import hashlib

import markdown_it
import pytest

from competency_tools.config import load_role
from competency_tools.publish import (
    _MD_VERSION,
    _unique,
    build_cover,
    build_published,
    build_toc,
    check_published_anchors,
    demote_level,
    md_to_tokens,
    part_header_text,
    prepare_part,
    publish_role,
    render_tokens,
    sha256_12,
    slugify,
    split_banner,
    stitch,
    validate_prefix,
    write_published,
)
from tests.conftest import make_role


def test_demote_level_rule():
    # A stray in-body h1 drops to h4 (below section level); every other heading +1, clamped at h6.
    assert demote_level(1) == 4
    assert [demote_level(n) for n in (2, 3, 4, 5, 6)] == [3, 4, 5, 6, 6]


def test_part_header_text_format():
    assert part_header_text(1, 3, "Framework and Crosswalks") == "Part 1 of 3 — Framework and Crosswalks"


def test_renderer_version_is_pinned():
    # The committed published bytes depend on markdown-it-py's serialization, so the module's
    # pin must equal the installed version (asserted here, never embedded in committed bytes).
    assert markdown_it.__version__ == _MD_VERSION


def test_table_rule_on_and_raw_html_escaped():
    # GFM table renders; html:false escapes raw-HTML/angle-bracket prose to literal text.
    tokens, env = md_to_tokens("| A | B |\n|---|---|\n| 1 | 2 |")
    assert "<table>" in render_tokens(tokens, env)
    tokens, env = md_to_tokens("P&L grew >90% when <month YYYY> shipped")
    out = render_tokens(tokens, env)
    assert "&amp;" in out and "&gt;90%" in out and "&lt;month YYYY&gt;" in out
    assert "<month" not in out  # never interpreted as a tag


def test_slugify_known_headings():
    assert slugify("1) Cover and Snapshot") == "1-cover-and-snapshot"
    assert slugify("C-01 Enterprise Technology Strategy") == "c-01-enterprise-technology-strategy"
    assert slugify("   ") == "section"  # empty -> stable fallback


def test_slugify_normalizes_accented_unicode():
    # NFKD-fold accented Latin to ASCII so a heading anchor stays meaningful (not "r-sum").
    assert slugify("Résumé and Naïve") == "resume-and-naive"
    assert slugify("Café Strategy") == "cafe-strategy"


def test_unique_collision_suffixing_is_deterministic():
    seen: dict[str, int] = {}
    assert _unique("dup", seen) == "dup"
    assert _unique("dup", seen) == "dup-1"
    assert _unique("dup", seen) == "dup-2"
    assert _unique("other", seen) == "other"


def test_unique_never_emits_an_already_reserved_id():
    # A natural slug "foo-1" then two "foo"s must NOT re-emit "foo-1" (a duplicate HTML id).
    seen: dict[str, int] = {}
    assert _unique("foo-1", seen) == "foo-1"
    assert _unique("foo", seen) == "foo"
    assert _unique("foo", seen) == "foo-2"  # skips the taken "foo-1"
    # every id handed out is distinct
    seen2: dict[str, int] = {}
    out = [_unique(s, seen2) for s in ["a", "a", "a-1", "a", "a-2", "a"]]
    assert len(out) == len(set(out)), f"duplicate id emitted: {out}"


# One representative of each heterogeneous banner style (header note above lists all six roles).
_CIO = "# Title\n## Part 1 of 3: X (Sections 1 to 4)\n\nVersion v1.0.\n\n---\n\n## 1) Cover\n\nBody.\n"
_COO = "# Title\n\n**Part 1 of 3: X.** Version 1.0.\n\n\n## 1) Cover\n\nBody.\n"
_CPO = "> One report in three parts. **Part 1 of 3**.\n\n## 1) Cover\n\n# In-body Title\n\nBody.\n"


@pytest.mark.parametrize("src", [_CIO, _COO, _CPO])
def test_split_banner_keys_off_first_numbered_section(src):
    prefix, body = split_banner(src, part_label="part 1")
    assert body.startswith("## 1) Cover")
    assert "## 1)" not in prefix  # the boundary line is the start of the body, never the prefix


def test_split_banner_fails_fast_without_numbered_section():
    with pytest.raises(ValueError, match="no '## N\\)' section heading"):
        split_banner("# Title\n\nJust prose, no numbered section.\n", part_label="part 2")


# Chrome above the first ## N): a single H1 title, the ## Part H2 label, a leading blockquote,
# paragraphs, --- rules. All must validate clean.
@pytest.mark.parametrize("prefix", [
    "# Title\n## Part 1 of 3: X\n\nVersion v1.0.\n\n---\n\n",   # cio/cto/caio
    "# Title\n\n**Part 1 of 3: X.** Version 1.0.\n\n\n",          # coo/ciso
    "> One report in three parts. **Part 1 of 3**.\n\n",         # cpo
])
def test_validate_prefix_accepts_known_chrome(prefix):
    validate_prefix(prefix, part_label="part 1")  # does not raise


@pytest.mark.parametrize("bad", [
    "# Title\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n",   # a table above the first section
    "# Title\n\n- a bullet list\n- second item\n\n",    # a list
    "# Title\n\n### A stray H3\n\n",                     # a heading that isn't title H1 / part H2
])
def test_validate_prefix_rejects_unrecognized_block(bad):
    with pytest.raises(ValueError, match="unexpected pre-section"):
        validate_prefix(bad, part_label="part 1")


def test_validate_prefix_rejects_banner_link_reference_definition():
    # A `[label]: url` definition stranded in the banner is parsed into env then discarded with the
    # prefix; a body `[label]` use would render as broken literal text. Reject it loudly.
    with pytest.raises(ValueError, match="link reference"):
        validate_prefix("# Title\n\n[ref]: https://example.com\n\n", part_label="part 1")


_PART = (
    "# Title\n## Part 1 of 3: X\n\nVersion v1.0.\n\n---\n\n"
    "## 1) Cover and Snapshot\n\n"
    "# In-body Restated Title\n\n"   # CAIO/CPO restate the role title inside §1
    "### 1.1 A subsection\n\nBody.\n\n"
    "## 3) Another Section\n\nMore.\n"
)


def test_prepare_part_demotes_anchors_and_collects_numbered_sections():
    seen: dict[str, int] = {}
    p = prepare_part(_PART, index=1, total=3,
                     filename="cio-framework-part1-framework-and-crosswalks.md", seen=seen)
    # synthesized part header data
    assert p.label == "Framework and Crosswalks"
    assert (p.sec_lo, p.sec_hi) == (1, 3)
    assert p.anchor == "part-1"
    # only originally-## N) headings are collected for the TOC (the in-body title + ### subsection excluded)
    assert [(n, t) for n, t, _ in p.sections] == [(1, "1) Cover and Snapshot"), (3, "3) Another Section")]
    # the discarded banner prefix is captured verbatim (for the oracle pin)
    assert p.discard.startswith("# Title\n## Part 1 of 3")
    assert "## 1)" not in p.discard


def test_prepare_part_demotion_levels():
    # ## N) sections -> h3; ### subsection -> h4; a stray in-body # title -> h4 (never h2/h3).
    seen: dict[str, int] = {}
    p = prepare_part(_PART, index=1, total=3, filename="r-framework-part1-x.md", seen=seen)
    tags = [(t.tag, tokens_text(p, i)) for i, t in enumerate(p.body_tokens) if t.type == "heading_open"]
    levels = {text: tag for tag, text in tags}
    assert levels["1) Cover and Snapshot"] == "h3"
    assert levels["In-body Restated Title"] == "h4"
    assert levels["1.1 A subsection"] == "h4"

    # Render-level guard: the token-tag checks above don't catch a mismatched close tag.
    # A dropped `close.tag` mutation would emit "<h3 ...>…</h2>"; pin that demoted headings
    # open AND close at their demoted level and no body heading sits at h1/h2.
    html = render_tokens(p.body_tokens, p.env)
    assert "<h2" not in html and "</h2>" not in html
    assert "</h3>" in html and "</h4>" in html
    assert html.count("<h3") == html.count("</h3>")
    assert html.count("<h4") == html.count("</h4>")


def tokens_text(prepared, open_index):
    return prepared.body_tokens[open_index + 1].content


def test_prepare_part_label_prefers_curated_over_filename():
    # A curated role.yaml label (board-grammatical) overrides the lossy filename-derived label;
    # an empty label falls back to the filename derivation (back-compat for roles without one).
    fn = "r-framework-part3-plans-toolkits-references.md"
    over = prepare_part(_PART, index=3, total=3, filename=fn, label="Plans, Toolkits and References", seen={})
    assert over.label == "Plans, Toolkits and References"
    fallback = prepare_part(_PART, index=3, total=3, filename=fn, label="", seen={})
    assert fallback.label == "Plans Toolkits References"   # filename slug drops the comma and "and"


def test_build_cover_is_deterministic_and_uses_role_date(tmp_path):
    role_yaml = make_role(tmp_path, id="t", title="The T Framework", version="v2.0", date="2026-01-15")
    rc = load_role(role_yaml)
    pins = [("part1.md", "aaaaaaaaaaaa"), ("theme.css", "bbbbbbbbbbbb")]
    a = build_cover(rc, pins)
    b = build_cover(rc, pins)
    assert a == b                                   # same inputs -> same bytes
    assert "<h1>The T Framework</h1>" in a
    assert "v2.0 · 2026-01-15" in a                 # role.yaml's authored date, never "today"
    assert "aaaaaaaaaaaa" in a and "bbbbbbbbbbbb" in a  # provenance pins present
    assert "<header class=\"cover\">" in a


def test_build_cover_escapes_html_special_chars(tmp_path):
    # Cover fields are escaped (defense-in-depth; acceptance #2): a title with &/<> must not leak raw.
    rc = load_role(make_role(tmp_path, id="s", title="CTO & <CISO>", version="v1", date="2026-01-01"))
    out = build_cover(rc, [("p1.md", "a" * 12)])
    assert "CTO &amp; &lt;CISO&gt;" in out
    assert "CTO & <CISO>" not in out


def test_sha256_12_is_first12():
    assert sha256_12(b"hello") == hashlib.sha256(b"hello").hexdigest()[:12]


def _prep(src, idx, filename):
    return prepare_part(src, index=idx, total=3, filename=filename, seen={})


def test_build_toc_is_source_aware():
    p = _prep(_PART, 1, "r-framework-part1-framework-and-crosswalks.md")
    toc = build_toc([p])
    # part header + its originally-## N) sections are present...
    assert 'href="#part-1"' in toc
    assert "Part 1 of 3 — Framework and Crosswalks" in toc
    assert ">1) Cover and Snapshot</a>" in toc
    assert ">3) Another Section</a>" in toc
    # ...but the demoted in-body title and the ### subsection are NOT (no duplicate role-title entries)
    assert "Restated Title" not in toc
    assert "1.1 A subsection" not in toc
    # every section href points at a real collected id
    ids = {sid for _, _, sid in p.sections}
    for sid in ids:
        assert f'href="#{sid}"' in toc


# A part ending in the unnumbered closing "## Limitations and Confidence Note" h2 (5 of 6 roles
# carry one; every banner advertises it as the closing section).
_PART_WITH_CLOSING = (
    "# Title\n## Part 3 of 3: X\n\nv1.\n\n---\n\n"
    "## 8) Plans\n\nBody.\n\n"
    "## 14) References\n\n1. A source.\n\n"
    "## Limitations and Confidence Note\n\nWhat to verify before board use.\n"
)


def test_toc_includes_unnumbered_closing_section_without_skewing_span():
    p = _prep(_PART_WITH_CLOSING, 3, "r-framework-part3-plans-toolkits-references.md")
    texts = [t for _, t, _ in p.sections]
    assert "Limitations and Confidence Note" in texts        # the closing note is a TOC section now
    assert (p.sec_lo, p.sec_hi) == (8, 14)                   # unnumbered -> excluded from the span
    toc = build_toc([p])
    assert ">Limitations and Confidence Note</a>" in toc
    # the in-body restated title (h1) and numbered sections still behave as before
    assert ">8) Plans</a>" in toc and ">14) References</a>" in toc


def test_heading_inline_markup_normalizes_toc_text_and_slug():
    # TOC label + slug come from the heading's rendered plain text, not the raw markdown source.
    src = ("# T\n## Part 1 of 3: X\n\nv1.\n\n---\n\n"
           "## 5) Risk **and** `Controls`\n\nBody.\n")
    p = _prep(src, 1, "r-part1-x.md")
    assert [t for _, t, _ in p.sections] == ["5) Risk and Controls"]   # no literal ** or backticks
    assert p.sections[0][2] == "5-risk-and-controls"                   # slug from the plain text
    html = render_tokens(p.body_tokens, p.env)
    assert "<strong>and</strong>" in html and "<code>Controls</code>" in html  # body keeps the markup


def test_toc_skips_headings_nested_in_blockquote():
    # A "## N)" nested in a blockquote is not a real section: it must not be collected (or skew span).
    src = ("# T\n## Part 1 of 3: X\n\nv1.\n\n---\n\n"
           "## 1) Real Section\n\n> ## 2) Quoted Heading\n\nBody.\n")
    p = _prep(src, 1, "r-part1-x.md")
    assert [n for n, _, _ in p.sections] == [1]   # the blockquoted "## 2)" is excluded
    assert (p.sec_lo, p.sec_hi) == (1, 1)
    # it is still demoted + anchored in the body (only the TOC collection is gated)
    html = render_tokens(p.body_tokens, p.env)
    assert "Quoted Heading" in html


def test_stitch_is_self_contained_single_h1_and_resolvable(tmp_path):
    rc = load_role(make_role(tmp_path, id="t", title="T", version="v1", date="2026-01-01"))
    p = _prep(_PART, 1, "r-framework-part1-framework-and-crosswalks.md")
    cover = build_cover(rc, [("part1.md", "a" * 12)])
    toc = build_toc([p])
    html = stitch(rc, "body { color: #222; }\n", cover, toc, [p])
    assert html.count("<h1>") == 1                     # the cover is the sole <h1>
    assert "<style>" in html and "<link" not in html   # theme inlined, no external fetch
    assert '<section class="part" id="part-1">' in html
    assert check_published_anchors(html) == []         # every TOC/heading href resolves (M1 slice)


def test_check_published_anchors_flags_dangling_link():
    assert check_published_anchors('<a href="#nope">x</a><h3 id="real">y</h3>') == \
        ["dangling internal link #nope (no matching id)"]


def test_check_published_anchors_ignores_css_attribute_selectors_in_style():
    # The inlined theme <style> can carry CSS attribute selectors (a[href="#x"], [id="y"]) that are
    # NOT real links/ids — they must not produce false dangling-link errors (the theme is swappable).
    html = (
        '<style>\n'
        'a[href="#ghost"] { color: red; }\n'
        '[id="phantom"] { font-weight: bold; }\n'
        '</style>\n'
        '<a href="#real">x</a><h3 id="real">y</h3>\n'
        '<a href="https://example.com/#frag">ext</a>'  # external href must also be ignored
    )
    assert check_published_anchors(html) == []


def test_check_published_anchors_ignores_hyphenated_id_and_href_attributes():
    # `data-id="x"` / `data-href="#x"` are NOT real ids/links — the word-boundary guard must not
    # let a hyphenated cousin harvest a phantom id (masking a real dangling link) or a phantom link.
    html = '<span data-id="ghost"></span><a data-href="#decoy">d</a><a href="#ghost">y</a>'
    assert check_published_anchors(html) == ["dangling internal link #ghost (no matching id)"]


# A 3-part mini role exercising the heterogeneous banners (## Part H2, bold part line, blockquote)
# and the M2 home shapes (a #### C-NN heading, a **M-NN …** def, a numbered reference list).
_MINI_OUTPUT = {
    "p1.md": ("# T\n## Part 1 of 3: Framework and Crosswalks (Sections 1 to 4)\n\nv1.\n\n---\n\n"
              "## 1) Cover and Snapshot\n\n# In-body Restated Title\n\nIntro mentions C-01.\n\n"
              "## 3) Competency Framework\n\n#### C-01 Strategy\n\nDefinition of C-01.\n"),
    "p2.md": ("# T\n\n**Part 2 of 3: Assessment and Metrics (Sections 5-7).** v1.\n\n\n"
              "## 5) Rubric\n\nUses M-01 early.\n\n"
              "## 7) KPI/OKR and Formulas Library\n\n**M-01 Spend.** Definition.\n"),
    "p3.md": ("> One report in three parts. **Part 3 of 3** (Sections 8-14).\n\n"
              "## 8) Plans\n\nSee [1].\n\n## 14) References\n\n1. A Source. http://x (accessed y).\n"),
}


def _mini_role(tmp_path):
    parts = [{"file": f"p{n}.md", "banner_id": f"b{n}", "prose": [], "normalize": []} for n in (1, 2, 3)]
    banners = {f"b{n}": "# T\n" for n in (1, 2, 3)}
    # source_count=1 matches the single reference entry in _MINI_OUTPUT's p3 — it is publish-irrelevant
    # in M1 but bounds M2's _anchor_ref_homes (this helper is reused by the M2 link test).
    return make_role(tmp_path, id="t", title="The T Framework", version="v1", date="2026-01-01",
                     source_count=1, parts=parts, banners=banners, output=_MINI_OUTPUT)


def test_publish_role_writes_self_contained_doc(tmp_path):
    paths = publish_role(_mini_role(tmp_path))
    assert len(paths) == 2
    html_out, md_out = paths
    assert html_out.name == "t-framework.html"
    assert html_out.parent.name == "published"
    html = html_out.read_text(encoding="utf-8")
    assert html.count("<h1>") == 1
    assert "<style>" in html and "<link" not in html
    assert check_published_anchors(html) == []
    assert md_out.name == "t-framework.md"
    assert md_out.parent.name == "published"


def test_publish_role_is_deterministic(tmp_path):
    html_a, _ = publish_role(_mini_role(tmp_path))
    html_b, _ = publish_role(_mini_role(tmp_path / "second"))
    a = html_a.read_text(encoding="utf-8")
    b = html_b.read_text(encoding="utf-8")
    # identical inputs (different dir) -> byte-identical output (no clock/order leak)
    assert a == b


def test_build_published_returns_html_without_writing(tmp_path):
    # The build seam is pure: it returns (path, html) but touches no disk, so cli._publish can
    # build every role before writing any (publish-all is all-or-nothing).
    out, html = build_published(_mini_role(tmp_path))
    assert out.name == "t-framework.html" and out.parent.name == "published"
    assert not out.exists()                                   # build wrote nothing
    assert html.count("<h1>") == 1 and check_published_anchors(html) == []
    written = write_published(out, html)
    assert written == out and out.read_text(encoding="utf-8") == html


def test_build_published_fails_fast_on_unresolved_anchor(tmp_path, monkeypatch):
    # publish self-validates its own output: a dangling internal link raises before any write.
    monkeypatch.setattr("competency_tools.publish.check_published_anchors",
                        lambda html: ["dangling internal link #ghost (no matching id)"])
    with pytest.raises(ValueError, match="unresolved internal anchors"):
        build_published(_mini_role(tmp_path))
