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
