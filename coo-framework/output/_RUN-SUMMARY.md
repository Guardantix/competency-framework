# COO Framework, Run Summary

> **Phase 2 migration (2026-05-31).** coo now lives in the `spine/ + prose/ + role.yaml` shape; its three `output/` parts and `_shared/*.md` views are **rendered** by `tools/competency_tools` (`render coo`) and gated by the byte-oracle (empty `output/` diff) plus `audit`/`validate`/`capabilities validate` — all PASS on the role-generic foundation (Section 4 renders from `spine/crosswalks.yaml`, with per-table `note_header`s and one competency name — C-02 — synced to the spine canonical form; the Bennett and Miles archetype roster is in `spine/archetypes.yaml`, embedded into the competencies view). The legacy `_scratch/_assemble.py` and section drafts are superseded; `prompts/coo-framework.md` is now assembled by the prompt engine (`core + _deltas/coo.md`, via `competency prompt coo`), so regenerate `output/` via `render coo`, not by running the prompt. The run details below describe the original 2026-05-30 authoring run.

**Prepared 2026-05-30. Version 1.0.** Calibration: general and global defaults (industry-agnostic, scale-agnostic, full operating-model spread, weighted across all seven Bennett and Miles archetypes), per the user's confirmed scoping answers. These are stated as labeled assumptions in the Executive Summary (Section 2, Part 1) and can be re-run for a specific sector, scale, operating model, or archetype.

## Pipeline
Contract-first, then parallel fan-out. The orchestrator verified every framework version, regulation status, and load-bearing statistic live (WebSearch and WebFetch) on 2026-05-30, then locked four shared contracts (`_shared/competencies.md`, `kpi-registry.md`, `sources.md`, `style.md`). Seven Opus sub-agents (A to G) then wrote the section drafts in parallel against those contracts. The orchestrator reconciled: assembled the three Parts, built Section 14 from the verified source list, promoted the one new agent-found source to a permanent number, and ran a full mechanical integrity audit.

## Output files and sizes
| File | Sections | Approx words |
|---|---|---|
| output/coo-framework-part1-framework-and-crosswalks.md | 1 to 4 (Snapshot, Executive Summary, the 14 competencies, Crosswalks A to D) | ~9,200 |
| output/coo-framework-part2-assessment-and-metrics.md | 5 to 7 (Rubric, 14-competency Question Bank, 31-metric KPI Library) | ~8,800 |
| output/coo-framework-part3-plans-toolkits-references.md | 8 to 14 plus Limitations (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary, References) | ~5,500 |

Word counts are raw token counts; markdown tables inflate them, so readable prose is roughly 15 to 25% lower. Parts 1 and 2 run above the prompt's target ranges because every one of the 14 competencies, 31 metrics, and the 56-cell crosswalk carries its full mandated structure; the prompt treats budgets as targets, not caps, and the quality checklist prioritizes completeness.

## Coverage and integrity (mechanically verified on the assembled files)
- 14 competencies (C-01 to C-14) in 4 domains, each fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills, "Try this next week").
- 31 KPIs (M-01 to M-31): all referenced by ID in Section 3 and all defined once in Section 7; 10 worked examples (target was 5).
- Citations: 53 sources; every inline `[n]` resolves to a Section 14 entry and every entry is cited at least once (no orphans); no leftover `[NEW-]` tokens.
- Forbidden dash codepoints (horizontal bar, figure dash, minus sign): 0 across all three files (pure ASCII; em-dash and en-dash are now permitted but unused).
- OpEx disambiguation, "operational resilience" as the regime, and "BPM" spelled out: applied throughout. Locked IDs (C, M, A) consistent across all parts.
- At least half of the 53 sources are primary or official (standards bodies, regulators, official journals, peer-recognized research).

## Items to confirm before using with your Board, CEO, or CFO
**Frameworks and regulations to check before reliance (baseline research 2026-05-30; later corrections are noted separately):**
- ISO 9001:2026: sixth edition published 16 September 2026, checked against the ISO catalogue on 2 December 2026. Confirm the organization-specific certification transition separately [3].
- ISO 14001:2026: published 15 April 2026 (4th edition), three-year transition from the 2015 edition [7].
- Baldrige Excellence Framework 2025-2026 edition: reorganized as a maturity-model guide with Maturity Pathways (Establishing, Developing, Maturing); business/nonprofit released fall 2025, education and health care due summer 2026 [16].
- EU AI Act Digital Omnibus: enacted and in force since 27 July 2026. Amended Article 113(c) sets 2 December 2027 for Article 6(2)/Annex III and 2 August 2028 for Article 6(1)/Annex I for the specified high-risk provisions [29][53].
- EU CSRD and CSDDD Omnibus I: Council adopted 24 February 2026; revised ESRS by delegated act targeted for FY2027 application [30][31]. UK SRS S1/S2 published 25 February 2026 for voluntary use [33].
- SCOR Digital Standard v14.0 (2025) [1]; APQC PCF Cross-Industry v7.4 (2024) [2]; EFQM Model 2025 [17].

**Benchmark ranges (Section 7):** where no single primary source publishes a defensible cross-industry figure, the metric is stated qualitatively and tagged `[UNVERIFIED - confirm before use]` with the benchmarking source named (APQC [42], Hackett [43]) rather than given an invented number. Treat those ranges as indicative and calibrate to your sector and your own baseline before quoting them.

**Excluded:** the McKinsey "COO Excellence" article could not be fetched live (it timed out on 2026-05-30), so it is not in the locked source list; the COO-to-CEO pipeline claim is instead anchored on Spencer Stuart [51] (40% of S&P 1500 CEO appointments) and Heidrick & Struggles [52].

## Weakest areas (see the full Limitations and Confidence note at the end of Part 3)
The proprietary-instrument crosswalks are the softest: Table A maps to Korn Ferry's public four-factor level only ([Inferred] throughout, clusters and competencies are gated [50]); Tables B and C are softer than the CIO/CISO equivalents because the COO role has no single published "agenda" and the archetypes describe why a COO is hired, not a competency taxonomy.
