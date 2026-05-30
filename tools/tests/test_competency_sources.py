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
    assert cs.competency("cio", "C-01").name == "Enterprise Technology Strategy and Roadmapping"
    assert cs.competency("cto", "C-01").name == "Technology Vision, Strategy and Bets"
    assert cs.competency("cpo", "C-01").name == "Product Vision and Strategy"
    assert cs.competency("coo", "C-01").name == "Operating Strategy and Execution"
    assert cs.competency("ciso", "C-01").name == "Enterprise Security Strategy and Roadmapping"


def test_unknown_role_raises():
    with pytest.raises(ValueError):
        CompetencySources(REPO).iter_competencies("caio")
