"""Tier-A external checks (A3/A7/A8/A9), each exercised through its own extracted per-rule function
so a single rule's behavior is asserted in isolation (issue #73). `test_clean_external_aggregate`
covers the _tier_a_external concatenation + the ExternalEvidence bundle the CLI builds."""
from competency_tools.capabilities import (
    OnetRegistry,
    SfiaAttestation,
    _a3_anchors,
    _a7_seed_sources,
    _a8_attestation,
    _a9_coverage,
    _tier_a_external,
    load_library,
)
from tests._capabilities import mini_attestation, mini_evidence, mini_onet, sources_covering_library
from tests.conftest import FIXTURES


def _lib():
    return load_library(FIXTURES / "mini_library.yaml")


def test_clean_external_aggregate_passes():
    # the concatenation over a clean ExternalEvidence bundle yields no failures
    assert _tier_a_external(_lib(), mini_evidence()) == []


def test_a3_clean_only():
    assert _a3_anchors(_lib().active, mini_attestation(), mini_onet()) == []


def test_sfia_code_not_in_attestation_fails_a3():
    att = SfiaAttestation("9", "x", "", "2026-05-30", skill_codes=set())  # ITSP missing
    fails = _a3_anchors(_lib().active, att, mini_onet())
    assert fails and all(f.startswith("A3") for f in fails)


def test_onet_id_not_in_registry_fails_a3():
    fails = _a3_anchors(_lib().active, mini_attestation(), OnetRegistry())
    assert fails and all(f.startswith("A3") for f in fails)


def test_anchored_without_codes_fails_a3():
    lib = _lib()
    lib.by_id["CAP-ops-risk"].anchor.onet = []  # now anchored but no resolved code
    fails = _a3_anchors(lib.active, mini_attestation(), mini_onet())
    assert any("no resolved anchor code" in f for f in fails)


def test_unverified_without_note_fails_a3():
    lib = _lib()
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []
    cap.anchor.status = "unverified"
    cap.anchor.note = ""  # required for unverified
    fails = _a3_anchors(lib.active, mini_attestation(), mini_onet())
    assert any("requires a note" in f for f in fails)


def test_stale_seed_name_fails_a7():
    lib = _lib()
    lib.capabilities[0].seeded_by[0].name = "Totally Different Name"
    fails = _a7_seed_sources(lib.active, sources_covering_library())
    assert fails and all(f.startswith("A7") for f in fails)


def test_a7_reports_source_lookup_error_instead_of_crashing():
    class _Raising:
        def competency(self, role, c_id):
            raise ValueError(f"unknown role {role!r}")

        def all_competencies(self):
            return []

    fails = _a7_seed_sources(_lib().active, _Raising())
    assert any("A7" in f and "source lookup failed" in f for f in fails)


def test_onet_provenance_failure_is_a8():
    fails = _a8_attestation(_lib().active, mini_attestation(), ["onet: sha256 mismatch"])
    assert fails == ["A8 onet: sha256 mismatch"]


def test_attestation_missing_sha256_fails_a8():
    att = SfiaAttestation(version="9", export="x.ttl", export_sha256="",
                          verified_on="2026-05-30", skill_codes={"ITSP"})
    fails = _a8_attestation(_lib().active, att, [])
    assert any("A8" in f and "sha256" in f for f in fails)


def test_uncovered_competency_fails_a9():
    lib = _lib()
    sources = sources_covering_library()
    sources._rows[("cpo", "C-06")] = "UX, Design and Product Craft"  # not in any seeded_by
    fails = _a9_coverage(lib, sources)
    assert fails and all(f.startswith("A9") for f in fails)
