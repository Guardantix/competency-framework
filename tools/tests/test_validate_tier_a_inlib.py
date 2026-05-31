from pathlib import Path

import yaml

from competency_tools.capabilities import _norm, _tier_a_inlib, load_library

FIX = Path(__file__).parent / "fixtures"


def _maps():
    return yaml.safe_load((FIX / "mini_role_maps.yaml").read_text())


def test_clean_library_only_trips_count_and_cio_size():
    # the 2-capability fixture cannot satisfy A2 ([30,60]) or A5 (cio >=5 distinct);
    # every OTHER in-library check must be clean.
    lib = load_library(FIX / "mini_library.yaml")
    residual = [f for f in _tier_a_inlib(lib, _maps()) if not f.startswith(("A2", "A5"))]
    assert residual == [], residual


def test_one_role_seed_fails_a1():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].seeded_by = lib.capabilities[0].seeded_by[:1]  # only cio
    fails = _tier_a_inlib(lib, _maps())
    assert any("A1" in f for f in fails)


def test_count_out_of_band_fails_a2():
    lib = load_library(FIX / "mini_library.yaml")  # only 2 active -> below 30
    assert any("A2" in f for f in _tier_a_inlib(lib, _maps()))


def test_verbatim_rename_fails_a4():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].name = "Enterprise Technology Strategy and Roadmapping"  # == a seed name
    assert any("A4" in f for f in _tier_a_inlib(lib, _maps()))


def test_cio_under_5_fails_a5():
    lib = load_library(FIX / "mini_library.yaml")
    maps = {"cio": {"C-01": ["CAP-strategy-translation"]}}  # 1 distinct
    assert any("A5" in f for f in _tier_a_inlib(lib, maps))


def test_dangling_maps_to_fails_a5():
    lib = load_library(FIX / "mini_library.yaml")
    maps = _maps()
    maps["cio"]["C-01"] = ["CAP-does-not-exist"]
    assert any("A5" in f for f in _tier_a_inlib(lib, maps))


def test_bad_supersede_fails_a6():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].state = "superseded"  # no superseded_by, no migration
    assert any("A6" in f for f in _tier_a_inlib(lib, _maps()))


def test_norm_collapses_whitespace_and_drops_punctuation():
    # dropping a "&" must not leave a double space (else A4/A7 get false mismatches)
    assert _norm("Governance & Risk") == _norm("Governance Risk") == "governance risk"
    # tabs / newlines / repeated spaces all collapse to a single space
    assert _norm("Data  Driven\tDecision\nMaking") == "data driven decision making"
