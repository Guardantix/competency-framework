import textwrap
from pathlib import Path

import pytest

from competency_tools.cli import _validate_crosswalks
from competency_tools.config import load_role
from competency_tools.models import (
    CrosswalkCell,
    Crosswalks,
    CrosswalkTable,
    load_competencies,
    load_crosswalks,
    load_sources,
)
from competency_tools.render import apply_citations, render_crosswalks

ROOT = Path(__file__).resolve().parents[2]
CIO = ROOT / "cio-framework"


@pytest.mark.parametrize("role", ["cio", "coo", "cto", "cpo", "ciso"])
def test_rendered_crosswalks_match_committed_section4(role):
    """Each role's structured spine reproduces its committed Section 4 byte-for-byte
    (after key->styled-token transform). Skips roles not yet structured."""
    rc = load_role(ROOT / f"{role}-framework" / "role.yaml")
    cw_path = rc.spine_path("crosswalks.yaml")
    if not cw_path.exists():
        pytest.skip(f"{role} has no crosswalks.yaml yet")
    cw = load_crosswalks(cw_path)
    names = {c.id: c.name for c in load_competencies(rc.spine_path("competencies.yaml")).competencies}
    number_map = load_sources(rc.spine_path("sources.yaml")).number_map()
    rendered = apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map, rc.citation_style)
    heading = rc.crosswalks.get("section_heading", "## Section 4. Crosswalk Tables")
    part1 = rc.output_path(f"{role}-framework-part1-framework-and-crosswalks.md").read_text(encoding="utf-8")
    section4 = part1[part1.index(heading):].rstrip()
    assert rendered == section4


def test_render_crosswalks_tag_and_no_public_basis():
    cw = Crosswalks(
        intro="I", integrity_protocol="P", closing="C",
        tables=[CrosswalkTable(
            id="t", title="Table X: themes", target_header="Theme", note_column=True,
            preamble="pre", load_bearing="lb",
            cells=[
                CrosswalkCell(competency="C-01", target="Foo", note="n1",
                              confidence="Medium", basis="public-documented", source_key="src"),
                CrosswalkCell(competency="C-02", target="Bar", note="n2",
                              confidence="High", basis="inferred", basis_note="reasoned"),
                CrosswalkCell(competency="C-03", note="honest gap", basis="none"),
            ],
        )],
    )
    out = render_crosswalks(cw, {"C-01": "Alpha", "C-02": "Beta", "C-03": "Gamma"})
    assert out.startswith("## Section 4. Crosswalk Tables\n\nI\n\nP\n\n### Table X: themes\n\npre\n\n")
    assert "| Competency | Theme | Note | Confidence | Tag |" in out
    # Medium abbreviates to Med; public-documented carries the source key inside the tag
    assert "| C-01 Alpha | Foo | n1 | Med | [Public-documented] [src] |" in out
    assert "| C-02 Beta | Bar | n2 | High | [Inferred] reasoned |" in out
    # no-public-basis renders the n/a / "no public basis" trio
    assert "| C-03 Gamma | no public basis | honest gap | n/a | no public basis |" in out
    assert out.rstrip().endswith("\n\nC")


def test_render_crosswalks_note_less_table_keeps_inline_citations():
    cw = Crosswalks(
        intro="I", integrity_protocol="P", closing="C",
        tables=[CrosswalkTable(
            id="d", title="Table D: open", target_header="Anchor", note_column=False,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="X [src]",
                                 confidence="High", basis="public-documented")],
        )],
    )
    out = render_crosswalks(cw, {"C-01": "Alpha"})
    assert "| Competency | Anchor | Confidence | Tag |" in out
    assert "| C-01 Alpha | X [src] | High | [Public-documented] |" in out
    # inline keys survive render and are mapped by the caller's citation pass
    assert apply_citations(out, {"src": 7}).count("[7]") == 1


def test_render_crosswalks_escapes_table_breaking_chars():
    cw = Crosswalks(
        intro="I", integrity_protocol="P", closing="C",
        tables=[CrosswalkTable(
            id="t", title="Table X", target_header="Theme", note_column=True,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="Run | Grow | Transform",
                                 note="line one\nline two", confidence="High",
                                 basis="inferred", basis_note="x")],
        )],
    )
    out = render_crosswalks(cw, {"C-01": "Alpha"})
    row = next(ln for ln in out.splitlines() if ln.startswith("| C-01"))
    assert "Run \\| Grow \\| Transform" in row  # pipes escaped, not column breaks
    assert "line one line two" in row           # embedded newline flattened
    assert row.count(" | ") == 4                 # 5 columns -> 4 real separators intact


def test_validate_crosswalks_real_cio_is_clean():
    comp_ids = [c.id for c in load_competencies(CIO / "spine" / "competencies.yaml").competencies]
    keys = set(load_sources(CIO / "spine" / "sources.yaml").by_key)
    assert _validate_crosswalks(CIO, comp_ids, keys) == []


def test_validate_crosswalks_flags_schema_violations(tmp_path):
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i [ghostintro]"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "T"
            target_header: "Theme"
            note_column: true
            preamble: "pre [ghostpre]"
            load_bearing: "lb [ghostlb]"
            cells:
              - competency: C-01      # out-of-enum confidence + bad basis_note citation
                target: Foo
                confidence: Bogus
                basis: inferred
                basis_note: r [ghostbasis]
              - competency: C-99      # competency id not in the spine + bad note citation
                note: x [ghostnote]
                basis: none
              - competency: C-02      # unresolved inline citation + bad source_key
                target: Bar [nope]
                confidence: High
                basis: public-documented
                source_key: ghost
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01", "C-02"], {"real"})
    joined = "\n".join(problems)
    assert "confidence must be" in joined          # Bogus confidence
    assert "unknown competency id" in joined        # C-99
    assert "unknown source [nope]" in joined        # inline citation in target
    assert "source_key 'ghost'" in joined           # unresolved source_key
    # chrome citations render into Section 4, so they are validated too
    assert "crosswalks/intro: cites unknown source [ghostintro]" in joined
    assert "crosswalks t/preamble: cites unknown source [ghostpre]" in joined
    assert "crosswalks t/load_bearing: cites unknown source [ghostlb]" in joined
    # note and basis_note also render into the row, so their citations are validated too
    assert "crosswalks t/C-99: cites unknown source [ghostnote]" in joined
    assert "crosswalks t/C-01: cites unknown source [ghostbasis]" in joined


def test_validate_crosswalks_catches_single_char_key_and_skips_placeholder(tmp_path):
    """A one-char typo like [x] must be flagged (render raises on it), while the
    documented [n] citation placeholder must not be — validate now mirrors render's
    _CITE_KEY/_CITE_PLACEHOLDERS, not a >=2-char pattern that silently skipped [x]."""
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "cite convention: [n]"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "T"
            target_header: "Theme"
            note_column: true
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: "Foo [x]"
                confidence: High
                basis: public-documented
                source_key: real
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    joined = "\n".join(problems)
    assert "crosswalks t/C-01: cites unknown source [x]" in joined  # single-char typo caught
    assert "[n]" not in joined                                       # placeholder not flagged


def test_validate_crosswalks_flags_positional_tokens_in_rendered_fields(tmp_path):
    """A stale positional token ([7]/[S-07]) in a crosswalk field that renders into
    Section 4 must fail validate — apply_citations RAISES on it at render, so the
    authoring gate must mirror that rather than reporting OK while render breaks."""
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i [5]"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "T"
            target_header: "Theme"
            note_column: true
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: "Foo"
                note: "stale [S-07] ref"
                confidence: High
                basis: public-documented
                source_key: real
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    joined = "\n".join(problems)
    assert "crosswalks/intro: positional citation token(s) ['[5]']" in joined
    assert "crosswalks t/C-01: positional citation token(s) ['[S-07]']" in joined


def test_load_crosswalks_drops_explicit_null_fields(tmp_path):
    """An explicit YAML null must fall back to the typed default, not propagate as None."""
    from competency_tools.models import load_crosswalks

    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "T"
            target_header: "Theme"
            note_column: true
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: null
                note: null
                basis: none
    """), encoding="utf-8")
    cell = load_crosswalks(spine / "crosswalks.yaml").tables[0].cells[0]
    assert cell.target == "" and cell.note == ""  # not None, not "None"


def test_load_crosswalks_new_fields(tmp_path):
    """Cell `tag`, table `full_coverage`/`postamble` load with correct defaults."""
    import textwrap

    from competency_tools.models import load_crosswalks
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "T"
            target_header: "Theme"
            note_column: false
            full_coverage: false
            preamble: "pre"
            postamble: "post"
            load_bearing: "lb"
            cells:
              - competency: C-08
                target: Foo
                confidence: High
                basis: public-documented
                tag: "[Public-documented] literal"
          - id: t2
            title: "T2"
            target_header: "Theme"
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                basis: none
    """), encoding="utf-8")
    cw = load_crosswalks(spine / "crosswalks.yaml")
    t, t2 = cw.tables
    assert t.full_coverage is False and t.postamble == "post"
    assert t.cells[0].tag == "[Public-documented] literal"
    # defaults when omitted
    assert t2.full_coverage is True and t2.postamble == ""
    assert t2.cells[0].tag == ""


def test_render_crosswalks_literal_tag_overrides_builder():
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF", note_column=True,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="Thought", note="n",
                       confidence="Medium", basis="public-documented",
                       tag="[Public-documented] factors [korn-ferry]; alignment [Inferred]")])])
    out = render_crosswalks(cw, {"C-01": "Alpha"})
    assert ("| C-01 Alpha | Thought | n | Med | "
            "[Public-documented] factors [korn-ferry]; alignment [Inferred] |") in out
    # empty integrity_protocol/closing are skipped, not rendered as blank blocks
    assert "## Section 4. Crosswalk Tables\n\nI\n\n### Table A\n\n" in out
    assert out.rstrip().endswith("lb")  # load_bearing is the last block (closing was empty -> skipped)


def test_render_crosswalks_unknown_competency_raises():
    """A cell id absent from the competency spine is a fail-fast (no silent blank-named
    row when `render` runs without `validate`)."""
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF", note_column=False,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-99", target="Thought",
                       confidence="High", basis="public-documented")])])
    with pytest.raises(ValueError, match="unknown competency 'C-99'"):
        render_crosswalks(cw, {"C-01": "Alpha"})


def test_render_crosswalks_partial_confidence_display_merges_over_default():
    """A role overriding only one confidence label keeps the default display for the
    others (per-key merge), instead of dropping omitted keys to the raw enum."""
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF", note_column=False,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="t1", confidence="High",
                                 basis="public-documented"),
                   CrosswalkCell(competency="C-02", target="t2", confidence="Medium",
                                 basis="public-documented")])])
    out = render_crosswalks(cw, {"C-01": "Alpha", "C-02": "Beta"}, {"confidence_display": {"Low": "Lo"}})
    assert "| C-01 Alpha | t1 | High |" in out   # High kept from default
    assert "| C-02 Beta | t2 | Med |" in out     # Medium->Med kept from default, not raw "Medium"


def test_validate_crosswalks_checks_title_and_postamble_citations(tmp_path):
    """Codex finding: cited table titles render into §4, so a stale title key must fail
    validate (cio omitted this; coo/cto put citations in titles). Same for postamble."""
    import textwrap
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "Table A [ghosttitle]"
            target_header: "Theme"
            note_column: false
            preamble: "pre"
            postamble: "see [ghostpost]"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: Foo
                confidence: High
                basis: public-documented
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    joined = "\n".join(problems)
    assert "crosswalks t/title: cites unknown source [ghosttitle]" in joined
    assert "crosswalks t/postamble: cites unknown source [ghostpost]" in joined


def test_validate_crosswalks_literal_tag_must_match_basis(tmp_path):
    import textwrap
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "Table A"
            target_header: "Theme"
            note_column: false
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: Foo
                confidence: High
                basis: inferred
                tag: "[Public-documented] wrong label"
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    assert any("literal tag must lead with its basis label [Inferred]" in p for p in problems)


def test_validate_crosswalks_literal_tag_leading_label_catches_dual_label(tmp_path):
    """A coo-shaped tag carries BOTH labels; the basis must match the LEADING one. A tag
    that leads with [Public-documented] but whose basis is inferred is flagged even though
    [Inferred] appears later in the tag (a substring check would have passed it)."""
    import textwrap
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "Table A"
            target_header: "Theme"
            note_column: false
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                target: Foo
                confidence: High
                basis: inferred
                tag: "[Public-documented] factors; alignment [Inferred]"
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    assert any("literal tag must lead with its basis label [Inferred]" in p for p in problems)


def test_validate_crosswalks_no_basis_cell_rejects_literal_tag(tmp_path):
    """A basis:none cell with a literal tag would render a provenance claim contradicting
    'no public basis' (render returns the tag before the unmapped branch), so validate
    rejects it."""
    import textwrap
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t
            title: "Table A"
            target_header: "Theme"
            note_column: false
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                basis: none
                tag: "[Public-documented] stray"
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01"], {"real"})
    assert any("no-public-basis cell must not carry target/confidence/source_key/tag" in p for p in problems)


def test_validate_crosswalks_full_coverage_false_allows_subset(tmp_path):
    """full_coverage:false allows a subset (cpo Table C); a duplicate still fails;
    a full_coverage:true table still requires every competency."""
    import textwrap

    def run(table_yaml: str, comp_ids: list[str]) -> list[str]:
        spine = tmp_path / "spine"
        spine.mkdir(exist_ok=True)
        (spine / "crosswalks.yaml").write_text(
            textwrap.dedent("""\
                intro: "i"
                integrity_protocol: "p"
                closing: "c"
                tables:
            """) + table_yaml,
            encoding="utf-8",
        )
        return _validate_crosswalks(tmp_path, comp_ids, {"real"})

    # (a) subset is CLEAN when full_coverage is false
    subset = textwrap.indent(textwrap.dedent("""\
        - id: partial
          title: "Table C"
          target_header: "Theme"
          note_column: false
          full_coverage: false
          preamble: "pre"
          load_bearing: "lb"
          cells:
            - competency: C-02
              target: Foo
              confidence: High
              basis: inferred
    """), "  ")
    assert run(subset, ["C-01", "C-02"]) == []  # C-01 missing is allowed

    # (b) a DUPLICATE still fails even when full_coverage is false
    dup = textwrap.indent(textwrap.dedent("""\
        - id: partial
          title: "Table C"
          target_header: "Theme"
          note_column: false
          full_coverage: false
          preamble: "pre"
          load_bearing: "lb"
          cells:
            - competency: C-02
              target: Foo
              confidence: High
              basis: inferred
            - competency: C-02
              target: Bar
              confidence: Low
              basis: inferred
    """), "  ")
    assert any("duplicate competencies" in p for p in run(dup, ["C-01", "C-02"]))

    # (c) a full_coverage:true table still requires EVERY competency
    full = textwrap.indent(textwrap.dedent("""\
        - id: whole
          title: "Table A"
          target_header: "Theme"
          note_column: false
          full_coverage: true
          preamble: "pre"
          load_bearing: "lb"
          cells:
            - competency: C-02
              target: Foo
              confidence: High
              basis: inferred
    """), "  ")
    assert any("missing competencies" in p for p in run(full, ["C-01", "C-02"]))


def test_render_crosswalks_config_knobs():
    cfg = {"section_heading": "# 4) Crosswalk Tables", "table_heading_prefix": "##",
           "competency_header": "ID", "tag_header": "Provenance", "competency_cell": "{id}",
           "confidence_display": {"High": "High", "Medium": "Medium", "Low": "Low"}}
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF", note_column=False,
            preamble="pre", postamble="post", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="Thought", confidence="Medium",
                       basis="inferred")])])
    out = render_crosswalks(cw, {"C-01": "Alpha"}, cfg)
    assert out.startswith("# 4) Crosswalk Tables\n\nI\n\n## Table A\n\npre\n\n")
    assert "| ID | KF | Confidence | Provenance |" in out
    assert "| C-01 | Thought | Medium | [Inferred] |" in out          # {id}-only cell, Medium not abbreviated
    assert "\n\npost\n\nlb" in out  # postamble between table and load_bearing


def test_render_crosswalks_note_header_default_and_custom():
    """note_header defaults to 'Note' when omitted; a custom value is emitted instead."""
    cell = CrosswalkCell(competency="C-01", target="Foo", note="n1",
                         confidence="High", basis="public-documented")
    # --- default: no note_header set → header reads "Note" ---
    cw_default = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="Theme",
            note_column=True, preamble="pre", load_bearing="lb", cells=[cell])])
    out_default = render_crosswalks(cw_default, {"C-01": "Alpha"})
    assert "| Competency | Theme | Note | Confidence | Tag |" in out_default

    # --- custom: note_header = "Alignment note" → header reads "Alignment note" ---
    cw_custom = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="b", title="Table B", target_header="Theme",
            note_column=True, note_header="Alignment note",
            preamble="pre", load_bearing="lb", cells=[cell])])
    out_custom = render_crosswalks(cw_custom, {"C-01": "Alpha"})
    assert "| Competency | Theme | Alignment note | Confidence | Tag |" in out_custom
    assert "| Competency | Theme | Note | Confidence | Tag |" not in out_custom


def test_render_crosswalks_separator_style_padded():
    """separator_style: padded sets each column's dash run to the header cell inner width
    (len(header)+2); compact (default) stays |---|. cio/coo/cto use compact."""
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF factor (public)",
            note_column=False, preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="Thought", confidence="High",
                       basis="public-documented")])])
    cfg = {"separator_style": "padded",
           "confidence_display": {"High": "High", "Medium": "Medium", "Low": "Low"}}
    out = render_crosswalks(cw, {"C-01": "Alpha"}, cfg)
    assert "| Competency | KF factor (public) | Confidence | Tag |" in out
    assert "|------------|--------------------|------------|-----|" in out   # 12,20,12,5
    # default is still compact
    out_compact = render_crosswalks(cw, {"C-01": "Alpha"},
        {"confidence_display": {"High": "High", "Medium": "Medium", "Low": "Low"}})
    assert "|---|---|---|---|" in out_compact


def test_load_crosswalks_note_header_default_and_override(tmp_path):
    """load_crosswalks gives 'Note' when note_header is absent; reads an explicit value."""
    spine = tmp_path / "spine"
    spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
          - id: t1
            title: "T1"
            target_header: "Theme"
            note_column: true
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                basis: none
          - id: t2
            title: "T2"
            target_header: "Theme"
            note_column: true
            note_header: "How it re-weights"
            preamble: "pre"
            load_bearing: "lb"
            cells:
              - competency: C-01
                basis: none
    """), encoding="utf-8")
    cw = load_crosswalks(spine / "crosswalks.yaml")
    t1, t2 = cw.tables
    assert t1.note_header == "Note"                    # default when absent
    assert t2.note_header == "How it re-weights"       # explicit value loaded
