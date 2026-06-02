# Citation Unification to `numeric` `[n]` — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make all six roles render inline citations as `numeric` `[n]`, deleting the per-role citation-token abstraction while preserving the orthogonal `sid` numbering mechanism (coo) and cto's `[P]`/`[S]` marker.

**Architecture:** Two render-time things differ across roles: the **token format** (`[n]`/`[S-n]`/`[Sn]`) and the **numbering scheme** (positional vs `sid`-decoupled). We unify only the *token format* onto `[n]`. cto and ciso re-render (their `sid` was load-bearing only through the s-id token, so they go positional); coo keeps its `sid` and stays byte-identical; cio/cpo/caio are untouched. We migrate each affected role's data first (machinery intact, suite stays green), then delete the token-style code, then update docs/QA.

**Tech Stack:** Python 3 (`tools/competency_tools` package), `pytest`, YAML spines, a CLI (`python3 -m competency_tools.cli <cmd> <role>`). All tool commands run from the `tools/` directory.

**Spec:** `docs/superpowers/specs/2026-06-02-citation-unification-design.md`. Read it first.

---

## Key facts (verified against the code on 2026-06-02)

- **Prose cites by source KEY** for every role; the inline token is applied at render time by `apply_citations`/`format_citation`. A `validate` gate forbids positional tokens in prose. So prose is **never edited**.
- **`sid` is retained.** `coo` is `numeric` *and* `sid`-decoupled: `eu-ai-act-framework` is at list position 30 but cited `[53]`, and coo's §14 is numbered by `{sid}` (`- **{sid}.**`). Only `cto`/`ciso` drop *their own* `sid` (it was meaningful only via the s-id token). `Source.sid`, `number_map`, `render_references`'s `{sid}`, and `shared_views`'s sid logic all **stay**.
- **The byte oracle** is `tools/tests/test_oracle_diff.py::test_rendered_output_matches_committed_head` — it re-renders cio/coo/cto/cpo/ciso and asserts `git diff` is empty. "Re-freeze" = commit the new cto/ciso output; the test then passes. caio is **not** in this oracle (it only loses a dead input key, so its output cannot change).
- **§14 intro strings describe the s-id scheme** and are rendered into output (cto `[S-07]`; ciso `[S4]`). The normalized-diff guard *blanks* s-id shapes, so it would **mask** a forgotten intro edit — the residue grep (each migration task) is the backstop.

---

## File structure (what changes and why)

**Tooling (`tools/competency_tools/`):**
- `config.py` — drop the `citation_style` field from `RoleConfig` + its `load_role` line.
- `render.py` — `format_citation` → numeric-only; `apply_citations` drops its `style` param; two `render_role` call sites updated. `render_references`, `number_map`, `_POSITIONAL_CITE` unchanged.
- `audit.py` — `_INLINE_CITE` dict removed; `citation_failures` drops its `style` param; call site updated. `entry_id_regex` config + `max(refs14)` logic kept (coo).
- `qa.py` — `citation_label` call drops the `rc.citation_style` arg.
- `shared_views.py` — **unchanged** (serves coo's decoupled numbering).

**Tests (`tools/tests/`):**
- `test_render_role.py` — add the cto marker-preservation test.
- `test_render.py` — rewrite `test_format_citation_styles`, delete `test_apply_citations_styles`, rewrite `test_decoupled_sid_renders_and_cites_consistently` to numeric/coo shape.
- `test_audit_failures.py` — rewrite the two `citation_failures` tests (drop `style` param + s-id arms).
- `test_qa.py` — `[S1]` → `[1]` (lines 329, 633); synthetic role `citation_style` → `numeric`.
- `test_crosswalks.py` — drop `rc.citation_style` from the `apply_citations` call.

**Data / config:**
- `cto-framework/{role.yaml, spine/sources.yaml, spine/crosswalks.yaml}` + re-rendered `output/` + `_shared/`.
- `ciso-framework/{role.yaml, spine/sources.yaml, spine/crosswalks.yaml}` + re-rendered `output/` + `_shared/`.
- `cio`/`coo`/`cpo`/`caio` `role.yaml` — remove the dead `citation_style` key only.

**Docs / QA:**
- `CLAUDE.md`, `tools/README.md`, cto/ciso `_scratch` notes + `output/_RUN-SUMMARY.md`, ciso `_scratch/_qa-*` (re-baseline).

---

## Task 1: Add the cto marker-preservation guard (characterization test)

This passes on the *current* (pre-migration) output too — markers already exist — so it guards the migration end-to-end.

**Files:**
- Test: `tools/tests/test_render_role.py`

- [ ] **Step 1: Establish the clean baseline.**

Run: `cd tools && python3 -m pytest tests/ -q`
Expected: all pass (this includes the byte oracle, proving the renderer reproduces committed output before any edit).

- [ ] **Step 2: Add the marker-count test** at the end of `tools/tests/test_render_role.py`.

```python
def test_cto_section14_preserves_primary_secondary_markers():
    # The [P] (primary, x36) / [S] (secondary, x16) marker is a per-source datum that
    # survives the citation unification (spec section 5.3). Counting in the rendered
    # section 14 is a semantic guard independent of the byte oracle's exact positions.
    from competency_tools.audit import slice_section

    cto = Path(__file__).resolve().parents[2] / "cto-framework"
    written = render_role(cto / "role.yaml")
    part3 = next(p for p in written if "part3" in p.name).read_text(encoding="utf-8")
    sec14 = slice_section(14, [part3])
    assert sec14.count("[P]") == 36
    assert sec14.count("[S]") == 16
```

- [ ] **Step 3: Run the test, expect PASS.**

Run: `cd tools && python3 -m pytest tests/test_render_role.py::test_cto_section14_preserves_primary_secondary_markers -v`
Expected: PASS (cto's current §14 already carries 36 `[P]` + 16 `[S]`).

- [ ] **Step 4: Confirm nothing else moved, then commit.**

Run: `cd tools && python3 -m pytest tests/test_oracle_diff.py -q` (expect PASS) and `git status --short` (expect only the test file modified).

```bash
git add tools/tests/test_render_role.py
git commit -m "test: guard cto's 36 [P] / 16 [S] section-14 markers before citation unification"
```

---

## Task 2: Migrate cto to numeric (data flip; tooling untouched)

The token-style code still exists; setting `citation_style: numeric` makes it render `[n]`, and removing cto's `sid:` lines makes its numbering positional. The whole suite stays green.

**Files:**
- Modify: `cto-framework/spine/sources.yaml` (remove `sid:` lines; reword §14 intro)
- Modify: `cto-framework/role.yaml:5` (citation_style) and its `references` block (entry_template, entry_id_regex)
- Modify: `cto-framework/spine/crosswalks.yaml` (stale comment)
- Re-rendered: `cto-framework/output/*.md`, `cto-framework/_shared/*.md`

- [ ] **Step 1: Snapshot the committed output for the lossless guard.**

```bash
rm -rf /tmp/cit-cto && mkdir -p /tmp/cit-cto
cp cto-framework/output/cto-framework-part*.md /tmp/cit-cto/
```

- [ ] **Step 2: Remove every `sid:` line from cto's spine.**

Run: `sed -i '/^[[:space:]]*sid:[[:space:]]/d' cto-framework/spine/sources.yaml`
Verify: `grep -c '^[[:space:]]*sid:' cto-framework/spine/sources.yaml` → `0`. (`marker:` lines are untouched: `grep -c 'marker:' cto-framework/spine/sources.yaml` → `52`.)

- [ ] **Step 3: Reword the cto §14 intro** in `cto-framework/spine/sources.yaml` to drop the s-id language. Replace the multi-line `intro:` block (the four lines beginning `intro: "Numbered endnotes grouped by source type.`) with this single line:

```yaml
intro: "Numbered endnotes grouped by source type. Inline citations throughout this report use the endnote number (for example [7]); each endnote below is numbered so any inline citation traces directly here. All URLs accessed 2026-05-29. Type: P = primary/official or recognized standards body; S = secondary.\n"
```

(YAML double-quoted line folding collapses the old escaped breaks to single spaces, so the whitespace is equivalent; only the wording changes. Keep the trailing `\n`.)

- [ ] **Step 4: Edit `cto-framework/role.yaml`.** Change the citation style:

```yaml
citation_style: numeric
```

In the `references:` block, change the entry template to drop the `(S-{sid:02d})` label (keep `{marker}`):

```yaml
  entry_template: "{n}. {title}. {url} {marker} Accessed {date}."
```

and **delete** the `entry_id_regex` line (`entry_id_regex: "\\(S-(\\d+)\\)"`) so it falls back to the default `^(\d+)\.\s` (the positional leading number). Update the two explanatory comments above those lines to describe the numeric scheme (no `(S-NN)`, no S-id).

- [ ] **Step 5: Fix the stale comment in `cto-framework/spine/crosswalks.yaml`** — change `Citation keys ([sfia-9], ...) map to [S-NN] at render` to `... map to [n] at render` (comment only; not rendered).

- [ ] **Step 6: Re-render cto.**

Run: `cd tools && python3 -m competency_tools.cli render cto`
Expected: writes the three `output/` parts and the `_shared/*.md` views.

- [ ] **Step 7: Run the lossless transform-and-guard + residue grep.** Save this as `/tmp/guard.py` and run it for cto:

```python
import re, sys, pathlib
def norm(t):
    t = re.sub(r"\(S-\d+\)", "", t)     # cto §14 s-id label
    t = re.sub(r"\[S-?\d+\]", "", t)    # old inline s-id token
    t = re.sub(r"\[\d+\]", "", t)       # new inline numeric token
    t = re.sub(r"[ \t]+", " ", t)       # collapse whitespace the removals leave behind
    return [ln.rstrip() for ln in t.splitlines()]
role, olddir = sys.argv[1], pathlib.Path(sys.argv[2])
new = pathlib.Path(f"{role}-framework/output")
import difflib
changed = []
for f in sorted(olddir.glob("*.md")):
    o = norm(f.read_text()); n = norm((new / f.name).read_text())
    for line in difflib.unified_diff(o, n, lineterm=""):
        if line[:1] in "+-" and line[:3] not in ("---", "+++"):
            changed.append((f.name, line))
for name, line in changed:
    print(name, "|", line)
print("RESIDUAL DIFF LINES:", len(changed))
```

Run (from repo root): `python3 /tmp/guard.py cto /tmp/cit-cto`
Expected: the only residual lines are the §14 **intro** sentence (the reworded "endnote number"/"numbered" text). If any §14 entry body, prose line, or a `[P]`/`[S]` marker appears in the residual diff, STOP — that is unintended drift.

Run the residue grep (from repo root):
`grep -rEn '\[S[-#0-9Nn]+\]|\(S-[0-9N]+\)' cto-framework/output`
Expected: **no matches** (the letter-only `[P]`/`[S]` markers do not match; any stale `[S-07]`/`(S-01)` would).

- [ ] **Step 8: Audit + validate cto.**

Run: `cd tools && python3 -m competency_tools.cli audit cto && python3 -m competency_tools.cli validate cto`
Expected: both PASS.

- [ ] **Step 9: Run the full suite.**

Run: `cd tools && python3 -m pytest tests/ -q`
Expected: all pass (the marker test still reads 36/16; the s-id machinery tests still pass because the token-style code is still present; `test_oracle_diff[cto]` now matches the freshly-rendered, about-to-be-committed output).

- [ ] **Step 10: Commit.**

```bash
git add cto-framework/role.yaml cto-framework/spine/sources.yaml cto-framework/spine/crosswalks.yaml cto-framework/output cto-framework/_shared
git commit -m "cto: migrate inline citations to numeric [n] (drop sid + s-id labels; keep [P]/[S])"
```

---

## Task 3: Migrate ciso to numeric (data flip; tooling untouched)

Same shape as Task 2. ciso has no marker; it also has a stale permutation comment to remove.

**Files:**
- Modify: `ciso-framework/spine/sources.yaml` (remove `sid:` lines; rewrite the stale permutation comment; reword §14 intro)
- Modify: `ciso-framework/role.yaml:5` + its `references` block (entry_template, entry_id_regex)
- Modify: `ciso-framework/spine/crosswalks.yaml` (stale comment)
- Re-rendered: `ciso-framework/output/*.md`, `ciso-framework/_shared/*.md`

- [ ] **Step 1: Snapshot committed output.**

```bash
rm -rf /tmp/cit-ciso && mkdir -p /tmp/cit-ciso
cp ciso-framework/output/ciso-framework-part*.md /tmp/cit-ciso/
```

- [ ] **Step 2: Remove every `sid:` line from ciso's spine.**

Run: `sed -i '/^[[:space:]]*sid:[[:space:]]/d' ciso-framework/spine/sources.yaml`
Verify: `grep -c '^[[:space:]]*sid:' ciso-framework/spine/sources.yaml` → `0`.

- [ ] **Step 3: Replace the stale permutation comment** at the top of `ciso-framework/spine/sources.yaml` (the multi-line block from `# The ciso §14 list is NUMBERED` through `# group label, so this string carries no trailing newline.`) with:

```yaml
# The ciso §14 list is numbered (1., 2., ...) and inline citations use the same
# positional numbers ([1], [2], ...). The committed §14 intro is a single line (one
# blank separates it from the first group label), so the intro string carries no
# trailing newline.
```

- [ ] **Step 4: Reword the ciso §14 intro** in `ciso-framework/spine/sources.yaml` — change the tail of the `intro:` line from `Citations in the text use these IDs (for example [S4]).` to `Citations in the text use these numbers (for example [4]).` The full line becomes:

```yaml
intro: "Numbered sources cited across all three parts, grouped by type. Every URL was verified live on the access date 2026-05-29. More than half are primary or official sources (standards bodies, regulators, and recognized authorities). Citations in the text use these numbers (for example [4])."
```

- [ ] **Step 5: Edit `ciso-framework/role.yaml`.** Change the citation style:

```yaml
citation_style: numeric
```

In the `references:` block, change the entry template to drop the `[S{sid}]` label:

```yaml
  entry_template: "{n}. {title} {url}"
```

and **delete** the `entry_id_regex` line (`entry_id_regex: "\\[S(\\d+)\\]"`) so it falls back to the default. Update the two explanatory comments above those lines to the numeric scheme. (Leave `group_heading_blanks: 0` as-is.)

- [ ] **Step 6: Fix the stale comment in `ciso-framework/spine/crosswalks.yaml`** — change `Citation keys map to [S#] at render time via the sources spine (s-id-bare).` to `Citation keys map to [n] at render time via the sources spine.` (comment only).

- [ ] **Step 6b: Scrub remaining s-id refs from ciso's `_shared/` contract views.** (This closes the gap found during cto's Task 2 — the original residue check covered only `output/`, but `_shared/style.md` and the `contract_views` preamble/notes also carry s-id references that must be eliminated.)
  - **`ciso-framework/role.yaml` `contract_views.sources` preamble** (rendered verbatim into `_shared/sources.md`): change `Cite by the stable **S-ID** (for example \`[S4]\`); reconciliation renders S-IDs into numbered Section 14 endnotes.` to `Cite by the stable **source key** (for example \`[nist-csf]\`); the renderer maps keys to numbered \`[n]\` citations and builds the Section 14 endnotes.`
  - **`ciso-framework/_shared/style.md`** (hand-written; edit directly, NOT re-rendered): change the citation instruction that says `ID from \`_shared/sources.md\` (e.g., \`[S4]\`)` to `source key from \`_shared/sources.md\` (e.g., \`[nist-csf]\`)`. Then scan the whole file for any other `[S<digits>]` token and replace each with its source key (look the key up by the adjacent source name in `spine/sources.yaml`).
  - Ensure the `references` block comments edited in Step 5 leave no `[S#]`/`[S{sid}]`/S-id language behind.

- [ ] **Step 7: Re-render ciso.**

Run: `cd tools && python3 -m competency_tools.cli render ciso`

- [ ] **Step 8: Run the guard + residue grep** (reuse `/tmp/guard.py`, from repo root):

`python3 /tmp/guard.py ciso /tmp/cit-ciso`
Expected: only the §14 **intro** sentence differs.

`grep -rEn '\[S[-#0-9Nn]+\]|\(S-[0-9N]+\)' ciso-framework/output ciso-framework/_shared`
Expected: **no matches** (covers both rendered output AND the `_shared/` contract views, per Step 6b).

- [ ] **Step 9: Audit + validate ciso.**

Run: `cd tools && python3 -m competency_tools.cli audit ciso && python3 -m competency_tools.cli validate ciso`
Expected: both PASS.

- [ ] **Step 10: Full suite, then commit.**

Run: `cd tools && python3 -m pytest tests/ -q` (expect all pass).

```bash
git add ciso-framework/role.yaml ciso-framework/spine/sources.yaml ciso-framework/spine/crosswalks.yaml ciso-framework/output ciso-framework/_shared
git commit -m "ciso: migrate inline citations to numeric [n] (drop sid + s-id labels)"
```

---

## Task 4: Delete the token-style abstraction

Now no role's *output* depends on a non-numeric token. Collapse the code and update the tests that exercised the deleted branches in the same commit (so the suite stays green). `sid`/`marker`/`number_map`/`render_references`/`shared_views` are deliberately left intact.

**Files:**
- Modify: `tools/competency_tools/config.py`, `render.py`, `audit.py`, `qa.py`
- Modify: `cio`/`coo`/`cto`/`cpo`/`ciso`/`caio` `role.yaml` (remove `citation_style` key)
- Modify: `tools/tests/test_render.py`, `test_audit_failures.py`, `test_qa.py`, `test_crosswalks.py`

- [ ] **Step 1: `config.py` — drop the field.** Delete line `    citation_style: str` from the `RoleConfig` dataclass, and delete `        citation_style=raw["citation_style"],` from `load_role`.

- [ ] **Step 2: `render.py` — collapse `format_citation`.** Replace the function (lines 38-45) with:

```python
def format_citation(n: int) -> str:
    """Render a 1-based citation number as the inline token, e.g. 7 -> "[7]"."""
    return f"[{n}]"
```

- [ ] **Step 3: `render.py` — drop the `style` param from `apply_citations`.** Change the signature `def apply_citations(text: str, number_map: dict[str, int], style: str = "numeric") -> str:` to `def apply_citations(text: str, number_map: dict[str, int]) -> str:`, and change the body's `return format_citation(style, number_map[key])` to `return format_citation(number_map[key])`. (Keep the `_POSITIONAL_CITE` guard and the unknown-key raise.)

- [ ] **Step 4: `render.py` — update the two call sites** in `render_role` (drop `, rc.citation_style`):

```python
            return apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map)
```
```python
                    piece = apply_citations(piece, number_map)
```

- [ ] **Step 5: `audit.py` — remove `_INLINE_CITE` and simplify `citation_failures`.** Delete the `_INLINE_CITE = { ... }` dict (lines 71-75). Change the signature `def citation_failures(style: str, entry_id_regex: str, source_count: int, whole: str, sec14_text: str)` to `def citation_failures(entry_id_regex: str, source_count: int, whole: str, sec14_text: str)`, and change `inline_re = _INLINE_CITE.get(style, _INLINE_CITE["numeric"])` to:

```python
    inline_re = r"\[(\d+)\]"
```

(Keep the rest of the function, including the `max(refs14)` range bound — coo's reordered-but-dense ids still satisfy `max == source_count`.)

- [ ] **Step 6: `audit.py` — update the call site.** Change:

```python
    fail += citation_failures(
        entry_id_regex, rc.source_count,
        whole, slice_section(rc.references_section, [parts[-1][1]]),
    )
```

(drop the leading `rc.citation_style,` argument; `entry_id_regex` is still read from `rc.references.get("entry_id_regex", r"^(\d+)\.\s")` on the line above.)

- [ ] **Step 7: `qa.py` — drop the style arg.** Change line 464 `citation_label=format_citation(rc.citation_style, nmap[src.key]),` to:

```python
            key=src.key, citation_label=format_citation(nmap[src.key]),
```

(Keep the `from .render import format_citation, render_role` import.)

- [ ] **Step 8: Remove the dead `citation_style` key from all six role.yamls.**

Run: `sed -i '/^citation_style:/d' cio-framework/role.yaml coo-framework/role.yaml cto-framework/role.yaml cpo-framework/role.yaml ciso-framework/role.yaml caio-framework/role.yaml`
Verify: `grep -rl '^citation_style:' *-framework/role.yaml` → no output.

- [ ] **Step 9: Rewrite the broken token-style tests.**

In `tools/tests/test_render.py`: replace `test_format_citation_styles` (the `format_citation("numeric"|"s-id-padded"|"s-id-bare", ...)` test) with:

```python
def test_format_citation_numeric():
    from competency_tools.render import format_citation

    assert format_citation(7) == "[7]"
    assert format_citation(109) == "[109]"
```

Delete `test_apply_citations_styles` entirely (its numeric case duplicates `test_apply_citations_maps_keys_to_numbers`). Replace `test_decoupled_sid_renders_and_cites_consistently` with the coo-shaped numeric version:

```python
def test_decoupled_sid_renders_and_cites_consistently():
    # coo path: the number is decoupled from list position (sid), rendered as numeric.
    # list numeral can stay positional while the citation number is the sid; the inline
    # token and the §14 label agree end-to-end.
    s = load_sources(FIX / "mini_sources_sid.yaml")  # alpha sid3, bravo sid1, charlie sid2
    cfg = {"grouped": False, "entry_template": "- **{sid}.** {title}, {publisher}. {url}"}
    refs = render_references(s, cfg)
    assert "- **3.** Alpha, Pub A. https://example.org/a" in refs  # sid 3
    assert "- **2.** Charlie, Pub C. https://example.org/c" in refs  # sid 2

    inline = apply_citations("see [alpha] and [charlie]", s.number_map())
    assert inline == "see [3] and [2]"

    from competency_tools.audit import citation_failures

    assert citation_failures(r"^- \*\*(\d+)\.\*\*\s", 3, inline, refs) == []
```

In `tools/tests/test_audit_failures.py`: replace `test_citation_failures_numeric_and_s_id_and_width` with:

```python
def test_citation_failures_numeric_and_width():
    from competency_tools.audit import citation_failures

    sec14 = "1. A\n2. B\n3. C\n"
    assert citation_failures(r"^(\d+)\.\s", 3, "see [2] and [3]", sec14) == []
    # 3-digit citation must not be silently dropped (the old \d{1,2} cap)
    big = "".join(f"{i}. e\n" for i in range(1, 110))
    assert citation_failures(r"^(\d+)\.\s", 109, "ref [109]", big) == []
    # dangling citation is reported
    assert any("not in Section 14" in f for f in
               citation_failures(r"^(\d+)\.\s", 3, "ref [9]", sec14))
```

and replace `test_citation_failures_allows_sparse_s_ids` with the coo decoupled-numeric case:

```python
def test_citation_failures_resolves_decoupled_numeric_ids():
    from competency_tools.audit import citation_failures

    # coo shape: §14 numbered by a decoupled sid via "- **{sid}.**" (53 sits between 29
    # and 30). entry_id_regex reads the bold label; citations resolve against it.
    sec14 = "- **29.** A\n- **53.** B\n- **30.** C\n"
    eid = r"^- \*\*(\d+)\.\*\*\s"
    assert citation_failures(eid, 3, "see [53] and [30]", sec14) == []
    fails = citation_failures(eid, 3, "see [99]", sec14)
    assert any("not in Section 14" in f for f in fails)
```

In `tools/tests/test_qa.py`: change line 329 `== "[S1]"  # s-id-bare, position 1` to `== "[1]"  # numeric, position 1`; change line 633 `and "[S1]" in report` to `and "[1]" in report`; and change the synthetic role's `"citation_style": "s-id-bare",` (line ~44) to `"citation_style": "numeric",` (the key is now ignored, but keep the fixture honest).

In `tools/tests/test_crosswalks.py`: change line 33 `apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map, rc.citation_style)` to:

```python
    rendered = apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map)
```

- [ ] **Step 10: Re-render every role and confirm byte-identical output.**

Run (from `tools/`): `for r in cio coo cto cpo ciso caio; do python3 -m competency_tools.cli render $r; done`
Run (from repo root): `git diff --stat -- '*-framework/output/*part*.md'`
Expected: **empty** (numeric behavior is unchanged by the deletion; cto/ciso already match their Task 2/3 commits, and the four numeric roles — especially **coo** — are untouched). A non-empty coo diff means the `sid` mechanism regressed: STOP.

- [ ] **Step 11: Full suite.**

Run: `cd tools && python3 -m pytest tests/ -q`
Expected: all pass.

- [ ] **Step 12: Confirm no `citation_style` / `_INLINE_CITE` references remain in the package.**

Run: `grep -rnE 'citation_style|_INLINE_CITE' tools/competency_tools/`
Expected: no output.

- [ ] **Step 13: Commit.**

```bash
git add tools/competency_tools cio-framework/role.yaml coo-framework/role.yaml cto-framework/role.yaml cpo-framework/role.yaml ciso-framework/role.yaml caio-framework/role.yaml tools/tests
git commit -m "tools: delete the citation-token-style abstraction (numeric only); keep sid + marker"
```

---

## Task 5: Re-baseline ciso's QA proof

Editing ciso's `role.yaml` + `sources.yaml` changes the QA input-hash manifest, so `qa-report ciso` would flag stale inputs. No externally verifiable fact changed (URLs/titles/claims/dates untouched), so the verdicts in `_qa-findings.yaml` (keyed by source key) carry over — we only regenerate the work-list (new hashes + `[n]` labels) and re-render the report. No live re-verification.

**Files:**
- Re-generated: `ciso-framework/_scratch/_qa-worklist.yaml`, `ciso-framework/_scratch/_qa-research-report.md`

- [ ] **Step 1: Regenerate the work-list.**

Run: `cd tools && python3 -m competency_tools.cli qa-prep ciso`
Expected: prints `qa-prep ciso: N sources ...`. `_qa-worklist.yaml`'s `inputs.files` hashes update and `citation_label` values become `[1]`, `[2]`, … .

- [ ] **Step 2: Re-render + validate the report.**

Run: `cd tools && python3 -m competency_tools.cli qa-report ciso`
Expected: prints `qa-report ciso: PASS -> ...` (input-freshness passes against the just-regenerated work-list manifest — `_qa-findings.yaml` carries no manifest of its own, only per-key verdicts; completeness passes because the source keys are unchanged).
**Fallback:** if `qa-report` fails on a check that depends on a value the citation edit touched (it should not — only labels/hashes moved), fall back to the spec's conservative path: a full live `/research-qa ciso` re-run, then `qa-report ciso`. Flag this to the user before doing a live run.

- [ ] **Step 3: Confirm no s-id labels remain in the QA artifacts and findings are unchanged.**

Run (from repo root):
`grep -rEn '\[S[0-9]' ciso-framework/_scratch/_qa-worklist.yaml ciso-framework/_scratch/_qa-research-report.md`
Expected: no matches.
Run: `git diff --stat ciso-framework/_scratch/_qa-findings.yaml`
Expected: empty (verdicts unchanged). If `_qa-findings.yaml` did change, STOP and reconsider — only the work-list and report should move.

- [ ] **Step 4: Commit.**

```bash
git add ciso-framework/_scratch/_qa-worklist.yaml ciso-framework/_scratch/_qa-research-report.md
git commit -m "ciso: re-baseline QA work-list + report to numeric [n] labels (no fact re-verification)"
```

---

## Task 6: Documentation + comment staleness (same-branch rule)

This is the comprehensive staleness sweep: prose docs, package docstrings/comments, and dead test-fixture keys. **Apply judgment** — fix every reference that now *lies* about the scheme (describes the removed cto-sparse / ciso-permuted sid, or the deleted `citation_style` styles as live), but KEEP references that are still *accurate*: comments describing the validate/render guards that legitimately still *reject* `[S-NN]`/`[S#]`/`[S-07]` as invalid-in-prose forms are correct and stay (e.g. `render.py` `_POSITIONAL_CITE`, `cli.py` positional-token arms), and coo's decoupled-`sid` (`[53]` at position 30) is live and stays.

**Files:**
- Modify: `CLAUDE.md`, `tools/README.md`
- Modify: `tools/competency_tools/*.py` docstrings/comments that now misdescribe the scheme (at least `models.py` `Source.sid` docstring, `config.py` `references` field comment, `shared_views.py` sid comment — see Step 4b)
- Modify: `tools/tests/*` + `tools/tests/fixtures/mini_role.yaml` — remove the now-dead `citation_style` keys from fixture role dicts/yaml (Step 4c)
- Modify (if they reference the citation style): cto/ciso `_scratch/_orchestrator-notes.md`, `output/_RUN-SUMMARY.md`

- [ ] **Step 1: Find every stale citation-style reference.**

Run (from repo root):
`grep -rnE 's-id-padded|s-id-bare|\[S-NN\]|\[S#\]|\[S-?[0-9]|citation_style|permuted|sparse S' CLAUDE.md tools/README.md tools/competency_tools/ tools/tests/ cto-framework/_scratch cto-framework/output/_RUN-SUMMARY.md ciso-framework/_scratch ciso-framework/output/_RUN-SUMMARY.md 2>/dev/null`
This is the work-list. For each hit, decide: does it describe the OLD scheme (fix it) or a still-active guard / coo's live decoupled numbering (keep it)?

- [ ] **Step 2: Rewrite the `CLAUDE.md` citation prose.** Replace the per-role token-style descriptions (cto `[S-NN]`/`s-id-padded`/sparse-`sid`; ciso `[S#]`/`s-id-bare`/permuted-`sid`; "Citation style differs per role"; the `numeric`/`s-id-padded`/`s-id-bare` configurability mentions) with the single-style end-state. The replacement must say, in the project's own voice: **all six roles render inline citations as `numeric` `[n]`; the citation-token-style abstraction (`citation_style`, the s-id `format_citation`/audit branches) was removed; `coo` keeps its decoupled `sid` numbering (e.g. `[53]` at list position 30) under `numeric` style; `cto` retains the `[P]`/`[S]` per-source marker in its §14.** Do **not** delete CLAUDE.md's `sid` / decoupled-numbering explanation — it still describes live behavior (coo). Cross-reference: the brief's `Citation style differs per role` invariant under "Locked contracts" becomes "all roles use `[n]`".

- [ ] **Step 3: Update `tools/README.md`.** Remove `s-id-padded`/`s-id-bare` from the documented `citation_style` options (the key no longer exists); note that inline citations are always `[n]`, that `sid` remains a per-source field for decoupled numbering (coo), and that `marker` remains (cto's `[P]`/`[S]`).

- [ ] **Step 4: Update the cto/ciso `_scratch` notes + `_RUN-SUMMARY.md`** for any hits from Step 1 — change s-id descriptions to the numeric scheme. (These are not byte-oracle'd; `test_oracle_diff` covers only the three part files.)

- [ ] **Step 4b: Refresh package docstrings/comments on RETAINED code that now misdescribe the scheme** (these survived the deletion because they sit on kept code — `sid`/`references`/`shared_views`):
  - **`models.py` `Source.sid` docstring** — currently uses ciso's removed permutation as its example (`"32. [S35] ... 34. [S32]"`). Rewrite so the example is coo's live decoupled numbering (a `sid` like 53 emitted at an earlier list position), since coo is now the sole `sid` user. `sid` itself stays.
  - **`config.py` `references` field comment** — drop "reproduce `[S-NN]`/`[S#]` reference shapes byte-exact" (no role does this now); describe the per-role §14 chrome generically (e.g. coo's bold-label `{sid}` list, cto's `{marker}`).
  - **`shared_views.py` sid comment** (~line 82) — drop "cto's sparse S-ids; ciso's permuted last…"; keep "coo's 53 at position 30" (the one live example).
  - **KEEP unchanged** (still accurate): `render.py` `_POSITIONAL_CITE` comment and the `cli.py` positional-token-guard comments — they correctly describe that `[S-07]`/`[S-NN]`/`[S#]` are now *invalid* forms the prose gate still rejects.

- [ ] **Step 4c: Remove the dead `citation_style` keys from test fixtures.** Several test role dicts / `tools/tests/fixtures/mini_role.yaml` still set `citation_style:` (now silently ignored by `load_role`). From the Step 1 grep, edit each such fixture to drop the key. (Harmless either way, but removes dead config.) Run the suite after — it must still pass (these keys were never read).

- [ ] **Step 5: Verify the docs/comments are consistent and nothing stale remains.**

Run: `grep -rnE 's-id-padded|s-id-bare|\[S-NN\]|\[S#\]|citation_style' CLAUDE.md tools/README.md tools/competency_tools/ tools/tests/`
Expected: no matches (any remaining `sid`/`[S-07]`-shaped mentions should be ONLY the legitimate coo decoupled-numbering explanation or the still-active prose-guard descriptions in `render.py`/`cli.py` — eyeball those; they must read as "now-invalid form the guard rejects", not as a live style).
Then `cd tools && python3 -m pytest tests/ -q` → all pass.

- [ ] **Step 6: Commit.**

```bash
git add CLAUDE.md tools/README.md tools/competency_tools tools/tests cto-framework ciso-framework
git commit -m "docs: update CLAUDE.md/README + code comments + fixtures for single numeric citation style"
```

---

## Final verification (before opening the PR)

- [ ] **Whole suite green:** `cd tools && python3 -m pytest tests/ -q` → all pass.
- [ ] **All roles render clean:** from `tools/`, `for r in cio coo cto cpo ciso caio; do python3 -m competency_tools.cli render $r && python3 -m competency_tools.cli audit $r && python3 -m competency_tools.cli validate $r; done` → every audit/validate PASS.
- [ ] **Byte oracle + four-role regression:** `git diff --stat -- '*-framework/output/*part*.md'` is empty after a fresh render of all roles (cto/ciso already committed; cio/coo/cpo/caio unchanged — coo is the load-bearing proof that `sid` survived).
- [ ] **No residual s-id tokens anywhere in output OR `_shared/`:** `grep -rEn '\[S-?[0-9N#]|\(S-[0-9]' *-framework/output *-framework/_shared` → no matches. Use the **open-ended** pattern (no required closing `]`) so it also catches **range notation** like `[S-44..S-50]`; markers `[P]`/`[S]` are letter-only and excluded by construction. `_shared/` is in scope because `style.md` is hand-written and `contract_views` preambles/notes render into the views (Tasks 2/3), and the open-ended pattern is required because a closing-`]`-anchored grep missed a dangling `[S-29..S-31]` range in a cto NOTE (caught only by the final whole-branch review).
- [ ] **No dead config:** `grep -rnE 'citation_style|_INLINE_CITE' tools/competency_tools/ tools/tests/ *-framework/role.yaml` → no matches (Task 6 strips the dead `citation_style` keys from test fixtures too).
- [ ] **No lying comments:** `grep -rnE 's-id-padded|s-id-bare|sparse S|permuted' tools/competency_tools/` → no matches; any remaining `[S-…]`/`sid` mentions are only coo's live decoupled-numbering or the prose-guard's "now-invalid form" descriptions (eyeball).
- [ ] **Issue housekeeping:** PR body notes it closes **#29 Item 2** and references **#42** (deferred section-heading unification).
