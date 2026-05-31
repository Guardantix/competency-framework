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


@pytest.mark.skipif(not LIB.exists(), reason="capability library not built yet (Task 11)")
def test_capabilities_validate_supports_migrated_cto():
    # cto is migrated (Phase 2): it has an authored maps_to spine, so it is validated
    # (not refused). Exit 0 (clean) or 1 (Tier-A gaps); either way it lists Tier B.
    r = _run("capabilities", "validate", "cto")
    assert r.returncode in (0, 1), r.stderr
    assert "Tier B" in (r.stdout + r.stderr)


def test_capabilities_validate_rejects_unmigrated_role():
    # A role with no authored maps_to spine yet (cpo here) must be refused, not silently
    # validated against the wrong maps.
    r = _run("capabilities", "validate", "cpo")
    assert r.returncode == 2
    assert "no authored maps_to" in (r.stdout + r.stderr)
