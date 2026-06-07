import pytest

from competency_tools.competency_sources import ROLES, CompetencySources

REPO = __import__("pathlib").Path(__file__).resolve().parents[2]


def test_each_role_has_14_competencies():
    cs = CompetencySources(REPO)
    for role in ROLES:
        comps = cs.iter_competencies(role)
        assert len(comps) == 14, f"{role}: {len(comps)}"
        assert [c.id for c in comps] == [f"C-{i:02d}" for i in range(1, 15)]


def test_known_competency_names():
    cs = CompetencySources(REPO)

    def name(role: str, c_id: str) -> str:
        comp = cs.competency(role, c_id)
        assert comp is not None, f"{role} {c_id} not found"
        return comp.name

    assert name("cio", "C-01") == "Enterprise Technology Strategy and Roadmapping"
    assert name("cto", "C-01") == "Technology Vision, Strategy and Bets"
    assert name("cpo", "C-01") == "Product Vision and Strategy"
    assert name("coo", "C-01") == "Operating Strategy and Execution"
    assert name("ciso", "C-01") == "Enterprise Security Strategy and Roadmapping"
    assert name("caio", "C-01") == "AI Vision, Strategy and Business Alignment"


def test_unknown_role_raises():
    with pytest.raises(ValueError):
        CompetencySources(REPO).iter_competencies("cmo")


def test_expected_competencies_constant():
    from competency_tools.competency_sources import EXPECTED_COMPETENCIES

    assert EXPECTED_COMPETENCIES == 14


def test_competency_count_guard_reads_the_constant(monkeypatch):
    # The C-01..C-14 invariant lives in EXPECTED_COMPETENCIES; the guard must reference it, not a
    # re-inlined literal (issue #68). Bump the constant and a real 14-competency role must now fail.
    import competency_tools.competency_sources as csrc

    monkeypatch.setattr(csrc, "EXPECTED_COMPETENCIES", 99)
    with pytest.raises(ValueError, match="expected 99 competencies"):
        csrc.CompetencySources(REPO).iter_competencies("cio")


def test_null_competencies_key_raises_clean_error(tmp_path):
    # An explicit `competencies: null` in the spine must surface the clean
    # "expected 14" ValueError (via the count guard), not a raw TypeError.
    spine = tmp_path / "cio-framework" / "spine"
    spine.mkdir(parents=True)
    (spine / "competencies.yaml").write_text("competencies: null\n", encoding="utf-8")
    with pytest.raises(ValueError, match="expected 14"):
        CompetencySources(tmp_path).iter_competencies("cio")
