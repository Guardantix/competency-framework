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
    # Exit code may be 0 (clean) or 1 (Tier-A/B failures); either way it must name the
    # Tier-B invariants — deferred on a provisional library, enforced on a stable one —
    # and never crash.
    assert r.returncode in (0, 1), r.stderr
    assert "Tier B" in (r.stdout + r.stderr)


def test_capabilities_mode_selection():
    # The (engine_mode, display_label) decision table for `capabilities validate`.
    # A provisional library defers Tier B by default and only gates it under --promote;
    # a *stable* library enforces Tier B on every run (continuous enforcement), so a later
    # regression fails the default run instead of surviving until someone passes --promote.
    from competency_tools.cli import _capabilities_mode

    assert _capabilities_mode(False, "provisional") == ("provisional", "provisional")
    assert _capabilities_mode(True, "provisional") == ("promote", "promote")
    assert _capabilities_mode(False, "stable") == ("promote", "stable")
    assert _capabilities_mode(True, "stable") == ("promote", "promote")


@pytest.mark.skipif(not LIB.exists(), reason="capability library not built yet (Task 11)")
def test_stable_library_default_run_enforces_tier_b():
    # On a stable library, the default (no --promote) run must ENFORCE Tier B, not defer it.
    import yaml

    status = yaml.safe_load(LIB.read_text(encoding="utf-8"))["status"]
    if status != "stable":
        pytest.skip("library not stable; continuous-enforcement path not exercised")
    r = _run("capabilities", "validate", "cio")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert "PASS (stable); Tier B enforced" in out
    assert "DEFERRED" not in out


def test_capabilities_validate_rejects_unmigrated_role(tmp_path, monkeypatch):
    # A role whose competency spine has no authored maps_to must be refused (rc=2), not
    # silently validated against an empty map. Driven through the CLI against a SYNTHETIC
    # role under a monkeypatched REPO, so the test does not depend on any real role staying
    # unmigrated: after Phase 2 all five leadership roles are migrated, so no real role can
    # serve as the "unmigrated" example (a spine-exists-but-empty-maps role only exists
    # synthetically). The gate logic itself is unit-tested in test_role_maps_gate.py.
    import contextlib
    import io

    import competency_tools.cli as cli

    spine = tmp_path / "cto-framework" / "spine"
    spine.mkdir(parents=True)
    spine.joinpath("competencies.yaml").write_text(
        "domains:\n  - id: A\n    name: A\n    blurb: b\n"
        "competencies:\n"
        "  - id: C-01\n    name: N C-01\n    domain: A\n    definition: d\n"
        "    primary_kpi_refs: [M-01]\n    maps_to: []\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(cli, "REPO", tmp_path)

    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        rc = cli.main(["capabilities", "validate", "cto"])
    assert rc == 2
    assert "no authored maps_to" in err.getvalue()
