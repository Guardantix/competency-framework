# Phase 2 (Spec 1) — Foundation + Multi-Role Migration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend the `competency_tools` package so it is fully role-generic (archetypes, render-time citation styles, config-driven term rules, a canonical-input citation gate), then migrate cto/cpo/ciso/coo into the spine+prose+`role.yaml` shape, each gated by a byte-identical oracle.

**Architecture:** Two phases. **Phase A (Foundation)** is classic TDD on `tools/competency_tools/` — every change is additive and back-compatible so the existing **cio** role keeps rendering/auditing/validating clean (the regression gate). **Phase F (Migration)** is a parallel content fan-out (one subagent per role) executing a fixed recipe against the per-role byte-oracle — not sequential coding, so it is specified as a recipe + dispatch handoff, per spec §7.

**Tech Stack:** Python 3.11, PyYAML, pytest 9, ruff. No new dependencies. Tests run from `tools/` (`cd tools && python3 -m pytest`). The CLI is `python3 -m competency_tools.cli <cmd> <role>`.

**Governing spec:** `docs/superpowers/specs/2026-05-31-phase2-foundation-and-migration-design.md`.

---

## Scope Check

The spec deliberately couples a **testable tooling subsystem** (the foundation) with a **parallel content fan-out** (the 4-role migration). They are different in kind: the foundation is TDD-able Python; the migration is a per-role extraction recipe verified by `git diff` + `audit` + `validate`, which spec §7 prescribes as parallel subagent PRs. This plan therefore gives Phase A full TDD detail and Phase F a concrete recipe + dispatch handoff. Phase A produces working, testable software on its own (all new mechanisms + green suite); Phase F consumes it.

**Out of scope (Spec 2, separate plan):** native caio authoring, the capability Tier-B gate + library promotion (`provisional → stable`), the follow-up-research QA agent, per-role `crosswalks.yaml` structuring, citation unification, and prompt-engine deltas.

---

## File Structure

**Phase A modifies (all under `tools/`):**

| File | Responsibility | Change |
|---|---|---|
| `competency_tools/render.py` | spine+prose → output; citation transform; §14 | `format_citation`; style-aware `apply_citations`; template-driven `render_references`; positional-token guard |
| `competency_tools/config.py` | `role.yaml` → `RoleConfig` | new fields: `term_rules`, `references`, `archetypes` (replaces `dora_rule`) |
| `competency_tools/audit.py` | integrity audit of output | `term_rule_failures`; width/style-safe `citation_failures` |
| `competency_tools/models.py` | spine dataclasses + loaders | `Archetype`, `Archetypes`, `load_archetypes` |
| `competency_tools/shared_views.py` | `_shared/*.md` views from spine | `render_archetypes_view` + wiring |
| `competency_tools/cli.py` | command surface | `_validate_prose_citations` wired into `validate` |
| `cio-framework/role.yaml` | cio run-config | `dora_rule: true` → `term_rules:` block (regression-neutral) |
| `tools/tests/*` | the suite | new tests per task + new fixtures (`mini_archetypes.yaml`) |
| `tools/README.md`, `CLAUDE.md` | docs | foundation reference (Task 9) |

**Phase F creates (per migrated role `<r>` ∈ {cto, cpo, ciso, coo}):** `<r>-framework/role.yaml`, `<r>-framework/spine/{competencies,kpi-registry,sources}.yaml` (+ `archetypes.yaml` for cto/coo), `<r>-framework/prose/*.md`; regenerates `<r>-framework/_shared/*.md` and `output/*`.

---

## Phase A — Foundation (TDD)

### Task 1: Citation-formatting primitive

**Files:**
- Modify: `tools/competency_tools/render.py`
- Test: `tools/tests/test_render.py`

- [ ] **Step 1: Write the failing test** (append to `tools/tests/test_render.py`)

```python
def test_format_citation_styles():
    from competency_tools.render import format_citation

    assert format_citation("numeric", 7) == "[7]"
    assert format_citation("numeric", 109) == "[109]"
    assert format_citation("s-id-padded", 7) == "[S-07]"
    assert format_citation("s-id-padded", 109) == "[S-109]"
    assert format_citation("s-id-bare", 7) == "[S7]"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_render.py::test_format_citation_styles -v`
Expected: FAIL — `ImportError: cannot import name 'format_citation'`

- [ ] **Step 3: Write minimal implementation** (add near the top of `render.py`, after the regex constants)

```python
def format_citation(style: str, n: int) -> str:
    """Render a 1-based source position as the role's inline citation token.
    numeric -> [7]; s-id-padded -> [S-07] (cto/cpo); s-id-bare -> [S7] (ciso)."""
    if style == "s-id-padded":
        return f"[S-{n:02d}]"
    if style == "s-id-bare":
        return f"[S{n}]"
    return f"[{n}]"  # numeric (default)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_render.py::test_format_citation_styles -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/render.py tools/tests/test_render.py
git commit -m "feat(render): add format_citation primitive for per-role citation styles"
```

---

### Task 2: Style-aware `apply_citations`

**Files:**
- Modify: `tools/competency_tools/render.py` (`apply_citations`, `render_role`'s call sites)
- Test: `tools/tests/test_render.py`

- [ ] **Step 1: Write the failing test**

```python
def test_apply_citations_styles():
    nm = {"itil-4": 7, "togaf-10th": 12}
    text = "A [itil-4] B [togaf-10th]."
    assert apply_citations(text, nm) == "A [7] B [12]."  # numeric default unchanged
    assert apply_citations(text, nm, "s-id-padded") == "A [S-07] B [S-12]."
    assert apply_citations(text, nm, "s-id-bare") == "A [S7] B [S12]."
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_render.py::test_apply_citations_styles -v`
Expected: FAIL — `apply_citations() takes 2 positional arguments but 3 were given`

- [ ] **Step 3: Write minimal implementation** — change `apply_citations`'s signature and the `repl` return in `render.py`:

```python
def apply_citations(text: str, number_map: dict[str, int], style: str = "numeric") -> str:
    """Rewrite ``[source-key]`` tokens to the role's styled citation token.

    (docstring unchanged: issue #10 — raise rather than pass an unknown key through.)
    """
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        key = m.group(1)
        if key in number_map:
            return format_citation(style, number_map[key])
        if key not in _CITE_PLACEHOLDERS:
            unknown.add(key)
        return m.group(0)

    out = _CITE_KEY.sub(repl, text)
    if unknown:
        raise ValueError(f"unknown citation key(s) not in sources: {', '.join(sorted(unknown))}")
    return out
```

Then thread `rc.citation_style` through both call sites in `render_role` (the `render_section4` inner function and the prose loop):

```python
        return apply_citations(render_crosswalks(cw, names), number_map, rc.citation_style)
```
```python
                    piece = apply_citations(piece, number_map, rc.citation_style)
```

- [ ] **Step 4: Run the full render suite to verify cio is unchanged**

Run: `cd tools && python3 -m pytest tests/test_render.py tests/test_render_role.py tests/test_oracle_diff.py -v`
Expected: PASS — new test green; cio output diff still empty (numeric default preserved).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/render.py tools/tests/test_render.py
git commit -m "feat(render): make apply_citations citation-style aware (cio numeric unchanged)"
```

---

### Task 3: Template-driven `render_references`

**Files:**
- Modify: `tools/competency_tools/render.py` (`render_references`), `tools/competency_tools/config.py` (`RoleConfig.references`)
- Test: `tools/tests/test_render.py`

- [ ] **Step 1: Add the `references` field to `RoleConfig`** in `config.py` (dataclass + `load_role`):

```python
    # Per-role §14 reference rendering (spec §3.2). Empty -> the default numbered,
    # grouped format (cio/coo); migrated roles override entry_template/grouped to
    # reproduce [S-NN]/[S#] reference shapes byte-exact.
    references: dict = field(default_factory=dict)
```
```python
        references=raw.get("references", {}),
```

- [ ] **Step 2: Write the failing tests**

```python
def test_render_references_default_matches_cio_shape():
    s = load_sources(FIX / "mini_sources.yaml")
    out = render_references(s)  # no ref_cfg -> default numbered grouped
    assert (
        "### Group One\n\n1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4"
        " (accessed 2026-05-29). Current generation."
    ) in out


def test_render_references_s_id_template():
    s = load_sources(FIX / "mini_sources.yaml")
    cfg = {"grouped": True, "entry_template": "{n}. (S-{n}) {title}. {url} [S] Accessed {date}."}
    out = render_references(s, cfg)
    assert "1. (S-1) ITIL 4. https://www.peoplecert.org/itil-4 [S] Accessed 2026-05-29. Current generation." in out


def test_render_references_bulleted_ungrouped_template():
    s = load_sources(FIX / "mini_sources.yaml")
    cfg = {"grouped": False, "entry_template": "- **[S{n}]** {title}, {publisher}. {url}"}
    out = render_references(s, cfg)
    assert "- **[S1]** ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4 Current generation." in out
    assert "### Group One" not in out  # ungrouped: no group headings
```

- [ ] **Step 3: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_render.py -k render_references -v`
Expected: FAIL — `test_render_references_s_id_template` (no `ref_cfg` arg) etc.

- [ ] **Step 4: Implement template-driven `render_references`** — replace the function in `render.py`:

```python
_DEFAULT_REF = {
    "grouped": True,
    "entry_template": "{n}. {title}, {publisher}. {url} (accessed {date}).",
}


def render_references(sources: Sources, ref_cfg: dict | None = None) -> str:
    cfg = {**_DEFAULT_REF, **(ref_cfg or {})}
    tmpl, grouped = cfg["entry_template"], cfg["grouped"]
    lines = ["## Section 14. References", "", sources.intro]
    n = 0
    for group in sources.groups:
        if grouped:
            lines += ["", f"### {group.name}", ""]
        for src in group.sources:
            n += 1
            entry = tmpl.format(
                n=n, title=src.title, publisher=src.publisher,
                url=src.url, date=sources.access_date,
            )
            if src.ref_note:
                entry += f" {src.ref_note}"
            lines.append(entry)
    return "\n".join(lines)
```

Then pass the role's config at the `render_role` call site (the `§14:generated` branch):

```python
            if prose_id == "§14:generated":
                piece = render_references(sources, rc.references)
```

- [ ] **Step 5: Run the render + oracle suite**

Run: `cd tools && python3 -m pytest tests/test_render.py tests/test_render_role.py tests/test_oracle_diff.py -v`
Expected: PASS — cio §14 byte-identical (default cfg reproduces it).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/render.py tools/competency_tools/config.py tools/tests/test_render.py
git commit -m "feat(render): template-driven render_references for per-role §14 formats"
```

---

### Task 4: Config-driven `term_rules` (replaces `dora_rule`)

**Files:**
- Modify: `tools/competency_tools/config.py`, `tools/competency_tools/audit.py`, `cio-framework/role.yaml`
- Test: `tools/tests/test_audit_failures.py`, `tools/tests/test_audit.py`

- [ ] **Step 1: Write the failing unit test** for a new pure helper (append to `tools/tests/test_audit_failures.py`)

```python
def test_term_rule_flags_bare_but_allows_disambiguated_forms():
    from competency_tools.audit import term_rule_failures

    rules = [{"label": "DORA", "banned": "DORA", "allow_when": ["EU DORA", "DORA (DevOps"]}]
    clean = [("f.md", "We use DORA (DevOps, Four Keys) and EU DORA today.")]
    assert term_rule_failures(rules, clean) == []
    bad = [("f.md", "We track DORA metrics weekly.")]
    fails = term_rule_failures(rules, bad)
    assert len(fails) == 1 and "DORA" in fails[0]
```

- [ ] **Step 2: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_audit_failures.py::test_term_rule_flags_bare_but_allows_disambiguated_forms -v`
Expected: FAIL — `cannot import name 'term_rule_failures'`

- [ ] **Step 3a: Implement the helper + use it in `audit.py`** — add the function and replace the bare-DORA block (step 2 of `audit_role`):

```python
def term_rule_failures(rules: list[dict], parts: list[tuple[str, str]]) -> list[str]:
    """A banned bare term is a failure unless an allowed disambiguated form appears
    in a small window around it. Generalizes the cio-only DORA check (spec §3.3)."""
    fails: list[str] = []
    for rule in rules:
        pattern, allow = rule["banned"], rule.get("allow_when", [])
        label = rule.get("label", pattern)
        for fn, txt in parts:
            for m in re.finditer(pattern, txt):
                window = txt[max(0, m.start() - 6):m.end() + 24]
                if any(a in window for a in allow):
                    continue
                snippet = txt[max(0, m.start() - 15):m.end() + 10].strip()
                fails.append(f"{fn}: banned term {label!r} near '...{snippet}...'")
    return fails
```

Replace the existing block:

```python
    # 2. bare DORA
    if rc.dora_rule:
        for fn, txt in parts:
            for m in re.finditer(r"DORA", txt):
                pre = txt[max(0, m.start() - 3):m.start()]
                post = txt[m.end():m.end() + 8]
                if pre.endswith("EU ") or post.startswith(" (DevOps"):
                    continue
                ctx = txt[max(0, m.start() - 15):m.end() + 10].strip()
                fail.append(f"{fn}: bare DORA near '...{ctx}...'")
```

with:

```python
    # 2. role-configured term rules (banned bare terms; e.g. DORA, "PM", OpEx)
    fail += term_rule_failures(rc.term_rules, parts)
```

- [ ] **Step 3b: Replace `dora_rule` with `term_rules` in `config.py`** (dataclass field + `load_role`):

```python
    # Banned-bare-term rules enforced by the audit (spec §3.3). Each: {label, banned,
    # allow_when:[...]}. Replaces the cio-only dora_rule bool.
    term_rules: list[dict] = field(default_factory=list)
```
```python
        term_rules=raw.get("term_rules", []),
```
Remove the `dora_rule: bool` field and its `raw["dora_rule"]` line.

- [ ] **Step 3c: Migrate `cio-framework/role.yaml`** — replace `dora_rule: true` with:

```yaml
term_rules:
  - { label: DORA, banned: "DORA", allow_when: ["EU DORA", "DORA (DevOps"] }
```

- [ ] **Step 3d: Update the synthetic-role fixtures/tests** in `test_audit_failures.py` — in `_BASE_ROLE`, replace `"dora_rule": True,` with:

```python
    "term_rules": [{"label": "DORA", "banned": "DORA", "allow_when": ["EU DORA", "DORA (DevOps"]}],
```

and update `test_bare_dora_context_window_is_anchored_at_start` to match the new message:

```python
    fails = audit_role(_role(tmp_path, body))
    dora = [f for f in fails if "banned term 'DORA'" in f]
    assert dora and "DORA without" in dora[0], fails
```

- [ ] **Step 4: Run the audit suite + cio audit**

Run: `cd tools && python3 -m pytest tests/test_audit.py tests/test_audit_failures.py -v`
Expected: PASS — cio audit clean; DORA still caught, now via term_rules.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/audit.py tools/competency_tools/config.py cio-framework/role.yaml tools/tests/test_audit_failures.py
git commit -m "feat(audit): config-driven term_rules replacing the cio-only DORA check"
```

---

### Task 5: Width/style-safe citation + §14 audit

**Files:**
- Modify: `tools/competency_tools/audit.py`
- Test: `tools/tests/test_audit_failures.py`

- [ ] **Step 1: Write the failing unit test** for a new pure helper

```python
def test_citation_failures_numeric_and_s_id_and_width():
    from competency_tools.audit import citation_failures

    sec14 = "1. A\n2. B\n3. C\n"
    assert citation_failures("numeric", r"^(\d+)\.\s", 3, "see [2] and [3]", sec14) == []
    # S-ID style resolves against an (S-N)-labelled numbered list
    sec14b = "1. (S-1) A\n2. (S-2) B\n"
    assert citation_failures("s-id-padded", r"^(\d+)\.\s", 2, "see [S-01] and [S-02]", sec14b) == []
    # 3-digit citation must not be silently dropped (the old \d{1,2} cap)
    big = "".join(f"{i}. e\n" for i in range(1, 110))
    assert citation_failures("numeric", r"^(\d+)\.\s", 109, "ref [109]", big) == []
    # dangling citation is reported
    assert any("not in Section 14" in f for f in
               citation_failures("numeric", r"^(\d+)\.\s", 3, "ref [9]", sec14))
```

- [ ] **Step 2: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_audit_failures.py::test_citation_failures_numeric_and_s_id_and_width -v`
Expected: FAIL — `cannot import name 'citation_failures'`

- [ ] **Step 3: Implement `citation_failures` + wire it into `audit_role`** — add the helper:

```python
_INLINE_CITE = {
    "numeric": r"\[(\d+)\]",
    "s-id-padded": r"\[S-(\d+)\]",
    "s-id-bare": r"\[S(\d+)\]",
}


def citation_failures(style: str, entry_id_regex: str, source_count: int,
                      whole: str, sec14_text: str) -> list[str]:
    """Style-aware, width-safe citation resolution (spec §3.3). Replaces the
    \\d{1,2}-capped numeric-only checks so cto (109 sources) / cpo (103) and the
    [S-NN]/[S#] styles resolve correctly."""
    fails: list[str] = []
    inline_re = _INLINE_CITE.get(style, _INLINE_CITE["numeric"])
    cites = {int(x) for x in re.findall(inline_re, whole)}
    refs14 = {int(x) for x in re.findall(entry_id_regex, sec14_text, re.M)}
    dangling = sorted(cites - refs14)
    if dangling:
        fails.append(f"citations not in Section 14: {dangling}")
    if len(refs14) != source_count:
        fails.append(f"Section 14 has {len(refs14)} entries, expected {source_count}")
    oor = sorted(n for n in cites if n < 1 or n > source_count)
    if oor:
        fails.append(f"citations out of range: {oor}")
    return fails
```

Replace the numeric-only block in `audit_role` (the `cites`/`refs14`/`dangling`/count lines under comment `# 6.`) with a call that keeps the style-independent unresolved-key leak guard and delegates the rest:

```python
    # 6. citation resolution. Unresolved lowercase keys must not leak (style-independent),
    #    then style/width-safe numeric resolution of the role's inline tokens to §14.
    unresolved = sorted(set(_UNRESOLVED_CITE.findall(whole)) - _CITE_PLACEHOLDERS)
    if unresolved:
        fail.append(f"unresolved citation keys in output: {unresolved}")
    entry_id_regex = rc.references.get("entry_id_regex", r"^(\d+)\.\s")
    fail += citation_failures(
        rc.citation_style, entry_id_regex, rc.source_count,
        whole, _section(_SEC14, [parts[-1][1]]),
    )
```

- [ ] **Step 4: Run the audit suite + cio audit + the synthetic-failure regressions**

Run: `cd tools && python3 -m pytest tests/test_audit.py tests/test_audit_failures.py -v`
Expected: PASS — cio audit clean (49 numeric sources still resolve); the `test_section14_count_not_masked_by_earlier_numbered_list` and `test_out_of_range_citation_is_caught` regressions still pass.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/audit.py tools/tests/test_audit_failures.py
git commit -m "feat(audit): style-aware, width-safe citation + §14 resolution"
```

---

### Task 6: Archetype model + loader

**Files:**
- Create: `tools/tests/fixtures/mini_archetypes.yaml`
- Modify: `tools/competency_tools/models.py`
- Test: `tools/tests/test_models.py`

- [ ] **Step 1: Create the fixture** `tools/tests/fixtures/mini_archetypes.yaml`

```yaml
model_name: Mini Archetypes
intro: A small archetype set for tests.
archetypes:
  - id: A-01
    name: The Builder
    definition: Builds things.
    source_key: itil-4
  - id: A-02
    name: The Scaler
    definition: Scales things.
```

- [ ] **Step 2: Write the failing test** (append to `tools/tests/test_models.py`)

```python
def test_load_archetypes():
    from competency_tools.models import load_archetypes

    a = load_archetypes(FIX / "mini_archetypes.yaml")
    assert a.model_name == "Mini Archetypes"
    assert [x.id for x in a.archetypes] == ["A-01", "A-02"]
    assert a.archetypes[0].name == "The Builder"
    assert a.archetypes[0].source_key == "itil-4"
    assert a.archetypes[1].source_key == ""  # optional, defaults empty
```

- [ ] **Step 3: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_models.py::test_load_archetypes -v`
Expected: FAIL — `cannot import name 'load_archetypes'`

- [ ] **Step 4: Implement in `models.py`** (after the `Crosswalks` block)

```python
@dataclass
class Archetype:
    id: str
    name: str
    definition: str = ""
    source_key: str = ""


@dataclass
class Archetypes:
    model_name: str
    intro: str
    archetypes: list[Archetype]


def load_archetypes(path: Path) -> Archetypes:
    raw = _load(path)
    return Archetypes(
        model_name=raw.get("model_name", ""),
        intro=raw.get("intro", ""),
        archetypes=[Archetype(**a) for a in raw["archetypes"]],
    )
```

- [ ] **Step 5: Run to verify pass**

Run: `cd tools && python3 -m pytest tests/test_models.py::test_load_archetypes -v`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/models.py tools/tests/test_models.py tools/tests/fixtures/mini_archetypes.yaml
git commit -m "feat(models): Archetype roster model + loader"
```

---

### Task 7: Archetype config block + `_shared` archetypes view

**Files:**
- Modify: `tools/competency_tools/config.py` (`RoleConfig.archetypes`), `tools/competency_tools/shared_views.py`
- Test: `tools/tests/test_shared_views.py`

- [ ] **Step 1: Add the `archetypes` field to `RoleConfig`** in `config.py`

```python
    # Optional archetype block (spec §3.1). None for roles without archetypes (cio/cpo/ciso).
    # {view: separate} -> standalone _shared/archetypes.md (cto); {view: embedded} ->
    # the roster folds into the competencies view (coo).
    archetypes: dict | None = None
```
```python
        archetypes=raw.get("archetypes"),
```

- [ ] **Step 2: Write the failing test** (append to `tools/tests/test_shared_views.py`)

```python
def test_render_archetypes_view_lists_every_id_and_model():
    from competency_tools.models import load_archetypes
    from competency_tools.shared_views import render_archetypes_view

    FIX = Path(__file__).parent / "fixtures"
    arch = load_archetypes(FIX / "mini_archetypes.yaml")
    out = render_archetypes_view(arch, {"preamble": "Two archetypes."})
    assert "Two archetypes." in out
    assert "Mini Archetypes" in out
    assert "### A-01 The Builder" in out and "### A-02 The Scaler" in out
    assert "CAP-" not in out
```

- [ ] **Step 3: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_shared_views.py::test_render_archetypes_view_lists_every_id_and_model -v`
Expected: FAIL — `cannot import name 'render_archetypes_view'`

- [ ] **Step 4: Implement `render_archetypes_view` + wire into `write_shared_views`** in `shared_views.py`

```python
def render_archetypes_view(arch, chrome: dict[str, str]) -> str:
    rows = [f"### {a.id} {a.name}\n{a.definition}".rstrip() for a in arch.archetypes]
    return _doc(
        "# _shared/archetypes.md — Locked Archetype Model",
        chrome.get("preamble", "").strip(),
        f"Model: {arch.model_name}." if arch.model_name else "",
        "---",
        "\n\n".join(rows),
    )
```

Add the archetypes branch inside `write_shared_views`, after the three views are built and before the write loop, importing `load_archetypes`:

```python
    if rc.archetypes and "archetypes" in cv:
        from .models import load_archetypes

        arch = load_archetypes(rc.spine_path("archetypes.yaml"))
        rendered = render_archetypes_view(arch, cv["archetypes"])
        if rc.archetypes.get("view") == "embedded":
            views["competencies.md"] = views["competencies.md"].rstrip() + "\n\n" + rendered
        else:
            views["archetypes.md"] = rendered
```

(`load_competencies/load_kpis/load_sources` are already imported at the top of `write_shared_views`.)

- [ ] **Step 5: Run to verify pass + cio unchanged**

Run: `cd tools && python3 -m pytest tests/test_shared_views.py -v`
Expected: PASS — new test green; cio's three-view tests unaffected (cio has no `archetypes` block, so the branch is skipped).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/config.py tools/competency_tools/shared_views.py tools/tests/test_shared_views.py
git commit -m "feat(shared-views): render _shared/archetypes.md from the roster (separate + embedded)"
```

---

### Task 8: Prose citation-integrity gate (canonical-input)

**Files:**
- Modify: `tools/competency_tools/render.py` (positional guard in `apply_citations`), `tools/competency_tools/cli.py` (`_validate_prose_citations` + wire into `validate`)
- Test: `tools/tests/test_render.py`, `tools/tests/test_cli.py`

- [ ] **Step 1: Write the failing render test** (append to `tools/tests/test_render.py`)

```python
def test_apply_citations_raises_on_positional_token():
    with pytest.raises(ValueError) as exc:
        apply_citations("stale [7] ref", {"itil-4": 1})
    assert "positional" in str(exc.value)
    with pytest.raises(ValueError):
        apply_citations("stale [S-07] ref", {})
```

- [ ] **Step 2: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_render.py::test_apply_citations_raises_on_positional_token -v`
Expected: FAIL — no exception raised (positional tokens currently pass through).

- [ ] **Step 3a: Add the positional guard to `render.py`** — add the constant near the other regexes and the check at the top of `apply_citations`:

```python
# A rendered positional citation (numeric [7], or [S-07]/[S7]) — the forms _CITE_KEY
# does NOT match. In canonical prose these are un-migrated citations (spec §3.4).
_POSITIONAL_CITE = re.compile(r"\[(?:S-?)?\d+\]")
```
```python
def apply_citations(text: str, number_map: dict[str, int], style: str = "numeric") -> str:
    positional = sorted(set(_POSITIONAL_CITE.findall(text)))
    if positional:
        raise ValueError(
            f"positional citation token(s) must be source keys, not numbers: {positional}"
        )
    unknown: set[str] = set()
    # ... rest unchanged ...
```

- [ ] **Step 3b: Run the render + oracle suite to confirm cio prose is already key-only**

Run: `cd tools && python3 -m pytest tests/test_render.py tests/test_render_role.py tests/test_oracle_diff.py -v`
Expected: PASS — cio prose carries no positional tokens, so render still succeeds and the diff stays empty.

- [ ] **Step 4: Write the failing validate test** (append to `tools/tests/test_cli.py`)

```python
def test_validate_prose_citations_flags_positional_and_unknown(tmp_path):
    import yaml

    from competency_tools.cli import _validate_prose_citations
    from competency_tools.config import load_role

    (tmp_path / "prose").mkdir()
    (tmp_path / "prose" / "sec.md").write_text(
        "Good [itil-4]. Stale [7] and [S-09]. Typo [foo].", encoding="utf-8"
    )
    role = {
        "id": "t", "title": "T", "version": "v1", "date": "2026-05-29",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 1, "forbidden_dashes": ["—"], "term_rules": [],
        "parts": [{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
        "banners": {"b": "# T\n"},
    }
    (tmp_path / "role.yaml").write_text(yaml.safe_dump(role), encoding="utf-8")
    rc = load_role(tmp_path / "role.yaml")
    problems = _validate_prose_citations(rc, {"itil-4"})
    assert any("[7]" in p and "positional" in p for p in problems)
    assert any("[S-09]" in p and "positional" in p for p in problems)
    assert any("foo" in p and "unknown source" in p for p in problems)
    # the resolvable key produces no problem
    assert not any("itil-4" in p for p in problems)
```

- [ ] **Step 5: Run to verify failure**

Run: `cd tools && python3 -m pytest tests/test_cli.py::test_validate_prose_citations_flags_positional_and_unknown -v`
Expected: FAIL — `cannot import name '_validate_prose_citations'`

- [ ] **Step 6: Implement `_validate_prose_citations` + wire into `validate`** in `cli.py`. Add the helper near `_validate_crosswalks`:

```python
def _validate_prose_citations(rc, source_keys: set[str]) -> list[str]:
    """Canonical-input gate (spec §3.4): board-doc prose must cite only by sources.yaml
    key. The key arm mirrors render's _CITE_KEY/_CITE_PLACEHOLDERS (exactly as strict as
    apply_citations); the positional arm catches [S-NN]/[S#]/[n] tokens apply_citations
    silently passes through — the empty-diff oracle's blind spot."""
    from .render import _CITE_KEY, _CITE_PLACEHOLDERS, _POSITIONAL_CITE

    problems: list[str] = []
    seen: set[str] = set()
    for part in rc.parts:
        for prose_id in part.prose:
            if prose_id.startswith("§") or prose_id in seen:
                continue
            seen.add(prose_id)
            path = rc.prose_path(prose_id)
            if not path.exists():
                continue
            txt = path.read_text(encoding="utf-8")
            positional = sorted(set(_POSITIONAL_CITE.findall(txt)))
            if positional:
                problems.append(f"prose/{prose_id}.md: positional citation token(s) {positional} — must be source keys")
            for key in _CITE_KEY.findall(txt):
                if key not in _CITE_PLACEHOLDERS and key not in source_keys:
                    problems.append(f"prose/{prose_id}.md: cites unknown source [{key}]")
    return problems
```

In the `validate` branch of `main`, load the role config and fold the prose problems in. After `source_keys = ...` and before/with the existing `problems` assignment:

```python
        from .config import load_role

        rc = load_role(role_yaml)
        problems: list[str] = _validate_crosswalks(
            rc_dir, [c.id for c in comp.competencies], source_keys
        )
        problems += _validate_prose_citations(rc, source_keys)
```

- [ ] **Step 7: Run validate tests + cio validate end-to-end**

Run: `cd tools && python3 -m pytest tests/test_cli.py -v && cd /home/guardantix/workspace/vaults/competency-framework && python3 -m competency_tools.cli validate cio`

Wait — run the CLI from `tools/`:

Run: `cd tools && python3 -m pytest tests/test_cli.py -v && python3 -m competency_tools.cli validate cio`
Expected: PASS — new test green; `validate cio` prints the OK line (cio prose is key-only).

- [ ] **Step 8: Commit**

```bash
git add tools/competency_tools/render.py tools/competency_tools/cli.py tools/tests/test_render.py tools/tests/test_cli.py
git commit -m "feat(validate): canonical-input prose citation-integrity gate (spec §3.4)"
```

---

### Task 9: Foundation regression gate + docs (staleness)

**Files:**
- Modify: `tools/README.md`, `CLAUDE.md`
- Verify: full suite + ruff + cio oracle/audit/validate

- [ ] **Step 1: Run the full foundation regression**

Run: `cd tools && python3 -m pytest -q && ruff check .`
Expected: PASS — entire suite green, no lint errors.

- [ ] **Step 2: Run the cio oracle end-to-end** (the regression gate — new code must leave cio clean)

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
cd tools && python3 -m competency_tools.cli render cio && python3 -m competency_tools.cli audit cio && python3 -m competency_tools.cli validate cio
cd /home/guardantix/workspace/vaults/competency-framework && git diff --exit-code -- cio-framework/output/
```
Expected: render prints 3 parts; audit `PASS`; validate `OK`; `git diff` exit 0 (empty). If `cio-framework/role.yaml` shows in `git status` it is only the `dora_rule → term_rules` change from Task 4 — expected.

- [ ] **Step 3: Update `tools/README.md`** — document the new role-generic capabilities. Add a section:

```markdown
## Per-role configuration (role.yaml)

- `citation_style`: `numeric` (`[7]`), `s-id-padded` (`[S-07]`), or `s-id-bare` (`[S7]`).
- `references`: `{ grouped: bool, entry_template: "<str.format with {n}/{title}/{publisher}/{url}/{date}>", entry_id_regex: "<§14 entry-number regex>" }`. Absent = the default numbered, grouped format.
- `term_rules`: list of `{ label, banned: "<regex>", allow_when: ["<allowed form>", ...] }` — a banned bare term not in an allowed disambiguated form fails `audit`.
- `archetypes`: `{ view: separate | embedded }` (omit for roles without archetypes). Roster lives in `spine/archetypes.yaml`; render emits `_shared/archetypes.md` (separate) or folds it into the competencies view (embedded).

`validate <role>` enforces the canonical-input citation gate: every inline citation in `prose/*.md` must be a `sources.yaml` key — no positional `[S-NN]`/`[S#]`/`[n]` survives.
```

- [ ] **Step 4: Update `CLAUDE.md`** — add one sentence to the cio tooling paragraph noting the tooling is now role-generic ahead of migration. After the existing description of the cio commands, add:

```markdown
The `tools/competency_tools` package is role-generic as of Phase 2 Spec 1: `render`/`audit`/`validate` read all run-config from `role.yaml`, including per-role citation styles (`numeric`/`s-id-padded`/`s-id-bare`), the §14 `references` template, `term_rules` (the cio-only DORA check generalized), an optional `archetypes` roster (`spine/archetypes.yaml` → `_shared/archetypes.md`), and a canonical-input prose citation gate in `validate`. cto/cpo/ciso/coo migrate onto this in the same Phase-2 effort; until each lands it keeps its legacy `_shared/_scratch/output` shape and monolithic prompt.
```

- [ ] **Step 5: Commit**

```bash
git add tools/README.md CLAUDE.md
git commit -m "docs: document role-generic tooling (citation styles, term_rules, archetypes, prose gate)"
```

- [ ] **Step 6: Open the Foundation PR**

```bash
git push -u origin arch/phase2-foundation-and-migration
gh pr create --title "Phase 2 (Spec 1) foundation: role-generic tooling for archetypes, citation styles, term rules, prose gate" --body "Implements the foundation of docs/superpowers/specs/2026-05-31-phase2-foundation-and-migration-design.md (§3). Additive + back-compatible: cio render/audit/validate stay clean (regression gate). Migration of cto/cpo/ciso/coo follows as separate per-role PRs."
```

**Foundation acceptance:** full suite + ruff green; `cio` renders/audits/validates clean with an empty `output/` diff.

---

## Phase F — Migration fan-out (recipe + dispatch handoff)

> **Not sequential coding.** Each role is an independent extraction gated by a byte-oracle. Per spec §7 and brief §F, execute this as **`/dispatching-parallel-agents`** — one subagent per role, after the Foundation PR merges. Each subagent owns one role end-to-end and opens one atomic PR off a fresh branch from updated `main`.

### Per-role recipe (identical for cto, cpo, ciso, coo)

Given role `<r>` with the targets in the table below, the subagent:

1. **`spine/sources.yaml`** — extract every source from `<r>-framework/_shared/sources.md` (+ the committed `output/` §14) into ordered groups with a stable lowercase `key` each, **preserving order** so positions reproduce the committed numerals. Capture each entry's verbatim `title`/`publisher`/`url`/`ref_note` so the §14 render is byte-exact.
2. **`spine/kpi-registry.yaml`** — extract the M-registry; author `binding_phrase` only where a metric has a distinctive phrase (optional; empty = skipped).
3. **`spine/competencies.yaml`** — extract C-01.. + domains; author binary `maps_to: [CAP-…]` per competency against `capabilities/capability-library.yaml` (targets must be `active`; the role's `seeded_by` already exists from Plan 1b clustering).
4. **`spine/archetypes.yaml`** — **cto and coo only**: the roster (`A-NN`, name, definition, `source_key`).
5. **`prose/*.md`** — move the `_scratch` section drafts; strip `=== MANIFEST ===` tails; **rewrite every inline citation to its `[source-key]`** (the §3.4 gate proves this — no positional token may remain). Section 4 crosswalks migrate **as prose** (`prose/section4-crosswalks.md`); coo's per-competency archetype-emphasis text and Table C stay in prose.
6. **`role.yaml`** — fill from the table: `citation_style`, `kpi_range`, `competency_range`, `source_count`, `forbidden_dashes`, `term_rules`, `references` (entry_template/grouped/entry_id_regex to reproduce the role's §14), optional `archetypes`, the three Part banners (verbatim from the committed output), and `contract_views` chrome (preambles + orchestration metadata; an `archetypes` chrome block for cto/coo).

### Per-role targets

> **Authority note:** Author `citation_style` and the §14 format from each role's COMMITTED OUTPUT, not its `style.md` — they can diverge (cpo's `style.md` says `[S-NN]` but its output uses `[n]`); the byte-oracle is the arbiter. The audit's §7/§14 slicing is heading-format-tolerant (`slice_section`), so no role.yaml section-heading config is needed even though cto uses `# N)` (H1) and cpo/ciso use `## N)` (H2).

| `<r>` | `citation_style` | comps | kpis | `source_count` | `archetypes` | term_rules (beyond DORA) | §14 `references` notes |
|---|---|---|---|---|---|---|---|
| **cto** | `s-id-padded` | C-01..14 | M-01..32 | 109 | `{view: separate}`, A-01..04 | Platform sense; Architecture sense | grouped; `entry_template: "{n}. (S-{n}) {title}. {url} {marker} Accessed {date}."` where `{marker}` is a per-source field (`[P]` primary ×36 / `[S]` secondary ×16 — NOT a fixed literal); cto adds a `marker` field to each `sources.yaml` entry and a small render extension threads it into `render_references`; `entry_id_regex: "^(\d+)\.\s"` |
| **cpo** | `numeric` | C-01..14 | M-01..30 | 103 | none | "PM" ban (Product/Project Manager, PMM) | plain numbered `[n]` entries (cio-shape) — cpo's committed output uses `[n]` despite `style.md` saying `[S-NN]` |
| **ciso** | `s-id-bare` | C-01..14 | M-01..29 | 36 | none | Spencer-Stuart CISO-archetype caution lives in crosswalk prose | numbered entries `{n}. [S{n}] {title}. {url}` (NOT bulleted); the DEFAULT `entry_id_regex` `^(\d+)\.\s` works |
| **coo** | `numeric` | C-01..14 | M-01..31 | 53 | `{view: embedded}`, A-01..07 (Bennett & Miles) | OpEx vs Operational Excellence; BPM; Operational Resilience; DORA = EU only | default numbered grouped (cio-shape) |

The exact `entry_template`/`grouped`/`entry_id_regex` and term-rule regexes are **tuned against the byte-oracle** — the committed `output/` is the source of truth; adjust until the diff is empty.

### Per-role oracle (the gate — STOP and show the diff)

```bash
cd tools
python3 -m competency_tools.cli render <r>
python3 -m competency_tools.cli audit <r>      # expect: AUDIT RESULT: PASS
python3 -m competency_tools.cli validate <r>    # expect: ... OK  (incl. §3.4 prose gate)
cd .. && git diff --exit-code -- <r>-framework/output/   # expect: empty (modulo declared normalizations)
```

A clean diff is **necessary but not sufficient** — it must be paired with a passing `validate` (the §3.4 gate proves the prose citation rewrite happened). If the diff is non-empty for any non-declared reason, fix the migration; do not widen normalizations.

### Per-role staleness (same branch, per CLAUDE.md)

Regenerate `<r>-framework/_shared/*.md` (now rendered from the spine), update the role's `_scratch/_orchestrator-notes.md` + `output/_RUN-SUMMARY.md`, and update `CLAUDE.md`'s per-role status line. Delete the now-superseded `_scratch` section drafts only after the oracle passes.

### Dispatch handoff

After the Foundation PR merges, invoke **`/dispatching-parallel-agents`** with four subagents (cto, cpo, ciso, coo), each given: this recipe, its row from the targets table, the cio-framework as the worked reference, and the oracle. Review each role's PR against its oracle output before merge.

---

## Self-Review

**Spec coverage:** §3.1 archetypes → Tasks 6–7; §3.2 citation styles + §14 → Tasks 1–3; §3.3 term_rules + width/style audit → Tasks 4–5; §3.4 prose gate → Task 8; §3.5 (not touched) → respected (no prompt-engine/crosswalk-structuring/unification work); §4 recipe + §4.3 oracle → Phase F; §5 maps_to (promotion deferred) → Phase F step 3 + out-of-scope note; §6 staleness → Task 9 + Phase F; §7 execution (foundation PR then parallel) → Task 9 step 6 + Phase F dispatch. No gaps.

**Placeholder scan:** none — every code/test step shows complete content; per-role `entry_template`/regex values that are genuinely oracle-tuned are flagged as such (a migration-time fact, not a plan TODO).

**Type consistency:** `format_citation(style, n)` (Task 1) is used by `apply_citations(text, number_map, style)` (Task 2); `_POSITIONAL_CITE` (Task 8) is shared by `apply_citations` and `_validate_prose_citations` (Task 8); `RoleConfig.references`/`term_rules`/`archetypes` (Tasks 3/4/7) match their consumers in `render_references`/`citation_failures`/`term_rule_failures`/`write_shared_views`; `load_archetypes`→`Archetypes`→`render_archetypes_view` chain (Tasks 6→7) is consistent.
