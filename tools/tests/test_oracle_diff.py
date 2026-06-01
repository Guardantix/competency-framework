import subprocess
from pathlib import Path

import pytest

from competency_tools.render import render_role

ROOT = Path(__file__).resolve().parents[2]

# The oracle checks only the three rendered part files per role — not _RUN-SUMMARY.md,
# which is hand-maintained and may be updated within the same branch.
ROLE_PART_FILES = {
    role: [f"{role}-framework/output/{role}-framework-part{n}-{suffix}.md"
           for n, suffix in [(1, "framework-and-crosswalks"),
                             (2, "assessment-and-metrics"),
                             (3, "plans-toolkits-references")]]
    for role in ("cio", "coo", "cto", "cpo", "ciso")
}


@pytest.mark.parametrize("role", list(ROLE_PART_FILES))
def test_rendered_output_matches_committed_head(role):
    render_role(ROOT / f"{role}-framework" / "role.yaml")
    r = subprocess.run(
        ["git", "diff", "--exit-code", "--"] + ROLE_PART_FILES[role],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode == 0, f"{role} output diff not empty:\n{r.stdout}"
