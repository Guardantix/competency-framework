from pathlib import Path

from competency_tools.models import load_sources
from competency_tools.render import render_references

ROOT = Path(__file__).resolve().parents[2]
CIO = ROOT / "cio-framework"

def test_cio_sources_round_trip_section14():
    s = load_sources(CIO / "spine" / "sources.yaml")
    keys = [src.key for src in s.iter_sources()]
    assert len(keys) == 50
    assert len(set(keys)) == 50
    golden = (CIO / "_scratch" / "section14-references.md").read_text(encoding="utf-8").rstrip()
    assert render_references(s).rstrip() == golden
