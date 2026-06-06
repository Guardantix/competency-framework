from pathlib import Path

from competency_tools.fit import load_demand, load_ladder, validate_public

FIX = Path(__file__).parent / "fixtures"
ACTIVE = {"CAP-strategy-translation", "CAP-ops-risk"}
# role -> set(maps_to union); demand must EQUAL this per role (F3)
ROLE_MAPS = {
    "cio": {"CAP-strategy-translation", "CAP-ops-risk"},
    "ciso": {"CAP-strategy-translation", "CAP-ops-risk"},
}


def _good():
    return load_ladder(FIX / "mini_ladder.yaml"), load_demand(FIX / "mini_role_demand.yaml")


def test_public_clean_passes():
    lad, dm = _good()
    assert validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS) == []


def test_f1_ladder_must_be_1_to_7():
    lad, dm = _good()
    lad.levels = lad.levels[:6]  # drop level 7
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p for p in probs)


def test_f2_signals_cover_every_active_cap_once():
    lad, dm = _good()
    del lad.signals["CAP-ops-risk"]
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "CAP-ops-risk" in p for p in probs)


def test_f3_demand_must_equal_maps_to_union():
    lad, dm = _good()
    dm.by_role["cio"].entries.pop()  # cio now missing CAP-ops-risk
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F3" in p and "cio" in p and "missing" in p for p in probs)


def test_f3_flags_extra_capability():
    lad, dm = _good()
    dm.by_role["cio"].entries.append(
        type(dm.by_role["cio"].entries[0])(capability="CAP-bogus", level=3, rationale="x"))
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F3" in p and "extra" in p for p in probs)


def test_f4_level_out_of_range_and_role_set():
    lad, dm = _good()
    dm.by_role["cio"].entries[0].level = 9
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4" in p for p in probs)


def test_f6_rationale_required():
    lad, dm = _good()
    dm.by_role["ciso"].entries[0].rationale = ""
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F6" in p for p in probs)


def test_f4_unknown_role():
    lad, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE,
                            role_maps={k: v for k, v in ROLE_MAPS.items() if k != "ciso"})
    assert any("F4" in p and "unknown role" in p for p in probs)


def test_f2_signals_no_orphan_cap():
    lad, dm = _good()
    lad.signals["CAP-retired"] = "some signal"
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "CAP-retired" in p and "not an active" in p for p in probs)


def test_f1_empty_descriptor_flagged():
    lad, dm = _good()
    lad.levels[2].descriptor = "   "
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p and "empty descriptor" in p for p in probs)


def test_f4_rejects_duplicate_role():
    # A doubled seat collapses in by_role/set, so the role-set check alone can't see it;
    # the gate must count raw role ids and reject the duplicate (else fit run ranks it twice).
    lad, dm = _good()
    dm.roles.append(dm.roles[0])  # 'cio' appears twice
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4" in p and "duplicate role" in p and "cio" in p for p in probs)


def test_f2_rejects_duplicate_signal():
    # A doubled signal row last-wins in the dict; F2's "exactly once" gate must catch it.
    lad, dm = _good()
    lad.signal_caps.append("CAP-ops-risk")  # second signal row for the same capability
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "duplicate capability" in p and "CAP-ops-risk" in p for p in probs)


def test_f5_clean_profile_passes():
    from competency_tools.fit import load_profile, validate_profile
    prof = load_profile(FIX / "mini_profile.yaml")
    assert validate_profile(prof, active_caps=ACTIVE) == []


def test_f5_rejects_trailing_dash_id():
    from competency_tools.fit import Assessment, Profile, validate_profile
    prof = Profile(id="trailing-", name="x",
                   assessments=[Assessment("CAP-ops-risk", 4, "e", "2026-06-05")])
    probs = validate_profile(prof, active_caps=ACTIVE)
    assert any("F5" in p and "id" in p for p in probs)


def test_f5_rejects_bad_date_format():
    from competency_tools.fit import Assessment, Profile, validate_profile
    prof = Profile(id="tester", name="x",
                   assessments=[Assessment("CAP-ops-risk", 4, "e", "06/05/2026")])
    probs = validate_profile(prof, active_caps=ACTIVE)
    assert any("F5" in p and "date" in p for p in probs)


def test_f5_rejects_bad_id_duplicate_and_empty_evidence():
    from competency_tools.fit import Assessment, Profile, validate_profile
    prof = Profile(id="../escape", name="x", assessments=[
        Assessment("CAP-ops-risk", 4, "e", "2026-06-05"),
        Assessment("CAP-ops-risk", 5, "", "2026-06-05"),   # duplicate + empty evidence
        Assessment("CAP-nope", 3, "e", "2026-06-05"),       # unknown capability
        Assessment("CAP-strategy-translation", 9, "e", "2026-06-05"),  # level out of range
    ])
    probs = validate_profile(prof, active_caps=ACTIVE)
    assert any("F5" in p and "id" in p for p in probs)
    assert any("F5" in p and "duplicate" in p for p in probs)
    assert any("F5" in p and "evidence" in p for p in probs)
    assert any("F5" in p and "CAP-nope" in p for p in probs)
    assert any("F5" in p and "level" in p for p in probs)
