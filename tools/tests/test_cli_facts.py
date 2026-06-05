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
