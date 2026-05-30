from pathlib import Path

from competency_tools.models import load_sources
from competency_tools.render import apply_citations, normalize_section4, render_references

FIX = Path(__file__).parent / "fixtures"


def test_render_references_format():
    s = load_sources(FIX / "mini_sources.yaml")
    out = render_references(s)
    assert out.startswith("## Section 14. References\n\nNumbered endnotes, grouped by type.\n")
    assert (
        "### Group One\n\n1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4"
        " (accessed 2026-05-29). Current generation."
    ) in out
    assert "### Group Two\n\n2. TOGAF Standard, 10th Edition, The Open Group." in out


def test_apply_citations_maps_keys_to_numbers():
    nm = {"itil-4": 1, "togaf-10th": 2}
    text = "Use ITIL [itil-4] and TOGAF [togaf-10th]; keep [Inferred] and [UNVERIFIED]."
    assert apply_citations(text, nm) == "Use ITIL [1] and TOGAF [2]; keep [Inferred] and [UNVERIFIED]."


def test_normalize_section4_collapses_header():
    raw = "#### Section 4: Crosswalk Tables\n\nbody line\n"
    assert normalize_section4(raw) == "## Section 4. Crosswalk Tables\n\nbody line"
