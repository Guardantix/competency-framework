from tests._fit import write_ladder
from tests.conftest import REPO, cli_run

LADDER = REPO / "capabilities" / "capability-ladder.yaml"


def test_fit_run_rejects_non_slug_id(tmp_path, capsys):
    # `fit run --id ../escape` must be refused before it builds a path outside the profile dir
    # (mirrors `fit init`'s slug gate; the public model is valid, so the guard is what stops it).
    from competency_tools.cli import main
    rc = main(["fit", "run", "--id", "../escape", "--profile", str(tmp_path)])
    assert rc == 2
    # The guard's own message — not the generic "no profile" path (which would also exit 2).
    assert "must be a slug" in capsys.readouterr().err


def test_fit_run_profile_dir_is_a_file_no_crash(tmp_path, capsys):
    # When --profile points at a FILE (not a directory), auto-discovery must not raise: Path.glob
    # yields an empty iterator on a non-directory path (verified on the project's min Python, 3.11+),
    # so it falls through to the clean "no profile" exit rather than a traceback.
    from competency_tools.cli import main
    f = tmp_path / "notadir"
    f.write_text("x", encoding="utf-8")
    rc = main(["fit", "run", "--profile", str(f)])
    assert rc == 2
    assert "no profile" in capsys.readouterr().err


def test_fit_validate_runs_when_model_present():
    if not LADDER.exists():
        import pytest
        pytest.skip("ladder not authored yet (Task 4)")
    r = cli_run("fit", "validate")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "FIT VALIDATE" in (r.stdout + r.stderr)


def test_fit_validate_missing_model_is_clean_error():
    # When the ladder is absent the CLI must exit 2 with a clear message, not crash.
    if LADDER.exists():
        import pytest
        pytest.skip("ladder present; missing-model path not exercised here")
    r = cli_run("fit", "validate")
    assert r.returncode == 2
    assert "not found" in (r.stdout + r.stderr)


def test_fit_validate_missing_model_unit(tmp_path, monkeypatch, capsys):
    # In-process, model-independent: with CAPS pointing at an empty dir, `fit validate`
    # must exit 2 with a "not found" message — stays covered after the ladder is authored.
    import competency_tools.cli as cli
    monkeypatch.setattr(cli, "CAPS", tmp_path)
    rc = cli.main(["fit", "validate"])
    assert rc == 2
    out = capsys.readouterr()
    assert "not found" in (out.out + out.err)


def _synthetic_model(tmp_path, monkeypatch):
    """Build a synthetic public model + library under a monkeypatched REPO/CAPS and return the
    profile dir to use. Shared by the init/run integration tests."""
    import competency_tools.cli as cli
    repo = tmp_path / "repo"
    caps = repo / "capabilities"
    caps.mkdir(parents=True)
    (caps / "capability-library.yaml").write_text(
        "status: stable\ncapabilities:\n"
        "  - { id: CAP-a, state: active, name: A, definition: d, anchor: {sfia9: [X], status: anchored}, "
        "seeded_by: [{role: cio, competency: C-01, name: n}, {role: ciso, competency: C-01, name: n}] }\n",
        encoding="utf-8")
    write_ladder(caps / "capability-ladder.yaml", signals=[("CAP-a", "s")])
    (caps / "role-demand.yaml").write_text(
        "version: v1\nroles:\n"
        "  - { role: cio, demand: [{capability: CAP-a, level: 6, rationale: r}] }\n"
        "  - { role: ciso, demand: [{capability: CAP-a, level: 7, rationale: r}] }\n", encoding="utf-8")
    monkeypatch.setattr(cli, "REPO", repo)
    monkeypatch.setattr(cli, "CAPS", caps)
    monkeypatch.setattr(cli, "_role_maps", lambda: {"cio": {"C-01": ["CAP-a"]}, "ciso": {"C-01": ["CAP-a"]}})
    return tmp_path / "profile"


def test_fit_init_then_run_render(tmp_path, monkeypatch):
    import competency_tools.cli as cli

    pdir = _synthetic_model(tmp_path, monkeypatch)
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"]) == 0
    prof = pdir / "tester.yaml"
    assert prof.exists()
    # Fill the scaffold in (replace the blank level/evidence).
    prof.write_text(
        "version: v1\nprofile:\n  id: tester\n  name: Test\nassessments:\n"
        "  - { capability: CAP-a, level: 5, evidence: e, date: 2026-06-05 }\n", encoding="utf-8")
    assert cli.main(["fit", "run", "--profile", str(pdir), "--render"]) == 0
    assert (pdir / "tester-fit.md").exists()


def test_fit_run_aborts_on_invalid_profile(tmp_path, monkeypatch, capsys):
    # The D7 gate: `fit run` must refuse to score a profile that fails F5 (here, empty evidence),
    # not rank it anyway. Guards the validate_profile wiring end-to-end through the CLI.
    import competency_tools.cli as cli
    pdir = _synthetic_model(tmp_path, monkeypatch)
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"]) == 0
    (pdir / "tester.yaml").write_text(
        "version: v1\nprofile:\n  id: tester\n  name: Test\nassessments:\n"
        '  - { capability: CAP-a, level: 5, evidence: "", date: 2026-06-05 }\n', encoding="utf-8")
    rc = cli.main(["fit", "run", "--profile", str(pdir)])
    assert rc == 1
    assert "FIT RUN ABORTED (invalid profile)" in capsys.readouterr().err


def test_fit_init_aborts_on_invalid_public_model(tmp_path, monkeypatch, capsys):
    # `fit init` seeds a scaffold from the public model (active caps + ladder signals), so a malformed
    # model must abort init the same way it aborts `fit run` — not silently write a profile seeded with
    # blank/stale guidance. Here CAP-a's evidence signal is blanked (trips F2); init must refuse with
    # rc 1 and leave no profile file behind.
    import competency_tools.cli as cli
    pdir = _synthetic_model(tmp_path, monkeypatch)
    caps = tmp_path / "repo" / "capabilities"
    write_ladder(caps / "capability-ladder.yaml", signals=[("CAP-a", '""')])  # blank signal trips F2
    rc = cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"])
    assert rc == 1
    assert "FIT INIT ABORTED (public model invalid)" in capsys.readouterr().err
    assert not (pdir / "tester.yaml").exists()   # nothing seeded from the bad model


def test_fit_init_refuses_overwrite(tmp_path, monkeypatch, capsys):
    # Re-running `fit init` must NOT clobber a user's filled-in self-assessment.
    import competency_tools.cli as cli
    pdir = _synthetic_model(tmp_path, monkeypatch)
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"]) == 0
    prof = pdir / "tester.yaml"
    prof.write_text("MY FILLED-IN PROFILE", encoding="utf-8")   # stand-in for the user's edits
    rc = cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"])
    assert rc == 2
    assert "already exists" in capsys.readouterr().err
    assert prof.read_text(encoding="utf-8") == "MY FILLED-IN PROFILE"   # bytes untouched


def test_fit_run_rejects_id_mismatch_before_rendering(tmp_path, monkeypatch, capsys):
    # `fit run --id alice` selects alice.yaml by stem; if the file's profile.id was hand-edited to
    # another valid slug (bob), rendering by the declared id would write bob-fit.md and clobber bob's
    # report while the CLI looked like it ran alice. The mismatch must abort (rc 2) before any render.
    import competency_tools.cli as cli
    pdir = _synthetic_model(tmp_path, monkeypatch)
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "alice", "--name", "Alice"]) == 0
    # Valid, fully-assessed profile — but the header declares a DIFFERENT (valid) id than the filename.
    (pdir / "alice.yaml").write_text(
        "version: v1\nprofile:\n  id: bob\n  name: Alice\nassessments:\n"
        "  - { capability: CAP-a, level: 5, evidence: e, date: 2026-06-05 }\n", encoding="utf-8")
    rc = cli.main(["fit", "run", "--profile", str(pdir), "--id", "alice", "--render"])
    assert rc == 2
    assert "does not match" in capsys.readouterr().err
    assert not (pdir / "bob-fit.md").exists()      # the cross-clobber this guards against
    assert not (pdir / "alice-fit.md").exists()    # nothing rendered at all


def test_fit_run_ambiguous_profiles_errors(tmp_path, monkeypatch, capsys):
    import competency_tools.cli as cli
    pdir = _synthetic_model(tmp_path, monkeypatch)
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "alice", "--name", "Alice"]) == 0
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "bob", "--name", "Bob"]) == 0
    # No --id and >1 profile -> exit 2 with an actionable "multiple profiles" message.
    rc = cli.main(["fit", "run", "--profile", str(pdir), "--render"])
    assert rc == 2
    err = capsys.readouterr().err
    assert "multiple profiles" in err and "alice" in err and "bob" in err
