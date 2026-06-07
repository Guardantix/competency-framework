from competency_tools.fit import (
    Assessment,
    DemandEntry,
    DemandMatrix,
    Profile,
    RoleDemand,
    compute_fit,
)


def _demand():
    # broad seat (3 caps) vs narrow seat (2 caps), to exercise size-invariance + divergence
    return DemandMatrix(version="t", roles=[
        RoleDemand("broad", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r")]),
        RoleDemand("narrow", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),
    ])


def _profile(levels):  # levels: dict cap->level
    return Profile(id="t", name="t",
                   assessments=[Assessment(c, lv, "e", "2026-06-05") for c, lv in levels.items()])


def test_surplus_is_discarded_and_full_assessment_is_rankable():
    # 1 level short everywhere on both seats -> identical fit (size-invariant), broad has higher raw.
    res = compute_fit(_demand(), _profile({"A": 5, "B": 5, "C": 5}))
    by = {s.role: s for s in res.ranked}
    assert by["broad"].fit == by["narrow"].fit == 1.0          # (1*6)/6 == 1.0 for both
    assert by["broad"].raw == 18 and by["narrow"].raw == 12     # 3*6 vs 2*6
    over = compute_fit(_demand(), _profile({"A": 7, "B": 7, "C": 7}))   # over-qualified
    assert all(s.fit == 0.0 for s in over.ranked)               # surplus discarded


def test_incomplete_seat_held_out_unless_included():
    # Only A,B assessed -> 'broad' (needs C) is incomplete, 'narrow' is complete.
    res = compute_fit(_demand(), _profile({"A": 5, "B": 5}))
    assert [s.role for s in res.ranked] == ["narrow"]
    assert [s.role for s in res.insufficient] == ["broad"]
    assert res.included_incomplete is False
    inc = compute_fit(_demand(), _profile({"A": 5, "B": 5}), include_incomplete=True)
    assert {s.role for s in inc.ranked} == {"broad", "narrow"}
    assert inc.included_incomplete is True


def test_no_data_seat_never_scored():
    # narrow's caps unassessed entirely -> no_data, never ranked even with --include-incomplete.
    res = compute_fit(_demand(), _profile({"C": 5}), include_incomplete=True)
    assert [s.role for s in res.no_data] == ["narrow"]
    assert all(s.role != "narrow" for s in res.ranked)


def test_tie_break_determinism_by_role_id():
    # Same fit and coverage -> alphabetic role id wins (deterministic ranking).
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("zzz", [DemandEntry("A", 6, "r")]),
        RoleDemand("aaa", [DemandEntry("A", 6, "r")]),
    ])
    res = compute_fit(dm, _profile({"A": 5}))
    assert [s.role for s in res.ranked] == ["aaa", "zzz"]


def test_raw_vs_fit_divergence_flagged():
    # 'wide' has better fit ratio (1.0) but higher raw (30) than 'deep' (fit=2.0, raw=14):
    # fit-key ranks wide first; raw-key ranks deep first -> orderings differ -> divergence flagged.
    # wide: A=6,B=6,C=6,D=6,E=6 demanded; yours=5 each -> gap=1 each, raw=30, fit=30/30=1.0
    # deep: A=7 demanded; yours=5 -> gap=2, raw=14, fit=14/7=2.0
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("wide", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r"),
                            DemandEntry("D", 6, "r"), DemandEntry("E", 6, "r")]),
        RoleDemand("deep", [DemandEntry("A", 7, "r")]),
    ])
    prof = _profile({"A": 5, "B": 5, "C": 5, "D": 5, "E": 5})
    res = compute_fit(dm, prof)
    assert {s.raw for s in res.ranked} == {30, 14}           # raw differs
    assert res.divergent_roles                               # raw/fit ordering differs -> flagged


def test_render_report_blocks_and_provenance():
    from competency_tools.fit import render_report
    dm = _demand()
    prof = Profile(id="t", name="Test Person",
                   assessments=[Assessment(c, 5, "e", "2026-06-05") for c in ("A", "B", "C")])
    res = compute_fit(dm, prof)
    md = render_report(res, prof, {"ladder": "abc123", "demand": "def456", "library": "ghi789"})
    assert "# Fit report — Test Person" in md
    assert "abc123" in md and "def456" in md and "ghi789" in md   # provenance pinned
    assert "## Seat ranking" in md
    assert "narrow" in md and "broad" in md
    assert "fit" in md.lower() and "raw" in md.lower()


def test_render_report_marks_insufficient_data():
    from competency_tools.fit import render_report
    prof = _profile({"A": 5, "B": 5})   # broad incomplete -> only narrow ranked
    res = compute_fit(_demand(), prof)
    md = render_report(res, prof, {"ladder": "x", "demand": "y", "library": "z"})
    assert "Insufficient data" in md and "broad" in md
    # held-out seats are framed by what's MISSING (the blocking gap), not what's assessed.
    assert "**broad** — 1 of 3 unassessed" in md


def test_render_report_flags_divergence():
    from competency_tools.fit import render_report
    # wide (fit=1.0, raw=30) vs deep (fit=2.0, raw=14): fit-key and raw-key disagree -> divergence.
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("wide", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r"),
                            DemandEntry("D", 6, "r"), DemandEntry("E", 6, "r")]),
        RoleDemand("deep", [DemandEntry("A", 7, "r")]),
    ])
    prof = _profile({"A": 5, "B": 5, "C": 5, "D": 5, "E": 5})
    res = compute_fit(dm, prof)
    md = render_report(res, prof, {"ladder": "x", "demand": "y", "library": "z"})
    assert "diverges" in md


def test_render_report_shows_gaps_for_incomplete_seats():
    from competency_tools.fit import render_report
    prof = _profile({"A": 5, "B": 5})   # broad needs A,B,C -> incomplete (insufficient)
    res = compute_fit(_demand(), prof)
    md = render_report(res, prof, {"ladder": "x", "demand": "y", "library": "z"})
    assert "## Per-seat gaps" in md
    assert "broad (incomplete — 1 of 3 unassessed)" in md   # held-out heading foregrounds the gap
    assert "| C |" in md                        # its unassessed cap C is shown in the gap table


def test_render_report_rough_read_surfaces_completeness():
    # --include-incomplete folds 'broad' (2 of 3 assessed) into the ranking; its row and gap heading
    # must surface comp_S so a partial fit doesn't read as authoritative (design §4 legibility).
    from competency_tools.fit import render_report
    prof = _profile({"A": 5, "B": 5})   # broad needs A,B,C -> incomplete, narrow complete
    res = compute_fit(_demand(), prof, include_incomplete=True)
    assert "broad" in {s.role for s in res.ranked}      # folded into the ranking, not insufficient
    assert res.insufficient == []
    md = render_report(res, prof, {"ladder": "x", "demand": "y", "library": "z"})
    assert "incomplete rough read (2 of 3 assessed)" in md       # completeness in the ranking note
    assert "broad (incomplete — 2 of 3 assessed)" in md         # and in the per-seat gap heading


def test_tie_break_raw_before_role_id():
    # identical fit (1.0) + coverage (0.0), different raw -> lower raw ranks first, beating role id.
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("zzz", [DemandEntry("A", 6, "r")]),                            # raw 6
        RoleDemand("aaa", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),  # raw 12
    ])
    res = compute_fit(dm, _profile({"A": 5, "B": 5}))
    assert [s.role for s in res.ranked] == ["zzz", "aaa"]   # zzz (raw 6) before aaa (raw 12)


def test_fit_and_raw_keys_express_the_sort_policy_directly():
    # The two ranking keys are module-level so the tie-break / divergence policy is testable without
    # routing a whole demand+profile through compute_fit (issue #73, finding 6).
    from competency_tools.fit import SeatScore, _fit_key, _raw_key
    # _fit_key: lower fit first, then HIGHER coverage (negated), then lower raw, then role id.
    lo_cov = SeatScore("a", demanded=2, assessed=2, raw=4, fit=1.0, coverage=0.5, gaps=[])
    hi_cov = SeatScore("b", demanded=2, assessed=2, raw=4, fit=1.0, coverage=1.0, gaps=[])
    assert [s.role for s in sorted([lo_cov, hi_cov], key=_fit_key)] == ["b", "a"]
    # _fit_key orders by fit first, _raw_key by raw first -> the two readings can disagree (divergence).
    lowfit_highraw = SeatScore("x", 5, 5, 30, fit=1.0, coverage=0.0, gaps=[])
    highfit_lowraw = SeatScore("y", 1, 1, 14, fit=2.0, coverage=0.0, gaps=[])
    pair = [lowfit_highraw, highfit_lowraw]
    assert sorted(pair, key=_fit_key)[0].role == "x"   # fit 1.0 < 2.0
    assert sorted(pair, key=_raw_key)[0].role == "y"   # raw 14 < 30


def test_completeness_phrase_assessed_and_unassessed_framings():
    # One helper, two framings: the ranked rough-read states the basis it scored over ("assessed"),
    # the held-out seat foregrounds the blocking gap ("unassessed"). Same split, one place.
    from competency_tools.fit import SeatScore, _completeness_phrase
    s = SeatScore("broad", demanded=3, assessed=2, raw=0, fit=None, coverage=None, gaps=[])
    assert _completeness_phrase(s) == "2 of 3 assessed"
    assert _completeness_phrase(s, framing="unassessed") == "1 of 3 unassessed"
