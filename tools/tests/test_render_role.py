from pathlib import Path

from competency_tools.render import render_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"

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
