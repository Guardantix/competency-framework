from pathlib import Path

from competency_tools.capabilities import load_library

FIX = Path(__file__).parent / "fixtures"


def test_load_library_null_status_defaults_provisional(tmp_path):
    # An explicit YAML null status (`status:`) parses to Python None; load_library must coerce
    # it to the "provisional" default so the str-typed .status never leaks None — matching the
    # loader's own `... or <default>` idiom for sfia9/note/superseded_by. (A *missing* key is
    # already covered by the .get default; this is the explicit-null case the .get default misses.)
    p = tmp_path / "lib.yaml"
    p.write_text("status:\ncapabilities: []\n", encoding="utf-8")
    assert load_library(p).status == "provisional"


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
