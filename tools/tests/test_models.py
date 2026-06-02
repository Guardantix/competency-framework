from pathlib import Path

from competency_tools.models import load_sources

FIX = Path(__file__).parent / "fixtures"


def test_metric_maturity_defaults_empty_and_loads(tmp_path):
    from competency_tools.models import load_kpis

    p = tmp_path / "kpi.yaml"
    p.write_text(
        "metrics:\n"
        "  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n"
        "  - {id: M-02, name: Two, definition: d, unit: u, lead_lag: L, primary_competency: C-01,"
        " maturity: Emerging}\n"
        "  - {id: M-03, name: Three, definition: d, unit: u, lead_lag: L, primary_competency: C-01,"
        " maturity: null}\n",
        encoding="utf-8",
    )
    kr = load_kpis(p)
    assert kr.metrics[0].maturity == ""       # absent -> default
    assert kr.metrics[1].maturity == "Emerging"
    assert kr.metrics[2].maturity == ""       # explicit null -> filtered to default


def test_sources_order_and_number_map():
    s = load_sources(FIX / "mini_sources.yaml")
    keys = [src.key for src in s.iter_sources()]
    assert keys == ["itil-4", "togaf-10th"]
    assert s.number_map() == {"itil-4": 1, "togaf-10th": 2}
    assert s.by_key["togaf-10th"].publisher == "The Open Group"
    assert s.access_date == "2026-05-29"


def test_load_archetypes():
    from competency_tools.models import load_archetypes

    a = load_archetypes(FIX / "mini_archetypes.yaml")
    assert a.model_name == "Mini Archetypes"
    assert [x.id for x in a.archetypes] == ["A-01", "A-02"]
    assert a.archetypes[0].name == "The Builder"
    assert a.archetypes[0].source_key == "itil-4"
    assert a.archetypes[1].source_key == ""  # optional, defaults empty
