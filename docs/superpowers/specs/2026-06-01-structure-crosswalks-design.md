# Structure `crosswalks.yaml` for coo / cto / cpo / ciso

**Status:** Design — approved architecture, pending spec review
**Date:** 2026-06-01
**Precedent:** issue #8 (structured cio's Section 4); foundation spec `2026-05-31-phase2-foundation-and-migration-design.md` §4.2 (`:119`), `:164`, the `:38` archetype-schema fork
**Scope:** oracle-neutral, separable follow-on — the per-role `crosswalks.yaml` structuring deferred in the foundation spec (§8)

---

## 1. Problem

Four roles (coo, cto, cpo, ciso) migrated to the data shape with **Section 4 crosswalks left as prose** — rendered via the `read_prose` path, not the `§4:crosswalks` token. Only **cio** renders Section 4 from a structured `spine/crosswalks.yaml` (issue #8). This spec ports the four roles' crosswalk tables into structured `spine/crosswalks.yaml` so that, like cio:

- competency **labels are looked up from the competency spine** at render time (they cannot drift from the competency the cell maps), for the roles that display names;
- `basis`/`confidence` become **machine-validated** structured fields (the Crosswalk Integrity Protocol in enforceable form);
- Section 4 renders from the spine via the `§4:crosswalks` token instead of hand-maintained prose.

The work is **content-preserving**: each role's committed `output/` Section 4 must reproduce **byte-for-byte** (the byte-oracle the repo leans on). No restyling, no content rewrite.

### 1.1 Why this isn't a clean copy of cio

The four roles diverge from cio's renderer in concrete, byte-level ways. These divergences are **historical artifacts** of each role being authored by an independent research run before any shared §4 template existed — they are each role's *house style*, consistent with the rest of that role's document (e.g. cto's `# 4) Crosswalk Tables` matches its own `# 1)`/`# 2)`/`# 3)` section headings; ciso's bare-ID columns match its terse style). They are **not** principled per-role requirements, and normalizing §4 alone would make it clash with §1–3 of the same document.

The cio renderer (`tools/competency_tools/render.py:render_crosswalks`) hard-codes choices that must become configurable, **each defaulting to cio's current value** so cio re-renders byte-identical (the regression gate):

| Concern | cio (default) | Divergence |
|---|---|---|
| Section heading | `## Section 4. Crosswalk Tables` | coo: same; cpo/ciso: `## 4) Crosswalk Tables`; cto: `# 4) Crosswalk Tables` |
| Table heading prefix | `###` | cto: `##` |
| First column header | `Competency` | ciso: `ID` |
| Tag column header | `Tag` | ciso: `Provenance` |
| Competency cell | `{id} {name}` (name from spine) | ciso: `{id}` only |
| Confidence display | `Medium → Med` | cpo/cto/ciso: keep `Medium` |

Two structural needs go beyond cio's model:

- **Partial-coverage tables.** cpo's Table C maps only 5 of 14 competencies and explains the 9 skips in a prose note. cio's "every table covers all 14 once" validator rule must become a **per-table flag**.
- **Post-table chrome.** cpo has weakness/skipped/derailer notes *between* the table and the load-bearing line; cio only models `preamble` (before) + `load_bearing` (after). Need an optional **`postamble`**, and empty chrome blocks must be **skipped** (cpo has no `integrity_protocol` paragraph; coo/cpo/cto/ciso have no `closing`).

And the genuine fork (resolved during brainstorming):

- **Tag representation — hybrid.** cio *generates* the tag from a `basis` enum. cto/ciso fit that cleanly (bare `[Inferred]`/`[Public-documented]`). coo's tags are **compound** (`[Public-documented] factors [korn-ferry]; alignment [Inferred]` — two labels, citation mid-string) and cpo's are **colon-rationales** (`[Inferred]: business/financial acumen sits in Results…`), neither of which decomposes into cio's builder. **Decision:** keep the generated builder where it fits (cto, ciso); add an optional literal `tag:` override only where it doesn't (coo, cpo). cio is untouched. `basis` stays a required enum on every cell either way.

---

## 2. Architecture

Mirrors the established split the codebase already uses for §14 references — **content in the spine YAML, format chrome in `role.yaml`** (the per-role `references:` block: `section_heading`, `group_heading`, …). This spec is the §4 analog of that already-accepted pattern.

### 2.1 Canonical defaults, legacy-only overrides (the scalability contract)

The per-role `crosswalks:` format knobs are a **bounded legacy-compatibility bridge, not a per-role tax**:

- The knob set is **frozen by the five committed outputs** — it does not grow with role count. Its purpose is to wrap outputs that already exist and cannot change without losing their oracle.
- **New roles (role #6 onward, e.g. caio) inherit the canonical defaults and set no knobs.** A new role has no committed output to preserve, so it is generated straight to the canonical format (the renderer's defaults = cio's style), supplies only its `crosswalks.yaml` *content*, and uses the clean **generated** tag builder (no literal `tag:`). It is byte-exact-by-construction — the renderer *is* the spec.
- The bridge has a **sunset**: when the legacy five are eventually unified to one style (the same trajectory the foundation spec commits to for citation styles — "unification to one style is a separate effort after Phase 2"), the knobs are deleted.

> **Spec intent to carry forward:** the `crosswalks:` block in `role.yaml` is a *legacy override*. New roles leave it empty and conform to the canonical defaults. Do not copy a legacy role's knobs into a new role.

This is also *why* structuring is the scalable choice: prose-per-role is what produced five incompatible §4 styles in the first place; a canonical structured renderer stops new roles from reinventing the format.

### 2.2 Components touched

- **`<role>-framework/spine/crosswalks.yaml`** (new, ×4) — content: `intro`, `integrity_protocol`, `closing`, `tables[]` with `id`, `title`, `target_header`, `preamble`, `load_bearing`, `cells[]`. Same top-level shape as cio's.
- **`<role>-framework/role.yaml`** (×4) — add the `crosswalks:` format block (only the knobs that differ from cio); swap the §4 prose entry in `parts:` for the `"§4:crosswalks"` token.
- **`tools/competency_tools/render.py`** — generalize `render_crosswalks` to read the knobs; literal-tag branch in `_crosswalk_tag`; skip empty chrome blocks; emit `postamble`.
- **`tools/competency_tools/models.py`** — `CrosswalkCell.tag`, `CrosswalkTable.full_coverage`, `CrosswalkTable.postamble`; a `CrosswalksConfig` (or extend `RoleConfig`) for the knobs.
- **`tools/competency_tools/config.py`** — load the `crosswalks:` block with cio defaults.
- **`tools/competency_tools/cli.py`** — `_validate_crosswalks`: honor `full_coverage`; validate literal tags (basis-label present + citations resolve); keep `basis` enum on every cell.
- **Prose:** delete `coo-framework/prose/section4-crosswalks.md` and `cpo-framework/prose/section4-crosswalks.md`; truncate `cto-framework/prose/sections1-4.md` and `ciso-framework/prose/sections1-4.md` at the trailing `---` and **rename each to `sections1-3.md`** (the file now holds §1–3 + the `---`), updating that role's `parts.prose` entry `sections1-4` → `sections1-3`.
- **Tests:** parametrize the §4 oracle across all five roles; unit tests for literal tag, `full_coverage`, `postamble`, skip-empty.

---

## 3. Schema

### 3.1 `crosswalks.yaml` (content)

```yaml
intro: |            # required chrome before the tables
integrity_protocol: |   # optional; omit -> block skipped (cpo/cto have only an intro para)
closing: |          # optional; omit -> block skipped (only cio has one)
tables:
  - id: korn-ferry
    title: "Table A: …"          # the full heading text incl. "Table A:"/"Table A." and any embedded [key]
    target_header: "KF factor (public)"
    note_column: true            # already exists; coo true, cpo/cto/ciso false
    full_coverage: true          # NEW, default true; cpo Table C sets false (maps a subset)
    preamble: |                  # chrome before the table
    postamble: |                 # NEW, optional; chrome between table and load_bearing (cpo notes)
    load_bearing: |              # chrome after the table (the "*Load-bearing …*" line)
    cells:
      - competency: C-01
        target: "Thought"        # mapped construct; may carry inline [key] citations (cto/cpo Table D)
        note: "…"                # one-line note (note_column tables only)
        confidence: High         # High | Medium | Low (canonical; display-mapped at render)
        basis: inferred          # public-documented | inferred | none — REQUIRED on every cell
        # cio builder path (cto, ciso, cio):
        source_key: ""           #   optional source ref inside the generated tag
        basis_note: ""           #   optional trailing rationale in the generated tag
        # literal override path (coo, cpo):
        tag: ""                  # NEW, optional; when set, rendered verbatim (after apply_citations)
```

`CrosswalkCell.mapped` stays `basis != "none"`. The literal `tag` and the builder fields are mutually exclusive in practice (a cell uses one or the other); both still carry `basis`.

### 3.2 `role.yaml` `crosswalks:` block (format; all default to cio)

```yaml
crosswalks:
  section_heading: "## Section 4. Crosswalk Tables"
  table_heading_prefix: "###"
  competency_header: "Competency"
  tag_header: "Tag"
  competency_cell: "{id} {name}"         # ciso: "{id}"
  confidence_display: { High: High, Medium: Med, Low: Low }   # cpo/cto/ciso: identity (Medium)
```

Per-role settings:

- **coo:** none except the tag model is literal (a cell-level concern, not a knob). Defaults match (`## Section 4.`, `###`, Competency/Tag, `{id} {name}`, `Med`).
- **cpo:** `section_heading: "## 4) Crosswalk Tables"`, `confidence_display` identity. `note_column: false` per table.
- **cto:** `section_heading: "# 4) Crosswalk Tables"`, `table_heading_prefix: "##"`, `confidence_display` identity. `note_column: false`.
- **ciso:** `section_heading: "## 4) Crosswalk Tables"`, `competency_header: "ID"`, `tag_header: "Provenance"`, `competency_cell: "{id}"`, `confidence_display` identity. `note_column: false`.

---

## 4. Renderer changes (`render.py`)

1. **`render_crosswalks(cw, comp_names, cfg)`** takes the per-role `crosswalks` config.
   - Emit `cfg.section_heading`; tables as `f"{cfg.table_heading_prefix} {table.title}"`.
   - Header row from `cfg.competency_header` / `table.target_header` / (`Note` if `note_column`) / `Confidence` / `cfg.tag_header`.
   - Competency cell from `cfg.competency_cell.format(id=…, name=comp_names[id])` — `{id}`-only roles never touch the name map, so a missing name cannot break them.
   - Confidence via `cfg.confidence_display.get(value, value)`.
2. **`_crosswalk_tag(cell)`** — `return cell.tag if cell.tag else <existing builder>`. The builder path is byte-unchanged for cio/cto/ciso.
3. **Skip empty chrome blocks.** Build the block list and drop falsy `intro`/`integrity_protocol`/`closing` and per-table `preamble`/`postamble`/`load_bearing` before the `"\n\n".join`, so an omitted block adds no blank line.
4. **`postamble`** rendered as a block between the table and `load_bearing`.
5. `apply_citations` still runs over the whole rendered Section 4 (cell `target`/`note`/`tag` and chrome), unchanged — literal tags carry `[key]` citations that resolve exactly like prose.

Citation handling is unchanged: `[key]` → role's styled token (`[n]`/`[S-NN]`/`[S#]`) via `apply_citations`; positional tokens still raise.

---

## 5. Validator changes (`cli.py:_validate_crosswalks`)

Extends the existing checks (no-op when `crosswalks.yaml` is absent, so unmigrated roles are unaffected):

- `basis ∈ {public-documented, inferred, none}` on **every** cell (unchanged).
- Mapped cells need `confidence ∈ {High, Medium, Low}` and a `target` (unchanged).
- **Literal-tag cells:** the `tag` must contain its basis's label bracket (`[Public-documented]` for `public-documented`, `[Inferred]` for `inferred`); run `check_cites` + the positional-token check on `tag` (it renders into Section 4).
- **Coverage:** when `table.full_coverage` is true, require all competencies once (unchanged); when false, require the cells be a **duplicate-free subset** of valid competency ids (no missing-check). Duplicate check always applies.
- **Chrome citation checks** cover every field that renders into Section 4 and passes through `apply_citations`: intro/integrity_protocol/closing, and per-table **`title`**, preamble, **postamble**, load_bearing — plus cell `target`/`note`/`tag`/`basis_note`. `title` is the newly load-bearing one: cio's validator omitted it (cio titles carry no citations), but coo/cto put `[key]` citations in their titles, so a stale/missing key in a title must fail `validate` here rather than escaping to `render`. Both the unknown-key and positional-token checks apply.

`audit` is unaffected (it scans rendered `output/`, which is byte-identical).

---

## 6. Per-role authoring notes

- **coo** — four tables A–D; **Table C is the archetype→target crosswalk** (A-01..A-07 Bennett & Miles, per foundation `:38` — it rides this schema rather than a Gartner-style table). Literal compound tags. Table titles carry embedded `[key]` citations and use `Table A.`-style periods (content, not a knob). No `closing`. `note_column: true`.
- **cpo** — four tables A–D, `note_column: false`. Literal tags (bare `[Public-documented]`, and `[Inferred]: …`/`[Public-documented]: …` colon-rationales). **Table C `full_coverage: false`** (maps C-08..C-12) with a `postamble` carrying the "Skipped competencies" + "Weakness note" paragraphs; Table A/B carry `postamble` notes too. Only an `intro` (no `integrity_protocol` paragraph). No `closing`.
- **cto** — four tables A–D, `note_column: false`, **generated** tags (bare labels) from `basis`; citations live **in the `target` column** (free text). `# 4)` section heading, `##` table prefix. §4 currently inline in `sections1-4.md` (lines ~432–526) — extract it and **rename the file to `sections1-3.md`** (`parts.prose` becomes `[sections1-3, "§4:crosswalks", …]`); the `---` between §3 and §4 stays as the file's trailing content and is reproduced by `piece_blanks: 1`. No `closing`.
- **ciso** — four tables A–D, `note_column: false`, **generated** bare `[Inferred]`/`[Public-documented]` tags. `ID`/`Provenance` headers, bare-`{id}` cells. Per-table "Blanket rationale" sits in `preamble`; `**Load-bearing citations:**` lines in `load_bearing`. §4 inline in `sections1-4.md` (lines ~522–616) — extract at the trailing `---` and **rename the file to `sections1-3.md`** (`parts.prose` becomes `[sections1-3, "§4:crosswalks", …]`). No `closing`.

---

## 7. Byte-exact gate (the proof — STOP and show the diff)

Per role, after rendering:

1. `python3 -m competency_tools.cli render <role>` → `git diff <role>-framework/output/` is **empty** (no declared normalizations needed — §4 reproduces exactly; citation tokens are identical). For cto/ciso the §4 extraction + `sections1-4.md` → `sections1-3.md` rename must leave Part 1's §1–3 + `---` byte-identical and the regenerated §4 byte-identical (the rename touches only file names + the `parts.prose` id, not output bytes).
2. `python3 -m competency_tools.cli audit <role>` → **PASS**.
3. `python3 -m competency_tools.cli validate <role>` → **PASS** (now exercising the crosswalk schema: every cell resolves, basis/confidence present, literal tags consistent, coverage honored).
4. **cio regression gate:** `render cio` diff empty + `audit`/`validate cio` PASS — the generalization must not perturb the proven role.

Tests:

- Parametrize the existing `test_crosswalks.py::test_rendered_crosswalks_match_committed_section4` across all five roles (each role's rendered §4 == the §4 slice of its committed `output/`).
- Unit tests: literal-tag passthrough, `full_coverage: false` subset, `postamble` placement, empty-chrome-skip, `{id}`-only competency cell, identity `confidence_display`.
- **Negative validation test (Codex finding):** a `table.title` carrying a missing/stale citation key — and one carrying a positional token (`[7]`/`[S-07]`) — makes `validate` fail. Guards the gap where cited titles render into §4 but were not schema-checked.

A clean diff is necessary but not sufficient — it is paired with passing `validate` (the §3.4 canonical-input posture), so a stale token can't masquerade as a clean migration.

---

## 8. Staleness (same-branch rule)

Updated before the PR opens, in this branch:

- **`CLAUDE.md`** — the four roles now render Section 4 from `spine/crosswalks.yaml` via the `§4:crosswalks` token (no longer prose); cto/ciso have §4 lifted out of their now-renamed `sections1-3.md`; drop cto's "standalone `section4-crosswalks.md` is a deferred cleanup" note and the "Section 4 crosswalks as prose" statements for these roles; record that all five roles now structure §4.
- **Filename references** — any mention of cto/ciso `sections1-4.md` in `_RUN-SUMMARY.md` / `_scratch/_orchestrator-notes.md` updates to `sections1-3.md`. (The QA prep prose scanner globs `prose/*.md`, so the rename is transparent there; `QA_PREP_VERSION` is unaffected.)
- **`tools/README.md`** — document the `crosswalks:` `role.yaml` block, the cell `tag`/`full_coverage`/`postamble` additions, and the **canonical-default / legacy-override** intent.
- Each migrated role's **`_RUN-SUMMARY.md`** / `_scratch/_orchestrator-notes.md` where they describe §4 as prose.
- **`_shared/*` is unaffected** — crosswalks do not render into the `_shared` views.

---

## 9. Sequencing

One branch, in dependency order:

1. **Generalization** (`models`/`config`/`render`/`cli` + the six default knobs) lands with **cio re-rendering byte-identical** (regression gate) — no role data yet.
2. **Four role data PRs** authored against it — `crosswalks.yaml` + `role.yaml` wiring + prose deletion/truncation — each gated by its own empty `output/` diff + `audit`/`validate` PASS.

Can ship as one cohesive PR (the task is a single scoped unit) or split into generalization-then-four if per-role review is preferred. cto and ciso (inline extraction) are the higher-risk migrations and worth doing first as the schema's hardest cases.

## 10. Out of scope

- Restyling/unifying the five roles to one §4 format (a separate post-migration effort, like citation unification).
- Structuring anything beyond Section 4.
- Prompt deltas for the four roles (authored only when a role is regenerated).

## 11. Implementation notes (deviations from this spec)

Two engine additions surfaced during the data migrations and were folded in as further legacy-override knobs (each defaulting to cio so the regression gate held):

- **Per-table `note_header`** (spine field on `CrosswalkTable`, default `"Note"`). coo's note columns are `Alignment note` (Tables A/B/D) and `How it re-weights` (Table C) — two different headers within one role — so the header had to be per-table in the spine (alongside `target_header`), not a role-level `crosswalks:` knob. cio/cto/cpo/ciso omit it.
- **`separator_style` knob** (`crosswalks:` block, `compact` default / `padded`). cpo and ciso's committed §4 outputs use hand-formatted separators whose dash run matches each header cell's inner width (`len(header)+2`); `compact` (cio/coo/cto) emits `|---|`. The renderer derives the separator from the shared header-cell list, so the knob is the only addition needed.

Two **competency-name reconciliations** amended the byte-exact premise for the name-rendering roles (the spine is canonical — its names match the §1-3 headings — and the old §4 prose carried stale copies; rendering §4 from the spine corrects them, which is the "labels can't drift" integrity working as intended):

- **coo**: one name (C-02 → `…Second-in-Command Effectiveness`), corrected in §4 and the lone stale part-2 matrix row. User-approved.
- **cto**: six abbreviated names (C-02, C-06, C-09, C-11, C-12, C-14) reconciled to the spine canonical forms across §4 (24 cells) and the part-2 coverage matrix (5 rows). User-approved "full reconcile."

cpo and ciso migrated fully byte-identical (cpo's prose names already matched the spine; ciso renders bare `{id}` cells, so no name can drift).
