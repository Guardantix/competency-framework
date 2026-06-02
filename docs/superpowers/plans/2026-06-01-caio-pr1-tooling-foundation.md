# caio PR1 — Tooling Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add the five backward-compatible tooling capabilities the (yet-to-be-authored) caio role needs — a KPI maturity tag, generalized `§N` part tokens, config-driven audit section numbers, a 6th `_shared/role-definition.md` view, and a prompt-engine that supports a divergent section structure — without changing any existing role's rendered output or cio's assembled prompt.

**Architecture:** Every change is additive with a default that preserves the five committed roles (cio, coo, cto, cpo, ciso) byte-for-byte and cio's assembled `prompts/cio-framework.md` byte-for-byte. No caio artifacts are created here, and `caio` is NOT added to any role list (that is PR2, to avoid stranding the capability checks). Spec: `docs/superpowers/specs/2026-06-01-caio-authoring-design.md` §3.

**Tech Stack:** Python 3.11, pytest, ruff (line-length 110), PyYAML. All commands run from `tools/`.

---

## The byte-identical regression gate (every task must keep it green)

The committed `output/`, `_shared/`, and `prompts/cio-framework.md` files ARE the canonical tool output (verified at baseline: re-rendering produces zero diff). After any change, this must still hold. Run from repo root:

```bash
cd tools && for r in cio coo cto cpo ciso; do python3 -m competency_tools.cli render $r >/dev/null; done && python3 -m competency_tools.cli prompt cio >/dev/null && cd ..
git status --porcelain | grep -E 'framework/(output|_shared)/|prompts/cio-framework\.md' && echo "REGRESSION: artifacts changed" || echo "byte-identical OK"
```

Expected: `byte-identical OK` (the `grep` finds nothing). Also `cd tools && python3 -m pytest -q` stays fully green, and `audit`/`validate` stay PASS for all five roles. Keep new edits ruff-clean (`ruff check <files-you-touched>`); the pre-existing 15 ruff errors in `tests/test_crosswalks.py` etc. are out of scope — but if you edit `models.py` or `cli.py`, fix the single pre-existing error in the file you touch.

---

## File Structure

| File | Responsibility | Tasks |
|---|---|---|
| `competency_tools/models.py` | `Metric.maturity` field; null-filter in `load_kpis` | 1 |
| `competency_tools/shared_views.py` | Maturity column (when present); `render_role_definition_view` + routing | 1, 4 |
| `competency_tools/cli.py` | maturity enum check in `validate` | 1 |
| `competency_tools/render.py` | generalized `§N:crosswalks`/`§N:generated` token match | 2 |
| `competency_tools/config.py` | `kpi_section`/`references_section` on `RoleConfig` + loader | 3 |
| `competency_tools/audit.py` | use `rc.kpi_section`/`rc.references_section` in slices | 3 |
| `competency_tools/prompt_engine.py` | fixpoint substitution + DEFAULT-region override | 5 |
| `prompts/_engine/core.md` | wrap OUTPUT-SPEC + divergent regions in DEFAULT markers | 5 |
| `tools/tests/test_*.py` | new tests per task | all |

---

### Task 1: KPI maturity tag

**Files:**
- Modify: `competency_tools/models.py` (`Metric` dataclass ~`:101-111`; `load_kpis` ~`:125-131`)
- Modify: `competency_tools/shared_views.py` (`render_kpi_view` ~`:53-68`)
- Modify: `competency_tools/cli.py` (`validate` command body ~`:308`)
- Test: `tools/tests/test_models.py`, `tools/tests/test_shared_views.py`, `tools/tests/test_cli.py`

**Context:** caio carries a per-metric maturity tag (`Established`/`Emerging`/`Proxy`) — many AI-value metrics are not standardized. The five existing registries have no `maturity:` key, so the field is optional with a `""` default and the rendered `_shared/kpi-registry.md` gains a Maturity **column only when at least one metric in the registry sets it** — otherwise the existing five views stay byte-identical. `load_kpis` currently uses `Metric(**m)` with no null filter (unlike `load_competencies`/`load_sources`); add one for consistency so a `maturity: null` falls back to `""`.

- [ ] **Step 1: Write the failing test (field + null-filter)** — add to `tools/tests/test_models.py`:

```python
def test_metric_maturity_defaults_empty_and_loads(tmp_path):
    from competency_tools.models import load_kpis
    p = tmp_path / "kpi.yaml"
    p.write_text(
        "metrics:\n"
        "  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n"
        "  - {id: M-02, name: Two, definition: d, unit: u, lead_lag: L, primary_competency: C-01, maturity: Emerging}\n"
        "  - {id: M-03, name: Three, definition: d, unit: u, lead_lag: L, primary_competency: C-01, maturity: null}\n",
        encoding="utf-8",
    )
    kr = load_kpis(p)
    assert kr.metrics[0].maturity == ""      # absent -> default
    assert kr.metrics[1].maturity == "Emerging"
    assert kr.metrics[2].maturity == ""      # explicit null -> filtered to default
```

- [ ] **Step 2: Run it, verify it fails** — `python3 -m pytest tests/test_models.py::test_metric_maturity_defaults_empty_and_loads -v` → FAIL (`TypeError: unexpected keyword argument 'maturity'`).

- [ ] **Step 3: Implement** — in `models.py`, add to `Metric` after `binding_phrase`:

```python
    # Optional per-metric maturity tag (Established/Emerging/Proxy), authored for roles
    # whose metrics are not yet standardized (caio). Empty default keeps existing
    # registries (no `maturity:`) unchanged; rendered into the kpi-registry view only
    # when at least one metric sets it. validate enforces the enum when present.
    maturity: str = ""
```

And change `load_kpis`'s metric construction to drop nulls (mirror `load_competencies`):

```python
        metrics=[Metric(**{k: v for k, v in m.items() if v is not None}) for m in raw["metrics"]],
```

- [ ] **Step 4: Run it, verify it passes** — same command → PASS.

- [ ] **Step 5: Write the failing test (render column only when present)** — add to `tools/tests/test_shared_views.py`:

```python
def test_kpi_view_adds_maturity_column_only_when_present():
    from competency_tools.models import KpiRegistry, Metric
    from competency_tools.shared_views import render_kpi_view
    chrome = {"preamble": "p", "notes": "n"}
    plain = KpiRegistry("", [Metric("M-01", "One", "d", "u", "L", "C-01")])
    out_plain = render_kpi_view(plain, chrome)
    assert "Maturity" not in out_plain
    assert "| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |" in out_plain
    tagged = KpiRegistry("", [Metric("M-01", "One", "d", "u", "L", "C-01", maturity="Proxy")])
    out_tagged = render_kpi_view(tagged, chrome)
    assert "| Maturity |" in out_tagged
    assert "| Proxy |" in out_tagged
```

- [ ] **Step 6: Run it, verify it fails** — `python3 -m pytest tests/test_shared_views.py::test_kpi_view_adds_maturity_column_only_when_present -v` → FAIL.

- [ ] **Step 7: Implement** — rewrite `render_kpi_view` so the column is conditional:

```python
def render_kpi_view(kr: KpiRegistry, chrome: dict[str, str]) -> str:
    has_maturity = any(m.maturity for m in kr.metrics)
    if has_maturity:
        header = (
            "| ID | Metric | One-line definition | Unit | Lead/Lag | Maturity | Primary competency |\n"
            "|----|--------|---------------------|------|----------|----------|--------------------|"
        )
        rows = [
            f"| {m.id} | {m.name} | {m.definition} | {m.unit} | {m.lead_lag} | {m.maturity} | {m.primary_competency} |"
            for m in kr.metrics
        ]
    else:
        header = (
            "| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |\n"
            "|----|--------|---------------------|------|----------|--------------------|"
        )
        rows = [
            f"| {m.id} | {m.name} | {m.definition} | {m.unit} | {m.lead_lag} | {m.primary_competency} |"
            for m in kr.metrics
        ]
    table = header + "\n" + "\n".join(rows)
    return _doc(
        "# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)",
        chrome["preamble"].strip(),
        table,
        chrome["notes"].strip(),
    )
```

- [ ] **Step 8: Run it, verify it passes** — same command → PASS.

- [ ] **Step 9: Write the failing test (validate enum)** — add to `tools/tests/test_cli.py` (use the existing synthetic-role helpers there; if none, build a minimal role dir whose `spine/kpi-registry.yaml` has a metric with `maturity: Bogus` and assert `validate` returns nonzero and prints the enum problem). Minimal direct form:

```python
def test_validate_rejects_unknown_maturity(tmp_path, capsys, monkeypatch):
    # A metric with a maturity outside {Established, Emerging, Proxy} fails validate.
    from competency_tools import cli
    role = _make_min_validatable_role(tmp_path)  # see helper note below
    kpi = role.parent / "spine" / "kpi-registry.yaml"
    kpi.write_text(kpi.read_text().replace("primary_competency: C-01}",
                   "primary_competency: C-01, maturity: Bogus}"), encoding="utf-8")
    rc = cli.main(["validate", "min", ...])  # wire to the role; see test_cli.py patterns
    out = capsys.readouterr().out
    assert "maturity" in out and "Bogus" in out
```

> Implementer note: follow the existing `test_cli.py` conventions for constructing a validatable role and invoking `cli.main`. If that scaffolding is heavy, instead unit-test a small extracted helper `kpi_maturity_problems(kr) -> list[str]` and assert it flags `Bogus` and accepts `Emerging`/empty. Either is acceptable; the behavior under test is "non-empty maturity must be in the enum."

- [ ] **Step 10: Run it, verify it fails.**

- [ ] **Step 11: Implement** — in `cli.py` `validate` command, after the crosswalk/prose problems are gathered (~`:311`), add:

```python
        _MATURITY = {"Established", "Emerging", "Proxy"}
        for m in kr.metrics:
            if m.maturity and m.maturity not in _MATURITY:
                problems.append(f"{m.id}: maturity {m.maturity!r} not in {sorted(_MATURITY)}")
```

- [ ] **Step 12: Run it, verify it passes.**

- [ ] **Step 13: Regression gate** — run the byte-identical gate block above + `python3 -m pytest -q`. Expected: `byte-identical OK`, all tests pass.

- [ ] **Step 14: Commit**

```bash
git add tools/competency_tools/models.py tools/competency_tools/shared_views.py tools/competency_tools/cli.py tools/tests/
git commit -m "Tooling: optional per-metric maturity tag (Established/Emerging/Proxy)"
```

---

### Task 2: Generalized `§N` part tokens

**Files:**
- Modify: `competency_tools/render.py` (`render_role` token dispatch ~`:244-256`)
- Test: `tools/tests/test_render_role.py`

**Context:** The part-token dispatch matches the literal strings `"§14:generated"` and `"§4:crosswalks"`. caio's References are §15 and crosswalks §5, so it needs `"§15:generated"` and `"§5:crosswalks"`. The section number is display-only chrome (the heading text comes from `references.section_heading` / `crosswalks.section_heading`), so the dispatch should match any `§<N>:generated` / `§<N>:crosswalks`. Existing `§4`/`§14` still match → five roles unchanged.

- [ ] **Step 1: Write the failing test** — add to `tools/tests/test_render_role.py`:

```python
def test_part_tokens_match_any_section_number(tmp_path):
    # A role using §5:crosswalks / §15:generated must dispatch to the crosswalk and
    # references renderers, not be treated as a prose filename.
    import yaml
    from competency_tools.render import render_role
    role_dir = tmp_path / "x-framework"
    (role_dir / "spine").mkdir(parents=True)
    (role_dir / "prose").mkdir()
    (role_dir / "spine" / "sources.yaml").write_text(
        "access_date: 2026-06-01\nintro: intro line\n"
        "groups:\n  - name: G\n    sources:\n"
        "      - {key: s1, title: T1, publisher: P, url: https://e.com/1}\n",
        encoding="utf-8",
    )
    (role_dir / "spine" / "competencies.yaml").write_text(
        "domains:\n  - {id: A, name: D, blurb: b}\n"
        "competencies:\n  - {id: C-01, name: Alpha, domain: A, definition: d, primary_kpi_refs: [M-01]}\n",
        encoding="utf-8",
    )
    (role_dir / "spine" / "crosswalks.yaml").write_text(
        "intro: cw intro\nintegrity_protocol: ''\nclosing: ''\n"
        "tables:\n  - id: D\n    title: 'Table D'\n    target_header: Std\n"
        "    preamble: ''\n    load_bearing: ''\n    note_column: false\n"
        "    cells:\n      - {competency: C-01, target: NIST, confidence: High, basis: public-documented}\n",
        encoding="utf-8",
    )
    role = {
        "id": "x", "title": "X", "version": "v1", "date": "2026-06-01",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 1, "forbidden_dashes": ["—"],
        "crosswalks": {"section_heading": "## Section 5. Crosswalk Tables"},
        "references": {"section_heading": "## 15) References"},
        "parts": [{"file": "p1.md", "banner_id": "b", "prose": ["§5:crosswalks", "§15:generated"]}],
        "banners": {"b": "BANNER"},
    }
    (role_dir / "role.yaml").write_text(yaml.safe_dump(role), encoding="utf-8")
    render_role(role_dir / "role.yaml")
    out = (role_dir / "output" / "p1.md").read_text(encoding="utf-8")
    assert "## Section 5. Crosswalk Tables" in out  # crosswalk token dispatched
    assert "## 15) References" in out               # references token dispatched
    assert "§5:crosswalks" not in out and "§15:generated" not in out
```

- [ ] **Step 2: Run it, verify it fails** — `python3 -m pytest tests/test_render_role.py::test_part_tokens_match_any_section_number -v` → FAIL (tries to open `prose/§5:crosswalks.md`).

- [ ] **Step 3: Implement** — in `render.py` `render_role`, change the dispatch to match by suffix:

```python
        for prose_id in part.prose:
            if prose_id.startswith("§") and prose_id.endswith(":generated"):
                piece = render_references(sources, rc.references)
            elif prose_id.startswith("§") and prose_id.endswith(":crosswalks"):
                piece = render_section4()
            else:
                piece = read_prose(rc.prose_path(prose_id))
                ...
```

(Keep the body of the `else` branch unchanged.)

- [ ] **Step 4: Run it, verify it passes** — same command → PASS.

- [ ] **Step 5: Regression gate** — byte-identical gate block + `python3 -m pytest -q`. Expected green.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/render.py tools/tests/test_render_role.py
git commit -m "Tooling: generalize part tokens to §N:crosswalks / §N:generated"
```

---

### Task 3: Config-driven audit section numbers

**Files:**
- Modify: `competency_tools/config.py` (`RoleConfig` ~`:24-59`; `load_role` ~`:84-109`)
- Modify: `competency_tools/audit.py` (`audit_role`: `slice_section(7, …)` ~`:156`, `slice_section(14, …)` ~`:185`)
- Test: `tools/tests/test_config.py`, `tools/tests/test_audit.py`

**Context:** `audit` hard-codes §7 for KPI definitions and §14 for References. caio's KPI library is §8 and References §15. Add optional `kpi_section` (default 7) and `references_section` (default 14) to `RoleConfig`, read from `role.yaml`, and use them in the audit slices. Defaults preserve the five roles.

- [ ] **Step 1: Write the failing test (loader defaults + override)** — add to `tools/tests/test_config.py`:

```python
def test_role_config_section_numbers_default_and_override(tmp_path):
    from competency_tools.config import load_role
    base = ("id: r\ntitle: R\nversion: v1\ndate: 2026-06-01\ncitation_style: numeric\n"
            "anchor: sfia-9\nkpi_range: {prefix: M, first: 1, last: 1}\n"
            "competency_range: {prefix: C, first: 1, last: 1}\nsource_count: 1\n"
            "forbidden_dashes: ['—']\nparts: [{file: p.md, banner_id: b, prose: [a]}]\n"
            "banners: {b: X}\n")
    d1 = tmp_path / "a"; d1.mkdir(); (d1 / "role.yaml").write_text(base, encoding="utf-8")
    rc = load_role(d1 / "role.yaml")
    assert rc.kpi_section == 7 and rc.references_section == 14
    d2 = tmp_path / "b"; d2.mkdir()
    (d2 / "role.yaml").write_text(base + "kpi_section: 8\nreferences_section: 15\n", encoding="utf-8")
    rc2 = load_role(d2 / "role.yaml")
    assert rc2.kpi_section == 8 and rc2.references_section == 15
```

- [ ] **Step 2: Run it, verify it fails** — `python3 -m pytest tests/test_config.py::test_role_config_section_numbers_default_and_override -v` → FAIL (`AttributeError: kpi_section`).

- [ ] **Step 3: Implement** — in `config.py`, add two fields to `RoleConfig` (with the other optional fields):

```python
    # Section numbers the audit slices for KPI definitions and References. Default to
    # cio's layout (KPI §7, References §14); caio overrides to 8 / 15 because its §2
    # Role Definition pushes every later section down one.
    kpi_section: int = 7
    references_section: int = 14
```

And in `load_role`'s `RoleConfig(...)` construction add:

```python
        kpi_section=raw.get("kpi_section", 7),
        references_section=raw.get("references_section", 14),
```

- [ ] **Step 4: Run it, verify it passes.**

- [ ] **Step 5: Write the failing test (audit uses them)** — add to `tools/tests/test_audit.py` a test that a role whose KPI defs live in §8 and References in §15 audits clean (build a tiny two-part role, or assert via a focused check). Minimal behavioral form: construct a role with `kpi_section: 8`/`references_section: 15` and output where `## Section 8.` defines the metric and `## 15) References` lists the source, then assert `audit_role` returns `[]` (and that with the defaults it would FAIL because §7/§14 are absent).

```python
def test_audit_slices_configured_kpi_and_references_sections(tmp_path):
    from competency_tools.audit import audit_role
    # ... build a minimal role whose single output part contains:
    #   "## Section 8. KPI Library\n**M-01 ...**"  and  "## 15) References\n1. ..."
    #   with role.yaml carrying kpi_section: 8, references_section: 15,
    #   kpi_range last:1, competency_range last:1 (one C-01 heading present), source_count:1.
    # assert audit_role(role_yaml) == []
```

> Implementer note: model this on the existing `test_audit.py` role-construction helpers. The point under test: the audit finds the KPI definitions and the References block at the configured section numbers, not the hard-coded 7/14.

- [ ] **Step 6: Run it, verify it fails** (audit looks at §7/§14, finds nothing → reports M-01 undefined / refs mismatch).

- [ ] **Step 7: Implement** — in `audit.py` `audit_role`, replace the two literals:

```python
    sec7 = slice_section(rc.kpi_section, [t for _, t in parts])
```
```python
    fail += citation_failures(
        rc.citation_style, entry_id_regex, rc.source_count,
        whole, slice_section(rc.references_section, [parts[-1][1]]),
    )
```

- [ ] **Step 8: Run it, verify it passes.**

- [ ] **Step 9: Regression gate** — byte-identical gate + `python3 -m pytest -q` + confirm `audit` PASS for all five roles:

```bash
cd tools && for r in cio coo cto cpo ciso; do python3 -m competency_tools.cli audit $r >/dev/null && echo "$r audit PASS" || echo "$r AUDIT FAIL"; done
```

- [ ] **Step 10: Commit**

```bash
git add tools/competency_tools/config.py tools/competency_tools/audit.py tools/tests/
git commit -m "Tooling: config-driven audit KPI/References section numbers (default 7/14)"
```

---

### Task 4: Sixth `_shared/` view — `role-definition.md`

**Files:**
- Modify: `competency_tools/shared_views.py` (`write_shared_views` ~`:137-174`; new `render_role_definition_view`)
- Test: `tools/tests/test_shared_views.py`

**Context:** caio locks a §2 Role Definition before competencies, so it has a 6th locked contract `_shared/role-definition.md` (no other role has it) that binds the role definition narrative + the archetype roster (A-01..A-04). caio embeds its archetypes here rather than in a standalone `archetypes.md` (cto) or in `competencies.md` (coo). So: (a) add `render_role_definition_view(arch, chrome)`; (b) gate it on the role declaring `contract_views.role_definition`; (c) add a third archetype-view mode `"role_definition"` so the roster folds into role-definition.md instead of its own file. Existing roles declare no `role_definition` chrome → no behavior change. Preserve cto (`view: separate` → `archetypes.md`) and coo (`view: embedded` → into `competencies.md`) exactly.

- [ ] **Step 1: Write the failing test** — add to `tools/tests/test_shared_views.py`:

```python
def test_role_definition_view_binds_narrative_and_archetype_roster(tmp_path):
    # A role declaring contract_views.role_definition + archetypes:{view: role_definition}
    # emits _shared/role-definition.md with the narrative AND the A-id roster, and does
    # NOT emit a standalone archetypes.md.
    from competency_tools.shared_views import render_shared_views
    role_yaml = _write_role_definition_role(tmp_path)   # helper below
    written = render_shared_views(role_yaml)
    names = {p.name for p in written}
    assert "role-definition.md" in names
    assert "archetypes.md" not in names
    txt = (tmp_path / "_shared" / "role-definition.md").read_text(encoding="utf-8")
    assert "Locked Role Definition" in txt
    assert "the CAIO is" in txt                    # narrative from chrome.definition
    assert "### A-01 The Builder" in txt and "### A-02 The Scaler" in txt  # roster
    assert "CAP-" not in txt


def _write_role_definition_role(root):
    # Mirror _write_archetype_role, but add contract_views.role_definition and
    # archetypes:{view: role_definition}.
    from pathlib import Path
    spine = root / "spine"; spine.mkdir()
    (spine / "competencies.yaml").write_text(
        "domains:\n  - {id: A, name: First, blurb: first}\n"
        "competencies:\n  - {id: C-01, name: Alpha, domain: A, definition: d, primary_kpi_refs: [M-01]}\n",
        encoding="utf-8")
    (spine / "kpi-registry.yaml").write_text(
        "metrics:\n  - {id: M-01, name: One, definition: d, unit: u, lead_lag: L, primary_competency: C-01}\n",
        encoding="utf-8")
    (spine / "sources.yaml").write_text(
        "access_date: 2026-06-01\nintro: i\ngroups:\n  - name: G\n    sources:\n"
        "      - {key: s1, title: T, publisher: P, url: https://e.com}\n", encoding="utf-8")
    (spine / "archetypes.yaml").write_text(
        (Path(__file__).parent / "fixtures" / "mini_archetypes.yaml").read_text(encoding="utf-8"),
        encoding="utf-8")
    (root / "role.yaml").write_text(
        "id: minrd\ntitle: Mini RD\nversion: v1.0\ndate: 2026-06-01\ncitation_style: numeric\n"
        "anchor: sfia-9\nkpi_range: {prefix: M, first: 1, last: 1}\n"
        "competency_range: {prefix: C, first: 1, last: 1}\nsource_count: 1\nforbidden_dashes: ['—']\n"
        "parts:\n  - {file: p1.md, banner_id: b, prose: [a]}\nbanners: {b: X}\n"
        "archetypes: {view: role_definition}\n"
        "contract_views:\n"
        "  competencies: {preamble: cp, orchestration: co}\n"
        "  kpi_registry: {preamble: kp, notes: kn}\n"
        "  sources: {preamble: sp, notes: sn}\n"
        "  role_definition: {definition: 'the CAIO is the senior-most AI leader', notes: ''}\n",
        encoding="utf-8")
    return root / "role.yaml"
```

- [ ] **Step 2: Run it, verify it fails** — `python3 -m pytest tests/test_shared_views.py::test_role_definition_view_binds_narrative_and_archetype_roster -v` → FAIL (no `role-definition.md`).

- [ ] **Step 3: Implement** — in `shared_views.py` add the renderer:

```python
def render_role_definition_view(arch, chrome: dict[str, str]) -> str:
    """caio's 6th locked contract: the role definition narrative + the archetype
    roster the §2 author inherits. `arch` may be None (role without archetypes)."""
    parts = [
        "# _shared/role-definition.md — Locked Role Definition and Archetypes",
        chrome.get("definition", "").strip(),
        chrome.get("scope", "").strip(),
    ]
    if arch is not None:
        roster = "\n\n".join(f"### {a.id} {a.name}\n{a.definition}".rstrip() for a in arch.archetypes)
        parts += [
            f"Model: {arch.model_name}." if arch.model_name else "",
            arch.intro.strip(),
            "---",
            roster,
        ]
    parts.append(chrome.get("notes", "").strip())
    return _doc(*parts)
```

Then restructure the archetype/role-definition section of `write_shared_views` (load archetypes once; route by view; add the role_definition file). Replace the current `if rc.archetypes:` block with:

```python
    arch = None
    view = rc.archetypes.get("view") if rc.archetypes else None
    if rc.archetypes:
        arch = load_archetypes(rc.spine_path("archetypes.yaml"))
        if view == "embedded":
            rendered = render_archetypes_view(arch, cv.get("archetypes", {}))
            views["competencies.md"] = views["competencies.md"].rstrip() + "\n\n" + rendered
        elif view != "role_definition":   # "separate" (default) -> standalone file
            views["archetypes.md"] = render_archetypes_view(arch, cv.get("archetypes", {}))
        # view == "role_definition": roster folds into role-definition.md below
    # Emit when archetypes route here OR the role declares the chrome; a view:
    # role_definition role missing the chrome must still get role-definition.md.
    if view == "role_definition" or "role_definition" in cv:
        views["role-definition.md"] = render_role_definition_view(arch, cv.get("role_definition", {}))
```

- [ ] **Step 4: Run it, verify it passes.**

- [ ] **Step 5: Add a guard test that cto/coo are unchanged** — confirm the existing `test_archetypes_render_even_without_contract_views_chrome[separate]` and `[embedded]` still pass (they exercise the preserved branches). Run `python3 -m pytest tests/test_shared_views.py -v`.

- [ ] **Step 6: Regression gate** — byte-identical gate (cto `archetypes.md`, coo `competencies.md` must be untouched) + `python3 -m pytest -q`.

- [ ] **Step 7: Commit**

```bash
git add tools/competency_tools/shared_views.py tools/tests/test_shared_views.py
git commit -m "Tooling: 6th _shared view role-definition.md (archetype view mode 'role_definition')"
```

---

### Task 5: Prompt-engine support for a divergent section structure

**Files:**
- Modify: `competency_tools/prompt_engine.py` (`render_prompt` ~`:26-36`)
- Modify: `prompts/_engine/core.md` (wrap divergent regions in DEFAULT markers)
- Test: `tools/tests/test_prompt_engine.py`

**Context (recommended approach — implementer may choose an equivalent that meets the gates):** caio's research prompt diverges from cio across the OUTPUT SPEC (15 sections incl. a §2 Role Definition; KPI library §8; References §15; competency tables §4) and the §0.2/§0.3 orchestration boilerplate (a 5th `_shared/` contract `role-definition.md`; section-number references). The assembled prompt is **not** byte-oracled (only cio's must stay byte-identical, as a regression). Two backward-compatible mechanisms:

1. **Fixpoint substitution.** Change `render_prompt` to substitute `{{cfg.X}}`/`{{delta.X}}` repeatedly until stable (max ~10 passes), then run the leftover check. This lets a delta block contain cfg/delta tokens (needed when an override block carries `{{cfg.kpi_count}}` or embeds `{{delta.fanout}}`). For the current core (delta blocks carry no tokens) the result is identical → cio byte-identical.
2. **DEFAULT-region override.** Teach the engine a region marker so a delta can replace a core region, else the core's default text is kept. In `core.md`, wrap each region caio must diverge on (at minimum the whole OUTPUT SPEC; also the §0.2 deliverables paragraph and §0.3 Step-1 contract list) as:

```
<!-- DEFAULT: output_spec -->
...the existing 14-section OUTPUT SPEC text, verbatim...
<!-- END DEFAULT -->
```

The engine: if `blocks` has a key matching a DEFAULT region name, replace the region (markers + body) with the delta block; otherwise emit the region body with the markers stripped. cio provides no such blocks → its prompt is byte-identical (the marker lines are removed cleanly, preserving surrounding blank lines). caio (PR2) provides an `output_spec` block (and the smaller overrides) → its prompt reflects the 15-section structure.

> Critical regression: marker stripping must not alter cio's byte output. Place markers on their own lines and strip the marker line **and** its trailing newline so no blank line is introduced/removed. The new test `test_assemble_prompt_cio_is_byte_identical_to_committed` is the gate.

- [ ] **Step 1: Write the failing test (cio byte-identical to committed)** — add to `tools/tests/test_prompt_engine.py`:

```python
def test_assemble_prompt_cio_is_byte_identical_to_committed():
    committed = (ROOT / "prompts" / "cio-framework.md").read_text(encoding="utf-8")
    out = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    assert out == committed
```

(This passes at baseline; after you edit core.md it must STILL pass. Run it before AND after your core edits — it is the regression oracle. If your first core edit breaks it, your marker stripping is wrong.)

- [ ] **Step 2: Write the failing test (DEFAULT-region override + fixpoint)** — add:

```python
def test_render_prompt_default_region_kept_when_no_override():
    core = "A\n<!-- DEFAULT: spec -->\ndefault body\n<!-- END DEFAULT -->\nB"
    out = render_prompt(core, {}, {})
    assert out == "A\ndefault body\nB"   # markers stripped, default kept, no blank-line drift

def test_render_prompt_default_region_replaced_by_delta_block():
    core = "A\n<!-- DEFAULT: spec -->\ndefault body\n<!-- END DEFAULT -->\nB"
    out = render_prompt(core, {"spec": "OVERRIDE {{cfg.k}}"}, {"k": "9"})
    assert out == "A\nOVERRIDE 9\nB"     # delta replaces region; cfg token inside it resolves (fixpoint)

def test_render_prompt_resolves_cfg_token_inside_delta_block():
    out = render_prompt("X {{delta.body}}", {"body": "n={{cfg.n}}"}, {"n": "5"})
    assert out == "X n=5"
```

- [ ] **Step 3: Run them, verify the two new behavior tests fail** (DEFAULT markers leak through; nested cfg token unresolved → raises). The byte-identical test passes (baseline).

- [ ] **Step 4: Implement** `render_prompt` (fixpoint + DEFAULT regions). Sketch:

```python
_DEFAULT_REGION = re.compile(r"<!--\s*DEFAULT:\s*(\w+)\s*-->\n?(.*?)\n?<!--\s*END DEFAULT\s*-->", re.S)

def render_prompt(core: str, blocks: dict[str, str], cfg: dict[str, str]) -> str:
    def region(m: re.Match[str]) -> str:
        name, body = m.group(1), m.group(2)
        return blocks.get(name, body)          # delta override wins, else default body (markers gone)
    text = _DEFAULT_REGION.sub(region, core)
    tables = {"cfg": cfg, "delta": blocks}
    for _ in range(10):                          # fixpoint: blocks/regions may embed more tokens
        new = _TOKEN.sub(lambda m: tables[m.group(1)].get(m.group(2), m.group(0)), text)
        if new == text:
            break
        text = new
    leftover = sorted(set(_LEFTOVER.findall(text)))
    if leftover:
        raise ValueError("unresolved prompt placeholders: " + ", ".join(leftover))
    return text
```

- [ ] **Step 5: Run the three new tests, verify they pass.** Then run `test_assemble_prompt_cio_is_byte_identical_to_committed` — MUST still pass (no core.md edits yet, so trivially).

- [ ] **Step 6: Wrap the OUTPUT SPEC in core.md** — surround the `## OUTPUT SPEC (14 sections; …)` block through the end of `**14) References**` (lines ~74-126) with `<!-- DEFAULT: output_spec -->` / `<!-- END DEFAULT -->` on their own lines. Do the same for the §0.2 deliverables bullet list (the "Sections 1-4 / 5-7 / 8-14" paragraph, region name `deliverables`) and the §0.3 Step-1 contract list + the "four `_shared/` contracts" phrase (region name `shared_contracts`). Keep the body text verbatim.

- [ ] **Step 7: Run the byte-identical test** — `python3 -m pytest tests/test_prompt_engine.py::test_assemble_prompt_cio_is_byte_identical_to_committed -v`. Expected PASS (cio supplies no overrides → marker stripping yields the original bytes). If it fails, fix marker placement/stripping until byte-identical. Also re-run `prompt cio` and confirm the byte-identical regression gate.

- [ ] **Step 8: Write the failing test (divergent role via fixture)** — prove a role CAN override structure. Add a fixture delta + a synthetic core, OR (simpler) unit-test through `render_prompt` with a core containing the three DEFAULT regions and a `blocks` dict that overrides `output_spec` to a 15-section string; assert the override appears and the default 14-section text does not. (A full `assemble_prompt` fixture is optional; the unit test on `render_prompt` is sufficient to prove the mechanism. The real caio delta lands in PR2.)

```python
def test_default_region_override_supports_15_section_spec():
    core = ("pre\n<!-- DEFAULT: output_spec -->\n## OUTPUT SPEC (14 sections)\n**1)** A\n"
            "<!-- END DEFAULT -->\npost")
    fifteen = "## OUTPUT SPEC (15 sections)\n**2) Role Definition** ...\n**15) References** ..."
    out = render_prompt(core, {"output_spec": fifteen}, {})
    assert "15 sections" in out and "Role Definition" in out
    assert "14 sections" not in out
```

- [ ] **Step 9: Run it, verify it passes.**

- [ ] **Step 10: Full regression gate** — `python3 -m pytest -q` (all green, incl. the existing `test_assembled_cio_prompt_is_structurally_equivalent_in_intent` which checks sections 1-14) + the byte-identical gate block (covers `prompts/cio-framework.md`).

- [ ] **Step 11: Commit**

```bash
git add tools/competency_tools/prompt_engine.py prompts/_engine/core.md tools/tests/test_prompt_engine.py
git commit -m "Tooling: prompt engine supports divergent section structure (DEFAULT regions + fixpoint)"
```

---

## Final verification (after all five tasks)

- [ ] `cd tools && python3 -m pytest -q` → all pass.
- [ ] Byte-identical gate block → `byte-identical OK`.
- [ ] `for r in cio coo cto cpo ciso; do python3 -m competency_tools.cli audit $r; python3 -m competency_tools.cli validate $r; done` → all PASS.
- [ ] `python3 -m competency_tools.cli capabilities validate cio` → PASS (stable); Tier B enforced.
- [ ] `ruff check competency_tools/models.py competency_tools/cli.py competency_tools/render.py competency_tools/config.py competency_tools/audit.py competency_tools/shared_views.py competency_tools/prompt_engine.py` → clean (no NEW errors; fix any pre-existing error only in files you edited).
- [ ] Final code review of the whole branch, then open PR1.

## Self-review notes (plan author)

- **Spec coverage:** §3.1 maturity → Task 1; §3.2 tokens → Task 2; §3.3 audit sections → Task 3; §3.4 role-definition view → Task 4; §3.5 prompt engine → Task 5. §3.6 (no `ROLES` change, caio=14) is honored by *omission* here — PR1 touches no role list. ✓
- **Type consistency:** `Metric.maturity` (str), `RoleConfig.kpi_section`/`references_section` (int), `render_role_definition_view(arch, chrome)`, `render_prompt` signature unchanged. ✓
- **No placeholders:** every code step shows code; the two "implementer note" steps (validate-scaffold choice, audit role helper) name the exact behavior under test and point at the existing helper to mirror. ✓
