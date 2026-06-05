# CPO Framework — Run Summary

This run produced the World-Class Chief Product Officer (CPO) Competency Framework in three parts, following the master prompt and the locked `_shared/` contracts.

## Phase 2 (Spec 1) migration — now rendered from a spine

**As of the Phase 2 migration, the three `output/` parts and the `_shared/*.md` contract views are no longer hand-assembled — they are rendered** by the `tools/competency_tools` package from:
- `cpo-framework/role.yaml` (run-config + the `contract_views` chrome for the `_shared` views),
- `cpo-framework/spine/{sources,kpi-registry,competencies}.yaml` (the structured spine), and
- `cpo-framework/prose/*.md` (the manifest-free, citation-keyed section drafts).

Run `python3 -m competency_tools.cli render cpo` (from `tools/`) to regenerate; `audit cpo` and `validate cpo` check integrity, and `capabilities validate cpo` checks the capability layer. The superseded `_scratch/` section drafts were retired in the migration (cpo never carried committed assembly scripts), so regeneration is render-based only.

The crosswalk tables (Section 4) render from `spine/crosswalks.yaml` for cpo (`## 4)` heading, `note_column: false`, a partial Table C via `full_coverage: false`, per-table postambles, colon-rationale literal tags, and `separator_style: padded`). cpo has no archetype model.

## Output files
- `cpo-framework-part1-framework-and-crosswalks.md` — Sections 1-4.
- `cpo-framework-part2-assessment-and-metrics.md` — Sections 5-7.
- `cpo-framework-part3-plans-toolkits-references.md` — Sections 8-14 + Limitations.

## Contracts honored
- 14 competencies (C-01..C-14), 30 metrics (M-01..M-30), 46 sources.
- Citations numbered [1]..[46]; every inline citation resolves to a Section 14 entry.
- KPI IDs defined once in Section 7 and referenced by ID elsewhere.
- Product-role disambiguation enforced: bare "CPO" always means Chief Product Officer; bare "PM" and bare "DORA" are banned (DORA (DevOps, Four Keys) is M-27; EU DORA is the regulation).
