# RESEARCH PROMPT: World-Class CIO Competency Framework (v2, Claude Code edition)

> Run this in Claude Code. It is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing for me between steps.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./cio-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./cio-framework/_scratch/` for individual sub-agent outputs
  - `./cio-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./cio-framework/output/cio-framework-part1-framework-and-crosswalks.md` (Sections 1-4, target 6,000-8,000 words)
  - `./cio-framework/output/cio-framework-part2-assessment-and-metrics.md` (Sections 5-7, target 4,000-5,500 words)
  - `./cio-framework/output/cio-framework-part3-plans-toolkits-references.md` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs cited in Part 1 must resolve to definitions in Part 2.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`:
  - `competencies.md`: the final 12-14 competencies grouped into the four domains, each with a one-line definition and a stable ID (e.g., `C-03`). Merge the known overlaps (Operating Model, IT Financial Management vs Value Metrics, IT Governance vs Regulatory Fluency) here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID (e.g., `M-12`), name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into full formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file. An agent needing a new source appends it here rather than citing ad hoc.
  - `style.md`: the binding constraints (no em-dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the DORA disambiguation rule in 0.5) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent the four `_shared/` contracts plus its assignment, and require it to (a) use only the locked competency set and KPI IDs, (b) cite only from `sources.md` (appending new verified sources as needed), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return a short manifest (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files, then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; no duplicated failure-mode or operating-model content; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; the DORA disambiguation rule is applied everywhere; no em-dashes anywhere. Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, or CFO.

**0.4 Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Gartner).** These are proprietary, gated instruments. For every mapping:
- Map only to the framework's **publicly documented structure** (e.g., publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the framework's structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 DORA disambiguation rule (critical for this role).** The acronym "DORA" refers to two unrelated things that both appear in a CIO framework. Never use the bare term. Always disambiguate:
- "DORA (DevOps, Four Keys)" for the DevOps Research and Assessment delivery-performance metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time).
- "EU DORA (Digital Operational Resilience Act)" for the EU financial-sector resilience regulation.
This rule lives in `style.md` and is checked during reconciliation.

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief Information Officer (CIO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major IT leadership, governance, value, and delivery frameworks and authorities (Gartner, MIT CISR, ITIL 4 / PeopleCert, ISACA / COBIT, The Open Group / TOGAF, SFIA Foundation, ISO/IEC, TBM Council, FinOps Foundation, DAMA / EDM Council, NACD, WEF). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).

## OBJECTIVE
Build a rigorous, research-backed, world-class CIO competency framework I can use to self-assess and develop as a sitting CIO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CIOs, where "top-decile" is grounded in observable differentiators (business value and revenue contribution, digital and AI initiative success rates, delivery throughput and reliability, IT cost-to-value, stakeholder trust, talent and operating-model maturity), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading standards, governance bodies, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.

## CONTEXT AND AUDIENCE
- Primary audience: me, a sitting CIO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CFO / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (mid-market to Fortune 500) and operating models (centralized / federated / business-unit-aligned / product-and-platform).
- The CIO mandate varies. Account for the full spread from run-the-business (reliability, cost, service) to transform-the-business (digital growth, new revenue, AI-enabled change), and note where a competency weights differently across that spread.
- Where security sits: treat cybersecurity as a CIO governance and partnership competency (with the CISO as peer or report), not as the spine of the role. Reference NIST CSF 2.0 and ISO/IEC 27001:2022 rather than re-deriving a security program.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Obey fair-use limits: prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2025, ..."). When authorities conflict (e.g., bimodal vs product-operating-model debates, what counts as a digital initiative success, ITFM vs FinOps scope), present both views and the practical implication for a CIO.
- **De-duplicate by reference.** Each KPI is defined once in the locked registry (`_shared/kpi-registry.md`) and expanded in the central KPI/OKR Library (Section 7); competency tables reference KPIs by ID (e.g., `M-12`) rather than re-defining them. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12. Where a competency overlaps a later section (notably Operating Model and Regulatory Fluency), cross-reference instead of repeating.
- **Style:** No em-dashes anywhere in the output (use commas, colons, parentheses, or restructure). Apply the DORA disambiguation rule (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate. Verify the current status/version of each item before citing.

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions.
- **Standards / frameworks (IT leadership and delivery):** ITIL 4 (service management, PeopleCert/Axelos); ISACA COBIT 2019 (governance and management objectives, the EDM domain); ISO/IEC 38500 (corporate governance of IT, confirm current edition); ISO/IEC 20000-1:2018 (IT service management); TOGAF Standard, 10th Edition (The Open Group, enterprise architecture, confirm latest 2025 update set); SFIA 9 (2024, Skills Framework for the Information Age); Technology Business Management (TBM) Taxonomy (TBM Council, confirm current v5.x); FinOps Framework (FinOps Foundation, confirm the 2025 "Scopes" / Cloud+ expansion); DORA (DevOps, Four Keys) delivery metrics from the Accelerate research and the annual State of DevOps reports; scaled-delivery references (SAFe, PMI Disciplined Agile) for product and portfolio context; DAMA-DMBOK2 and EDM Council DCAM for data management maturity.
- **AI governance (CIO increasingly owns enablement):** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates).
- **Security partnership (referenced, not owned):** NIST CSF 2.0 (2024); ISO/IEC 27001:2022.
- **Regulators / authorities relevant to the CIO:** GDPR; EU DORA (Digital Operational Resilience Act, application date confirm); EU NIS2 (transposition confirm); US SEC cybersecurity disclosure rules (2023, Form 8-K Item 1.05 and Reg S-K Item 106, often co-owned with the CISO); HIPAA and US health-data interoperability rules; PCI DSS v4.x; digital accessibility (EU Accessibility Act, WCAG, US Section 508/ADA); data residency and sovereignty regimes; sector clouds (FedRAMP for US public sector). Disambiguate EU DORA from DORA (DevOps) per 0.5.
- **Governance / board:** NACD Director's Handbook on technology and digital oversight; MIT CISR research (operating-model archetypes, the "Future Ready" pathways, digitally savvy boards and executives, by Weill, Woerner, Sebastian and colleagues); WEF technology and digital outlooks.
- **Benchmarks / workforce / market:** Gartner IT Key Metrics Data and Gartner IT Score (maturity); Foundry (IDG) State of the CIO survey; Deloitte Global Technology Leadership Study (formerly the Global CIO Survey); McKinsey technology and IT-value research; Flexera State of the Cloud and ITAM reports; ISG / Everest Group sourcing and managed-services benchmarks; TBM Council State of TBM and FinOps Foundation State of FinOps. Cite directly.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CIO role, CIO-to-board transitions, and board readiness; Gartner public CIO research and press (CIO Agenda, including its publicly described pillars such as the 2026 A.R.T. set of Agile realignment, Risk readiness, and Tenacity; Gartner IT Score maturity; Outcome-Driven Metrics, ODM; Digital Execution Scorecard). Handle all three per Protocol 0.4.

---

## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class CIO." A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (value realized, delivery performance, cost-to-value, stakeholder trust, talent and maturity), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (mid-market vs. Fortune 500), operating model (centralized / federated / business-unit-aligned / product-and-platform), and mandate (run-the-business vs. transform-the-business). A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) CIO Competency Framework** (core; ~3,500-5,000w)
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably #16 Operating Model with #10 Delivery Operating Model, #12 Org Design, and Section 9; #2 IT Financial Management with #15 Performance and Value Metrics; and #14 IT Governance with Section 10 Regulatory), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) Business Leadership and Value; (B) Technology and Architecture; (C) Delivery, Operations and Sourcing; (D) Governance, Risk and People.

For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, audit and regulator outcomes, value and benefits reports, delivery and reliability metrics, program-health indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
1. Enterprise Technology Strategy and Roadmapping (business-IT alignment, digital strategy, technology vision and bets)
2. IT Financial Management and Value Realization (TBM, FinOps, budgeting, run/grow/transform portfolio, business cases, ROI)
3. Digital Transformation and Innovation (digital business models, innovation portfolio, experimentation, emerging-tech adoption)
4. Enterprise and Solution Architecture (TOGAF-informed, standards, interoperability, platform strategy, technical-debt management)
5. Infrastructure, Cloud and Platform Engineering (hybrid/multi-cloud, IaC, SRE/reliability, platform engineering)
6. Application Portfolio Management and Modernization (rationalization, core/ERP systems, legacy modernization, SaaS strategy)
7. Data, Analytics and AI Enablement (data governance and management, analytics, AI strategy and governance, model risk; partner with CDO/CAIO)
8. Cybersecurity, Technology Risk and Resilience (security governance and CISO partnership, BCM/DR, operational resilience)
9. IT Service Management and Operational Excellence (ITIL/ITSM, reliability, incident/problem/change, experience-level agreements)
10. Delivery Operating Model and Engineering Culture (agile and product-centric IT, DevOps and DORA (DevOps, Four Keys), throughput, quality)
11. Sourcing, Vendor and Ecosystem Management (strategic sourcing, vendor governance, partner ecosystems, contract value)
12. Talent, Culture and Org Design (workforce and skills strategy via SFIA, succession, hiring, engagement, leadership bench)
13. Stakeholder Influence and Executive Communication (Board / CEO / CFO / business-unit leaders / customers, storytelling, demand management)
14. IT Governance and Decision Rights (COBIT / ISO/IEC 38500 informed, policy, investment governance, portfolio prioritization)
15. Performance Management and Business-Value Metrics (outcome-driven metrics, value and cost transparency, benefits realization)
16. Operating Model and Capability Maturity (centralized / federated / business-aligned / product-and-platform, RACI, spans and layers)
17. Global Regulatory and Compliance Fluency (EU AI Act, GDPR, EU DORA, NIS2, sector and accessibility rules, data sovereignty)

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart CIO archetypes / board-readiness traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner CIO constructs (publicly described CIO Agenda pillars, IT Score maturity, Outcome-Driven Metrics) -> note + confidence + tag.
- Table D: Competency -> SFIA 9 skills; COBIT 2019 governance and management objectives; ITIL 4 practices; TOGAF architecture domains and ADM phases; ISO/IEC 38500 principles; and where useful, MIT CISR operating-model archetypes.
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (IT strategy, architecture roadmap, portfolio and investment decks, service and reliability reports, board and CEO/CFO decks, value and benefits reports, vendor scorecards, talent and skills plans).

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
20-30 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions (for example: DORA (DevOps, Four Keys) lead time for changes; IT spend as a percent of revenue and the run/grow/transform split; cloud unit cost or cost-per-transaction (FinOps); benefits-realization rate against approved business cases; application rationalization rate; service availability and SLA/XLA attainment; digital or AI initiative success rate). This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CFO reporting cadence, investment and portfolio calibration, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
Centralized vs. federated vs. business-unit-aligned vs. product-and-platform trade-offs; plan-build-run vs. product-operating-model shift; RACI, spans and layers. Budget and team benchmarks (IT spend as a percent of revenue ranges, run/grow/transform splits, FTE-to-contractor ratios), sourcing mix (FTE / managed services / automation), each cited.

**10) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens in financial services, healthcare/life sciences, critical infrastructure/OT, retail/consumer, manufacturing, and public sector. Regulatory modifiers: EU AI Act, GDPR, EU DORA, NIS2, US SEC disclosure, digital-accessibility regimes, data residency and sovereignty, UK and APAC highlights.

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / technology-committee deck outline, value-and-cost transparency pack, technology-risk narrative template, investment and portfolio narrative, digital-ambition and maturity story, and a scenario/tabletop outline (operational-resilience event and major-program go/no-go).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: keep-the-lights-on with no business value, order-taker IT, big-bang transformation or ERP failure, shadow IT and ungoverned SaaS sprawl, project-centric instead of product-centric delivery, unmanaged technical debt, tool and vendor sprawl with lock-in, activity metrics and dashboard theater, under-investing in reliability and employee/customer experience, AI pilot purgatory with no realized ROI, and a misaligned operating model.

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (standards and frameworks, governance and board, regulators, research and analyst, executive-search insights, industry surveys). Minimum 15-25 high-quality sources; at least 50% primary/official or peer-reviewed/recognized bodies. Apply Protocol 0.1 (no fabricated citations).

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable industry and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; 12-14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]`/`[Inferred]`; no proprietary content reproduced.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; no duplicated failure-mode or operating-model content; DORA disambiguation applied everywhere per 0.5.
- Global applicability: sector/geography modifiers present; regulatory status current.
- Style: no em-dashes; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; which crosswalks are weakest and why; any figures or framework versions I should independently verify before using this with my Board, CEO, or CFO; and any places you inferred or estimated. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1 (e.g., my industry, company size, current operating model, and whether my mandate leans run-the-business or transform-the-business). If I do not answer promptly, proceed on the global/general-enterprise assumptions above, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.