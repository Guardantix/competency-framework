# NOTE (Plan 1c, 2026-05-30): the canonical dispatch pattern now lives in the prompt engine —
# the shared preamble + per-section fan-out are generated into `prompts/cio-framework.md` from
# `prompts/_engine/core.md` (§0.3 + the dispatch skeleton in `prompts/_engine/templates/`) and the
# `fanout` block of `prompts/_deltas/cio.md`. The locked registry is 31 metrics (M-01..M-31); the
# `_shared/*.md` contracts are now rendered from the spine via `competency render cio`. The text
# below is the ORIGINAL run record (it predates M-31 and the engine) — kept for provenance, not as
# the source of truth for a re-run.
#
# Content-agent dispatch prompts (Step 2-3). Dispatch all 7 (A-G) in parallel AFTER sources.md is locked. Model: opus (inherit). subagent_type: general-purpose. Before dispatch, replace __RANGE__ in the shared preamble with the highest source number in the locked sources.md.
# Files produced: A=section3-domainsAB.md, B=section3-domainsCD.md, C=sections1-2.md, D=sections5-6.md, E=section7.md, F=sections8-13.md, G=section4-crosswalks.md.
# Assembly: Part1 = sections1-2.md + section3-domainsAB.md + section3-domainsCD.md + section4-crosswalks.md (Sec1-4). Part2 = sections5-6.md + section7.md (Sec5-7). Part3 = sections8-13.md + Section14(orchestrator) + Limitations (Sec8-14).

## SHARED PREAMBLE (prepend to every agent A-F)

You are a content sub-agent writing part of a world-class CIO competency framework. The orchestrator has LOCKED four shared contracts. READ ALL FOUR IN FULL before writing anything:
1. /home/guardantix/workspace/vaults/competency-framework/cio-framework/_shared/competencies.md  (14 locked competencies C-01..C-14 in 4 domains; use these IDs/names EXACTLY)
2. /home/guardantix/workspace/vaults/competency-framework/cio-framework/_shared/kpi-registry.md  (30 locked metrics M-01..M-30; reference by ID only)
3. /home/guardantix/workspace/vaults/competency-framework/cio-framework/_shared/sources.md  (master verified source list; cite ONLY from here using [n])
4. /home/guardantix/workspace/vaults/competency-framework/cio-framework/_shared/style.md  (binding style + integrity rules; obey all)

NON-NEGOTIABLE RULES:
- STANDARD DASHES ONLY: the plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. (Checked mechanically.)
- Use ONLY the locked competency IDs/names and KPI IDs. Never invent or rename. Reference KPIs by ID (e.g., M-12) with a leading/lagging note; NEVER redefine a metric formula (that is Section 7 only).
- Cite ONLY from sources.md using bracketed numbers [n]. The VALID CITATION RANGE is [1] to [__RANGE__] (these are the only numbers that exist). Do NOT cite a number outside this range.
- DO NOT EDIT OR APPEND TO sources.md. (Six agents run concurrently; a shared write would corrupt the file.) If you genuinely need a source that is not in the valid range, you MUST fetch it live this session (WebSearch + WebFetch), confirm it resolves, then (a) cite it inline as [NEW-1], [NEW-2], etc., and (b) record it in your manifest under "New sources" with the full verified URL, publisher, date, and access date 2026-05-29. The orchestrator will assign it a permanent number during reconciliation. NEVER fabricate a URL, date, or statistic. Tag any claim you cannot verify live as [UNVERIFIED - confirm before use]. A tagged gap is rewarded; a fabricated citation is a critical failure.
- DORA disambiguation: never write bare "DORA". Use "DORA (DevOps, Four Keys)" for the DevOps delivery metrics, "EU DORA (Digital Operational Resilience Act)" for the EU regulation.
- Crosswalk Integrity Protocol for Korn Ferry / Spencer Stuart / Gartner: map only to PUBLICLY documented structure, paraphrase within fair use, reproduce NO proprietary definitions/lists, tag every mapping Confidence High/Med/Low + [Public-documented] or [Inferred].
- Tone: board-ready, concise, substantive, zero fluff. Proficiency and differentiators expressed as OBSERVABLE OUTCOMES, not adjectives. Second person ("you") for coaching moments only.
- Scope assumptions (general-enterprise defaults, the user did not specify): industry-agnostic (sector specifics only in Section 10), scale-agnostic (benchmarks as ranges mid-market to Fortune 500), cover all operating models (federated/hybrid as reference default), balanced run-the-business and transform-the-business mandate (note weighting shifts).
- De-dup by reference: do not duplicate content owned by another section; cross-reference instead (e.g., "see Section 9", "see Section 12").

OUTPUT INSTRUCTIONS:
- Write your section(s) to the named _scratch file using the Write tool. Clean markdown, ## and ### headings, tables that render.
- After each crosswalk table and each metric block, list the 3 to 5 most load-bearing citations (publisher, year, access date).
- At the very END of your file append:
=== MANIFEST ===
File: <path>
Sections covered: <list>
Competency IDs used: <list>
KPI IDs referenced: <list>
New sources (cited inline as [NEW-n]; full entry Title | Publisher | URL | date | access 2026-05-29, or "none"):
[UNVERIFIED] items: <list, or "none">
Approx word count: <n>
- Your final chat message (the return value) must be ONLY the manifest block above, not the whole file.

---

## AGENT A ASSIGNMENT
Write Section 3 competency tables for Domain A (C-01, C-02, C-03, C-04) and Domain B (C-05, C-06, C-07, C-08): eight tables. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section3-domainsAB.md . Target ~2,400-3,200 words total.
For EACH of the 8 competencies, produce a compact subsection (### C-0X Name) with:
- Definition (1-2 lines, may reuse/refine the contract definition).
- Proficiency levels: Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific OBSERVABLE behaviors per level (a markdown table works well).
- Evidence signals: artifacts/outcomes (board and CEO/CFO feedback, audit/regulator outcomes, value/benefits reports, delivery/reliability metrics, program-health indicators).
- KPIs/OKRs: reference the 3-5 metric IDs from that competency's "Primary KPI refs" line in competencies.md (by ID, with leading/lagging note). Do NOT redefine.
- Anti-patterns: 2-3 competency-specific failure behaviors (not the Section 12 list).
- Practice drills: a 30-60 day micro-habit to advance one level.
- "Try this next week:" a one-line callout.
Open with a 2-3 sentence intro to Domains A and B. Use citations [n] from sources.md where you assert a framework, standard, or benchmark (TOGAF, TBM, FinOps, SFIA, MIT CISR, Gartner, etc.).
DRAW A CRISP BOUNDARY between C-01 and C-03 to avoid redundancy: C-01 Enterprise Technology Strategy = setting direction, the roadmap, and the technology bets (the "where and why"); C-03 Digital Transformation and Innovation = EXECUTING new digital business models and running the innovation/experimentation portfolio (the "build and prove"). Strategy decides the bets; transformation delivers them. Keep behaviors, evidence, and anti-patterns non-overlapping between the two.

## AGENT B ASSIGNMENT
Write Section 3 competency tables for Domain C (C-09, C-10, C-11) and Domain D (C-12, C-13, C-14): six tables. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section3-domainsCD.md . Target ~1,800-2,400 words total.
Same per-competency structure as Agent A (Definition; Proficiency Practitioner->Advanced->Expert->World-Class with 2-3 observable behaviors each; Evidence signals; KPIs/OKRs by ID from each competency's Primary KPI refs; 2-3 Anti-patterns; Practice drills; "Try this next week").
CRITICAL cross-references (do NOT duplicate): C-09 operating-model patterns/benchmarks live in Section 9 (cross-ref). C-13 regulation catalogue lives in Section 10 (cross-ref). C-12 security is governance/partnership with the CISO, referenced via NIST CSF 2.0 / ISO/IEC 27001:2022, not re-derived. Use DORA (DevOps, Four Keys) correctly in C-09. Open with a 2-3 sentence intro to Domains C and D. Cite [n] from sources.md.

## AGENT C ASSIGNMENT
Write Sections 1 and 2 ONLY (Section 4 is now Agent G). Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/sections1-2.md . Target ~750-1,000 words total.
- Section 1 Cover and Snapshot (~300-400w): Title ("The World-Class CIO Competency Framework"), version (v1.0), date (2026-05-29). A 5-7 bullet definition of "world-class CIO". 8-12 differentiators expressed as OBSERVABLE OUTCOMES (value realized, delivery performance via DORA (DevOps, Four Keys), cost-to-value, stakeholder trust, talent/maturity), not adjectives. Cite [n] where you assert a benchmark or framework.
- Section 2 Executive Summary (~400-600w): 6-10 key-finding bullets. What changes across scale (mid-market vs Fortune 500), operating model (centralized/federated/business-unit-aligned/product-and-platform), and mandate (run vs transform). EXPLICITLY STATE THE LOCKED SCOPE ASSUMPTIONS (industry-agnostic, scale-agnostic, all operating models with federated/hybrid default, balanced run-and-transform mandate) as labeled assumptions, since the user did not specify them. End with a ONE-LINE preview naming the 5-7 failure modes (full detail deferred to Section 12; do not expand here). You may reference competency IDs/domains. Cite [n] for any market claim.

## AGENT G ASSIGNMENT (crosswalks; highest integrity sensitivity)
> Note (issue #8): cio's Section 4 is now a **structured spine view**, not prose. The cells, tags, and chrome live in `cio-framework/spine/crosswalks.yaml` and render via the `§4:crosswalks` token; `_scratch/section4-crosswalks.md` and `prose/section4-crosswalks.md` are retained/removed only as history. A re-run authors the YAML cells (each carries `confidence` + `basis`, `basis: none` for "no public basis"), not a prose file; the integrity rules below still bind.

Write Section 4 Crosswalk Tables ONLY. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section4-crosswalks.md . Target ~900-1,300 words.
INTEGRITY IS THE POINT OF THIS SECTION. Korn Ferry, Spencer Stuart, and Gartner are proprietary, gated instruments. The grader REWARDS BLANK / "no public basis" CELLS OVER INVENTED ONES. Do not invent cluster names, archetype names, or codes to fill a row. Every mapped cell MUST carry: (1) a one-line alignment note, (2) Confidence High/Med/Low, and (3) EITHER `[Public-documented]` with the sources.md citation number that documents that public structure, OR `[Inferred]` with a one-line rationale. If the public structure does not support a mapping for a given competency, write "no public basis" in that cell rather than inventing one.
Produce four tables mapping all 14 competencies (C-01..C-14):
- Table A: Competency -> Korn Ferry Leadership Architect PUBLIC structure (the publicly documented four factors and twelve clusters, and the stallers/derailers concept; do NOT reproduce the proprietary 38-competency definitions) -> note + Confidence + tag. Map to factors/clusters, not to proprietary competency text.
- Table B: Competency -> Spencer Stuart PUBLIC CIO archetypes / board-readiness themes (from their public articles) -> note + Confidence + tag.
- Table C: Competency -> Gartner PUBLIC CIO constructs (2026 CIO Agenda "A.R.T." = Agile realignment, Risk readiness, Tenacity; IT Score maturity; Outcome-Driven Metrics) -> note + Confidence + tag.
- Table D: Competency -> SFIA 9 skills; COBIT 2019 governance/management objectives; ITIL 4 practices; TOGAF 10 ADM phases/domains; ISO/IEC 38500:2024 principles; MIT CISR operating-model archetypes where useful. (These are open/standards frameworks, so mappings here can be [Public-documented] with high confidence.)
After each table, list the 3-5 most load-bearing citations. Reproduce NO proprietary content; paraphrase public summaries only; cite public sources only.

## AGENT D ASSIGNMENT
Write Sections 5 and 6. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/sections5-6.md .
- Section 5 Assessment Rubric and Self-Diagnostics (~500-800w): a 0-4 scale with behavioral anchors per level (define what 0,1,2,3,4 mean behaviorally, applicable across competencies). Weighted-scoring guidance (how to weight competencies by mandate). A heatmap template (competency x score, markdown table). A gap-to-goal plan template. An "artifacts to review" checklist (IT strategy, architecture roadmap, portfolio/investment decks, service/reliability reports, board and CEO/CFO decks, value/benefits reports, vendor scorecards, talent/skills plans).
- Section 6 Interview / Reflection Question Bank (~1,200-2,000w): for EACH of the 14 competencies (C-01..C-14), 5-7 targeted questions (mix behavioral + situational + case prompts). For each competency's set, add: "What a great answer includes", "Red-flag answers", and "Evidence to request". Reference competencies by ID and name. Keep tight; this is the longest section so be economical per question.

## AGENT E ASSIGNMENT
Write Section 7, the KPI/OKR and Formulas Library. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section7.md . Target ~1,800-2,600 words. THIS IS THE SINGLE SOURCE OF TRUTH for metrics referenced by Section 3.
Expand ALL 30 registry metrics (M-01..M-30 exactly as in kpi-registry.md). For each: stable ID + name; definition; formula (explicit numerator/denominator or computation); unit; data source; leading-vs-lagging tag; typical range or benchmark WITH a citation [n] where one exists (else tag [UNVERIFIED]). 
Include AT LEAST 5 worked example calculations with real numbers, units, and stated assumptions. Strongly recommended worked examples: M-16 lead time for changes (DORA (DevOps, Four Keys)); M-01 + M-02 IT spend as % of revenue and the run/grow/transform split; M-05 or M-06 cloud unit cost / cloud waste (FinOps); M-03 benefits realization rate; M-10 application rationalization rate; M-20 service availability and SLA attainment; M-08 digital/AI initiative success rate. 
Do NOT change any ID or rename any metric. If you find a credible benchmark range, cite it from sources.md (append a new verified source if needed). Use a clear per-metric format (a short block or a row-plus-detail layout). Begin with one sentence noting these are referenced by ID throughout Section 3.

## AGENT F ASSIGNMENT
Write Sections 8 through 13. Output file: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/sections8-13.md .
- Section 8 90/180-Day Capability Plan (~600-900w): Quick wins (first 30 days), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CFO reporting cadence, investment/portfolio calibration, talent actions. Present the systemic changes as a NUMBERED action plan.
- Section 9 Operating Model Patterns and Benchmarks (~500-800w): centralized vs federated vs business-unit-aligned vs product-and-platform trade-offs; plan-build-run vs product-operating-model shift; RACI, spans and layers. Budget/team benchmarks (IT spend as % of revenue ranges, run/grow/transform splits, FTE-to-contractor ratios), sourcing mix (FTE/managed services/automation), EACH cited [n]. This section OWNS the operating-model benchmark detail (C-09 cross-refs here).
- Section 10 Sector and Geography Modifiers (~500-700w): what tightens/loosens in financial services, healthcare/life sciences, critical infrastructure/OT, retail/consumer, manufacturing, public sector. Regulatory modifiers: EU AI Act (phased dates), GDPR, EU DORA (Digital Operational Resilience Act, applies 17 Jan 2025), NIS2, US SEC disclosure, digital-accessibility (EU Accessibility Act applies 28 Jun 2025 / WCAG / Section 508), data residency/sovereignty, plus UK and APAC highlights. This section OWNS the regulation catalogue (C-13 cross-refs here). Cite [n] for each regulation with its status/date from sources.md.
EU AI ACT DATE PRECISION (the orchestrator flags this): state the enacted phased dates (in force 1 Aug 2024; prohibited practices 2 Aug 2025... wait, prohibited practices applied 2 Feb 2025; GPAI obligations 2 Aug 2025; high-risk Annex III obligations 2 Aug 2026; full roll-out 2 Aug 2027). If sources.md notes a 2025-2026 "Digital Omnibus" proposal to delay parts of the high-risk regime, state the enacted date AND the proposed change with its status, rather than asserting a single date. Do not overstate certainty on the high-risk date.
- Section 11 Board and Executive Engagement Toolkit (~500-800w): quarterly board/technology-committee deck outline; value-and-cost transparency pack; technology-risk narrative template; investment/portfolio narrative; digital-ambition and maturity story; a scenario/tabletop outline (operational-resilience event and a major-program go/no-go).
- Section 12 Failure Modes and Anti-Patterns (~300-500w): FULL treatment of: keep-the-lights-on with no business value; order-taker IT; big-bang transformation or ERP failure; shadow IT and ungoverned SaaS sprawl; project-centric vs product-centric delivery; unmanaged technical debt; tool/vendor sprawl and lock-in; activity metrics and dashboard theater; under-investing in reliability and employee/customer experience; AI pilot purgatory with no realized ROI; misaligned operating model. One tight paragraph or bullet each (symptom -> consequence -> corrective move). This section OWNS failure modes (Section 2 only previews them).
- Section 13 Glossary and Abbreviations (~300-500w): define the jargon used across the report (TBM, FinOps, DORA (DevOps, Four Keys), EU DORA, SFIA, COBIT, ITIL, TOGAF, ODM, XLA, RTO/RPO, etc.). Alphabetical.
