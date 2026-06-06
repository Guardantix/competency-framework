from competency_tools.cli import main


def test_fit_run_rejects_non_slug_id(tmp_path, capsys):
    # `fit run --id ../escape` must be refused before it builds a path outside the profile dir
    # (mirrors `fit init`'s slug gate; the public model is valid, so the guard is what stops it).
    rc = main(["fit", "run", "--id", "../escape", "--profile", str(tmp_path)])
    assert rc == 2
    # The guard's own message — not the generic "no profile" path (which would also exit 2).
    assert "must be a slug" in capsys.readouterr().err


def test_fit_run_profile_dir_is_a_file_no_crash(tmp_path, capsys):
    # When --profile points at a FILE (not a directory), auto-discovery must not raise on glob:
    # is_dir() guards the glob so it falls through to the clean "no profile" exit, not a traceback.
    f = tmp_path / "notadir"
    f.write_text("x", encoding="utf-8")
    rc = main(["fit", "run", "--profile", str(f)])
    assert rc == 2
    assert "no profile" in capsys.readouterr().err
