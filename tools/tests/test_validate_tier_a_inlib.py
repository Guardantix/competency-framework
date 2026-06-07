"""Tier-A in-library checks (A1/A2/A4/A5/A6), each exercised through its own extracted per-rule
function so a single rule is asserted in isolation (issue #73). `test_clean_inlib_aggregate` covers
the _tier_a_inlib concatenation; the helper test pins the A5/B1 shared distinct-active-target rule."""
from competency_tools.capabilities import (
    _a1_seed_diversity,
    _a2_count,
    _a4_no_rename,
    _a5_cio_maps,
    _a6_ids_and_supersede,
    _distinct_active_targets,
    _norm,
    _tier_a_inlib,
    load_library,
)
from tests._capabilities import mini_role_maps as _maps
from tests.conftest import FIXTURES


def _lib():
    return load_library(FIXTURES / "mini_library.yaml")


def test_clean_inlib_aggregate_only_trips_count_and_cio_size():
    # the 2-capability fixture cannot satisfy A2 ([30,60]) or A5 (cio >=5 distinct);
    # every OTHER in-library check must be clean.
    residual = [f for f in _tier_a_inlib(_lib(), _maps()) if not f.startswith(("A2", "A5"))]
    assert residual == [], residual


def test_one_role_seed_fails_a1():
    lib = _lib()
    lib.capabilities[0].seeded_by = lib.capabilities[0].seeded_by[:1]  # only cio
    assert any("A1" in f for f in _a1_seed_diversity(lib.active))


def test_count_out_of_band_fails_a2():
    assert _a2_count(_lib().active)  # only 2 active -> below 30


def test_verbatim_rename_fails_a4():
    lib = _lib()
    lib.capabilities[0].name = "Enterprise Technology Strategy and Roadmapping"  # == a seed name
    assert any("A4" in f for f in _a4_no_rename(lib.active))


def test_cio_under_5_fails_a5():
    lib = _lib()
    maps = {"cio": {"C-01": ["CAP-strategy-translation"]}}  # 1 distinct
    assert any("A5" in f and "distinct" in f for f in _a5_cio_maps(lib.by_id, maps))


def test_dangling_maps_to_fails_a5():
    lib = _lib()
    maps = _maps()
    maps["cio"]["C-01"] = ["CAP-does-not-exist"]
    assert any("A5" in f and "does not resolve" in f for f in _a5_cio_maps(lib.by_id, maps))


def test_bad_supersede_fails_a6():
    lib = _lib()
    lib.capabilities[0].state = "superseded"  # no superseded_by, no migration
    assert any("A6" in f for f in _a6_ids_and_supersede(lib))


def test_distinct_active_targets_counts_active_only_a5_b1_shared():
    # A5 (cio) and B1 (every other role) both gate on this: only targets that resolve to an *active*
    # capability count, and duplicates across a role's competencies collapse to a distinct set.
    lib = _lib()
    comp_map = {
        "C-01": ["CAP-strategy-translation", "CAP-ops-risk"],
        "C-02": ["CAP-strategy-translation"],          # duplicate target -> still one
        "C-03": ["CAP-does-not-exist"],                # unresolved -> excluded
    }
    assert _distinct_active_targets(comp_map, lib.by_id) == {"CAP-strategy-translation", "CAP-ops-risk"}


def test_norm_collapses_whitespace_and_drops_punctuation():
    # dropping a "&" must not leave a double space (else A4/A7 get false mismatches)
    assert _norm("Governance & Risk") == _norm("Governance Risk") == "governance risk"
    # tabs / newlines / repeated spaces all collapse to a single space
    assert _norm("Data  Driven\tDecision\nMaking") == "data driven decision making"
