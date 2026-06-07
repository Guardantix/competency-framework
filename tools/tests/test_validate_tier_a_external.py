from competency_tools.capabilities import (
    OnetRegistry,
    SfiaAttestation,
    _tier_a_external,
    load_library,
)
from tests._capabilities import mini_attestation, mini_onet, sources_covering_library
from tests.conftest import FIXTURES


def test_clean_external_checks_pass():
    lib = load_library(FIXTURES / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=sources_covering_library(), attestation=mini_attestation(),
                             onet=mini_onet(), onet_provenance=[])
    assert fails == [], fails


def test_sfia_code_not_in_attestation_fails_a3():
    lib = load_library(FIXTURES / "mini_library.yaml")
    att = SfiaAttestation("9", "x", "", "2026-05-30", skill_codes=set())  # ITSP missing
    assert any("A3" in f for f in _tier_a_external(lib, sources=sources_covering_library(),
              attestation=att, onet=mini_onet(), onet_provenance=[]))


def test_onet_id_not_in_registry_fails_a3():
    lib = load_library(FIXTURES / "mini_library.yaml")
    assert any("A3" in f for f in _tier_a_external(lib, sources=sources_covering_library(),
              attestation=mini_attestation(), onet=OnetRegistry(), onet_provenance=[]))


def test_anchored_without_codes_fails_a3():
    lib = load_library(FIXTURES / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []  # now anchored but no resolved code
    assert any("A3" in f for f in _tier_a_external(lib, sources=sources_covering_library(),
              attestation=mini_attestation(), onet=mini_onet(), onet_provenance=[]))


def test_unverified_without_note_fails_a3():
    lib = load_library(FIXTURES / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []
    cap.anchor.status = "unverified"
    cap.anchor.note = ""  # required for unverified
    assert any("A3" in f for f in _tier_a_external(lib, sources=sources_covering_library(),
              attestation=mini_attestation(), onet=mini_onet(), onet_provenance=[]))


def test_stale_seed_name_fails_a7():
    lib = load_library(FIXTURES / "mini_library.yaml")
    lib.capabilities[0].seeded_by[0].name = "Totally Different Name"
    assert any("A7" in f for f in _tier_a_external(lib, sources=sources_covering_library(),
              attestation=mini_attestation(), onet=mini_onet(), onet_provenance=[]))


def test_uncovered_competency_fails_a9():
    lib = load_library(FIXTURES / "mini_library.yaml")
    sources = sources_covering_library()
    sources._rows[("cpo", "C-06")] = "UX, Design and Product Craft"  # not in any seeded_by
    assert any("A9" in f for f in _tier_a_external(lib, sources=sources, attestation=mini_attestation(),
              onet=mini_onet(), onet_provenance=[]))


def test_onet_provenance_failure_is_a8():
    lib = load_library(FIXTURES / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=sources_covering_library(), attestation=mini_attestation(),
                             onet=mini_onet(), onet_provenance=["onet: sha256 mismatch"])
    assert any("A8" in f for f in fails)


def test_a7_reports_source_lookup_error_instead_of_crashing():
    lib = load_library(FIXTURES / "mini_library.yaml")

    class _Raising:
        def competency(self, role, c_id):
            raise ValueError(f"unknown role {role!r}")

        def all_competencies(self):
            return []

    fails = _tier_a_external(lib, sources=_Raising(), attestation=mini_attestation(),
                             onet=mini_onet(), onet_provenance=[])
    assert any("A7" in f and "source lookup failed" in f for f in fails)


def test_attestation_missing_sha256_fails_a8():
    lib = load_library(FIXTURES / "mini_library.yaml")
    att = SfiaAttestation(version="9", export="x.ttl", export_sha256="",
                          verified_on="2026-05-30", skill_codes={"ITSP"})
    fails = _tier_a_external(lib, sources=sources_covering_library(), attestation=att,
                             onet=mini_onet(), onet_provenance=[])
    assert any("A8" in f and "sha256" in f for f in fails)
