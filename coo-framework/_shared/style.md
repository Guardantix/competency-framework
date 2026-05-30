# style.md — Binding Style and Integrity Contract (LOCKED CONTRACT)

Every sub-agent inherits these rules verbatim. They are not suggestions. The orchestrator checks each one during the Step 4 reconciliation pass. If a rule conflicts with your assignment, follow the rule and note the conflict in your manifest.

---

## 1. Locked scope assumptions (general / global defaults; Agent C states these in the Executive Summary)
The user confirmed the general defaults, so the framework runs on these documented assumptions. State them explicitly and label them as assumptions.
- **Industry:** general / cross-industry and industry-agnostic. Sector-specific tightening lives only in Section 10.
- **Scale:** scale-agnostic. Present benchmarks as ranges spanning mid-market to Fortune 500; note what changes by scale.
- **Operating model:** cover the full spread (centralized, decentralized, federated, shared-services-and-GBS, business-unit-aligned); use federated/hybrid as the reference default where one is needed.
- **COO archetype:** weight across all seven Bennett and Miles archetypes (A-01..A-07 in competencies.md); note where a competency re-weights by archetype rather than anchoring to one.

## 2. Hard formatting rules
- **NO DASH CHARACTERS other than the plain hyphen.** Do not use: em-dash (U+2014), en-dash (U+2013), horizontal bar (U+2015), figure dash (U+2012), or minus sign (U+2212). Use commas, colons, parentheses, or restructure the sentence. This is checked mechanically across all five codepoints; a single one fails reconciliation. The plain hyphen (U+002D) is allowed, including in numeric ranges like "2022-2026".
- Markdown tables must render cleanly: header row, separator row, aligned pipes, no stray pipes inside cells (escape or rephrase).
- Use footnote-style numeric citations in square brackets: `[1]`, `[12]`. Every number must resolve to an entry in `sources.md` (valid range [1] to [53]).
- After each crosswalk table and each metric block, list the 3 to 5 most load-bearing citation numbers.
- Headings: use `##` and `###`. Do not invent a title page; the orchestrator assembles the three Part files.

## 3. Tone and audience
- Audience: a sitting COO doing structured self-assessment, plus their CEO, Board, CFO, and CHRO for alignment. Reading level: senior executive.
- Board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible claims.
- Use second person ("you") for coaching moments (behaviors, drills, "Try this next week"). Use neutral executive prose elsewhere.
- Differentiators and proficiency anchors must be **observable outcomes**, not adjectives. "Holds important business services within impact tolerance in a board-tested scenario" beats "is excellent at resilience."

## 4. Facts, recency, and conflict handling
- **Facts over speculation.** Timestamp key claims with a year and a citation ("As of 2026, ..."). Prioritize 2022-2026 sources for leadership and market trends; the seminal COO archetype research dates to 2006 and remains the reference point.
- When authorities conflict (centralized shared services versus embedded business-unit operations; what counts as an important business service; the boundary between Operational Excellence and cost-cutting; ASCM SCOR versus APQC PCF process taxonomies), present both views and the practical implication for a COO. Do not flatten the debate.
- Versions, dates, and statuses come from `sources.md`, which the orchestrator verified live on 2026-05-30. Do not restate a framework version from memory.

## 5. Citation integrity (critical, zero tolerance for fabrication)
- **Never fabricate** a URL, publication date, access date, or statistic. A defensible report with honest gaps beats a polished one with invented sources.
- **Cite ONLY from `sources.md`** by number. **DO NOT EDIT OR APPEND TO `sources.md`** (seven agents run concurrently; a shared write corrupts it). If you need a source that is not listed, fetch it live (WebSearch + WebFetch), confirm it resolves, cite it inline as `[NEW-1]`, `[NEW-2]`, and record it in your manifest with full Title, Publisher, URL, date, and access date 2026-05-30. The orchestrator assigns the permanent number at reconciliation.
- If a fact cannot be verified live, write the claim and tag it `[UNVERIFIED - confirm before use]`. A tagged gap is the rewarded outcome; hiding a gap behind a fabricated citation is a critical failure.
- Do not invent benchmark numbers. If you cannot find a cited range, state the metric qualitatively and tag `[UNVERIFIED]`.

## 6. Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Heidrick & Struggles / Bennett and Miles)
- Map only to a framework's **publicly documented structure** (publicly described factors, clusters, archetypes, pillars) and cite the public source. The Bennett and Miles seven-archetype model is published (HBR 2006 [48]; the book "Riding Shotgun" [49]), so the archetype names may be used and mapped directly with citation. Korn Ferry Leadership Architect [50] is the gated instrument and gets the strictest handling: map to its public four factors / twelve clusters only, never the proprietary thirty-eight-competency definitions.
- Reproduce NO proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use; any quote must be short and attributed.
- Tag every mapping **Confidence: High / Medium / Low** AND one of `[Public-documented]` (the structure is public and you cite it) or `[Inferred]` (reasoned alignment beyond explicit public text, with a one-line rationale).
- Where a framework's structure is not publicly verifiable, write "no public basis" and skip rather than guess names or codes. A blank cell is rewarded over an invented one. Note that the COO role's archetype variance and the absence of a single published COO "agenda" make some mappings inherently softer than the CIO/CISO equivalents.

## 7. Terminology disambiguation (critical for this role; never use the bare term)
- **OpEx / OPEX.** Never write the bare term. Write **"OpEx (operating expense)"** for the cost line (the run-rate spend a COO is asked to reduce; prefer "operating expense"), and **"Operational Excellence"** spelled out in full for the Lean/Six Sigma/continuous-improvement discipline (the capability a COO is asked to build). Checked across every section.
- **Operational resilience.** Distinguish **"operational resilience" as the specific regulatory regime** (important business services, impact tolerances, EU DORA [22], UK PS21/3 [23]) from **"resilience" used loosely**. Use the precise term when you mean the regime.
- **BPM.** Write the intended term in full on first use: **Business Process Management** (process discipline) versus **Business Performance Management** (planning/analytics). Do not write a bare "BPM" that could be read either way.
- **DORA.** In this report "DORA" means **EU DORA (Digital Operational Resilience Act) [22]** only. Write it in full; there is no DevOps sense to disambiguate here.

## 8. Adjacent-role boundaries (reference, do not re-derive)
The COO owns execution and the operating model, not peer functions. Reference the relevant standards; do not rebuild these programs.
- **Technology / IT strategy = CIO partnership.** Reference, do not re-derive an IT strategy.
- **Security program = CISO partnership.**
- **Treasury, accounting, capital structure = CFO partnership.** The COO owns **operating-P&L execution and working-capital operations**, not treasury or capital structure.
- **Enterprise HR = CHRO partnership.** The COO owns **frontline and operational workforce execution and safety culture**, not enterprise HR.
- **Financial and sustainability reporting = CFO / Chief Sustainability Officer partnership.** The COO owns **operational execution and the underlying operational data**, not the external report.
- **Data and AI platform = CIO/CDO/CAIO partnership.** The COO owns the **operational deployment and governance of intelligent and agentic automation**, not the AI platform.

## 9. Operations-context tagging (apply where it materially changes the answer)
Operations means different things in different settings. Where a behavior, weighting, or benchmark differs, name the context:
- **Physical / industrial operations** (plants, logistics, field): supply chain, HSE/safety, OEE/throughput weight up.
- **Service / digital operations** (shared services, GBS, customer operations): service management, SLAs, automation weight up.
- **Enterprise / cross-functional operations** (the integrator and silo-buster mandate): operating model, transformation, stakeholder integration weight up.

## 10. De-duplicate by reference (do not repeat content)
- **KPIs are defined once** in `kpi-registry.md` and fully expanded only in Section 7. Everywhere else (especially Section 3), reference a metric by ID (`M-12`) with a leading/lagging note; never redefine a formula.
- **Failure modes** get a one-line preview in the Executive Summary (Section 2) and full treatment only in Section 12. Section 3 anti-patterns are competency-specific behaviors, not the Section 12 list.
- **Operating-model patterns and benchmarks** live in Section 9; the **regulation catalogue** lives in Section 10. Where C-12 (operating model) or C-09/C-10/C-11 (risk/resilience/regulatory) overlap, cross-reference ("see Section 9", "see Section 10") instead of repeating.

## 11. Locked identifiers (do not rename or renumber)
- Competency IDs `C-01` through `C-14` and names are fixed by `competencies.md`. Use them exactly.
- KPI IDs `M-01` through `M-31` are fixed by `kpi-registry.md`. Reference existing IDs; do not invent new ones (flag gaps in your manifest).
- Archetype IDs `A-01` through `A-07` (Bennett and Miles) are fixed by `competencies.md`. Use them exactly.
