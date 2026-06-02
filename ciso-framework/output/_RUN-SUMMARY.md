# CISO Framework, Run Summary

> **Phase 2 migration (2026-05-31).** ciso now lives in the `spine/ + prose/ + role.yaml` shape; its three `output/` parts and `_shared/*.md` views are **rendered** by `tools/competency_tools` (`render ciso`) and gated by the byte-oracle (empty `output/` diff) plus `audit`/`validate`/`capabilities validate` — all PASS on the role-generic foundation. Each metric carries an authored `binding_phrase`, so the tight KPI phrase→`M-id` binding check is active across all 29 metrics (parity with cio/coo/cto; 82 bindings, 0 mislabels). ciso exercises the `s-id-bare` `[S#]` citation style with **permuted, list-position-decoupled S-ids** (the §14 list is numbered `1.`-`36.`, but the last five labels are a fixed permutation of list order — ordinals 32-33 carry sids 35-36 and ordinals 34-36 carry sids 32-34), so each source carries an explicit `sid` and the §14 audit reads the `[S#]` label via `entry_id_regex: \[S(\d+)\]`. Section 4 crosswalks render from `spine/crosswalks.yaml` (bare `{id}` cells, `ID`/`Provenance` headers, `separator_style: padded`, generated bare tags), with §1-3 in the renamed `prose/sections1-3.md` joined to the rendered §4 by `piece_blanks: 1`; there is no archetype model. The legacy `_scratch/` section drafts are superseded and removed; `prompts/ciso-framework.md` is now assembled by the prompt engine (`core + _deltas/ciso.md`, via `competency prompt ciso`), so regenerate `output/` via `render ciso`, not by running the prompt. The run details below describe the original 2026-05-29 authoring run.

**Prepared 2026-05-29. Version 1.0.** Calibration: general and global defaults (industry-agnostic, scale-agnostic). These are stated as labeled assumptions in the Executive Summary (Section 2, Part 1) and can be re-run for a specific sector, scale, or operating model.

## Pipeline
Contract-first, then parallel fan-out. The orchestrator verified every framework version, regulation status, and load-bearing statistic live (WebSearch and WebFetch) on 2026-05-29, then locked four shared contracts (`_shared/competencies.md`, `kpi-registry.md`, `sources.md`, `style.md`). Six Opus sub-agents (A to F) then wrote the section drafts in parallel against those contracts. The orchestrator reconciled: assembled the three Parts, built Section 14 from the verified source list, and ran a full mechanical integrity audit.

## Output files and sizes
| File | Sections | Approx words |
|---|---|---|
| output/ciso-framework-part1-framework-and-crosswalks.md | 1 to 4 (Snapshot, Executive Summary, the 14 competencies, Crosswalks A to D) | ~9,400 |
| output/ciso-framework-part2-assessment-and-metrics.md | 5 to 7 (Rubric, 14-competency Question Bank, 29-metric KPI Library) | ~8,000 |
| output/ciso-framework-part3-plans-toolkits-references.md | 8 to 14 plus Limitations (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary, References) | ~6,400 |

Word counts are raw token counts; markdown tables inflate them, so readable prose is roughly 15 to 25% lower.

## Coverage and integrity (mechanically verified on the rendered files)
- 14 competencies (C-01 to C-14) in 4 domains, each fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills, "Try this next week").
- 29 KPIs (M-01 to M-29): all referenced by ID in Section 3 and all defined once in Section 7.
- Citations: 36 sources; every inline `[S#]` resolves to a Section 14 entry; no leftover `[NEW-]` tokens.
- Forbidden dash codepoints (horizontal bar, figure dash, minus sign): 0 across all three files (pure hyphen; em-dash and en-dash are now permitted but unused).
- DORA disambiguation (EU DORA / "DORA (Digital Operational ...")) applied throughout. Locked IDs (C, M) consistent across all parts.
- At least half of the 36 sources are primary or official (standards bodies, regulators, peer-recognized research).

## Items to confirm before using with your Board, CEO, or CHRO
- **Regulatory status:** confirm NIS2 national transposition (varies by member state), EU DORA, EU AI Act phasing, the US SEC disclosure rules, and the proposed (not final) HIPAA Security Rule NPRM against the current official text.
- **Benchmark figures (Section 7):** where no single primary source publishes a defensible figure, the metric is stated qualitatively and tagged `[UNVERIFIED - confirm before use]`. Confirm time-sensitive figures (Verizon DBIR 2025, IBM 2025 breach lifecycle, IANS 2025 budget percentages) against the primary reports before quoting them.

## Weakest areas (see the full Limitations and Confidence Note at the end of Part 3)
The Section 4 crosswalks to Korn Ferry (Table A) and Spencer Stuart (Table B) are the softest, by design: these are proprietary, gated instruments with no public CISO-competency mapping, so every row is `[Inferred]` reasoned alignment to each firm's publicly described structure. Table C (Gartner) is partly anchored to published constructs (ODM, PLA) but its per-competency assignments are inferred.
