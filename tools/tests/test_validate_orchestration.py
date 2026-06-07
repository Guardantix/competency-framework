from pathlib import Path

from competency_tools.capabilities import load_library, validate_capabilities
from tests._capabilities import (
    mini_attestation,
    mini_onet,
    mini_role_maps,
    sources_covering_library,
)

FIX = Path(__file__).parent / "fixtures"


def _ctx():
    return sources_covering_library(), mini_attestation(), mini_onet(), mini_role_maps()


def test_provisional_lists_deferred_tier_b():
    lib = load_library(FIX / "mini_library.yaml")
    sources, att, onet, maps = _ctx()
    res = validate_capabilities(lib, mode="provisional", sources=sources, attestation=att,
                                onet=onet, onet_provenance=[], role_maps=maps)
    # the only Tier-A failures here are A2 (2 caps) / A5 (<5) from the tiny fixture
    assert all(f.startswith(("A2", "A5")) for f in res.tier_a_failures), res.tier_a_failures
    assert res.deferred_tier_b and any("B4" in d for d in res.deferred_tier_b)
    assert res.tier_b_failures == []  # not run in provisional


def test_promote_runs_tier_b_and_blocks_unverified():
    lib = load_library(FIX / "mini_library.yaml")
    lib.by_id["CAP-ops-risk"].anchor.onet = []
    lib.by_id["CAP-ops-risk"].anchor.status = "unverified"
    lib.by_id["CAP-ops-risk"].anchor.note = "no clean anchor yet"
    sources, att, onet, maps = _ctx()
    res = validate_capabilities(lib, mode="promote", sources=sources, attestation=att,
                                onet=onet, onet_provenance=[], role_maps=maps)
    assert any("B4" in f for f in res.tier_b_failures)


def test_unknown_mode_is_rejected():
    import pytest

    lib = load_library(FIX / "mini_library.yaml")
    sources, att, onet, maps = _ctx()
    with pytest.raises(ValueError):
        validate_capabilities(lib, mode="stable", sources=sources, attestation=att,
                              onet=onet, onet_provenance=[], role_maps=maps)
