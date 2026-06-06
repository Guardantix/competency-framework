from pathlib import Path

from competency_tools.fit import load_demand, load_ladder

FIX = Path(__file__).parent / "fixtures"


def test_load_ladder_shapes():
    lad = load_ladder(FIX / "mini_ladder.yaml")
    assert lad.version == "v0-test"
    assert [lvl.level for lvl in lad.levels] == [1, 2, 3, 4, 5, 6, 7]
    assert lad.levels[6].descriptor.startswith("Sets enterprise strategy")
    assert lad.signals["CAP-ops-risk"].startswith("Ran a control framework")


def test_load_demand_shapes():
    dm = load_demand(FIX / "mini_role_demand.yaml")
    assert dm.version == "v0-test"
    assert sorted(dm.by_role) == ["cio", "ciso"]
    cio = dm.by_role["cio"]
    assert cio.by_cap == {"CAP-strategy-translation": 7, "CAP-ops-risk": 5}
    assert cio.entries[0].rationale == "C-01 headline."


def test_load_profile_shapes():
    from competency_tools.fit import load_profile
    prof = load_profile(FIX / "mini_profile.yaml")
    assert prof.id == "tester" and prof.name == "Test Person"
    assert prof.by_cap["CAP-ops-risk"].level == 4
    assert prof.by_cap["CAP-strategy-translation"].evidence == "Led roadmap X."


def test_load_ladder_null_blocks_no_crash(tmp_path):
    # `ladder:` / `signals:` as explicit YAML nulls parse to None; the loader must coerce to empty
    # lists (not iterate None) so the validators, not a TypeError traceback, are the failure surface.
    pf = tmp_path / "ladder.yaml"
    pf.write_text("version: v1\nladder:\nsignals:\n", encoding="utf-8")
    lad = load_ladder(pf)
    assert lad.levels == [] and lad.signal_rows == []


def test_load_demand_null_blocks_no_crash(tmp_path):
    # `roles:` and a role's `demand:` as explicit nulls must not traceback.
    pf = tmp_path / "demand.yaml"
    pf.write_text("version: v1\nroles:\n  - role: cio\n    demand:\n", encoding="utf-8")
    dm = load_demand(pf)
    assert dm.roles[0].role == "cio" and dm.roles[0].entries == []


def test_load_profile_null_blocks_no_crash(tmp_path):
    # A hand-edited profile with `profile:` / `assessments:` left null must load to empties, not raise
    # AttributeError (p.get on None) or TypeError (iterating None).
    from competency_tools.fit import load_profile
    pf = tmp_path / "profile.yaml"
    pf.write_text("version: v1\nprofile:\nassessments:\n", encoding="utf-8")
    prof = load_profile(pf)
    assert prof.id == "" and prof.name == "" and prof.assessments == []
    assert prof.malformed_header is False   # a null header is the legit empty case, not malformed


def test_load_profile_nonmapping_header_clean_f5(tmp_path):
    # A non-mapping `profile:` header (`profile: tester`) is truthy, so `or {}` can't catch it; the
    # loader must coerce + flag it so F5 names the structural problem instead of tracebacking on p.get.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "profile.yaml"
    pf.write_text("version: v1\nprofile: tester\nassessments: []\n", encoding="utf-8")
    prof = load_profile(pf)                 # no AttributeError
    assert prof.malformed_header is True and prof.id == ""
    probs = validate_profile(prof, active_caps=set())
    assert any("F5 profile" in p and "not a mapping" in p for p in probs)
    assert not any("must be slug" in p for p in probs)   # the precise message supersedes the slug one


def test_load_profile_nonlist_assessments_clean_f5(tmp_path):
    # A non-list `assessments:` block (`assessments: 1`, or a mapping) is truthy, so `or []` can't
    # catch it; the loader must coerce + flag it so F5 names the structural problem instead of
    # tracebacking on enumerate() (a scalar) or walking a mapping as keys. (PR #62 review.)
    from competency_tools.fit import load_profile, validate_profile
    for block in ("1", "{CAP-a: 5}"):
        pf = tmp_path / "profile.yaml"
        pf.write_text(f"version: v1\nprofile:\n  id: t\n  name: T\nassessments: {block}\n",
                      encoding="utf-8")
        prof = load_profile(pf)                          # no TypeError / key-walk
        assert prof.malformed_assessments is True and prof.assessments == []
        probs = validate_profile(prof, active_caps=set())
        assert any("F5 profile" in p and "assessments is not a list" in p for p in probs)


def test_load_profile_nonmapping_root_no_crash(tmp_path):
    # A profile file whose YAML *document root* is a list/scalar (not just the `profile:` header) must
    # not AttributeError on raw.get: _load coerces a non-mapping root to {}, so the profile loads empty
    # and F5 surfaces the empty/invalid id rather than tracebacking. (PR #62 review.)
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "profile.yaml"
    pf.write_text("- stray list item\n- another\n", encoding="utf-8")
    prof = load_profile(pf)                 # no AttributeError on the list root
    assert prof.id == "" and prof.name == "" and prof.assessments == []
    assert prof.malformed_header is False   # a non-mapping root reads as empty, not a malformed header
    assert validate_profile(prof, active_caps=set())   # F5 surfaces the empty profile, no traceback


def test_load_profile_skips_blank_level(tmp_path):
    from competency_tools.fit import load_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-x, level: 5, evidence: e, date: 2026-06-05 }\n"
        "  - capability: CAP-y\n    level:\n    evidence: \"\"\n    date: 2026-01-01\n",
        encoding="utf-8")
    prof = load_profile(pf)
    caps = {a.capability for a in prof.assessments}
    assert caps == {"CAP-x"}            # blank-level CAP-y skipped, no crash


def test_load_profile_nonint_level_no_crash(tmp_path):
    # A non-integer rating must not traceback; it becomes a sentinel so F5 rejects it cleanly.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: \"3.5\", evidence: e, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)                       # no ValueError
    probs = validate_profile(prof, active_caps={"CAP-ops-risk"})
    assert any("F5" in p and "whole number" in p for p in probs)


def test_load_profile_float_level_rejected(tmp_path):
    # A bare YAML float parses as Python float; int(3.5)==3 silently — the rating must NOT be
    # truncated into a valid level. It becomes the sentinel so F5 names it as a non-whole number.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: 3.5, evidence: e, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)                       # no truncation to 3
    probs = validate_profile(prof, active_caps={"CAP-ops-risk"})
    assert any("F5" in p and "whole number" in p for p in probs)


def test_load_profile_bool_level_rejected(tmp_path):
    # YAML `true` parses as Python True; int(True)==1 silently passes the 1..7 range. bool is an
    # int subclass, so it must be rejected explicitly rather than scored as level 1.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: true, evidence: e, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)
    probs = validate_profile(prof, active_caps={"CAP-ops-risk"})
    assert any("F5" in p and "whole number" in p for p in probs)


def test_load_profile_quoted_int_level_ok(tmp_path):
    # A quoted integer string is a legitimate hand-edit; int("5") genuinely validates → keep it.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: \"5\", evidence: e, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)
    assert prof.by_cap["CAP-ops-risk"].level == 5
    assert validate_profile(prof, active_caps={"CAP-ops-risk"}) == []


def test_load_profile_nonstr_evidence_no_crash(tmp_path):
    # Unquoted `evidence: 2024` parses as int; (2024).strip() would AttributeError in F5. Evidence
    # is coerced to str at load (like date) so F5 runs cleanly instead of throwing a traceback.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: 4, evidence: 2024, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)
    assert prof.by_cap["CAP-ops-risk"].evidence == "2024"
    assert validate_profile(prof, active_caps={"CAP-ops-risk"}) == []   # no crash; "2024" non-empty


def test_load_profile_skips_non_dict_row(tmp_path):
    # A mangled (non-mapping) assessment row must not AttributeError, AND must not vanish silently:
    # F5 names the row index so the user isn't told the capability is merely "unassessed".
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { capability: CAP-ops-risk, level: 5, evidence: e, date: 2026-06-05 }\n"
        "  - just-a-string\n",
        encoding="utf-8")
    prof = load_profile(pf)
    assert {a.capability for a in prof.assessments} == {"CAP-ops-risk"}   # bad row dropped, no crash
    probs = validate_profile(prof, active_caps={"CAP-ops-risk"})
    assert any("F5" in p and "row" in p and "mapping" in p for p in probs)  # surfaced, not silent


def test_load_profile_missing_capability_is_soft(tmp_path):
    # A row missing its capability key fails through F5 cleanly, not as a KeyError traceback.
    from competency_tools.fit import load_profile, validate_profile
    pf = tmp_path / "p.yaml"
    pf.write_text(
        "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
        "  - { level: 5, evidence: e, date: 2026-06-05 }\n",
        encoding="utf-8")
    prof = load_profile(pf)                       # no KeyError
    probs = validate_profile(prof, active_caps={"CAP-ops-risk"})
    assert any("F5" in p and "not an active" in p for p in probs)


def test_load_profile_unhashable_capability_clean_f5(tmp_path):
    # A hand-edited row whose `capability:` is an UNHASHABLE list/dict must not crash validate_profile
    # on `capability in active_caps` / `in seen` (TypeError: unhashable type). str(... or "") coerces
    # it to its str form so F5 reports a clean "not an active library capability". (PR #62 review.)
    from competency_tools.fit import load_profile, validate_profile
    for cap in ("[a, b]", "{x: 1}"):
        pf = tmp_path / "p.yaml"
        pf.write_text(
            "version: v1\nprofile:\n  id: t\n  name: T\nassessments:\n"
            f"  - {{ capability: {cap}, level: 5, evidence: e, date: 2026-06-05 }}\n",
            encoding="utf-8")
        prof = load_profile(pf)
        assert isinstance(prof.assessments[0].capability, str)   # coerced, hashable
        probs = validate_profile(prof, active_caps={"CAP-ops-risk"})   # no TypeError
        assert any("F5" in p and "not an active" in p for p in probs)
