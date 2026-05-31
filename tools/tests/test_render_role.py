import re
from pathlib import Path

from competency_tools.render import render_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"

# A citation key that survived rendering: lowercase slug, >=2 chars (mirrors the
# audit's _UNRESOLVED_CITE; the single-char "[n]" convention placeholder and the
# uppercase tags like [Inferred]/[UNVERIFIED] are deliberately excluded).
_CITE_SHAPE = re.compile(r"\[[a-z][a-z0-9-]+\]")


def test_render_role_writes_three_parts(tmp_path):
    written = render_role(CIO / "role.yaml")
    assert {p.name for p in written} == {
        "cio-framework-part1-framework-and-crosswalks.md",
        "cio-framework-part2-assessment-and-metrics.md",
        "cio-framework-part3-plans-toolkits-references.md",
    }
    p1 = (CIO / "output" / "cio-framework-part1-framework-and-crosswalks.md").read_text()
    assert p1.count("\n# ") == 0 and p1.startswith("# The World-Class CIO Competency Framework")
    assert "## Section 4. Crosswalk Tables" in p1
    assert "CAP-" not in p1


def test_rendered_parts_have_no_unconverted_citation_keys():
    # Issue #10: every source-key token must be converted to its numeric [n]
    # citation at render time; an unconverted key must never reach a board part.
    written = render_role(CIO / "role.yaml")
    for p in written:
        leaked = _CITE_SHAPE.findall(p.read_text(encoding="utf-8"))
        assert leaked == [], f"{p.name} leaked unconverted citation keys: {leaked}"
