import markdown_it
import pytest

from competency_tools.publish import (
    _MD_VERSION,
    _unique,
    md_to_tokens,
    render_tokens,
    slugify,
    split_banner,
    validate_prefix,
)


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
