import pytest

from competency_tools.fit import Ladder, LadderLevel, assert_writable, resolve_profile_dir, scaffold_profile


def test_resolve_precedence(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    # default = sibling ../competency-profile
    assert resolve_profile_dir(repo, None, {}) == (repo.parent / "competency-profile")
    # env overrides default
    env_only = {"COMPETENCY_PROFILE_DIR": str(tmp_path / "env")}
    assert resolve_profile_dir(repo, None, env_only) == (tmp_path / "env")
    # explicit arg overrides env
    assert resolve_profile_dir(repo, str(tmp_path / "arg"), env_only) == (tmp_path / "arg")


def test_write_guard_rejects_inside_repo_and_outside_profile_dir(tmp_path):
    repo = tmp_path / "repo"
    pdir = tmp_path / "profile"
    repo.mkdir()
    pdir.mkdir()
    # inside the repo tree -> rejected
    with pytest.raises(ValueError, match="inside the framework repo"):
        assert_writable(repo / "leak.md", pdir, repo)
    # escaping the profile dir -> rejected
    with pytest.raises(ValueError, match="outside the profile directory"):
        assert_writable(tmp_path / "elsewhere.md", pdir, repo)
    # legitimate target under the profile dir -> ok
    assert_writable(pdir / "tester-fit.md", pdir, repo)


def test_scaffold_lists_all_caps_with_signal_comments():
    lad = Ladder(version="v1", levels=[LadderLevel(i, f"L{i}", "d") for i in range(1, 8)],
                 signal_rows=[("CAP-a", "signal a"), ("CAP-b", "signal b")])
    text = scaffold_profile({"CAP-a", "CAP-b"}, lad, "tester", "Test Person")
    assert "id: tester" in text and "name: Test Person" in text
    assert "CAP-a" in text and "signal a" in text  # signal rendered as a guiding comment
    assert text.count("capability:") == 2


def test_scaffold_handles_colon_in_name():
    import yaml
    lad = Ladder(version="v1", levels=[LadderLevel(i, f"L{i}", "d") for i in range(1, 8)],
                 signal_rows=[("CAP-a", "signal a")])
    text = scaffold_profile({"CAP-a"}, lad, "tester", "Smith: John")
    doc = yaml.safe_load(text)  # must parse without raising
    assert doc["profile"]["name"] == "Smith: John"
    assert doc["profile"]["id"] == "tester"
    assert doc["assessments"][0]["capability"] == "CAP-a"
