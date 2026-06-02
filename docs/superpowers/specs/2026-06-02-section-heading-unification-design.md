# Section-heading unification across all six roles (issue #42)

**Date:** 2026-06-02
**Issue:** #42 ("Unify section-heading conventions across all six roles")
**Parent backlog:** #29
**Related:** `2026-06-02-citation-unification-design.md` (this resolves its deferred "leave headings as-is" thread)

## Problem

Each role's top-level section headings are internally consistent but diverge across roles on two axes — wording and level:

| Role | Section heading | Subsection / competency level | Conforms to `## N)`? |
|---|---|---|---|
| **cpo** | `## N) Title` | `###` / (none; C-xx at `###`) | yes (model) |
| **ciso** | `## N) Title` | `###` / (C-xx at `###`) | yes (model) |
| **cto** | `# N) Title` (**h1**) | `##` / `###` (one level shallow) | wording yes, **level no** |
| **cio** | mixed: §1-3/§7 `## Section N.`, §5/§6 `## Section N` (no period), §8-13 `## Section N:` (colon) | `###` / `####` | no |
| **coo** | `## Section N. Title` | `###` / `####` | no |
| **caio** | `## Section N. Title` (§5 crosswalk, §15 refs) | `###` / `####` | no |

The §4/§5 crosswalk and §14/§15 References headings are *rendered* (the `crosswalks.section_heading` / `references.section_heading` knobs in `role.yaml`, defaulting to the renderer's house style); every other section heading is authored in `prose/*.md`.

## Decision: canonical convention

**`## N) Title`** — h2 section headings, `N)` numbering. (Chosen by the user over `## Section N.`.) Subsections render at `###`, competency/example sub-subsections at `####`. The closing `## Limitations and Confidence Note` (unnumbered) stays h2 in every role, unchanged.

### Where "canonical" lives: the renderer default

The renderer already encodes a house-style **default** for the two rendered headings (`_DEFAULT_CROSSWALKS["section_heading"]`, `_DEFAULT_REF["section_heading"]` in `render.py`), documented as the shape "a new role that sets no block inherits." CLAUDE.md states the same invariant: *"a new role (#6+) inherits the cio defaults and sets no knobs."*

Because the house style itself is changing, we make the **default** the canonical form rather than leaving it at the abandoned `## Section N.` and forcing every role to override. This is the only end state where the documented invariant stays true and a future role inherits the canonical convention by setting nothing.

- `_DEFAULT_CROSSWALKS["section_heading"]`: `## Section 4. Crosswalk Tables` → `## 4) Crosswalk Tables`
- `_DEFAULT_REF["section_heading"]`: `## Section 14. References` → `## 14) References`
- `table_heading_prefix` default stays `###` (crosswalk table titles sit one level under the h2 §4).

Consequence: cio, coo, cto, cpo, ciso set **no** `section_heading` knob (they inherit canonical). Only **caio** overrides, solely because its section *numbers* differ (§5 crosswalk, §15 references), with the new `N)` wording.

`normalize_section4()` and `_SEC4_HDR` (the legacy prose-§4 normalizer, superseded by the `§4:crosswalks` spine token and unused by every role's `normalize: []`) are left untouched — out of the render path, no output effect.

## Change set (per role)

### Engine (`tools/competency_tools/render.py`)
- Flip the two default `section_heading` strings (above); refresh the adjacent comments to describe `## N)` as the house style.

### Engine tests (default-config assertions only; override-config tests unchanged)
- `tests/test_render.py` — default-references assertions (`## Section 14. References` → `## 14) References`).
- `tests/test_render_role.py` — cio part-1 assertion (`## Section 4. Crosswalk Tables` → `## 4) Crosswalk Tables`).
- `tests/test_crosswalks.py` — default-config assertions / fallback string (`## Section 4. Crosswalk Tables` → `## 4) Crosswalk Tables`).
- Untouched: tests that pass an explicit `# 14)` / `## 4)` / `## Section 5.` override (they verify the knobs still plumb through — backward-compat must hold).

### `role.yaml`
- **cio** — none (no references/crosswalks block; inherits the new canonical default).
- **coo** — drop `references.section_heading` (inherit default); keep the other references knobs; no crosswalks block (inherits).
- **caio** — `crosswalks.section_heading`: `## Section 5. Crosswalk Tables` → `## 5) Crosswalk Tables`; `references.section_heading`: `## Section 15. References` → `## 15) References`.
- **cpo** — drop `references.section_heading` and `crosswalks.section_heading` (both equal the new default); keep all other knobs (`entry_template`, group config, `separator_style`, `confidence_display`, …).
- **ciso** — drop `references.section_heading` and `crosswalks.section_heading`; keep other knobs (`competency_header: ID`, `tag_header: Provenance`, `competency_cell`, `separator_style`, …).
- **cto** — drop `references.section_heading` (`# 14)` → inherit `## 14)`); drop `crosswalks.section_heading` (`# 4)` → inherit `## 4)`) and `table_heading_prefix: "##"` (→ inherit `###`); keep `confidence_display` and the references `grouped`/`group_heading`/`entry_template`/`[P]`/`[S]` marker config.

### `prose/*.md` (the editorial sweep)
- **cpo, ciso** — 0 changes (already `## N)`).
- **cio** — 13 section headings `## Section N[.: ] Title` → `## N) Title` (normalizes the period/colon/no-period variants in one pass). `limitations.md` untouched.
- **coo** — 13 section headings `## Section N. Title` → `## N) Title`. `limitations.md` untouched.
- **caio** — 13 *prose* section headings `## Section N. Title` → `## N) Title` (§5 and §15 are rendered, not prose). The document `# The World-Class CAIO …` h1 title and the §2.x subsections stay. `limitations.md` untouched.
- **cto** — de-level the entire heading tree in `sections1-3.md`, `sections5-7.md`, `sections8-13.md` (NOT `limitations.md`): `### X` → `#### X`, `## X` → `### X`, `# N) X` → `## N) X` (the `N)` wording is already correct; only the level shifts). Done as a single pass classifying each line by its *original* prefix (deepest first), skipping fenced code blocks.

### Documentation (staleness is the branch's job)
- **CLAUDE.md** — update cto's crosswalk description `(`# 4)`/`##` headings …)` → `(`## 4)`/`###` headings …)`; add a one-line note that all six roles now use the canonical `## N)` h2 section headings and the renderer default is `## N)`. cpo/ciso quotes (`## 4)`, `## 14)`) are now the canonical form and stay accurate; caio's sentence quotes no stale heading string.
- **`output/_RUN-SUMMARY.md`** — no changes needed: the only summaries that quote a heading (cpo `## 4)`, ciso `## 14) References`) describe the now-canonical form, and the roles whose headings change (cio/coo/caio/cto) don't quote heading formats in their summaries.

## Out of scope (flagged, not lost)
Competency-ID headings carry an inconsistent trailing colon (`#### C-01:` vs `#### C-01`) within and across roles. This is a separate micro-style not covered by the section-numbering axis this issue defines, and the audit's `#{3,4} C-0*(\d+)` check is colon-agnostic. Left for a future pass.

## Verification
Per affected role (cio, coo, cto, cpo, ciso, caio): `render` → `audit` (PASS) → `validate` (PASS). Full `pytest` suite green (including the byte-oracle `test_oracle_diff.py`, which re-passes once the regenerated `output/` is committed). cpo/ciso `output/` should show **zero** diff (their headings were already canonical; only `role.yaml` knobs were dropped).
