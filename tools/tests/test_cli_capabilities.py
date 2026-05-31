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
