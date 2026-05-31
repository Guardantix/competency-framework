# Orchestrator notes (not a deliverable)

> **Phase 2 migration (2026-05-31).** The committed `output/` was migrated into the canonical `spine/{sources,kpi-registry,competencies,archetypes}.yaml` + `prose/*.md` + `role.yaml` shape and now renders byte-exact via `tools/competency_tools`. These notes are retained as the historical authoring record; `_assemble.py` and the section drafts below are superseded by the spine.

Run date 2026-05-30. Calibration: general / global defaults confirmed by the user (industry-agnostic, scale-agnostic, full operating-model spread, weight across all seven Bennett and Miles archetypes). See style.md Section 1.

## Orchestrator-verified version strings (my own WebSearch/WebFetch, 2026-05-30) -- HIGH confidence
These were verified directly by the orchestrator and override any conflicting sub-agent claim. Source numbers refer to sources.md.
- **ASCM SCOR Digital Standard v14.0 (2025)** [1]. Seven processes: Orchestrate, Plan, Order, Source, Transform, Fulfill, Return. Performance attributes include the added Sustainability/Environmental attribute alongside Reliability, Responsiveness, Agility, Cost, Asset Management Efficiency.
- **APQC PCF Cross-Industry v7.4 (Aug 2024)** [2].
- **ISO 9001** [3]: ISO 9001:2015 is current; ISO/FDIS 9001 reached Final Draft stage in April 2026, publication expected September 2026, three-year transition (to ~2029).
- **ISO 14001:2026 published 15 April 2026** (4th edition) [7]; three-year transition from ISO 14001:2015 (to ~May 2029). NOTE: cite :2026, not :2015. Verified via corroboration (ISO news URL plus TUV SUD/DNV/SGS/BSI).
- **ISO 45001:2018** current [6]; ISO/DIS 45001 revision in ballot, ISO 45001:2027 expected ~mid-2027.
- **ISO 22301:2019** [4]; **ISO 31000:2018** [5]; **ISO 13053:2011** [8]; **ISO 18404:2015** [9]; **ISO/IEC 42001:2023** [10].
- **Baldrige Excellence Framework 2025-2026 edition** [16]: reorganized as a maturity-model improvement guide with three Maturity Pathways (Establishing, Developing, Maturing); business/nonprofit released fall 2025, education and health care due summer 2026.
- **EFQM Model 2025** [17]: three areas (Direction, Execution, Results), seven criteria.
- **EU DORA, Reg (EU) 2022/2554, applies 17 January 2025** [22].
- **UK operational resilience** [23]: FCA PS21/3 + PRA SS1/21; operate important business services within impact tolerances by 31 March 2025.
- **UK Critical Third Parties** [24]: PRA PS16/24 / FCA PS24/16 + SS6/24; final rules 12 Nov 2024, regime effective 1 Jan 2025.
- **UK operational incident and third-party reporting** [25]: PRA PS7/26 / FCA PS26/2; published 18 March 2026, rules in force 18 March 2027.
- **FSB FIRE** [26]: final report 15 April 2025.
- **EU AI Act, Reg (EU) 2024/1689** [29]: Digital Omnibus provisional agreement 7 May 2026 defers high-risk Annex III to 2 Dec 2027, high-risk embedded in Annex I products to 2 Aug 2028, watermarking to 2 Dec 2026. Political agreement, pending formal adoption: state both the original and revised dates with status.
- **EU CSRD / CSDDD Omnibus I** [30][31]: Council adopted 24 Feb 2026; OJ 26 Feb 2026; revised ESRS by delegated act targeted for FY2027 application (voluntary FY2026 option). CSRD first-time application for FYs beginning on/after 1 Jan 2027.
- **ISSB IFRS S1/S2** [32]: issued 26 June 2023, effective annual periods from 1 Jan 2024.
- **UK SRS S1/S2** [33]: final standards published 25 Feb 2026 for voluntary use.
- **EU GPSR, Reg (EU) 2023/988** [37]: applicable 13 Dec 2024. **German LkSG** [38]: in force 1 Jan 2023.
- **Spencer Stuart 2024 CEO Transitions** [51]: COOs/presidents = 40% of S&P 1500 CEO appointments (largest, declining share).
- **Deloitte 2025 GBS Survey** [45]: ~55% of organizations with a global GBS leader achieved over 20% average savings; ~58% have begun or plan a GenAI journey.
- **Korn Ferry Leadership Architect public structure** [50]: four factors (Thought, Results, People, Self), twelve clusters, thirty-eight competencies, plus stallers/derailers (public structure only; instrument proprietary).
- **OSHA TRIR formula** [35]: (recordable cases x 200,000) / hours worked.

## Excluded / flagged
- **McKinsey "COO Excellence: The next generation of leadership"**: could not be fetched live (timed out twice on 2026-05-30), so NOT placed in locked sources.md. If a content agent verifies it live, cite as [NEW-n] for reconciliation.
- **Relied on corroboration rather than direct primary fetch** (official page returned HTTP 403 to automated fetch; corroborated by independent reputable sources on 2026-05-30): iso.org catalog pages [3][4][5][6][8][9][10], EU AI Act Council release [29], CSRD/CSDDD [30][31], WEF FoJ 2025 [41], Gartner SC Top 25 [44], APQC [2][42], BCG [47]. Flag these in the Limitations note for independent confirmation before board use.

## Fan-out plan (content agents, Step 2-3) -- dispatched AFTER all four contracts locked
- Agent A -> _scratch/section3-domainsAB.md : Section 3 tables C-01..C-08 (Domains A + B). ~2,800-3,400w.
- Agent B -> _scratch/section3-domainsCD.md : Section 3 tables C-09..C-14 (Domains C + D). ~2,000-2,600w.
- Agent C -> _scratch/sections1-2.md : Sec 1 Cover and Snapshot, Sec 2 Executive Summary (MUST state locked scope assumptions + 1-line preview of 5-7 failure modes).
- Agent D -> _scratch/sections5-6.md : Sec 5 Assessment Rubric, Sec 6 Question Bank (5-7 Qs x 14 competencies).
- Agent E -> _scratch/section7.md : Sec 7 KPI/OKR Library (expand all 31 metrics M-01..M-31 + >=5 worked examples).
- Agent F -> _scratch/sections8-13.md : Sec 8 90/180 Plan, Sec 9 Operating Model + Benchmarks, Sec 10 Sector/Geo, Sec 11 Board Toolkit, Sec 12 Failure Modes (full), Sec 13 Glossary.
- Agent G -> _scratch/section4-crosswalks.md : Sec 4 Crosswalk Tables A-D (highest integrity sensitivity).
- Section 14 References: orchestrator builds from sources.md in Step 4.

## Assembly map (Step 4)
- Part 1 (output/coo-framework-part1-framework-and-crosswalks.md): Sec 1-4 = sections1-2.md + section3-domainsAB.md + section3-domainsCD.md + section4-crosswalks.md.
- Part 2 (output/coo-framework-part2-assessment-and-metrics.md): Sec 5-7 = sections5-6.md + section7.md.
- Part 3 (output/coo-framework-part3-plans-toolkits-references.md): Sec 8-14 = sections8-13.md + Section 14 (built from sources.md) + Limitations and Confidence note.

## Reconciliation checklist (Step 4)
- Strip each draft's trailing `=== MANIFEST ===` block during assembly.
- Renumber any `[NEW-n]` sources: verify each live, assign the next permanent number after [52], add to Section 14, rewrite the inline citations.
- Grep for the three forbidden dash codepoints (U+2012, U+2015, U+2212); the em-dash (U+2014) and en-dash (U+2013) are allowed. Zero of the forbidden three allowed.
- Every `M-id` reference resolves to its Section 7 definition; KPI IDs only in [M-01..M-31].
- Every `[n]` resolves to a Section 14 entry; no orphan/fabricated entries.
- OpEx (operating expense) vs Operational Excellence disambiguation applied everywhere; no bare "OpEx", "DORA", or ambiguous "BPM".
- Competency IDs/names consistent across all parts; no duplicated failure-mode (Sec 12) or operating-model (Sec 9) content.
- Word budgets roughly met. Write the Limitations and Confidence note into Part 3.
