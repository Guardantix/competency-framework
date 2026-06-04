# Design: research-QA coverage for `spine/crosswalks.yaml` (issue #35)

- **Date:** 2026-06-04
- **Issue:** #35 — *research-QA: cover spine/crosswalks.yaml (§4 now renders from spine, not prose)*
- **Surfaced by:** Codex review on PR #34 (which moved §4 out of prose into `spine/crosswalks.yaml`).

## Problem

PR #34 moved Section 4 (crosswalk tables) for coo/cto/cpo/ciso out of `prose/*.md` into
`spine/crosswalks.yaml`, rendered via the `§4:crosswalks` part token. The research-QA pipeline
(`tools/competency_tools/qa.py`) was built when §4 lived in prose, so after #34 it no longer
covers Section 4 for any role. The issue names two gaps:

- **Gap (a) — input-freshness (real regression).** `manifest_files` (`qa.py`) hashes only
  `role.yaml`, `spine/sources.yaml`, and `prose/*.md`. `spine/crosswalks.yaml` is *not* hashed,
  so a crosswalk-cell edit after `qa-prep` does **not** trip `validate_run`'s input-freshness
  check — `qa-report` can pass on stale findings. Before #34 the same content lived in prose and
  *was* hashed, so this is a coverage regression introduced by the migration.
- **Gap (b) — claim scanning (lower risk).** `scan_prose_claims` iterates only `prose/*.md`, so a
  `[Volatile]`/`[UNVERIFIED]` tag or dated/percentage figure in a generated §4 row is invisible
  to the work-list.

## Investigation findings

1. **Crosswalk content is overwhelmingly *mappings*, not external benchmarks.** Cells carry
   `competency → target`, a `confidence` rating (High/Med/Low), and a provenance tag
   (`[Public-documented]`/`[Inferred]`). These are the same "internal framework value" class the
   existing `_in_table_row` exclusion already drops, and they render as markdown table rows.
2. **The only external figures in §4 live in free-text chrome and are *restatements* of figures
   already scanned in prose.** The single corpus example is ciso's `load_bearing` line — "69%
   reserve development time; ~3x non-IT stakeholder engagement" cited `[gartner-odm]`. Those exact
   figures already appear in `ciso-framework/prose/sections1-3.md` (the "about 69% of top
   performers" stat is work-list item **PC-002**, cited `[gartner-odm]`). Scanning §4 would
   **duplicate** existing coverage, not extend it.
3. **§4 has no editable prose target for `qa-fix`.** §4 is rendered from structured YAML. The
   whole prose-claim machinery — unique-anchor splice into `prose/*.md`, then re-render — has no
   `prose/*.md` to write to for a §4 claim; `output/*.md` must never be hand-edited and
   `crosswalks.yaml` cells are structured fields. A §4 claim could only ever be **report-only**, a
   strictly weaker contract than the find → verify → validate → **auto-fix** guarantee the
   prose-claim path provides.
4. **`qa-report ciso` already fails** ("role.yaml changed since qa-prep"): PR #44's heading
   unification edited `ciso/role.yaml` (dropping now-redundant `section_heading` overrides only —
   the `qa` block is untouched) without regenerating the committed QA artifacts. So the ciso
   artifacts are already stale and must be regenerated regardless of this change.

## Decision

### Gap (a) — implement (the real fix)

Add `spine/crosswalks.yaml` to `manifest_files` for prose-inclusive scopes (every scope except
`scope == "sources"`), guarded on existence so a role/fixture without a crosswalks file does not
crash and so an *added* crosswalks file is detected as a new manifest key (matching the prose
glob's add/remove/change semantics). This restores the freshness coverage lost in #34: an edit to
a §4 crosswalk cell after `qa-prep` now correctly stales the run.

A manifest change invalidates committed work-lists by design, so **`QA_PREP_VERSION` bumps 4 → 5**
(with a `# 5:` changelog comment in the existing convention).

### Gap (b) — out of scope, with documented rationale

Do **not** add §4/crosswalk claim-scanning. Rationale (recorded in a code comment at the scanner
and in the `research-qa` handbook):

- Crosswalk **cells** are framework *mappings* (target/confidence/provenance), the same internal
  class `_in_table_row` already excludes; they render as table rows and would be excluded even if
  §4 were scanned.
- The only external figures sit in **free-text chrome** and are **restatements of prose figures
  already covered** (ciso 69%/~3x → PC-002, cited `[gartner-odm]`). Scanning §4 duplicates, it
  does not extend.
- §4 is **rendered from structured YAML**, so there is no editable prose anchor for `qa-fix`; a §4
  claim could only be report-only — a weaker contract than the prose-claim path. Bolting on a
  parallel non-prose claim path for zero net coverage fails YAGNI.
- Gap (a) already closes the **real** exposure: a post-prep crosswalk edit now stales the run and
  forces a re-prep + re-verification.

This satisfies the issue's acceptance option: *"explicitly document it as out of scope with the
exclusion rationale."*

## Components touched

- **`tools/competency_tools/qa.py`** — `manifest_files` (add guarded `spine/crosswalks.yaml`
  hash inside the `scope != "sources"` branch); `QA_PREP_VERSION` 4 → 5 + `# 5:` comment; gap (b)
  exclusion note in the scanner docstring.
- **`tools/tests/test_qa.py`** — new test: crosswalks.yaml participates in the manifest for
  prose-inclusive scopes, is omitted for `scope == "sources"`, and an edit changes its hash
  (staleness). Existing tests are unaffected (the fixture writes no crosswalks file, so the guard
  keeps the asserted 3-file set intact).
- **`docs/handbook/research-qa.md`** — manifest inputs now include `spine/crosswalks.yaml`;
  `QA_PREP_VERSION` "currently 5"; a short gap-(b) exclusion paragraph.
- **`docs/handbook/tooling.md`** — `qa-prep` input list gains `spine/crosswalks.yaml`.
- **`ciso-framework/_scratch/_qa-{worklist}.yaml`, `_qa-research-report.md`** — regenerated.
  Findings are re-validated (unchanged: gap (a) changes only the input manifest + version, not the
  scanner's `sources`/`prose_claims` output), and `qa-report ciso` must PASS.

## Findings-regeneration note (acceptance #3)

Gap (a) changes the work-list's `inputs` (manifest + version) but **not** its verifiable content
(`sources` + `prose_claims` are byte-identical, proven by diff). `validate_run` has no recency
gate, and external reality is unchanged, so the committed `_qa-findings.yaml` remains valid
against the regenerated work-list and `qa-report ciso` passes. A live web re-verification would
re-confirm the same findings with fresher timestamps only; it is intentionally **not** run here to
keep the change scoped to the manifest defect (a live re-run can surface unrelated source drift,
which #34/#35 explicitly deferred). This is called out in the PR for transparency.

## Acceptance

- [x] `spine/crosswalks.yaml` participates in the QA input manifest for prose-inclusive scopes
  (gap a).
- [x] Gap (b) explicitly documented as out of scope with the exclusion rationale (code + handbook).
- [x] `QA_PREP_VERSION` bumped 4 → 5; ciso work-list/report regenerated; findings re-validated;
  `qa-report ciso` PASS.
- [x] `make check ROLE=ciso` (pytest + ruff + audit) PASS.

## Out of scope

- §4/crosswalk claim-scanning (gap b — deferred with rationale above; cf. the deferred
  internal-usage classes in #31/#32).
- A fresh live web re-verification of ciso external claims (unnecessary; scanner output unchanged).
- Wiring research-QA into `make check`/CI (it remains standalone, per the handbook).
