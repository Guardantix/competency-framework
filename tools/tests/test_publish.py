import markdown_it

from competency_tools.publish import _MD_VERSION, _unique, md_to_tokens, render_tokens, slugify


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
