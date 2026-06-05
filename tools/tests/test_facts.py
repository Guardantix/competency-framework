from pathlib import Path

import pytest

from competency_tools.facts import (
    ROLES,
    Verification,
    fact_render_map,
    load_facts_library,
    status_tag,
)

FIX = Path(__file__).parent / "fixtures"


def test_load_library_parses_sources_and_facts():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    assert lib.version == "v1.0"
    assert [s.key for s in lib.sources] == ["eu-ai-act"]
    src = lib.source_by_key["eu-ai-act"]
    assert src.publisher == "European Commission"
    assert src.used_by == ["cto", "cio"]
    assert src.verification.status == "live"
    assert [f.id for f in lib.facts] == ["eu-ai-act-annex3-date"]
    assert lib.fact_by_id["eu-ai-act-annex3-date"].value == "2 December 2027"


def test_status_tag_computed_from_verification():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    fact = lib.fact_by_id["eu-ai-act-annex3-date"]
    assert status_tag(fact.verification) == "[Volatile - verified June 2026, reverify before use]"
    assert status_tag(lib.source_by_key["eu-ai-act"].verification) == ""  # status: live -> no tag


def test_fact_render_map_maps_id_to_value_and_tag():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    m = fact_render_map(lib)
    assert m["eu-ai-act-annex3-date"] == (
        "2 December 2027", "[Volatile - verified June 2026, reverify before use]"
    )


def test_roles_constant():
    assert ROLES == ("cio", "cto", "cpo", "ciso", "coo", "caio")


def test_status_tag_none_and_live_return_empty():
    assert status_tag(None) == ""
    assert status_tag(Verification(status="live")) == ""


def test_status_tag_unknown_status_raises():
    with pytest.raises(ValueError):
        status_tag(Verification(status="bogus"))


def test_status_tag_volatile_missing_verified_at_raises():
    with pytest.raises(ValueError):
        status_tag(Verification(status="volatile", verified_at=""))
