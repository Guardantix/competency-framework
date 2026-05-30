from pathlib import Path

from competency_tools.models import load_competencies, load_kpis

CIO = Path(__file__).resolve().parents[2] / "cio-framework"


def test_kpi_registry_contiguous_31():
    kr = load_kpis(CIO / "spine" / "kpi-registry.yaml")
    assert kr.ids == [f"M-{i:02d}" for i in range(1, 32)]
    for m in kr.metrics:
        assert m.lead_lag in {"Leading", "Lagging"}
        assert m.primary_competency.startswith("C-")


def test_competencies_14_and_refs_resolve():
    kr = load_kpis(CIO / "spine" / "kpi-registry.yaml")
    comp = load_competencies(CIO / "spine" / "competencies.yaml")
    ids = [c.id for c in comp.competencies]
    assert ids == [f"C-{i:02d}" for i in range(1, 15)]
    assert {d.id for d in comp.domains} == {"A", "B", "C", "D"}
    valid_m = set(kr.ids)
    for c in comp.competencies:
        assert c.domain in {"A", "B", "C", "D"}
        assert c.primary_kpi_refs, f"{c.id} has no KPI refs"
        for ref in c.primary_kpi_refs:
            assert ref in valid_m, f"{c.id} references unknown {ref}"
