from pathlib import Path

from competency_tools.models import load_sources

FIX = Path(__file__).parent / "fixtures"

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
