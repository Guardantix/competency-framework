import subprocess
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1]
LIB = TOOLS.parent / "capabilities" / "capability-library.yaml"


def _run(*args):
    return subprocess.run(["python3", "-m", "competency_tools.cli", *args],
                          cwd=TOOLS, capture_output=True, text=True)


@pytest.mark.skipif(not LIB.exists(), reason="capability library not built yet (Task 11)")
def test_capabilities_validate_cio_runs_and_lists_tier_b():
    r = _run("capabilities", "validate", "cio")
    # Exit code may be 0 (clean) or 1 (Tier-A gaps during authoring); either way it must
    # name the deferred Tier-B invariants and never crash.
    assert r.returncode in (0, 1), r.stderr
    assert "Tier B" in (r.stdout + r.stderr)


def test_capabilities_validate_rejects_non_cio_role():
    # Phase 1 only supports cio; a non-cio role must be refused (not silently validated as cio).
    r = _run("capabilities", "validate", "cto")
    assert r.returncode == 2
    assert "only 'cio'" in (r.stdout + r.stderr)
