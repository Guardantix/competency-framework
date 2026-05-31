import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCR = ROOT / "cio-framework" / "_scratch"

def _run(script: str) -> str:
    r = subprocess.run(["python3", str(SCR / script)], cwd=ROOT, capture_output=True, text=True)
    return r.stdout + r.stderr

def test_legacy_kpicheck_tight_binding_passes():
    # Redundant cross-check: the tight KPI phrase->M-id binder is now authoritative in the
    # config-driven audit (issue #7, see test_audit_kpi_binding.py), driven by the spine's
    # per-metric `binding_phrase`. This legacy script is kept as an independent reimplementation
    # that must agree -- every distinctive metric phrase binds to its correct M-id.
    out = _run("_kpicheck.py")
    assert "RESULT: PASS" in out, out

def test_legacy_audit_has_only_swap_heuristic_noise():
    # _audit.py CHECK 5 is a loose +/-22-char adjacency heuristic that false-positives when a
    # competency lists its KPIs in sequence (e.g. M-15 next to M-16). Those hits are inherent to the
    # committed reference (rendered == committed, proven by the Task-9 oracle) and are confirmed NOT
    # real by the tight binder above and by the config-driven audit (Task 10). The deterministic
    # checks must yield ZERO failures; the only permitted issue lines are the swap-heuristic ones.
    out = _run("_audit.py")
    # Issue lines are indented with exactly 3 spaces + dash (the manifest list format).
    issues = [ln for ln in out.splitlines() if ln.startswith("   - ")]
    nonswap = [ln for ln in issues if "possible swap" not in ln]
    assert nonswap == [], "non-swap audit failures:\n" + "\n".join(nonswap)
