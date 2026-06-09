from types import SimpleNamespace

import pytest

from competency_tools.models import ROLES
from competency_tools.publish import _COVER_NOTE
from competency_tools.publish_md import (
    Heading,
    Homes,
    _MdPart,
    build_contents_md,
    build_cover_md,
    build_published_md,
    check_md_anchors,
    demote_headings,
    detect_homes,
    gh_slugify,
    iter_headings,
    linkify_refs,
    stitch_md,
)
from tests.conftest import REPO, cli_run, make_role


def test_gh_slugify_worked_examples():
    # The §3.2 fixtures — these are the slugs GitHub generates for the corpus's heading texts.
    seen: dict[str, int] = {}
    assert gh_slugify("7) KPI/OKR and Formulas Library", seen) == "7-kpiokr-and-formulas-library"
    assert gh_slugify("14) References", seen) == "14-references"
    # The em-dash is dropped and its surrounding spaces collapse to a DOUBLE hyphen — the exact
    # slug the synthesized part header carries on GitHub (publish.slugify would collapse it to one).
    assert (
        gh_slugify("Part 1 of 3 — Framework and Crosswalks", seen)
        == "part-1-of-3--framework-and-crosswalks"
    )
    # Punctuation set: quotes and parens dropped, the internal hyphen kept.
    assert gh_slugify('What "world-class" means (definition)', seen) == "what-world-class-means-definition"


def test_gh_slugify_document_order_dedup():
    # First occurrence keeps the bare slug; later identical headings get -1, -2 in document order.
    seen: dict[str, int] = {}
    a = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    b = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    assert a == "c-01-technology-vision-strategy-and-bets"
    assert b == "c-01-technology-vision-strategy-and-bets-1"


def test_gh_slugify_dedup_against_natural_collision():
    # A natural "...-1" heading reserves that slug, so a later collision skips to -2 (github-slugger
    # semantics: the generated suffix is itself checked against seen).
    seen: dict[str, int] = {}
    assert gh_slugify("Foo", seen) == "foo"
    assert gh_slugify("Foo 1", seen) == "foo-1"
    assert gh_slugify("Foo", seen) == "foo-2"


_BODY = (
    "## 1) Cover and Snapshot\n"
    "\n"
    "# Restated Title\n"
    "\n"
    '### What "world-class" means\n'
    "\n"
    "Prose with a `## not a heading` code span.\n"
    "\n"
    "```text\n"
    "## also not a heading\n"
    "#### nor this\n"
    "```\n"
    "\n"
    "#### C-01 Technology Vision\n"
)


def test_iter_headings_levels_text_and_skips_code():
    hs = iter_headings(_BODY)
    assert [(h.level, h.text) for h in hs] == [
        (2, "1) Cover and Snapshot"),
        (1, "Restated Title"),
        (3, 'What "world-class" means'),
        (4, "C-01 Technology Vision"),
    ]
    # The fenced `## also not a heading` / `#### nor this` lines are NOT headings.
    assert all(isinstance(h, Heading) for h in hs)


def test_demote_headings_mirrors_html_rule_and_leaves_code():
    out = demote_headings(_BODY)
    lines = out.split("\n")
    assert lines[0] == "### 1) Cover and Snapshot"        # h2 -> h3
    assert lines[2] == "#### Restated Title"              # stray in-body h1 -> h4
    assert lines[4] == '#### What "world-class" means'    # h3 -> h4
    assert lines[-2] == "##### C-01 Technology Vision"    # h4 -> h5 (lines[-1] is "" from the trailing \n)
    assert out.endswith("\n")                             # round-trip preserves the body's trailing newline
    assert "## also not a heading" in out                 # fenced code untouched
    assert "Prose with a `## not a heading` code span." in out


def test_iter_headings_raises_on_setext():
    with pytest.raises(ValueError, match="non-ATX"):
        iter_headings("Title\n---\n\nbody\n")


def _h(level, text, slug):
    return Heading(level=level, nesting=0, text=text, line=0, slug=slug)


def test_detect_homes_first_competency_and_section_titles():
    # Shape-agnostic: the KPI registry below is a #### heading (COO/CAIO shape); detect_homes finds
    # the M home by the SECTION TITLE, never the per-metric heading.
    headings = [
        _h(4, "C-01 Vision", "c-01-vision"),            # first def -> the home
        _h(2, "7) KPI/OKR and Formulas Library", "7-kpiokr-and-formulas-library"),
        _h(4, "M-01 Operating Margin", "m-01-operating-margin"),  # per-metric heading: NOT a home
        _h(2, "14) References", "14-references"),
        _h(4, "C-01 Vision", "c-01-vision-1"),          # part-2 rubric duplicate: ignored (first wins)
    ]
    homes = detect_homes(headings)
    assert homes.competency == {"C-01": "c-01-vision"}
    assert homes.kpi_section == "7-kpiokr-and-formulas-library"
    assert homes.references_section == "14-references"


def test_detect_homes_number_agnostic_for_caio_offset():
    headings = [
        _h(2, "8) KPI/OKR and Formulas Library", "8-kpiokr-and-formulas-library"),
        _h(2, "15) References", "15-references"),
    ]
    homes = detect_homes(headings)
    assert homes.kpi_section == "8-kpiokr-and-formulas-library"
    assert homes.references_section == "15-references"


def test_detect_homes_fails_loud_on_missing_or_duplicate_section():
    with pytest.raises(ValueError, match="KPI/OKR and Formulas Library"):
        detect_homes([_h(2, "14) References", "14-references")])  # no KPI section
    with pytest.raises(ValueError, match="References"):
        detect_homes([                                            # two References sections
            _h(2, "7) KPI/OKR and Formulas Library", "7-kpiokr-and-formulas-library"),
            _h(2, "14) References", "14-references"),
            _h(2, "15) References", "15-references"),
        ])


_HOMES = Homes(
    competency={"C-01": "c-01-vision", "C-02": "c-02-arch"},
    kpi_section="7-kpiokr-and-formulas-library",
    references_section="14-references",
)


def test_linkify_single_tokens():
    body = "A bet (C-01) measured by M-18 and M-26, cited [1].\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == (
        "A bet ([C-01](#c-01-vision)) measured by [M-18](#7-kpiokr-and-formulas-library) and "
        "[M-26](#7-kpiokr-and-formulas-library), cited [[1]](#14-references).\n"
    )
    assert missing == []


def test_linkify_skips_ranges_in_every_family():
    body = "Spans C-01 to C-14, M-01 through M-31, and [1] to [49] stay plain.\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == body                       # nothing rewritten
    assert missing == []


def test_linkify_leaves_multipart_ids_unlinked():
    # A multi-part identifier whose first two digits look like a KPI id must stay WHOLE: an OMB
    # memorandum (M-YY-NN, which the CAIO corpus cites and embeds in PDF URLs) and a future 3-digit
    # id both collide with the M-NN shape. The `(?![\d-])` boundary (mirroring the audit's KPI-ref
    # scan) leaves them plain — a bare `[M-25](...)` would both mis-link AND corrupt the reference
    # URL it sits inside — while a real adjacent KPI ref still links.
    body = (
        "OMB Memorandum M-25-21 and M-24-10 govern this; metric M-18 still links.\n"
        "URL .../uploads/2025/02/M-25-21-Accelerating-Federal-Use-of-AI.pdf stays intact.\n"
        "A future M-100 is left whole, not mangled.\n"
    )
    out, missing = linkify_refs(body, _HOMES)
    assert "[M-25]" not in out and "[M-24]" not in out and "[M-10]" not in out
    assert "M-25-21" in out and "M-24-10" in out and "M-100" in out
    assert "/uploads/2025/02/M-25-21-Accelerating" in out          # reference URL uncorrupted
    assert "[M-18](#7-kpiokr-and-formulas-library)" in out         # real KPI ref still links
    assert missing == []


def test_linkify_skips_code_spans_fences_and_existing_links():
    body = (
        "Inline `M-01` and `[1]` stay plain.\n"
        "An [existing M-02 link](#elsewhere) is untouched.\n"
        "\n"
        "```\nM-01 and [1] in a fence stay plain\n```\n"
        "\n"
        "#### M-01 Heading line is never linkified\n"
    )
    out, missing = linkify_refs(body, _HOMES)
    assert "`M-01`" in out and "`[1]`" in out
    assert "[existing M-02 link](#elsewhere)" in out
    assert "M-01 and [1] in a fence stay plain" in out
    assert "#### M-01 Heading line is never linkified" in out
    assert missing == []


def test_linkify_skips_indented_code_block():
    # A 4-space indented code block (markdown-it `code_block`, distinct from a fenced block) is
    # also located via the token map and never linkified.
    body = "Para before.\n\n    M-01 indented code stays plain\n\nAfter.\n"
    out, missing = linkify_refs(body, _HOMES)
    assert "    M-01 indented code stays plain" in out   # token inside the code block untouched
    assert missing == []


def test_linkify_collects_missing_competency_home():
    body = "Reference to C-99 has no definition heading.\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == body                       # left plain, never linked to a guess
    assert missing == ["C-99"]


def test_build_cover_md_h1_version_note_and_part_pins_only():
    rc = SimpleNamespace(title="World-Class CTO Competency Framework", version="v1.0", date="2026-05-29")
    pins = [("cto-framework-part1-x.md", "a1b2c3d4e5f6"),
            ("cto-framework-part2-x.md", "0f0f0f0f0f0f"),
            ("cto-framework-part3-x.md", "121212121212")]
    out = build_cover_md(rc, pins)
    lines = out.split("\n")
    assert lines[0] == "# World-Class CTO Competency Framework"     # the sole H1
    assert lines[1] == "v1.0 · 2026-05-29"
    assert f"> {_COVER_NOTE}" in out                                # the shared one-document note
    assert "<details><summary>Provenance</summary>" in out
    assert "- `cto-framework-part1-x.md` `a1b2c3d4e5f6`" in out
    assert "theme.css" not in out                                  # no theme pin in the Markdown cover


def test_build_contents_md_bold_label_parts_and_nested_sections():
    parts = [
        _MdPart(index=1, label="Framework", header_text="Part 1 of 3 — Framework",
                orig_headings=[], demoted_body="", header_slug="part-1-of-3--framework",
                sections=[(1, "1) Cover and Snapshot", "1-cover-and-snapshot"),
                          (None, "Limitations and Confidence Note", "limitations-and-confidence-note")]),
    ]
    out = build_contents_md(parts)
    assert out.split("\n")[0] == "**Contents**"     # bold label, NOT a heading (parts stay the only H2)
    assert "- [Part 1 of 3 — Framework](#part-1-of-3--framework)" in out
    assert "  - [1) Cover and Snapshot](#1-cover-and-snapshot)" in out
    assert "  - [Limitations and Confidence Note](#limitations-and-confidence-note)" in out


def test_stitch_md_layout():
    cover = "# Title\nv1.0 · 2026-05-29\n"
    contents = "**Contents**\n\n- [Part 1 of 1 — F](#part-1-of-1--f)\n"
    part = _MdPart(index=1, label="F", header_text="Part 1 of 1 — F", orig_headings=[],
                   demoted_body="", sec_lo=1, sec_hi=4, body="### 1) Cover\n\nProse.\n")
    out = stitch_md(cover, contents, [part])
    assert out == (
        "# Title\n"
        "v1.0 · 2026-05-29\n"
        "\n"
        "**Contents**\n"
        "\n"
        "- [Part 1 of 1 — F](#part-1-of-1--f)\n"
        "\n"
        "## Part 1 of 1 — F\n"
        "\n"
        "*Sections 1–4*\n"
        "\n"
        "### 1) Cover\n"
        "\n"
        "Prose.\n"
    )


def test_check_md_anchors_passes_when_every_href_resolves():
    md = (
        "# Title\n\n"
        "- [Go](#1-cover)\n\n"
        "### 1) Cover\n\n"
        "See [M-01](#7-kpiokr-and-formulas-library).\n\n"
        "## 7) KPI/OKR and Formulas Library\n"
    )
    assert check_md_anchors(md) == []


def test_check_md_anchors_reports_dangling_link():
    md = "# Title\n\n[broken](#nope)\n\n### 1) Cover\n"
    errs = check_md_anchors(md)
    assert errs == ["dangling internal link #nope (no matching heading slug)"]


def _fixture_role(tmp_path):
    # Two parts: §1 with a competency def + an inline ref, §2 with the two required section homes.
    part1 = (
        "# Banner Title\n"
        "## Part 1 of 2: F\n"
        "\n"
        "## 1) Cover and Snapshot\n"
        "\n"
        "Bet C-01 measured by M-01, cited [1]. Range C-01 to C-01 stays plain.\n"
        "\n"
        "#### C-01 Vision and Strategy\n"
        "\n"
        "Definition prose.\n"
    )
    part2 = (
        "# Banner Title\n"
        "## Part 2 of 2: M\n"
        "\n"
        "## 7) KPI/OKR and Formulas Library\n"
        "\n"
        "**M-01 Spend.** Definition.\n"
        "\n"
        "## 14) References\n"
        "\n"
        "1. A source.\n"
        "\n"
        "## Limitations and Confidence Note\n"
        "\n"
        "Reverify before board use.\n"
    )
    return make_role(
        tmp_path / "t-framework", id="t", title="Test Framework", version="v1.0", date="2026-05-29",
        kpi_range={"prefix": "M", "first": 1, "last": 1},
        competency_range={"prefix": "C", "first": 1, "last": 1},
        parts=[
            {"file": "t-framework-part1-f.md", "banner_id": "b1", "prose": [], "normalize": [], "label": "F"},
            {"file": "t-framework-part2-m.md", "banner_id": "b2", "prose": [], "normalize": [], "label": "M"},
        ],
        banners={"b1": "# Banner Title\n", "b2": "# Banner Title\n"},
        output={"t-framework-part1-f.md": part1, "t-framework-part2-m.md": part2},
    )


def test_build_published_md_end_to_end(tmp_path):
    role_yaml = _fixture_role(tmp_path)
    out, md = build_published_md(role_yaml)
    assert out.name == "t-framework.md"
    assert out.parent.name == "published"
    # Cover H1 + part headers are the only H1/H2 structure; sections demote to H3.
    assert md.startswith("# Test Framework\nv1.0 · 2026-05-29\n")
    assert "## Part 1 of 2 — F" in md and "## Part 2 of 2 — M" in md
    assert "### 1) Cover and Snapshot" in md
    assert "##### C-01 Vision and Strategy" in md          # h4 def -> h5 after demotion
    # Cross-references: C deep-links to its definition, M/[n] to their section homes.
    assert "[C-01](#c-01-vision-and-strategy)" in md
    assert "[M-01](#7-kpiokr-and-formulas-library)" in md
    assert "[[1]](#14-references)" in md
    assert "C-01 to C-01 stays plain" in md                # range untouched


def test_build_published_md_is_deterministic(tmp_path):
    role_yaml = _fixture_role(tmp_path)
    _, a = build_published_md(role_yaml)
    _, b = build_published_md(role_yaml)
    assert a == b


@pytest.mark.parametrize("role", ROLES)
def test_build_published_md_real_corpus_clean(role):
    # Every real role builds with no dangling anchor and no unhomed cross-reference.
    role_yaml = REPO / f"{role}-framework" / "role.yaml"
    out, md = build_published_md(role_yaml)
    assert out == REPO / f"{role}-framework" / "published" / f"{role}-framework.md"
    assert check_md_anchors(md) == []


def test_cli_publish_writes_and_prints_both_artifacts():
    # `publish cio` must build+write the .html AND the .md and print both paths. Re-publishing is
    # byte-deterministic, so it rewrites the committed cio artifacts identically — no cleanup needed
    # (the byte-oracle separately proves the committed bytes have not drifted).
    res = cli_run("publish", "cio")
    assert res.returncode == 0, res.stderr
    assert "cio-framework/published/cio-framework.html" in res.stdout
    assert "cio-framework/published/cio-framework.md" in res.stdout
