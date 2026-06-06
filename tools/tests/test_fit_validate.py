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
    lad.signal_rows = [r for r in lad.signal_rows if r[0] != "CAP-ops-risk"]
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
    lad.signal_rows.append(("CAP-retired", "some signal"))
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


def test_f4_rejects_in_seat_duplicate_capability():
    # A capability listed twice INSIDE one seat would double-count in score_seat (its loop has no
    # de-dup), skewing the fit ratio. F4 must reject it before scoring ever runs.
    lad, dm = _good()
    cio = dm.by_role["cio"]
    cio.entries.append(type(cio.entries[0])(capability="CAP-ops-risk", level=5, rationale="dup"))
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4" in p and "duplicate capability" in p and "CAP-ops-risk" in p for p in probs)


def test_f2_rejects_duplicate_signal():
    # A doubled signal row last-wins in the derived dict; F2's "exactly once" gate inspects the raw
    # signal_rows to catch it.
    lad, dm = _good()
    lad.signal_rows.append(("CAP-ops-risk", "second signal for the same capability"))
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "duplicate capability" in p and "CAP-ops-risk" in p for p in probs)


def test_f2_rejects_blank_signal():
    # Coverage isn't enough: an active cap whose signal text is blank passes the "covered" gate but
    # leaves `fit init` scaffolding empty guidance. F2 must reject the empty signal (like F1/F6 prose).
    lad, dm = _good()
    lad.signal_rows = [(c, "" if c == "CAP-ops-risk" else s) for c, s in lad.signal_rows]
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "CAP-ops-risk" in p and "empty evidence signal" in p for p in probs)


def test_f3_rejects_inactive_demand_cap():
    # A spine `maps_to` typo/retired id mirrored into demand: demand EQUALS the maps_to union (the F3
    # set check passes) yet the cap is not active, so the seat would be permanently unrankable. The
    # gate must reject the non-active demanded cap rather than validate "clean".
    lad, dm = _good()
    cio = dm.by_role["cio"]
    cio.entries.append(type(cio.entries[0])(capability="CAP-retired", level=3, rationale="r"))
    role_maps = {**ROLE_MAPS, "cio": ROLE_MAPS["cio"] | {"CAP-retired"}}
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=role_maps)
    assert any("F3" in p and "cio" in p and "CAP-retired" in p and "not an active" in p for p in probs)


def test_load_ladder_null_descriptor_clean_f1(tmp_path):
    # `descriptor:` (explicit YAML null) must surface as a clean F1 message, not an AttributeError on
    # None.strip() inside validate_public.
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        + "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in range(1, 7))
        + "  - { level: 7, name: L7, descriptor: }\n"
        "signals:\n"
        "  - { capability: CAP-ops-risk, signal: s }\n"
        "  - { capability: CAP-strategy-translation, signal: s }\n",
        encoding="utf-8")
    lad = load_ladder(lad_path)            # no crash on the null descriptor
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p and "empty descriptor" in p for p in probs)


def test_f1_rejects_non_whole_ladder_level(tmp_path):
    # A fractional level in the curated ladder must not truncate past F1 — load_ladder uses
    # _to_level, not int(), so 3.5 lands as the sentinel and F1 names it.
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        "  - { level: 3.5, name: L1, descriptor: d }\n"
        "signals:\n"
        "  - { capability: CAP-ops-risk, signal: s }\n",
        encoding="utf-8")
    lad = load_ladder(lad_path)
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p and "whole number" in p for p in probs)


def test_f4_rejects_non_whole_demand_level(tmp_path):
    # A fractional demand level must not truncate past F4 — load_demand uses _to_level.
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text(
        "version: v\nroles:\n"
        "  - role: cio\n    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 3.5, rationale: r }\n",
        encoding="utf-8")
    lad, _ = _good()
    dm = load_demand(dm_path)
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4" in p and "whole number" in p for p in probs)


def test_load_ladder_missing_key_clean_f(tmp_path):
    # A structurally-damaged curated ladder (a signal row missing its capability) must surface as a
    # clean F2 message, not a KeyError — load_ladder soft-loads so the validator is the failure surface.
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        + "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in range(1, 8))
        + "signals:\n  - { signal: orphan row with no capability key }\n",
        encoding="utf-8")
    lad = load_ladder(lad_path)            # no KeyError
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p for p in probs)


def test_load_demand_missing_key_clean_f(tmp_path):
    # A demand row missing its role/capability must surface via F3/F4, not a KeyError.
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text(
        "version: v\nroles:\n"
        "  - demand:\n"
        "      - { level: 5, rationale: r }\n",   # row missing both role and capability
        encoding="utf-8")
    lad, _ = _good()
    dm = load_demand(dm_path)              # no KeyError
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert probs   # surfaced cleanly (unknown/missing role, extra capability), not a traceback


def test_load_ladder_nonmapping_row_clean_f(tmp_path):
    # A stray non-mapping item under `ladder:` (a hand-edit like `- L7` where a mapping was meant) must
    # be dropped by the loader, not AttributeError on `.get` before validate_public runs; the resulting
    # gap surfaces as a clean F1 (a level goes missing) rather than a traceback. (PR #62 review.)
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        + "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in range(1, 7))
        + "  - L7\n"   # stray scalar in place of the level-7 mapping
        + "signals:\n"
        + "".join(f"  - {{ capability: {c}, signal: s }}\n" for c in sorted(ACTIVE)),
        encoding="utf-8")
    lad = load_ladder(lad_path)            # no AttributeError on the scalar row
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p for p in probs)   # levels [1..6], need exactly 1..7


def test_load_demand_nonmapping_row_clean_f(tmp_path):
    # A stray non-mapping item under `roles:` or a role's `demand:` (a bare scalar left while editing the
    # matrix) must be dropped, not AttributeError on `.get`; the gap surfaces via F3/F4 cleanly, not a
    # traceback before the public gate names the offending seat/capability. (PR #62 review.)
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text(
        "version: v\nroles:\n"
        "  - oops\n"                        # stray scalar role row
        "  - role: cio\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 7, rationale: r }\n"
        "      - badentry\n"                # stray scalar demand entry (drops CAP-ops-risk)
        "  - role: ciso\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 6, rationale: r }\n"
        "      - { capability: CAP-ops-risk, level: 5, rationale: r }\n",
        encoding="utf-8")
    lad, _ = _good()
    dm = load_demand(dm_path)              # no AttributeError on the scalar rows
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    # The dropped scalar entry leaves cio short of its maps_to union, named cleanly by F3.
    assert any("F3 cio" in p and "CAP-ops-risk" in p for p in probs)


def test_complete_ladder_with_stray_row_is_rejected_not_silently_dropped(tmp_path):
    # A COMPLETE, valid ladder/signals set PLUS one stray non-mapping item must NOT validate clean.
    # _rows drops the junk, so it leaves no structural gap — without recording it, the CI gate would
    # silently accept malformed authored YAML. Mirrors load_profile's record-and-surface of bad rows
    # (the no-gap case the earlier drop-before-traceback fix didn't cover). (PR #62 review.)
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        + "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in range(1, 8))  # complete 1..7
        + "  - L8\n"                                  # stray scalar — no gap left, passed silently before
        + "signals:\n"
        + "".join(f"  - {{ capability: {c}, signal: s }}\n" for c in sorted(ACTIVE))  # full coverage
        + "  - stray-signal\n",                       # stray scalar — coverage complete, passed silently
        encoding="utf-8")
    lad = load_ladder(lad_path)
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p and "row" in p and "mapping" in p for p in probs)  # stray level row named
    assert any("F2" in p and "row" in p and "mapping" in p for p in probs)  # stray signal row named


def test_complete_demand_with_stray_row_is_rejected_not_silently_dropped(tmp_path):
    # A COMPLETE demand matrix PLUS a stray non-mapping role row / demand entry must be rejected, not
    # silently dropped: the role/demand sets stay complete so F3/F4 see no gap, yet the artifact is
    # malformed. The loader records the bad rows and the gate names them by index. (PR #62 review.)
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text(
        "version: v\nroles:\n"
        "  - role: cio\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 7, rationale: r }\n"
        "      - { capability: CAP-ops-risk, level: 5, rationale: r }\n"
        "      - stray-entry\n"                        # stray demand entry — cio's demand set still complete
        "  - role: ciso\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 6, rationale: r }\n"
        "      - { capability: CAP-ops-risk, level: 5, rationale: r }\n"
        "  - stray-role\n",                            # stray role row — role set still complete
        encoding="utf-8")
    lad, _ = _good()
    dm = load_demand(dm_path)
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4 role-demand" in p and "row" in p and "mapping" in p for p in probs)  # stray role row
    assert any("F4 cio" in p and "demand row" in p and "mapping" in p for p in probs)   # stray demand entry


def test_load_ladder_nonstring_scalar_prose_no_crash(tmp_path):
    # A non-string scalar in a public prose field (descriptor: 1, signal: true) must coerce to str at the
    # loader, not reach the F1/F2 `.strip()` and AttributeError. A scalar that coerces to "" (false/0)
    # still surfaces the clean empty-field F-check. (PR #62 review.)
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text(
        "version: v\nladder:\n"
        + "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in range(1, 7))
        + "  - { level: 7, name: L7, descriptor: false }\n"   # falsy scalar -> "" -> F1 empty descriptor
        + "signals:\n"
        + "".join(f"  - {{ capability: {c}, signal: 1 }}\n" for c in sorted(ACTIVE)),  # truthy -> "1", ok
        encoding="utf-8")
    lad = load_ladder(lad_path)            # no AttributeError on the int/bool prose fields
    _, dm = _good()
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)   # no .strip() crash
    assert any("F1" in p and "descriptor" in p for p in probs)


def test_load_demand_nonstring_scalar_rationale_no_crash(tmp_path):
    # A non-string scalar rationale (rationale: 42) must coerce to str at the loader, not reach the F6
    # `.strip()` and AttributeError; a falsy scalar (rationale: 0) coerces to "" and surfaces F6. (PR #62.)
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text(
        "version: v\nroles:\n"
        "  - role: cio\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 7, rationale: 42 }\n"  # truthy -> '42', ok
        "      - { capability: CAP-ops-risk, level: 5, rationale: 0 }\n"               # falsy -> '' -> F6
        "  - role: ciso\n"
        "    demand:\n"
        "      - { capability: CAP-strategy-translation, level: 6, rationale: r }\n"
        "      - { capability: CAP-ops-risk, level: 5, rationale: r }\n",
        encoding="utf-8")
    lad, _ = _good()
    dm = load_demand(dm_path)              # no AttributeError on the int rationale
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)   # no .strip() crash
    assert any("F6 cio" in p and "CAP-ops-risk" in p for p in probs)           # rationale: 0 -> empty
    assert not any("F6 cio/CAP-strategy-translation" in p for p in probs)      # rationale: 42 -> '42', fine


def test_load_public_model_nonmapping_root_no_crash(tmp_path):
    # A public model file whose YAML *document root* is a list/scalar (a hand-edit like a file starting
    # `- ...`) must not AttributeError on raw.get before the gate runs: _load coerces a non-mapping root
    # to {}, so the loaders yield empty and F1/F4 report the gap cleanly. (PR #62 review.)
    lad_path = tmp_path / "ladder.yaml"
    lad_path.write_text("- not a mapping\n- another item\n", encoding="utf-8")   # list root
    dm_path = tmp_path / "demand.yaml"
    dm_path.write_text("just a scalar string\n", encoding="utf-8")               # scalar root
    lad = load_ladder(lad_path)           # no AttributeError on the list root
    dm = load_demand(dm_path)             # no AttributeError on the scalar root
    assert lad.levels == [] and lad.signal_rows == [] and dm.roles == []
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p for p in probs)  # empty ladder -> levels [], need exactly 1..7
    assert any("F4" in p for p in probs)  # empty demand -> missing roles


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
