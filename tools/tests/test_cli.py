import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def test_cli_audit_cio_exit_zero():
    r = subprocess.run(
        ["python3", "-m", "competency_tools.cli", "audit", "cio"],
        cwd=ROOT / "tools", capture_output=True, text=True,
    )
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PASS" in r.stdout
