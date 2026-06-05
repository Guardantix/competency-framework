import subprocess
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
LADDER = TOOLS.parent / "capabilities" / "capability-ladder.yaml"


def _run(*args):
    return subprocess.run(["python3", "-m", "competency_tools.cli", *args],
                          cwd=TOOLS, capture_output=True, text=True)


def test_fit_validate_runs_when_model_present():
    if not LADDER.exists():
        import pytest
        pytest.skip("ladder not authored yet (Task 4)")
    r = _run("fit", "validate")
    assert r.returncode in (0, 1), r.stderr
    assert "FIT VALIDATE" in (r.stdout + r.stderr)


def test_fit_validate_missing_model_is_clean_error():
    # When the ladder is absent the CLI must exit 2 with a clear message, not crash.
    if LADDER.exists():
        import pytest
        pytest.skip("ladder present; missing-model path not exercised here")
    r = _run("fit", "validate")
    assert r.returncode == 2
    assert "not found" in (r.stdout + r.stderr)
