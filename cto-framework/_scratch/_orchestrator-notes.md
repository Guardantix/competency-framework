# CTO Orchestrator Notes

## Phase 2 (Spec 1) migration — 2026-05-31

cto is migrated from the legacy `_shared/_scratch/output` shape into the canonical
`spine/ + prose/ + role.yaml` shape and is now rendered/audited/validated by
`tools/competency_tools` (the same pipeline as cio). See `output/_RUN-SUMMARY.md` for the
run commands and the oracle results.

What changed:
- **Spine authored** from the committed `_shared/*` + `output/*`:
  `spine/{competencies,kpi-registry,sources,archetypes}.yaml`. Source order + each
  source's verbatim title/url/`sid`/`marker` were preserved so `output/` §14 renders
  byte-exact. Each competency carries a binary `maps_to: [CAP-…]` against the (provisional)
  capability library; `maps_to` is spine-only and never reaches output/ or _shared.
- **Prose** moved into `prose/*.md` (extracted from the committed `output/`, manifests
  stripped, every `[S-NN]` rewritten to its `[source-key]`). cto's committed output
  separates sections with `---` rules + a single blank line, which is incompatible with
  the renderer's two-blank piece-join; Part 1 and Part 2 therefore each render from a
  SINGLE prose file (Section 4 crosswalks live inside `prose/sections1-4.md`, not a
  standalone file), and Part 3 uses `tight_join: true` so its three pieces (§8-13 prose,
  the generated §14, the Limitations note) keep single-blank `---` boundaries.
- **`_shared/*.md` are now rendered views** of the spine + `role.yaml` `contract_views`
  chrome (a softer check than the byte oracle); `_shared/style.md` stays hand-written.
- The former `_scratch/` section drafts (`section3-domain*.md`, `sections-*.md`,
  `qbank*.md`, `section5-and-qbankAB.md`, `section7-kpi.md`) are superseded by `prose/`
  and were deleted after the oracle passed.

cto has no `_dispatch-prompts.md` (it was assembled without committed dispatch scripts).
The legacy `prompts/cto-framework.md` remains the monolithic regeneration entry point
until a prompt delta is authored (Spec 2).

## Term-rule note (read before re-auditing)

style.md section 6 lists three disambiguations. Only **DORA** is encodable as a
containment `term_rule` against the committed oracle: the metrics sense is written
"DORA (DevOps, Four Keys)" and the regulation "EU DORA", while bare "DORA" is used as the
proper name of the DORA research program/report (e.g. "DORA core program", "2025 DORA
edition", "DORA five delivery metrics"). `role.yaml`'s DORA rule enumerates those
program-name forms in `allow_when` so the audit PASSES while still flagging a novel bare
"DORA". The **Platform-sense** and **Architecture-sense** guidance is soft "qualify the
sense" prose, not a never-the-bare-word ban: those words are ubiquitous and legitimately
bare in dozens of places in the committed output, so they cannot be a containment
term-rule without false-failing the byte oracle. They remain prose-level style guidance.
