import subprocess
from pathlib import Path

from competency_tools.render import render_role

ROOT = Path(__file__).resolve().parents[2]
CIO = ROOT / "cio-framework"

# The oracle checks only the three rendered part files — not _RUN-SUMMARY.md,
# which is a hand-maintained doc and may be updated within the same branch.
PART_FILES = [
    "cio-framework/output/cio-framework-part1-framework-and-crosswalks.md",
    "cio-framework/output/cio-framework-part2-assessment-and-metrics.md",
    "cio-framework/output/cio-framework-part3-plans-toolkits-references.md",
]

def test_rendered_output_matches_committed_head():
    render_role(CIO / "role.yaml")
    r = subprocess.run(
        ["git", "diff", "--exit-code", "--"] + PART_FILES,
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode == 0, f"output diff not empty:\n{r.stdout}"
