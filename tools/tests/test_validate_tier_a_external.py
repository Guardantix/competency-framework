from dataclasses import dataclass
from pathlib import Path

from competency_tools.capabilities import (
    OnetRegistry,
    SfiaAttestation,
    _tier_a_external,
    load_library,
    load_onet_registry,
)

FIX = Path(__file__).parent / "fixtures"


@dataclass
class _SC:  # stand-in for SourceCompetency
    role: str
    id: str
    name: str
    definition: str = ""


class _FakeSources:
    """Returns exactly the seeds the mini library cites, so A7/A9 can pass; tweakable per test."""
    def __init__(self, rows):
        self._rows = rows  # {(role, id): name}

    def competency(self, role, c_id):
        name = self._rows.get((role, c_id))
        return _SC(role, c_id, name) if name else None

    def all_competencies(self):
        return [_SC(r, c, n) for (r, c), n in self._rows.items()]


def _sources_covering_library():
    return _FakeSources({
        ("cio", "C-01"): "Enterprise Technology Strategy and Roadmapping",
        ("cto", "C-01"): "Technology Vision, Strategy and Bets",
        ("ciso", "C-13"): "Governance, Risk, Compliance and Regulatory Fluency",
        ("coo", "C-09"): "Operational Risk Management and Internal Control",
    })


def _att():
    return SfiaAttestation(version="9", export="x.ttl", export_sha256="0" * 64,
                           verified_on="2026-05-30", skill_codes={"ITSP"})


def _onet():
    return load_onet_registry(FIX / "mini_onet_registry.yaml")


def test_clean_external_checks_pass():
    lib = load_library(FIX / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=_sources_covering_library(), attestation=_att(),
                             onet=_onet(), onet_provenance=[])
    assert fails == [], fails


def test_sfia_code_not_in_attestation_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    att = SfiaAttestation("9", "x", "", "2026-05-30", skill_codes=set())  # ITSP missing
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=att, onet=_onet(), onet_provenance=[]))


def test_onet_id_not_in_registry_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=OnetRegistry(), onet_provenance=[]))


def test_anchored_without_codes_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []  # now anchored but no resolved code
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_unverified_without_note_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []
    cap.anchor.status = "unverified"
    cap.anchor.note = ""  # required for unverified
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_stale_seed_name_fails_a7():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].seeded_by[0].name = "Totally Different Name"
    assert any("A7" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_uncovered_competency_fails_a9():
    lib = load_library(FIX / "mini_library.yaml")
    sources = _sources_covering_library()
    sources._rows[("cpo", "C-06")] = "UX, Design and Product Craft"  # not in any seeded_by
    assert any("A9" in f for f in _tier_a_external(lib, sources=sources, attestation=_att(),
              onet=_onet(), onet_provenance=[]))


def test_onet_provenance_failure_is_a8():
    lib = load_library(FIX / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=_sources_covering_library(), attestation=_att(),
                             onet=_onet(), onet_provenance=["onet: sha256 mismatch"])
    assert any("A8" in f for f in fails)


def test_a7_reports_source_lookup_error_instead_of_crashing():
    lib = load_library(FIX / "mini_library.yaml")

    class _Raising:
        def competency(self, role, c_id):
            raise ValueError(f"unknown role {role!r}")

        def all_competencies(self):
            return []

    fails = _tier_a_external(lib, sources=_Raising(), attestation=_att(),
                             onet=_onet(), onet_provenance=[])
    assert any("A7" in f and "source lookup failed" in f for f in fails)


def test_attestation_missing_sha256_fails_a8():
    lib = load_library(FIX / "mini_library.yaml")
    att = SfiaAttestation(version="9", export="x.ttl", export_sha256="",
                          verified_on="2026-05-30", skill_codes={"ITSP"})
    fails = _tier_a_external(lib, sources=_sources_covering_library(), attestation=att,
                             onet=_onet(), onet_provenance=[])
    assert any("A8" in f and "sha256" in f for f in fails)
