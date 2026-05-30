from pathlib import Path

import yaml

from competency_tools.capabilities import load_library, validate_capabilities

FIX = Path(__file__).parent / "fixtures"


class _Src:
    def __init__(self, rows):
        self._rows = rows

    def competency(self, role, c_id):
        from types import SimpleNamespace
        n = self._rows.get((role, c_id))
        return SimpleNamespace(role=role, id=c_id, name=n) if n else None

    def all_competencies(self):
        from types import SimpleNamespace
        return [SimpleNamespace(role=r, id=c, name=n) for (r, c), n in self._rows.items()]


def _ctx():
    from competency_tools.capabilities import SfiaAttestation, load_onet_registry
    sources = _Src({
        ("cio", "C-01"): "Enterprise Technology Strategy and Roadmapping",
        ("cto", "C-01"): "Technology Vision, Strategy and Bets",
        ("ciso", "C-13"): "Governance, Risk, Compliance and Regulatory Fluency",
        ("coo", "C-09"): "Operational Risk Management and Internal Control",
    })
    att = SfiaAttestation("9", "x.ttl", "abc", "2026-05-30", skill_codes={"ITSP"})
    onet = load_onet_registry(FIX / "mini_onet_registry.yaml")
    maps = yaml.safe_load((FIX / "mini_role_maps.yaml").read_text())
    return sources, att, onet, maps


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
