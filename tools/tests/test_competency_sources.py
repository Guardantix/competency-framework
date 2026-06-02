import pytest

from competency_tools.competency_sources import ROLES, CompetencySources

REPO = __import__("pathlib").Path(__file__).resolve().parents[2]


def test_each_role_has_14_competencies():
    cs = CompetencySources(REPO)
    for role in ROLES:
        comps = cs.iter_competencies(role)
        assert len(comps) == 14, f"{role}: {len(comps)}"
        assert [c.id for c in comps] == [f"C-{i:02d}" for i in range(1, 15)]


def test_known_names_parse_per_format():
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
