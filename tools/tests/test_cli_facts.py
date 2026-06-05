from competency_tools.cli import main


def test_cli_facts_check_passes_on_empty_library(capsys, monkeypatch, tmp_path):
    # Point the CLI at a tmp repo with an empty library and no roles -> trivially passes.
    import competency_tools.cli as cli
    (tmp_path / "facts").mkdir()
    (tmp_path / "facts" / "facts-library.yaml").write_text(
        "version: v1.0\nsources: []\nfacts: []\n", encoding="utf-8")
    monkeypatch.setattr(cli, "REPO", tmp_path)
    rc = main(["facts", "check"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "FACTS CHECK: PASS" in out


def test_cli_facts_unknown_action_rejected():
    import pytest
    with pytest.raises(SystemExit):
        main(["facts", "bogus"])


def test_cli_facts_sync_aborts_on_invalid_library(capsys, monkeypatch, tmp_path):
    # facts sync must fail closed on a structurally-invalid master (here: duplicate source key)
    # rather than stamping invalid metadata into role files.
    import competency_tools.cli as cli
    (tmp_path / "facts").mkdir()
    (tmp_path / "facts" / "facts-library.yaml").write_text(
        "version: v1.0\n"
        "sources:\n"
        "  - key: dup\n    title: A\n    url: u1\n    used_by: [cio, cto]\n"
        "  - key: dup\n    title: B\n    url: u2\n    used_by: [cio, cto]\n"
        "facts: []\n", encoding="utf-8")
    monkeypatch.setattr(cli, "REPO", tmp_path)
    rc = main(["facts", "sync"])
    assert rc == 1
    assert "ABORTED" in capsys.readouterr().err
