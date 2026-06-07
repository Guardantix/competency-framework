import shutil

import yaml

from competency_tools.capabilities import load_attestation
from competency_tools.verify_anchors import parse_sfia_skill_codes, verify
from tests.conftest import FIXTURES


def test_parse_extracts_only_skill_subjects():
    codes = parse_sfia_skill_codes((FIXTURES / "mini_sfia.ttl").read_text(encoding="utf-8"))
    assert codes == {"ITSP", "ARCH"}   # SkillLevel ARCH-3 and attribute ADAP excluded


def test_load_attestation_parses_codes_as_set():
    att = load_attestation(FIXTURES / "mini_attestation.yaml")
    assert att.skill_codes == {"ITSP", "ARCH"} and att.version == "9"


def test_load_attestation_null_version_is_empty_not_string_none(tmp_path):
    # YAML null parses to None; str(None) == "None" is truthy and would slip past the
    # A8 `not attestation.version` / `not attestation.verified_on` well-formedness guard.
    p = tmp_path / "att.yaml"
    p.write_text(yaml.safe_dump({"sfia": {"version": None, "verified_on": None,
                                          "export": "x", "export_sha256": "y",
                                          "skill_codes": []}}), encoding="utf-8")
    att = load_attestation(p)
    assert att.version == "" and att.verified_on == ""


def test_load_attestation_null_string_fields_are_empty_not_none(tmp_path):
    # export/export_sha256/verified_by used `.get(k, "")`, which leaks None on an explicit null
    # (version/verified_on already go through _str). An explicit null must read as "" so the str-
    # typed fields never hold None — and the A8 `not attestation.export*` guard still fires. (#83)
    p = tmp_path / "att.yaml"
    p.write_text(yaml.safe_dump({"sfia": {"version": "9", "verified_on": "2026-05-30",
                                          "export": None, "export_sha256": None,
                                          "verified_by": None, "skill_codes": []}}),
                 encoding="utf-8")
    att = load_attestation(p)
    assert att.export == "" and att.export_sha256 == "" and att.verified_by == ""


def test_parse_handles_multitype_and_excludes_decoys():
    ttl = (
        'skills:ITSP a sfia:Skill ;\n    skos:notation "ITSP" .\n'
        'skills:ARCH a sfia:Skill, skos:Concept ;\n    skos:notation "ARCH" .\n'
        'skilllevels:ARCH-3 a sfia:SkillLevel ;\n    skos:notation "ARCH-3" .\n'
        'attributes:ADAP a sfia:Attribute .\n'
    )
    assert parse_sfia_skill_codes(ttl) == {"ITSP", "ARCH"}


def _caps(tmp_path, *, lib_codes, att_codes, att_sha=""):
    caps = tmp_path / "capabilities"
    caps.mkdir()
    shutil.copy(FIXTURES / "mini_sfia.ttl", caps / "sfia.ttl")
    lib = {"status": "provisional", "capabilities": [{
        "id": "CAP-x", "state": "active", "name": "X", "definition": "d",
        "anchor": {"sfia9": lib_codes, "onet": None, "status": "anchored", "note": ""},
        "seeded_by": [{"role": "cio", "competency": "C-01", "name": "A"},
                      {"role": "cto", "competency": "C-01", "name": "B"}],
    }], "migrations": [], "coverage_exclusions": []}
    (caps / "capability-library.yaml").write_text(yaml.safe_dump(lib), encoding="utf-8")
    att = {"sfia": {"version": "9", "export": "sfia.ttl", "export_sha256": att_sha,
                    "verified_on": "2026-05-30", "skill_codes": att_codes}}
    (caps / "anchors-attestation.yaml").write_text(yaml.safe_dump(att), encoding="utf-8")
    return caps


def test_verify_passes_when_all_codes_present(tmp_path):
    caps = _caps(tmp_path, lib_codes=["ITSP"], att_codes=["ITSP", "ARCH"])
    failures, codes = verify(caps, caps / "sfia.ttl")
    assert failures == [] and codes == {"ITSP", "ARCH"}


def test_verify_flags_library_code_absent_from_export(tmp_path):
    caps = _caps(tmp_path, lib_codes=["NOPE"], att_codes=["ITSP", "ARCH"])
    failures, _ = verify(caps, caps / "sfia.ttl")
    assert any("NOPE" in f for f in failures)


def test_verify_flags_attestation_code_absent_from_export(tmp_path):
    caps = _caps(tmp_path, lib_codes=["ITSP"], att_codes=["ITSP", "ZZZZ"])
    failures, _ = verify(caps, caps / "sfia.ttl")
    assert any("ZZZZ" in f for f in failures)


def test_verify_flags_stale_export_sha(tmp_path):
    # A committed checksum that no longer matches the export bytes fails the strict (non-refresh) check.
    caps = _caps(tmp_path, lib_codes=["ITSP"], att_codes=["ITSP"], att_sha="staleshanotmatching")
    failures, _ = verify(caps, caps / "sfia.ttl")
    assert any("export_sha256" in f for f in failures)


def test_refresh_mode_ignores_stale_attestation_metadata(tmp_path):
    # In --refresh mode the receipt is about to be overwritten, so BOTH stale-attestation
    # checks (the checksum and a skill_code retired from the export) must not block; only
    # the library-anchor gate applies. ITSP (the sole library anchor) is in the export.
    caps = _caps(tmp_path, lib_codes=["ITSP"], att_codes=["ITSP", "ZZZZ"], att_sha="staleshanotmatching")
    failures, _ = verify(caps, caps / "sfia.ttl", ignore_stale_attestation=True)
    assert failures == []


def test_refresh_mode_still_blocks_on_missing_anchor(tmp_path):
    # Suppressing stale-attestation metadata must not bless a library anchor absent from the new export.
    caps = _caps(tmp_path, lib_codes=["NOPE"], att_codes=["ITSP"], att_sha="staleshanotmatching")
    failures, _ = verify(caps, caps / "sfia.ttl", ignore_stale_attestation=True)
    assert any("NOPE" in f for f in failures)
    assert not any("export_sha256" in f for f in failures)
