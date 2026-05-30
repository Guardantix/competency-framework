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
