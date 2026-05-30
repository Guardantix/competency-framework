import subprocess
from pathlib import Path

from competency_tools.render import render_role

ROOT = Path(__file__).resolve().parents[2]
CIO = ROOT / "cio-framework"

def test_rendered_output_matches_committed_head():
    render_role(CIO / "role.yaml")
    r = subprocess.run(
        ["git", "diff", "--exit-code", "--", "cio-framework/output/"],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode == 0, f"output diff not empty:\n{r.stdout}"
