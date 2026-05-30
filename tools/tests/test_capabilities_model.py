from pathlib import Path

from competency_tools.capabilities import load_library

FIX = Path(__file__).parent / "fixtures"


def test_load_library_shapes():
    lib = load_library(FIX / "mini_library.yaml")
    assert lib.status == "provisional"
    assert [c.id for c in lib.capabilities] == ["CAP-strategy-translation", "CAP-ops-risk"]
    assert [c.id for c in lib.active] == ["CAP-strategy-translation", "CAP-ops-risk"]
    cap = lib.by_id["CAP-strategy-translation"]
    assert cap.anchor.sfia9 == ["ITSP"]
    assert cap.anchor.onet == []          # null normalizes to []
    assert cap.anchor.status == "anchored"
    assert [s.role for s in cap.seeded_by] == ["cio", "cto"]
    assert cap.seeded_by[0].name == "Enterprise Technology Strategy and Roadmapping"
    assert lib.by_id["CAP-ops-risk"].anchor.onet == ["4.A.4.b.4"]
    assert lib.migrations == [] and lib.coverage_exclusions == []
