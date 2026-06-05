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
    # Three seats of different breadth, all 1 level short everywhere: identical fit (1.0) but
    # raw differs (6/12/18). fit ties break by role id (broad<narrow<tiny); raw orders
    # tiny<narrow<broad -> the two orderings differ, so divergence must be flagged.
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("broad", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r")]),
        RoleDemand("narrow", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),
        RoleDemand("tiny", [DemandEntry("A", 6, "r")]),
    ])
    prof = _profile({"A": 5, "B": 5, "C": 5})
    res = compute_fit(dm, prof)
    assert all(s.fit == 1.0 for s in res.ranked)          # size-invariant: identical fit
    assert {s.raw for s in res.ranked} == {6, 12, 18}     # raw differs purely by breadth
    assert res.divergent_roles                            # raw/fit ordering differs -> flagged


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


def test_render_report_flags_divergence():
    from competency_tools.fit import render_report
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("broad", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r")]),
        RoleDemand("narrow", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),
        RoleDemand("tiny", [DemandEntry("A", 6, "r")]),
    ])
    prof = _profile({"A": 5, "B": 5, "C": 5})
    res = compute_fit(dm, prof)
    md = render_report(res, prof, {"ladder": "x", "demand": "y", "library": "z"})
    assert "diverges" in md
