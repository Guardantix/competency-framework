# Orchestrator notes (not a deliverable)

## Orchestrator-verified version strings (my own WebSearch, 2026-05-29) — HIGH confidence
These were verified directly by the orchestrator and override any conflicting sub-agent claim.

- **ISO/IEC 38500:2024** — Edition 3, published Feb 2024 (NOT the old 2015 edition). Adds AI, cloud, cybersecurity governance, sustainability; aligned to ISO 37000. URL: https://www.iso.org/standard/81684.html
- **SFIA 9** — published October 2024; current; no SFIA 10 exists. Adds AI/ML skills. URL: https://sfia-online.org/en/sfia-9/sfia-9
- **Gartner 2026 CIO Agenda "A.R.T."** — Agile realignment, Risk readiness, Tenacity. PUBLICLY documented. Public stats: 94% of CIOs expect major plan changes within 24 months; only 48% of digital initiatives meet/exceed business targets; "only 18% embrace dynamic off-cycle reprioritization"; "CIOs who proactively manage geo risk 51% more likely to outperform, only 28% do". URLs: https://www.gartner.com/en/articles/cio-agenda ; https://www.gartner.com/en/documents/7061098 . Good for Crosswalk Table C [Public-documented].
- **EU AI Act (Reg (EU) 2024/1689)** — in force 1 Aug 2024; prohibited practices 2 Feb 2025; GPAI obligations 2 Aug 2025; high-risk (Annex III) + most obligations 2 Aug 2026; full roll-out incl. high-risk-in-regulated-products 2 Aug 2027. NOTE: a 2025 "Digital Omnibus" delay was discussed; regulator (Agent 3) to confirm whether 2 Aug 2026 shifted. URL: https://artificialintelligenceact.eu/implementation-timeline/ ; European Parliament: https://www.europarl.europa.eu/RegData/etudes/ATAG/2025/772906/EPRS_ATA(2025)772906_EN.pdf
- **FinOps Framework 2025 "Scopes"** — approved March 2025; Scopes = Public Cloud, SaaS, Data Center (Cloud+ approach extends to private cloud, licensing, AI). FOCUS 1.2. URLs: https://www.finops.org/insights/2025-finops-framework/ ; https://www.finops.org/insights/finops-scope/
- **TOGAF Standard, 10th Edition** — released 25 April 2022; modular (Fundamental Content + Series Guides); 2024-2025 series guides added (Sustainable Information Systems 2024, Architecture Roles and Skills 2024); current. URL: https://www.opengroup.org/togaf/10thedition

## Sub-agent corrections flagged (to fold into sources.md)
- TBM Taxonomy is **v5.0.1** (not v4). TBM Council and FinOps Foundation did **NOT** merge (verify framing).
- DORA (DevOps) metric renamed (failed-deployment recovery time). Latest State of DevOps/DORA report year per Agent 2.
- EDM Council DCAM: v3 (30 Jun 2025) with possible v3.1 point release ambiguity (flag).
- Korn Ferry Leadership Architect public structure: 4 factors / 12 clusters / 38 competencies + stallers/derailers (confirmed by Agent 4).
- EU Accessibility Act: transposition 28 Jun 2022; application 28 Jun 2025 (Agent 3).
- Benchmarks (Agent 5): a "35%" stat attribution to verify; Gartner IT Key Metrics gated; McKinsey date conflicts.

## Fan-out plan (content agents, Step 2-3) — dispatch AFTER sources.md locked
- Agent A -> _scratch/section3-domainsAB.md : Section 3 tables C-01..C-08 (Domains A+B). ~2200-3000w.
- Agent B -> _scratch/section3-domainsCD.md : Section 3 tables C-09..C-14 (Domains C+D). ~1500-2200w.
- Agent C -> _scratch/sections1-2-4.md : Sec 1 Snapshot, Sec 2 Exec Summary (MUST state locked scope assumptions + 1-line preview of 5-7 failure modes), Sec 4 Crosswalks A-D.
- Agent D -> _scratch/sections5-6.md : Sec 5 Assessment Rubric, Sec 6 Question Bank (5-7 Qs x 14 comps).
- Agent E -> _scratch/section7.md : Sec 7 KPI/OKR Library (expand all 30 metrics + >=5 worked examples).
- Agent F -> _scratch/sections8-13.md : Sec 8 90/180 Plan, Sec 9 Operating Model+Benchmarks, Sec 10 Sector/Geo, Sec 11 Board Toolkit, Sec 12 Failure Modes (full), Sec 13 Glossary.
- Section 14 References: orchestrator builds from sources.md in Step 4.

## Assembly map (Step 4)
- Part 1 (output/cio-framework-part1-framework-and-crosswalks.md): Sec 1-4 = sections1-2-4.md + section3-domainsAB.md + section3-domainsCD.md.
- Part 2 (output/cio-framework-part2-assessment-and-metrics.md): Sec 5-7 = sections5-6.md + section7.md.
- Part 3 (output/cio-framework-part3-plans-toolkits-references.md): Sec 8-14 = sections8-13.md + Section 14 (built from sources.md) + Limitations & Confidence note.

## Migrated to spine + tools (2026-05-30)
The cio framework is now driven by the config-driven `tools/competency_tools` package.
- Canonical inputs: `cio-framework/role.yaml` (run-config), `cio-framework/spine/{sources,kpi-registry,competencies,crosswalks}.yaml` (structured spine), `cio-framework/prose/*.md` (manifest-free, citation-keyed section drafts).
- `output/` is RENDERED via `python3 -m competency_tools.cli render cio` (or `make render ROLE=cio`); citations use stable source keys in prose and are numbered at render time, reproducing the committed [1]..[49].
- Mechanical oracle (passing): rendered `output/` is byte-identical to the prior committed output; `audit cio` PASS (now includes the tight KPI phrase→`M-id` binder, ported from `_kpicheck.py` and driven by the spine's per-metric `binding_phrase` — issue #7); `_kpicheck.py` PASS (now a redundant cross-check that reproduces the audit exactly: 111 bindings, 0 mislabels). `_audit.py`'s CHECK-5 swap detector emits 21 adjacency false positives (non-authoritative; confirmed not-real by the tight binder).
- Retained as oracle only: `_assemble.py`, `_audit.py`, `_kpicheck.py`, `_finalcheck.py` (do not run `_assemble.py`/`_finalcheck.py` — they overwrite `output/` from the old drafts).
- Deferred at 1a, now DONE in Plan 1c (see the 1c section below): prompt engine core+delta and `_shared/*.md` view regeneration. Also DONE: tight-binding check consolidation into `audit` (issue #7); `crosswalks.yaml` (issue #8 — see the crosswalk-spine section below). Still deferred: other roles' migration (Phase 2).

## Capability layer (2026-05-30, Plan 1b)
- Built the role-agnostic capability library at `capabilities/capability-library.yaml` (`status: provisional`): 31 capabilities clustered from the five roles' 70 competencies, each `seeded_by` ≥2 distinct roles and anchored to SFIA 9 codes (one capability uses O\*NET for the physical supply-chain/logistics gap SFIA does not cover).
- Authored cio `maps_to` on all 14 competencies in `cio-framework/spine/competencies.yaml` (23 distinct active capabilities; every competency maps to ≥1). Other roles' `maps_to` is Phase 2 (#9).
- `capabilities validate cio` → **PASS (provisional)**, Tier-A enforced (incl. A7 seed-source re-verification and A9 full-corpus coverage), Tier-B listed as DEFERRED. `--promote` correctly FAILS (B2: capabilities reachable from only one role's `maps_to` until other roles migrate) — promotion to `stable` is genuinely gated, not a no-op.
- No board-doc regression: `render cio` output is byte-identical (maps_to is never rendered); `audit cio` PASS incl. the new `_shared/*.md` CAP-* containment scan.
- The library binds the personal layer only once promoted to `stable` (Phase 2); it ships `provisional` here.

## Prompt engine + _shared views (2026-05-30, Plan 1c)
- **Prompt engine (core + delta).** `prompts/cio-framework.md` is now ASSEMBLED, not hand-edited: `competency prompt cio` splices `prompts/_engine/core.md` (role-agnostic methodology: pipeline, integrity rules, dispatch preamble, the 14-section OUTPUT SPEC frame) + `prompts/_deltas/cio.md` (cio seeds: persona, competency candidates, regulatory landscape, benchmark sources, the DORA disambiguation rule, fan-out) + `role.yaml` run-config. `prompts/_engine/templates/` holds the spine/contract authoring template and the sub-agent dispatch skeleton. The assembler errors on any unresolved `{{cfg.*}}`/`{{delta.*}}` placeholder; engine proof is structural, not a byte oracle.
- **_shared views rendered from the spine.** `competency render cio` now also regenerates `_shared/{competencies,kpi-registry,sources}.md` from the spine rows + `role.yaml` `contract_views` chrome (preambles + orchestration metadata: the Section-3 agent assignments, the overlap-resolution summary, the kpi worked-examples note, the orchestrator source NOTES). `competencies.md` and `kpi-registry.md` regenerate byte-identical to the prior committed files; `sources.md` now carries the canonical (terser, more current) spine ref-notes while preserving the integrity rules, DORA disambiguation, and orchestrator NOTES verbatim. `_shared/style.md` stays hand-written.
- **Spine fix:** quoted seven `provenance: "Absorbs candidate #N."` values in `spine/competencies.yaml` — a bare `#` was a YAML comment, silently dropping the candidate number from the rendered view. Output parts are unaffected (provenance is never rendered into `output/`).
- **No board-doc regression:** `render cio` output is byte-identical; `audit cio` PASS (CAP-* containment scan covers the regenerated `_shared/*.md`); full pytest + ruff green.

## Crosswalk spine + Section 4 render (2026-05-30, issue #8)
- **Section 4 is now a rendered spine view, not prose.** `cio-framework/spine/crosswalks.yaml` holds the four crosswalk tables (Korn Ferry, Spencer Stuart, Gartner, open standards) as structured cells `{competency, target, note, confidence, basis, source_key}` plus the author-voice chrome (intro, integrity protocol, closing, and per-table title/preamble/load-bearing) — the same "rows + chrome co-located in YAML" shape `sources.yaml` already uses for the §14 intro. `prose/section4-crosswalks.md` was deleted.
- **Render path:** `role.yaml` part 1 now lists the `§4:crosswalks` generated token (sibling to `§14:generated`) instead of the `section4-crosswalks` prose slice; `render.render_crosswalks` emits the canonical `## 4)` heading (issue #42; was `## Section 4.`) and the tables, then the existing citation pass maps keys → numbers. **Competency labels are looked up from `spine/competencies.yaml`**, so a crosswalk row can never drift from the competency spine. `basis: none` renders the honest "no public basis" / `n/a` trio; `Medium` abbreviates to `Med` per the protocol.
- **Oracle:** `render cio` then `git diff` on the three `output/` parts is **empty** — Section 4 reproduces byte-for-byte. `audit cio` PASS (inline crosswalk citations resolve to §14 through the same key→number pass). New `validate cio` crosswalk checks: every cell resolves to a competency, every mapped cell carries confidence + basis, every `source_key`/inline citation resolves, each table covers all 14 competencies once.
- **Crosswalk Integrity Protocol preserved verbatim:** gated families (A/B/C) map to public structure only, tagged `[Public-documented]`/`[Inferred]`; the 7 "no public basis" cells stay honest gaps. No proprietary content was added — the structuring is a relocation of the committed prose, not a re-authoring.
