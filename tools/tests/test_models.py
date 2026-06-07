import pytest

from competency_tools.models import load_sources
from tests.conftest import FIXTURES


def test_metric_maturity_defaults_empty_and_loads(tmp_path):
    from competency_tools.models import load_kpis

    p = tmp_path / "kpi.yaml"
    p.write_text(
        "dora_note: d\n"
        "metrics:\n"
        "  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n"
        "  - {id: M-02, name: Two, definition: d, unit: u, lead_lag: L, primary_competency: C-01,"
        " maturity: Emerging}\n"
        "  - {id: M-03, name: Three, definition: d, unit: u, lead_lag: L, primary_competency: C-01,"
        " maturity: null}\n",
        encoding="utf-8",
    )
    kr = load_kpis(p)
    assert kr.metrics[0].maturity == ""       # absent -> default
    assert kr.metrics[1].maturity == "Emerging"
    assert kr.metrics[2].maturity == ""       # explicit null -> filtered to default


def test_load_kpis_explicit_null_falls_back_to_default(tmp_path):
    # Explicit YAML nulls on the registry's optional scalar/list fields must filter to the
    # dataclass defaults ("" / []), not leak None: a str field would render the literal "None",
    # and a None list breaks `for ... in`. `.get(k, default)` fills only a *missing* key, so it
    # misses the explicit-null case (issue #83).
    from competency_tools.models import load_kpis

    p = tmp_path / "kpi.yaml"
    p.write_text(
        "dora_note:\n"
        "worked_example_suggestions:\n"
        "metrics:\n"
        "  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n",
        encoding="utf-8",
    )
    kr = load_kpis(p)
    assert kr.dora_note == ""                  # explicit null -> default, not None
    assert kr.worked_example_suggestions == []  # explicit null -> [], not None


def test_sources_order_and_number_map():
    s = load_sources(FIXTURES / "mini_sources.yaml")
    keys = [src.key for src in s.iter_sources()]
    assert keys == ["itil-4", "togaf-10th"]
    assert s.number_map() == {"itil-4": 1, "togaf-10th": 2}
    assert s.by_key["togaf-10th"].publisher == "The Open Group"
    assert s.access_date == "2026-05-29"


def test_load_archetypes():
    from competency_tools.models import load_archetypes

    a = load_archetypes(FIXTURES / "mini_archetypes.yaml")
    assert a.model_name == "Mini Archetypes"
    assert [x.id for x in a.archetypes] == ["A-01", "A-02"]
    assert a.archetypes[0].name == "The Builder"
    assert a.archetypes[0].source_key == "itil-4"
    assert a.archetypes[1].source_key == ""  # optional, defaults empty


def test_load_archetypes_explicit_null_falls_back_to_default(tmp_path):
    # An explicit YAML null on an optional string field must filter to the dataclass default
    # ("") rather than overriding it with None (which would render the literal "None"). Mirrors
    # load_kpis' maturity-null handling; guards load_archetypes' formerly-missing null drop.
    from competency_tools.models import load_archetypes

    p = tmp_path / "archetypes.yaml"
    p.write_text(
        "model_name: M\n"
        "intro: i\n"
        "archetypes:\n"
        "  - {id: A-01, name: One, definition: null, source_key: null}\n",
        encoding="utf-8",
    )
    a = load_archetypes(p)
    assert a.archetypes[0].definition == ""   # explicit null -> filtered to default
    assert a.archetypes[0].source_key == ""


def test_load_archetypes_explicit_null_top_level_fields(tmp_path):
    # The test above covers the nested archetype fields (drop_nulls on the constructor splat);
    # this guards the top-level model_name/intro reads, which used `.get(k, "")` and so leaked
    # None on an explicit null (issue #83).
    from competency_tools.models import load_archetypes

    p = tmp_path / "archetypes.yaml"
    p.write_text(
        "model_name:\n"
        "intro:\n"
        "archetypes:\n"
        "  - {id: A-01, name: One}\n",
        encoding="utf-8",
    )
    a = load_archetypes(p)
    assert a.model_name == ""   # explicit null -> default, not None
    assert a.intro == ""


def test_load_crosswalks_explicit_null_table_opts_fall_back_to_default(tmp_path):
    # An explicit YAML null on an optional CrosswalkTable field must filter to the dataclass
    # default rather than overriding it with None. Guards load_crosswalks' optional-key
    # consolidation — the render oracle only exercises the non-null path.
    from competency_tools.models import load_crosswalks

    p = tmp_path / "crosswalks.yaml"
    p.write_text(
        "intro: i\n"
        "integrity_protocol: ip\n"
        "closing: c\n"
        "tables:\n"
        "  - id: A\n"
        "    title: Table A\n"
        "    target_header: KF\n"
        "    preamble: pre\n"
        "    load_bearing: lb\n"
        "    note_column: null\n"
        "    note_header: null\n"
        "    full_coverage: null\n"
        "    postamble: null\n"
        "    cells: []\n",
        encoding="utf-8",
    )
    t = load_crosswalks(p).tables[0]
    assert t.note_column is True       # explicit null -> default
    assert t.note_header == "Note"
    assert t.full_coverage is True
    assert t.postamble == ""


def test_load_kpis_missing_dora_note_fails_loud(tmp_path):
    # `dora_note` is required (no dataclass default): a *missing* key must fail loud (KeyError),
    # not silently default via `.get`. `.get` is reserved for genuinely optional fields — those
    # WITH a dataclass default (e.g. worked_example_suggestions). (issue #98)
    from competency_tools.models import load_kpis

    p = tmp_path / "kpi.yaml"
    p.write_text(
        "metrics:\n"   # dora_note omitted
        "  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n",
        encoding="utf-8",
    )
    with pytest.raises(KeyError, match="dora_note"):
        load_kpis(p)


def test_load_archetypes_missing_required_top_level_fails_loud(tmp_path):
    # `model_name`/`intro`/`archetypes` are required (no dataclass default): a *missing* key fails
    # loud (#98). (`archetypes` already read direct pre-#98; pinned here for the same contract.)
    from competency_tools.models import load_archetypes

    parts = {
        "model_name": "model_name: M\n",
        "intro": "intro: i\n",
        "archetypes": "archetypes:\n  - {id: A-01, name: One}\n",
    }
    for omit in parts:
        body = "".join(v for k, v in parts.items() if k != omit)
        p = tmp_path / "archetypes.yaml"
        p.write_text(body, encoding="utf-8")
        with pytest.raises(KeyError, match=omit):
            load_archetypes(p)
