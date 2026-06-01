# Structure `crosswalks.yaml` for coo / cto / cpo / ciso — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Port the Section 4 crosswalk tables of coo, cto, cpo and ciso from prose into structured `spine/crosswalks.yaml`, rendered via the `§4:crosswalks` token, reproducing each role's committed `output/` byte-for-byte.

**Architecture:** Generalize cio's crosswalk renderer/validator so the cio-specific format choices become per-role config (defaulting to cio, so cio is unchanged — the regression gate), add a literal `tag:` escape hatch and a per-table `full_coverage` flag, then author each role's `crosswalks.yaml` and wire `role.yaml` to render §4 from the spine. Content/format split mirrors the existing §14 `references:` pattern: **content in `spine/crosswalks.yaml`, format knobs in `role.yaml` `crosswalks:`**.

**Tech Stack:** Python 3 (dataclasses, PyYAML), pytest. No build system; run from `tools/`.

**Spec:** `docs/superpowers/specs/2026-06-01-structure-crosswalks-design.md`. Read it before starting.

---

## Orientation (read once)

- All commands run from the `tools/` directory unless noted. Tests: `python3 -m pytest tools/tests/...` from repo root, or `python3 -m pytest tests/...` from `tools/`. This plan uses repo-root paths.
- The renderer is `tools/competency_tools/render.py`; models `models.py`; config `config.py`; validator lives in `tools/competency_tools/cli.py` (`_validate_crosswalks`).
- **The proof for every data task is an empty `git diff` on that role's `output/` files** plus `audit`/`validate` PASS. Citations in the spine are `[source-key]` tokens; `render` maps them to the role's numbered/`[S-NN]`/`[S#]` form. The committed `output/` Section 4 is your diff target; the role's current §4 prose (same `[key]` tokens) is your transcription source.
- cio is the regression gate: it already has `crosswalks.yaml`; every default added in Phase A must equal cio's current hard-coded value so `render cio` stays byte-identical.

## File Structure

**Modified (Phase A — generalization):**
- `tools/competency_tools/models.py` — `CrosswalkCell.tag`; `CrosswalkTable.full_coverage`, `.postamble`; `load_crosswalks` wiring.
- `tools/competency_tools/config.py` — `RoleConfig.crosswalks` + loader.
- `tools/competency_tools/render.py` — config-driven `render_crosswalks`/`_crosswalk_row`/`_crosswalk_tag`; `render_role` passes the config.
- `tools/competency_tools/cli.py` — `_validate_crosswalks`: title/postamble citations, literal-tag basis-label check, `full_coverage`.
- `tools/tests/test_crosswalks.py`, `tools/tests/test_oracle_diff.py` — new unit tests + 5-role oracle.

**Created (Phase B — data, one per role):**
- `coo-framework/spine/crosswalks.yaml`, `cpo-framework/spine/crosswalks.yaml`, `cto-framework/spine/crosswalks.yaml`, `ciso-framework/spine/crosswalks.yaml`.

**Modified (Phase B — data):**
- `{coo,cpo,cto,ciso}-framework/role.yaml` — `parts` token swap; `crosswalks:` block (cpo/cto/ciso); `piece_blanks: 1` on cto/ciso part1.
- Delete `coo-framework/prose/section4-crosswalks.md`, `cpo-framework/prose/section4-crosswalks.md`.
- Rename + truncate `cto-framework/prose/sections1-4.md` → `sections1-3.md`, `ciso-framework/prose/sections1-4.md` → `sections1-3.md`.

**Modified (Phase C — staleness):** `CLAUDE.md`, `tools/README.md`, the four `_RUN-SUMMARY.md`/orchestrator notes.

---

# Phase A — Generalization (code, TDD)

### Task A1: Model fields — `tag`, `full_coverage`, `postamble`

**Files:**
- Modify: `tools/competency_tools/models.py` (CrosswalkCell ~163-174, CrosswalkTable ~177-185, load_crosswalks ~196-217)
- Test: `tools/tests/test_crosswalks.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_crosswalks.py`:

```python
def test_load_crosswalks_new_fields(tmp_path):
    """Cell `tag`, table `full_coverage`/`postamble` load with correct defaults."""
    import textwrap
    from competency_tools.models import load_crosswalks
    spine = tmp_path / "spine"; spine.mkdir()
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest tools/tests/test_crosswalks.py::test_load_crosswalks_new_fields -v`
Expected: FAIL — `TypeError: __init__() got an unexpected keyword argument 'full_coverage'` (or `tag`).

- [ ] **Step 3: Add the fields**

In `models.py`, in `CrosswalkCell`, after `source_key: str = ""`:

```python
    tag: str = ""           # literal author-written tag (coo/cpo); overrides the generated builder
```

In `CrosswalkTable`, change the body to:

```python
@dataclass
class CrosswalkTable:
    id: str
    title: str
    target_header: str
    preamble: str
    load_bearing: str
    cells: list[CrosswalkCell]
    note_column: bool = True
    full_coverage: bool = True   # False -> table maps a subset (cpo Table C); validate skips the all-14 check
    postamble: str = ""          # chrome between the table and load_bearing (cpo notes)
```

In `load_crosswalks`, change the `CrosswalkTable(...)` construction to pass the two new table fields (cells already flow `tag` through the `**kwargs` filter):

```python
        CrosswalkTable(
            id=t["id"],
            title=t["title"],
            target_header=t["target_header"],
            preamble=t["preamble"],
            load_bearing=t["load_bearing"],
            note_column=t.get("note_column", True),
            full_coverage=t.get("full_coverage", True),
            postamble=t.get("postamble", ""),
            cells=[CrosswalkCell(**{k: v for k, v in c.items() if v is not None}) for c in t["cells"]],
        )
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest tools/tests/test_crosswalks.py::test_load_crosswalks_new_fields -v`
Expected: PASS.

- [ ] **Step 5: Run the full crosswalk suite (no regressions)**

Run: `python3 -m pytest tools/tests/test_crosswalks.py -v`
Expected: PASS (all existing tests still green — new fields are optional with cio-compatible defaults).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/models.py tools/tests/test_crosswalks.py
git commit -m "Crosswalk model: add cell tag, table full_coverage/postamble"
```

---

### Task A2: `role.yaml` `crosswalks:` config block

**Files:**
- Modify: `tools/competency_tools/config.py` (RoleConfig ~23-55, load_role ~80-102)
- Test: `tools/tests/test_render_role.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_render_role.py`:

```python
def test_load_role_reads_crosswalks_block(tmp_path):
    """The optional crosswalks: format block loads as a dict; absent -> {}."""
    import yaml
    from competency_tools.config import load_role
    base = {
        "id": "r", "title": "R", "version": "v1", "date": "2026-05-29",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 0, "forbidden_dashes": ["—"],
        "parts": [{"file": "p.md", "banner_id": "bn", "prose": ["a"], "normalize": []}],
        "banners": {"bn": "# R"},
    }
    rd = tmp_path / "r-framework"; rd.mkdir()
    (rd / "role.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
    assert load_role(rd / "role.yaml").crosswalks == {}

    base["crosswalks"] = {"section_heading": "## 4) Crosswalk Tables", "competency_cell": "{id}"}
    (rd / "role.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
    assert load_role(rd / "role.yaml").crosswalks["competency_cell"] == "{id}"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest tools/tests/test_render_role.py::test_load_role_reads_crosswalks_block -v`
Expected: FAIL — `AttributeError: 'RoleConfig' object has no attribute 'crosswalks'`.

- [ ] **Step 3: Add the field + loader**

In `config.py`, in `RoleConfig`, after the `references: dict = field(default_factory=dict)` line:

```python
    # Per-role Section 4 crosswalk format chrome (spec §3.2). Empty -> cio defaults
    # (section heading, ### tables, Competency/Tag headers, "{id} {name}" cells,
    # Medium->Med). Legacy override only; new roles leave this empty.
    crosswalks: dict = field(default_factory=dict)
```

In `load_role`, in the `RoleConfig(...)` call, after `references=raw.get("references", {}),`:

```python
        crosswalks=raw.get("crosswalks", {}),
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest tools/tests/test_render_role.py::test_load_role_reads_crosswalks_block -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/config.py tools/tests/test_render_role.py
git commit -m "RoleConfig: add optional crosswalks format block"
```

---

### Task A3: Config-driven `render_crosswalks`

**Files:**
- Modify: `tools/competency_tools/render.py` (`_CONF_DISPLAY` ~10, `_crosswalk_tag` ~124-133, `_crosswalk_row` ~143-151, `render_crosswalks` ~154-178, `render_role`'s `render_section4` ~198-204)
- Test: `tools/tests/test_crosswalks.py`

- [ ] **Step 1: Write the failing tests**

Add to `tools/tests/test_crosswalks.py`:

```python
def test_render_crosswalks_literal_tag_overrides_builder():
    cw = Crosswalks(intro="I", integrity_protocol="", closing="",
        tables=[CrosswalkTable(id="a", title="Table A", target_header="KF", note_column=True,
            preamble="pre", load_bearing="lb",
            cells=[CrosswalkCell(competency="C-01", target="Thought", note="n",
                       confidence="Medium", basis="public-documented",
                       tag="[Public-documented] factors [korn-ferry]; alignment [Inferred]")])])
    out = render_crosswalks(cw, {"C-01": "Alpha"})
    assert "| C-01 Alpha | Thought | n | Med | [Public-documented] factors [korn-ferry]; alignment [Inferred] |" in out
    # empty integrity_protocol/closing are skipped, not rendered as blank blocks
    assert "## Section 4. Crosswalk Tables\n\nI\n\n### Table A\n\n" in out
    assert out.rstrip().endswith("lb")  # load_bearing is the last block (closing was empty -> skipped)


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
    assert "\n\npost\n\nlb" in out                                     # postamble between table and load_bearing
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `python3 -m pytest tools/tests/test_crosswalks.py::test_render_crosswalks_literal_tag_overrides_builder tools/tests/test_crosswalks.py::test_render_crosswalks_config_knobs -v`
Expected: FAIL — `render_crosswalks() takes 2 positional arguments but 3 were given` / literal tag not honored / postamble absent.

- [ ] **Step 3: Generalize the renderer**

In `render.py`, replace the `_CONF_DISPLAY` constant with a default-config dict (the old name is no longer referenced after this task):

```python
# cio's crosswalk format, used as the per-role default so cio renders byte-identical
# and a new role that sets no `crosswalks:` block inherits the canonical shape.
_DEFAULT_CROSSWALKS = {
    "section_heading": "## Section 4. Crosswalk Tables",
    "table_heading_prefix": "###",
    "competency_header": "Competency",
    "tag_header": "Tag",
    "competency_cell": "{id} {name}",
    # Medium abbreviates to Med in the rendered Confidence column; the spine stores the enum.
    "confidence_display": {"High": "High", "Medium": "Med", "Low": "Low"},
}
```

Replace `_crosswalk_tag` so a literal `tag` wins:

```python
def _crosswalk_tag(cell: CrosswalkCell) -> str:
    if cell.tag:                       # literal author-written tag (coo/cpo) wins
        return cell.tag
    if not cell.mapped:
        return "no public basis"
    label = "Public-documented" if cell.basis == "public-documented" else "Inferred"
    parts = [f"[{label}]"]
    if cell.source_key:
        parts.append(f"[{cell.source_key}]")  # -> [n] after apply_citations
    if cell.basis_note:
        parts.append(cell.basis_note)
    return " ".join(parts)
```

Replace `_crosswalk_row` to take the competency-name map + config:

```python
def _crosswalk_row(cell: CrosswalkCell, comp_names: dict[str, str], note_column: bool, cfg: dict) -> str:
    competency = cfg["competency_cell"].format(id=cell.competency, name=comp_names.get(cell.competency, ""))
    target = cell.target if cell.mapped else "no public basis"
    confidence = cfg["confidence_display"].get(cell.confidence, cell.confidence) if cell.mapped else "n/a"
    tag = _crosswalk_tag(cell)
    cols = [competency, target, cell.note, confidence, tag] if note_column else [
        competency, target, confidence, tag
    ]
    return "| " + " | ".join(_cell(c) for c in cols) + " |"
```

Replace `render_crosswalks` (config-driven; skips empty chrome; emits postamble):

```python
def render_crosswalks(cw: Crosswalks, comp_names: dict[str, str], cfg: dict | None = None) -> str:
    """Render Section 4 from the structured crosswalk spine (keys, not numbers).

    Competency labels are looked up from the competency spine so they cannot drift.
    `cfg` is the role's `crosswalks:` block; absent -> cio defaults. Empty chrome blocks
    are dropped so they add no blank lines; the literal `tag` (coo/cpo) overrides the
    generated builder. Citation keys are mapped to numbers by the caller (apply_citations).
    """
    cfg = {**_DEFAULT_CROSSWALKS, **{k: v for k, v in (cfg or {}).items() if v is not None}}
    blocks: list[str] = [cfg["section_heading"], cw.intro, cw.integrity_protocol]
    for table in cw.tables:
        if table.note_column:
            header = f"| {cfg['competency_header']} | {table.target_header} | Note | Confidence | {cfg['tag_header']} |"
            sep = "|---|---|---|---|---|"
        else:
            header = f"| {cfg['competency_header']} | {table.target_header} | Confidence | {cfg['tag_header']} |"
            sep = "|---|---|---|---|"
        rows = [_crosswalk_row(c, comp_names, table.note_column, cfg) for c in table.cells]
        table_md = "\n".join([header, sep, *rows])
        blocks += [f"{cfg['table_heading_prefix']} {table.title}", table.preamble, table_md,
                   table.postamble, table.load_bearing]
    blocks.append(cw.closing)
    # Drop empty chrome (integrity_protocol/closing/postamble a role omits) so the join
    # never emits a stray blank block; table rows and headings are always non-empty.
    return "\n\n".join(b.strip() for b in blocks if b and b.strip())
```

In `render_role`, update the `render_section4` closure to pass the role's config:

```python
    def render_section4() -> str:
        cw = load_crosswalks(rc.spine_path("crosswalks.yaml"))
        names = {c.id: c.name for c in load_competencies(rc.spine_path("competencies.yaml")).competencies}
        try:
            return apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map, rc.citation_style)
        except ValueError as e:  # hardened apply_citations (issue #10); add source context
            raise ValueError(f"crosswalks.yaml: {e}") from e
```

- [ ] **Step 4: Run the new + existing crosswalk tests**

Run: `python3 -m pytest tools/tests/test_crosswalks.py -v`
Expected: PASS — the two new tests AND the existing `test_render_crosswalks_tag_and_no_public_basis` / `_note_less_table_` / `_escapes_table_breaking_chars` (cio defaults reproduce prior behavior, incl. `Med`).

- [ ] **Step 5: Confirm cio still renders byte-identical (regression gate)**

Run: `python3 -m pytest tools/tests/test_render_role.py tools/tests/test_oracle_diff.py -v`
Expected: PASS. Then:
Run (from `tools/`): `python3 -m competency_tools.cli render cio && git -C .. diff --stat -- cio-framework/output/`
Expected: no output (empty diff).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/render.py tools/tests/test_crosswalks.py
git commit -m "render_crosswalks: config-driven format + literal tag + postamble/skip-empty"
```

---

### Task A4: Validator — title/postamble citations, literal-tag basis, full_coverage

**Files:**
- Modify: `tools/competency_tools/cli.py` (`_validate_crosswalks` ~42-112)
- Test: `tools/tests/test_crosswalks.py`

- [ ] **Step 1: Write the failing tests**

Add to `tools/tests/test_crosswalks.py`:

```python
def test_validate_crosswalks_checks_title_and_postamble_citations(tmp_path):
    """Codex finding: cited table titles render into §4, so a stale title key must fail
    validate (cio omitted this; coo/cto put citations in titles). Same for postamble."""
    import textwrap
    spine = tmp_path / "spine"; spine.mkdir()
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
    spine = tmp_path / "spine"; spine.mkdir()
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
    assert any("literal tag must contain its basis label [Inferred]" in p for p in problems)


def test_validate_crosswalks_full_coverage_false_allows_subset(tmp_path):
    """A partial table (cpo Table C) is clean when full_coverage is false; a duplicate
    still fails, and a full_coverage table still requires all competencies."""
    import textwrap
    spine = tmp_path / "spine"; spine.mkdir()
    (spine / "crosswalks.yaml").write_text(textwrap.dedent("""
        intro: "i"
        integrity_protocol: "p"
        closing: "c"
        tables:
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
    """), encoding="utf-8")
    problems = _validate_crosswalks(tmp_path, ["C-01", "C-02"], {"real"})
    assert problems == []   # C-01 missing is allowed for a non-full-coverage table
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `python3 -m pytest tools/tests/test_crosswalks.py -k "title_and_postamble or literal_tag_must or full_coverage_false" -v`
Expected: FAIL — title/postamble not checked; no basis-label check; missing-competency reported for the partial table.

- [ ] **Step 3: Extend the validator**

In `cli.py` `_validate_crosswalks`, in the `for table in cw.tables:` loop, add the title + postamble citation checks alongside the existing preamble/load_bearing ones:

```python
    for table in cw.tables:
        check_cites(table.title, f"crosswalks {table.id}/title")
        check_cites(table.preamble, f"crosswalks {table.id}/preamble")
        check_cites(table.postamble, f"crosswalks {table.id}/postamble")
        check_cites(table.load_bearing, f"crosswalks {table.id}/load_bearing")
        seen: list[str] = []
```

In the per-cell loop, extend the rendered-field citation tuple to include `cell.tag`, and add the literal-tag basis-label check. Replace the existing trailing block of the cell loop:

```python
            # target, note, basis_note AND a literal tag all render into the Section 4 row,
            # so any inline citation in them must resolve (render fails fast on a bad key).
            for field_text in (cell.target, cell.note, cell.basis_note, cell.tag):
                check_cites(field_text, loc)
            # A literal tag (coo/cpo) replaces the generated label, so it must still assert
            # the same basis the enum claims — else tag and basis could silently disagree.
            if cell.tag and cell.mapped:
                label = "[Public-documented]" if cell.basis == "public-documented" else "[Inferred]"
                if label not in cell.tag:
                    problems.append(f"{loc}: literal tag must contain its basis label {label}")
```

Wrap the missing-competency check in the `full_coverage` flag (leave the duplicate check unconditional):

```python
        if table.full_coverage:
            missing = [c for c in comp_ids if c not in seen]
            if missing:
                problems.append(f"crosswalks {table.id}: missing competencies {missing}")
        dupes = sorted({c for c in seen if seen.count(c) > 1})
        if dupes:
            problems.append(f"crosswalks {table.id}: duplicate competencies {dupes}")
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `python3 -m pytest tools/tests/test_crosswalks.py -v`
Expected: PASS (new tests + the existing `test_validate_crosswalks_*`, including `_real_cio_is_clean`).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/cli.py tools/tests/test_crosswalks.py
git commit -m "validate crosswalks: title/postamble cites, literal-tag basis, full_coverage"
```

---

### Task A5: Five-role oracle + parametrized §4 check

**Files:**
- Modify: `tools/tests/test_oracle_diff.py`, `tools/tests/test_crosswalks.py`

- [ ] **Step 1: Replace `test_oracle_diff.py` with a 5-role parametrization**

Overwrite `tools/tests/test_oracle_diff.py`:

```python
import subprocess
from pathlib import Path

import pytest

from competency_tools.render import render_role

ROOT = Path(__file__).resolve().parents[2]

# The oracle checks only the three rendered part files per role — not _RUN-SUMMARY.md,
# which is hand-maintained and may be updated within the same branch.
ROLE_PART_FILES = {
    role: [f"{role}-framework/output/{role}-framework-part{n}-{suffix}.md"
           for n, suffix in [(1, "framework-and-crosswalks"),
                             (2, "assessment-and-metrics"),
                             (3, "plans-toolkits-references")]]
    for role in ("cio", "coo", "cto", "cpo", "ciso")
}


@pytest.mark.parametrize("role", list(ROLE_PART_FILES))
def test_rendered_output_matches_committed_head(role):
    render_role(ROOT / f"{role}-framework" / "role.yaml")
    r = subprocess.run(
        ["git", "diff", "--exit-code", "--"] + ROLE_PART_FILES[role],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode == 0, f"{role} output diff not empty:\n{r.stdout}"
```

- [ ] **Step 2: Parametrize the focused §4 oracle in `test_crosswalks.py`**

Replace `test_rendered_crosswalks_match_committed_section4` (and the `CIO`/`PART1` module constants it used) with:

```python
import pytest
from competency_tools.config import load_role

ROOT = Path(__file__).resolve().parents[2]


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
```

- [ ] **Step 3: Run the oracle suite**

Run: `python3 -m pytest tools/tests/test_oracle_diff.py tools/tests/test_crosswalks.py -v`
Expected: PASS. `test_oracle_diff` renders all five roles — coo/cto/cpo/ciso still render §4 from prose at this point, so their diffs are empty. The focused §4 test runs cio and skips the other four (no `crosswalks.yaml` yet).

- [ ] **Step 4: Commit**

```bash
git add tools/tests/test_oracle_diff.py tools/tests/test_crosswalks.py
git commit -m "tests: 5-role output oracle + parametrized Section 4 oracle"
```

---

# Phase B — Per-role data migration

**Procedure (applies to every Phase B task):** author `crosswalks.yaml` so that `render <role>` produces a byte-identical `output/`. The role's current §4 prose is the transcription source (same `[source-key]` tokens); the committed `output/` §4 is the diff target. Each prose table row `| C-XX <name> | <target> | … | <Conf> | <tag-text> |` becomes one `cells:` entry. **Drop the competency name from the cell** — it is looked up from the spine (`competency_cell`); keep only `competency: C-XX`. Map the `<tag-text>` column:
- bare `[Public-documented]`/`[Inferred]` → `basis: public-documented`/`inferred`, no `tag:` (generated). **cto, ciso.**
- anything else (compound, colon-rationale) → set `basis:` to the leading label and put the whole cell verbatim in `tag:`. **coo, cpo.**
Chrome (`intro`, `integrity_protocol`, `closing`, per-table `preamble`/`postamble`/`load_bearing`, `title`) is copied verbatim from the prose, keeping `[source-key]` tokens. The empty-diff at the end is the completeness proof — you do not need to pre-compute citation numbers.

---

### Task B1: coo — literal compound tags, archetype Table C

**Files:**
- Create: `coo-framework/spine/crosswalks.yaml`
- Modify: `coo-framework/role.yaml` (parts), delete `coo-framework/prose/section4-crosswalks.md`
- Source: `coo-framework/prose/section4-crosswalks.md`; target: `coo-framework/output/coo-framework-part1-framework-and-crosswalks.md`

coo uses **all cio defaults** (`## Section 4. Crosswalk Tables`, `###`, Competency/Tag, `{id} {name}`, `Med`), so it needs **no `crosswalks:` block** — only literal tags in cells and the parts swap. `note_column: true` on all four tables. No `closing`.

- [ ] **Step 1: Author `coo-framework/spine/crosswalks.yaml`**

Top-level chrome from the prose (lines 3, 5 are the two pre-table paragraphs → `intro` and `integrity_protocol`):

```yaml
intro: |
  These tables map the 14 COO competencies (C-01..C-14) to four external reference systems. They exist to let you reconcile this framework with instruments your Board, search partners, and operating standards already use. Integrity governs this section: we map only to publicly documented structure, paraphrase public summaries within fair use, reproduce no proprietary definitions, and prefer a stated "no public basis" over an invented cell. Every mapped cell carries a one-line alignment note, a Confidence rating (High/Med/Low), and either [Public-documented] with the source number or [Inferred] with a rationale.
integrity_protocol: |
  An integrity note specific to Korn Ferry: the four factors (Thought, Results, People, Self) and the 4-factor / 12-cluster / 38-competency plus career stallers-and-stoppers (derailers) architecture are publicly documented [korn-ferry], but the twelve cluster names and the 38-competency definitions sit behind the gated technical manual and certification. Table A therefore maps to the public factor level only; finer cluster-level fit is marked [Inferred], and we do not name clusters we cannot source.
closing: ""
tables:
  - id: korn-ferry
    title: "Table A. COO competencies to Korn Ferry Leadership Architect public structure [korn-ferry]"
    target_header: "KF factor (public)"
    note_column: true
    preamble: |
      Korn Ferry publishes no COO-competency-to-factor mapping, so the factor names are public [korn-ferry] but the alignment in every cell below is our own reasoned judgment. Each cell therefore tags the public structure and marks the alignment [Inferred]; Confidence tracks how cleanly the competency sits in the factor(s), not how public the factor name is.
    load_bearing: |
      Load-bearing citations: [korn-ferry].
    cells:
      - competency: C-01
        target: "Thought, Results"
        note: "Strategic framing translated into delivered outcomes straddles two factors."
        confidence: Low
        basis: public-documented
        tag: "[Public-documented] factors [korn-ferry]; alignment [Inferred]"
      # … C-02 … C-14 transcribed the same way from prose lines 14-26 …
```

Transcription notes for the worked cell above (prose line 13): `KF factor (public)` column → `target`; `Alignment note` → `note`; `Confidence` (`Low`) → `confidence`; the tag text → verbatim `tag:`, with `basis: public-documented` (its leading label). Repeat for C-02..C-14 (lines 14-26). Do the same for **Table B** (prose 30-49), **Table C** (prose 51-72), **Table D** (prose 74-95). Table C is the **archetype→target crosswalk** (target_header `Archetype(s) most served`, note `How it re-weights`) and rides this schema unchanged. Table D's tags are bare `[Public-documented]` → generated (no `tag:`); its targets carry inline `[key]` citations (kept verbatim).

For each table, copy `### Table X. …` heading text (minus the `### `) into `title`, the pre-table paragraph(s) into `preamble`, and the `Load-bearing citations: …` line into `load_bearing`.

- [ ] **Step 2: Swap the parts token**

In `coo-framework/role.yaml`, in part 1's `prose:` list, change `section4-crosswalks` to `"§4:crosswalks"`:

```yaml
    prose: [sections1-2, section3-domainsAB, section3-domainsCD, "§4:crosswalks"]
```

- [ ] **Step 3: Delete the prose file**

```bash
git rm coo-framework/prose/section4-crosswalks.md
```

- [ ] **Step 4: Render and prove an empty diff**

Run (from `tools/`):
```bash
python3 -m competency_tools.cli render coo
git -C .. diff --exit-code -- coo-framework/output/ && echo "OUTPUT BYTE-IDENTICAL"
```
Expected: `OUTPUT BYTE-IDENTICAL`. If the diff is non-empty, the printed lines point at the exact cell/chrome that differs — fix that cell (not the renderer) and re-render. Common culprits: a missing trailing period in `note`, a `Med`/`Medium` mismatch (coo uses `Med` — the default), or a literal `tag:` that dropped a `[key]`.

- [ ] **Step 5: Audit + validate**

Run (from `tools/`):
```bash
python3 -m competency_tools.cli audit coo
python3 -m competency_tools.cli validate coo
```
Expected: both PASS. `validate` now reports `… , 4 crosswalk tables`.

- [ ] **Step 6: Run the oracle tests**

Run: `python3 -m pytest tools/tests/test_oracle_diff.py -k coo tools/tests/test_crosswalks.py -k section4 -v`
Expected: PASS (coo oracle + coo no longer skipped in the §4 test).

- [ ] **Step 7: Commit**

```bash
git add coo-framework/spine/crosswalks.yaml coo-framework/role.yaml
git commit -m "coo: structure Section 4 crosswalks (spine/crosswalks.yaml)"
```

---

### Task B2: cpo — colon-rationale tags, partial Table C, postambles

**Files:**
- Create: `cpo-framework/spine/crosswalks.yaml`
- Modify: `cpo-framework/role.yaml` (parts + `crosswalks:` block), delete `cpo-framework/prose/section4-crosswalks.md`
- Source: `cpo-framework/prose/section4-crosswalks.md`; target: `cpo-framework/output/cpo-framework-part1-framework-and-crosswalks.md`

cpo overrides: `section_heading: "## 4) Crosswalk Tables"`, `confidence_display` identity (keeps `Medium`). `note_column: false` on all tables. Only an `intro` (no `integrity_protocol`). No `closing`. **Table C is partial** (`full_coverage: false`).

- [ ] **Step 1: Add the `crosswalks:` block to `cpo-framework/role.yaml`**

After the `references:`/`contract_views:` blocks (anywhere top-level), add:

```yaml
crosswalks:
  section_heading: "## 4) Crosswalk Tables"
  confidence_display: { High: High, Medium: Medium, Low: Low }
```

- [ ] **Step 2: Swap the parts token**

In part 1's `prose:` list, change `section4-crosswalks` to `"§4:crosswalks"`:

```yaml
    prose: [sections1-2, section3-domainsAB, section3-domainsCD, "§4:crosswalks"]
```

- [ ] **Step 3: Author `cpo-framework/spine/crosswalks.yaml`**

`intro` from prose line 3; `integrity_protocol: ""` and `closing: ""`. Tables A/B/D are `full_coverage: true` (all 14); **Table C `full_coverage: false`** (maps C-08..C-12) with the skipped/weakness notes as `postamble`. Worked Table C (prose 55-71):

```yaml
  - id: gartner
    title: "Table C: Competencies to Gartner product-management / product-leadership constructs"
    target_header: "Gartner public topic area (paraphrased)"
    note_column: false
    full_coverage: false
    preamble: |
      Gartner's public product-management material is thin and largely gated behind client access [gartner]. Per the Crosswalk Integrity Protocol, rows are mapped only where a public Gartner topic area or construct is genuinely inferable, and the remaining competencies are skipped rather than matched to invented names or codes.
    postamble: |
      **Skipped competencies (no publicly verifiable Gartner construct):** C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-13, C-14. Public Gartner structure for product vision, customer insight, pricing, portfolio, discovery, design craft, AI product strategy, stakeholder communication, and product governance is not verifiable without client access, so these are deliberately not mapped rather than guessed.

      **Weakness note.** Gartner's publicly codified product-leadership structure is thin and gated. The rows above rest on Gartner's public topic taxonomy, not on a published competency model; treat them as orientation only.
    load_bearing: |
      Most load-bearing source: [gartner].
    cells:
      - competency: C-08
        target: "Product-management discipline and roadmapping topic area"
        confidence: Medium
        basis: inferred
        tag: "[Inferred]: roadmapping and prioritization are public Gartner product-management topics; no codified competency model is publicly verifiable."
      # … C-09, C-10, C-11, C-12 (prose 62-65) …
```

Tag mapping for cpo: a bare `[Public-documented]` → `basis: public-documented`, no `tag:`; a `[Inferred]: …`/`[Public-documented]: …` colon-rationale → `basis:` set to the leading label + the whole string in `tag:`. Table A (prose 5-28) has a `postamble` (the "Career derailers…" paragraph, prose 26) and `load_bearing: "Most load-bearing source: [korn-ferry]."`. Table B (prose 30-53) has a `**Weakness note.**` `postamble`. Table D (prose 73-94) targets carry inline `[key]` citations; tags are mostly bare `[Public-documented]` (generated) with a few colon-rationales (literal). Transcribe A/B/D as `full_coverage: true`.

- [ ] **Step 4: Delete the prose file**

```bash
git rm cpo-framework/prose/section4-crosswalks.md
```

- [ ] **Step 5: Render and prove an empty diff**

Run (from `tools/`):
```bash
python3 -m competency_tools.cli render cpo
git -C .. diff --exit-code -- cpo-framework/output/ && echo "OUTPUT BYTE-IDENTICAL"
```
Expected: `OUTPUT BYTE-IDENTICAL`. Watch for: `Medium` not abbreviating (the identity `confidence_display` must be set), the `## 4)` heading, and the Table C `postamble` blank-line spacing (two paragraphs separated by one blank line inside the `|` block).

- [ ] **Step 6: Audit + validate**

```bash
python3 -m competency_tools.cli audit cpo
python3 -m competency_tools.cli validate cpo
```
Expected: both PASS.

- [ ] **Step 7: Run the oracle tests + commit**

```bash
python3 -m pytest tools/tests/test_oracle_diff.py -k cpo tools/tests/test_crosswalks.py -k section4 -q
git add cpo-framework/spine/crosswalks.yaml cpo-framework/role.yaml
git commit -m "cpo: structure Section 4 crosswalks (partial Table C, postambles)"
```

---

### Task B3: cto — generated tags, `#`/`##` headings, inline extraction + rename

**Files:**
- Create: `cto-framework/spine/crosswalks.yaml`
- Rename: `cto-framework/prose/sections1-4.md` → `cto-framework/prose/sections1-3.md` (truncated at the `---`)
- Modify: `cto-framework/role.yaml` (part 1 prose + `piece_blanks: 1` + `crosswalks:` block)
- Source: `cto-framework/prose/sections1-4.md` §4 (lines 432-526); target: `cto-framework/output/cto-framework-part1-framework-and-crosswalks.md`

cto overrides: `section_heading: "# 4) Crosswalk Tables"`, `table_heading_prefix: "##"`, `confidence_display` identity. `note_column: false`. Tags are bare labels → **generated** (no `tag:`); citations live in the `target` column. No `closing`.

- [ ] **Step 1: Add the `crosswalks:` block + fix part 1 wiring in `cto-framework/role.yaml`**

Add top-level:

```yaml
crosswalks:
  section_heading: "# 4) Crosswalk Tables"
  table_heading_prefix: "##"
  confidence_display: { High: High, Medium: Medium, Low: Low }
```

Change part 1 from a single `[sections1-4]` piece to two pieces **and set `piece_blanks: 1`** (required: two pieces now join, and the `---`/§4 boundary is a single blank line):

```yaml
  - file: cto-framework-part1-framework-and-crosswalks.md
    banner_id: part1
    prose: [sections1-3, "§4:crosswalks"]
    normalize: []
    piece_blanks: 1
```

- [ ] **Step 2: Extract §4 and rename the prose file**

Move the file, then delete §4 (lines 432-526) from it, leaving §1-3 ending with the `---` rule that separated §3 from §4 (currently line 430):

```bash
git mv cto-framework/prose/sections1-4.md cto-framework/prose/sections1-3.md
```

Then open `cto-framework/prose/sections1-3.md` and delete from the line `# 4) Crosswalk Tables` to end of file, **and** the single blank line that preceded it, so the file's last non-empty line is the `---` rule. (Before: `…[mckinsey-cto].` / blank / `---` / blank / `# 4) …`. After: `…[mckinsey-cto].` / blank / `---`.) `render` re-rstrips, and `piece_blanks: 1` re-inserts the one blank line before the rendered §4 heading.

- [ ] **Step 3: Author `cto-framework/spine/crosswalks.yaml`**

`intro` from prose line 434; `integrity_protocol: ""`, `closing: ""`. Four tables, all `full_coverage: true`, `note_column: false`, generated tags. Worked Table A (prose 436-457):

```yaml
intro: |
  Each table maps the 14 competencies (C-01..C-14) to an external framework. Per the Crosswalk Integrity Protocol, mappings cite only publicly documented structure, paraphrase within fair use, reproduce no proprietary definitions or rubrics, and carry a confidence rating plus `[Public-documented]` or `[Inferred]`. Where structure is not publicly verifiable, the row says so and skips.
integrity_protocol: ""
closing: ""
tables:
  - id: korn-ferry
    title: "Table A: Competency -> Korn Ferry Leadership Architect public structure [korn-ferry-leadership-architect]"
    target_header: "Korn Ferry public factor alignment"
    note_column: false
    preamble: |
      Korn Ferry Leadership Architect publicly describes 38 competencies organized into 12 clusters and 4 factors (Thought, Results, People, Self), plus career stallers and stoppers [korn-ferry-leadership-architect]. The 38 competency definitions and the cluster content are proprietary and gated, so mappings below align to the **public four-factor structure only** and reproduce no proprietary competency or cluster names. Alignment to a factor is reasoned, not stated in a public document, so rows are tagged [Inferred]; the factor structure itself is [Public-documented].
    load_bearing: |
      Most load-bearing S-IDs: [korn-ferry-leadership-architect].
    cells:
      - competency: C-01
        target: "Thought factor (strategic, conceptual judgment)"
        confidence: High
        basis: inferred
      # … C-02 … C-14 (prose 440-455): target = the factor-alignment column verbatim
      #     (with any inline [key]); basis from the bare [Inferred]/[Public-documented] tag …
```

Transcribe Table B (prose 459-480), Table C (482-503), Table D (505-526) the same way. Table B/C/D targets carry inline `[key]` citations (e.g. `… [spencer-stuart-cto]`) — keep them verbatim in `target`. A `[Public-documented]` tag → `basis: public-documented`; `[Inferred]` → `basis: inferred`. Titles carry embedded `[key]` citations (e.g. Table B/C) — keep them in `title` (the validator now checks them).

- [ ] **Step 4: Render and prove an empty diff**

Run (from `tools/`):
```bash
python3 -m competency_tools.cli render cto
git -C .. diff --exit-code -- cto-framework/output/ && echo "OUTPUT BYTE-IDENTICAL"
```
Expected: `OUTPUT BYTE-IDENTICAL`. The highest-risk spot is the §3↔§4 boundary: if the diff shows an extra or missing blank line around `---`/`# 4)`, re-check that `sections1-3.md` ends at `---` (no trailing §4, no trailing blank) and that `piece_blanks: 1` is set on part 1.

- [ ] **Step 5: Audit + validate**

```bash
python3 -m competency_tools.cli audit cto
python3 -m competency_tools.cli validate cto
```
Expected: both PASS.

- [ ] **Step 6: Run oracle tests + commit**

```bash
python3 -m pytest tools/tests/test_oracle_diff.py -k cto tools/tests/test_crosswalks.py -k section4 -q
git add cto-framework/spine/crosswalks.yaml cto-framework/role.yaml cto-framework/prose/sections1-3.md
git commit -m "cto: structure Section 4 crosswalks; extract+rename sections1-4 -> sections1-3"
```

---

### Task B4: ciso — bare-ID cells, ID/Provenance headers, inline extraction + rename

**Files:**
- Create: `ciso-framework/spine/crosswalks.yaml`
- Rename: `ciso-framework/prose/sections1-4.md` → `ciso-framework/prose/sections1-3.md` (truncated at the `---`)
- Modify: `ciso-framework/role.yaml` (part 1 prose + `piece_blanks: 1` + `crosswalks:` block)
- Source: `ciso-framework/prose/sections1-4.md` §4 (lines 522-616); target: `ciso-framework/output/ciso-framework-part1-framework-and-crosswalks.md`

ciso overrides: `section_heading: "## 4) Crosswalk Tables"`, `competency_header: "ID"`, `tag_header: "Provenance"`, `competency_cell: "{id}"`, `confidence_display` identity. `note_column: false`. Generated bare tags; citations in the `target` column and titles. No `closing`.

- [ ] **Step 1: Add the `crosswalks:` block + fix part 1 wiring in `ciso-framework/role.yaml`**

Add top-level:

```yaml
crosswalks:
  section_heading: "## 4) Crosswalk Tables"
  competency_header: "ID"
  tag_header: "Provenance"
  competency_cell: "{id}"
  confidence_display: { High: High, Medium: Medium, Low: Low }
```

Change part 1 to two pieces with `piece_blanks: 1`:

```yaml
  - file: ciso-framework-part1-framework-and-crosswalks.md
    banner_id: part1
    prose: [sections1-3, "§4:crosswalks"]
    normalize: []
    piece_blanks: 1
```

- [ ] **Step 2: Extract §4 and rename the prose file**

```bash
git mv ciso-framework/prose/sections1-4.md ciso-framework/prose/sections1-3.md
```

Then delete from `## 4) Crosswalk Tables` (line 522) to EOF in `ciso-framework/prose/sections1-3.md`, plus the single blank line before it, leaving the file ending at the `---` rule (currently line 520).

- [ ] **Step 3: Author `ciso-framework/spine/crosswalks.yaml`**

`intro` from the `**Crosswalk Integrity Protocol applied.**` paragraph (prose 524); `integrity_protocol: ""`, `closing: ""`. Four tables, `full_coverage: true`, `note_column: false`, generated bare tags, `{id}`-only cells. Worked Table A (prose 526-547):

```yaml
intro: |
  **Crosswalk Integrity Protocol applied.** Each row is tagged with **Confidence** (High/Medium/Low) and a **Provenance** tag, either **[Public-documented]** (the cited source itself states the link or the construct is the same named concept) or **[Inferred]** (a thematic mapping made by this framework). These are orthogonal: an obvious mapping can be High confidence yet still [Inferred] because the source publishes no CISO-competency crosswalk. Where a framework does not publicly cover a competency, the row is marked Low or "gap" rather than forced.
integrity_protocol: ""
closing: ""
tables:
  - id: korn-ferry
    title: "Table A: Competency to Korn Ferry Leadership Architect (public structure) [korn-ferry]"
    target_header: "Korn Ferry Factor"
    note_column: false
    preamble: |
      Mapped at the Factor level (Thought, Results, People, Self). The 38 proprietary competency definitions are not reproduced. ([korn-ferry] is the sole public source for this crosswalk.) **Blanket rationale:** Korn Ferry publishes the 4-Factor public structure but no public CISO-competency mapping; rows below are inferred by thematic correspondence and are High confidence where the factor fit is unambiguous.
    load_bearing: |
      **Load-bearing citations:** [korn-ferry] Korn Ferry Leadership Architect public structure (4 Factors, 12 Clusters, 38 Competencies), 2026 access (sole public source for this crosswalk).
    cells:
      - competency: C-01
        target: "Thought (strategic)"
        confidence: High
        basis: inferred
      # … C-02 … C-14 (prose 531-544): target = the construct column verbatim; basis from the bare tag …
```

Transcribe Table B (prose 549-570), Table C (572-593), Table D (595-616). ciso `target` cells and titles carry inline `[key]` citations (e.g. Table D's `COBIT EDM/APO [cobit]`; the C-09 `gap (… [nist-nice]-[cis-controls] …)` row) — keep verbatim. All tags are bare → generated from `basis`.

- [ ] **Step 4: Render and prove an empty diff**

Run (from `tools/`):
```bash
python3 -m competency_tools.cli render ciso
git -C .. diff --exit-code -- ciso-framework/output/ && echo "OUTPUT BYTE-IDENTICAL"
```
Expected: `OUTPUT BYTE-IDENTICAL`. Watch the `| ID | … | Provenance |` header, the bare-`C-01` first column (no name), and the §3↔§4 `---` boundary (as in cto).

- [ ] **Step 5: Audit + validate**

```bash
python3 -m competency_tools.cli audit ciso
python3 -m competency_tools.cli validate ciso
```
Expected: both PASS.

- [ ] **Step 6: Run oracle tests + commit**

```bash
python3 -m pytest tools/tests/test_oracle_diff.py -k ciso tools/tests/test_crosswalks.py -k section4 -q
git add ciso-framework/spine/crosswalks.yaml ciso-framework/role.yaml ciso-framework/prose/sections1-3.md
git commit -m "ciso: structure Section 4 crosswalks; extract+rename sections1-4 -> sections1-3"
```

---

# Phase C — Staleness + final verification

### Task C1: Update docs (same-branch rule)

**Files:**
- Modify: `CLAUDE.md`, `tools/README.md`, the four `_RUN-SUMMARY.md` / `_scratch/_orchestrator-notes.md`

- [ ] **Step 1: `CLAUDE.md`** — in the per-role descriptions, change the "Section 4 crosswalks as prose" statements for coo/cpo/cto/ciso to "Section 4 renders from `spine/crosswalks.yaml` via `§4:crosswalks`" (mirroring cio). Remove cto's "standalone `section4-crosswalks.md` is a deferred cleanup" note; note cto/ciso §4 now lives in `crosswalks.yaml` with §1-3 in the renamed `sections1-3.md`. Add a sentence that all five roles now structure §4, and that the `crosswalks:` `role.yaml` block is a legacy override (new roles inherit cio defaults).

- [ ] **Step 2: `tools/README.md`** — document the `crosswalks:` `role.yaml` block (the six knobs + defaults), the cell `tag` / table `full_coverage` / `postamble` additions, and the canonical-default / legacy-override intent.

- [ ] **Step 3: Filename references** — grep and update any mention of cto/ciso `sections1-4.md`:

Run: `grep -rn "sections1-4" cto-framework ciso-framework --include=*.md`
Update each hit (e.g. in `_RUN-SUMMARY.md` / `_scratch/_orchestrator-notes.md`) to `sections1-3.md`. (Do **not** touch `tools/` test code — it references files by role, not by this name.)

- [ ] **Step 4: Commit**

```bash
git add CLAUDE.md tools/README.md cto-framework ciso-framework coo-framework cpo-framework
git commit -m "Docs: five roles structure Section 4; crosswalks config; sections1-3 rename"
```

---

### Task C2: Full-suite verification

- [ ] **Step 1: Whole test suite**

Run: `python3 -m pytest tools/tests/ -v`
Expected: PASS — including the 5-role `test_oracle_diff` and the parametrized §4 oracle (all five roles now run, none skipped).

- [ ] **Step 2: Render + audit + validate every role, confirm clean tree**

Run (from `tools/`):
```bash
for r in cio coo cto cpo ciso; do
  python3 -m competency_tools.cli render $r
  python3 -m competency_tools.cli audit $r
  python3 -m competency_tools.cli validate $r
done
git -C .. status --porcelain
```
Expected: every `audit`/`validate` prints PASS; `git status --porcelain` shows **no** modified `output/` files (all five render byte-identical — cio is the regression gate, the four are the migration gate).

- [ ] **Step 3: Confirm cio is byte-untouched end-to-end**

Run: `git diff --stat main -- cio-framework/`
Expected: empty (this branch must not change cio at all — its `output/`, `spine/`, or `role.yaml`).

- [ ] **Step 4: Final commit (if any docs/cleanup pending)** — only if Step 2 surfaced an uncommitted change; otherwise the branch is complete.

---

## Self-Review notes (for the implementer)

- **Spec coverage:** Phase A covers spec §2–§5 (config split, schema, renderer, validator incl. the Codex title-citation finding); Phase B covers §6 (per-role authoring) + the §2.2 prose ops + the `sections1-3` rename (§6/§8); Phase C covers §8 staleness; §7 byte-exact gate is enforced in every B task + C2.
- **Type consistency:** `render_crosswalks(cw, comp_names, cfg=None)`, `_crosswalk_row(cell, comp_names, note_column, cfg)`, `_crosswalk_tag(cell)`, `RoleConfig.crosswalks: dict`, `CrosswalkCell.tag`, `CrosswalkTable.full_coverage/postamble` — names used consistently across A3/A4/A5 and B tasks.
- **No new role needs a `crosswalks:` block by default** — coo proves the empty-block path; cpo/cto/ciso set only the knobs that differ.
