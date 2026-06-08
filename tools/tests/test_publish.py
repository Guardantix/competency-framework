import markdown_it

from competency_tools.publish import _MD_VERSION, md_to_tokens, render_tokens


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
