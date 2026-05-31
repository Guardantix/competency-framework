# RESEARCH PROMPT: World-Class COO Competency Framework

> **LEGACY PROMPT — DO NOT RUN AS-IS.** Since the Phase 2 migration, the **coo** framework is produced by the **spine + prose render pipeline** (`coo-framework/{role.yaml,spine/,prose/}` → `tools/competency_tools`), not by this prompt: the `output/` parts and `_shared/*.md` views are **rendered** and audited (`render coo`, `audit coo`, `validate coo`, from `tools/`). Running the orchestrator + `_scratch` fan-out below would regenerate outside that pipeline and **overwrite the rendered, byte-exact canonical artifacts.** This file is retained only as the research-methodology of record until the prompt-engine migration (engine core + delta, as done for cio) lands.

> This is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing for me between steps.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Several anchor frameworks for this role are mid-revision and MUST be re-checked live, not stated from memory: ISO 9001 (the 2015 edition is current, but ISO/FDIS 9001:2026 is at final-draft stage with publication expected in H2 2026); the Baldrige Excellence Framework (the 2026 edition is in staged release, replacing 2023-2024); the EFQM Model (confirm current edition and its Direction/Execution/Results structure); SCOR (confirm the current ASCM SCOR Digital Standard release); and the EU sustainability regime (CSRD and CSDDD as amended by Omnibus I, plus ISSB/UK SRS adoption). Verify each before citing.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./coo-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./coo-framework/_scratch/` for individual sub-agent outputs
  - `./coo-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./coo-framework/output/coo-framework-part1-framework-and-crosswalks.md` (Sections 1-4, target 6,000-8,000 words)
  - `./coo-framework/output/coo-framework-part2-assessment-and-metrics.md` (Sections 5-7, target 4,000-5,500 words)
  - `./coo-framework/output/coo-framework-part3-plans-toolkits-references.md` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs cited in Part 1 must resolve to definitions in Part 2.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`:
  - `competencies.md`: the final 12-14 competencies grouped into the four domains, each with a one-line definition and a stable ID (e.g., `C-03`). Merge the known overlaps here so no downstream agent re-creates them: Operating Model vs Organization Design vs Section 9; Operational Excellence vs Process Architecture/BPM; Operating Performance Metrics vs Financial Acumen; and the Operational Risk vs Resilience vs Regulatory vs Section 10 cluster.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID (e.g., `M-12`), name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into full formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file. An agent needing a new source appends it here rather than citing ad hoc.
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the OpEx disambiguation rule in 0.5) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent the four `_shared/` contracts plus its assignment, and require it to (a) use only the locked competency set and KPI IDs, (b) cite only from `sources.md` (appending new verified sources as needed), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return a short manifest (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files, then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; no duplicated failure-mode or operating-model content; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; the OpEx disambiguation rule is applied everywhere; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, or CFO.

**0.4 Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Heidrick & Struggles, plus the Bennett & Miles archetypes).** Some of these are proprietary, gated instruments and some are publicly published. For every mapping:
- Map only to the framework's **publicly documented structure** (e.g., publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure. The Bennett & Miles seven-archetype model is published in the public Harvard Business Review article and the book "Riding Shotgun," so its archetype names may be used and mapped directly with citation. Korn Ferry's Leadership Architect is the gated instrument and gets the strictest handling.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the framework's structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 OpEx disambiguation rule (critical for this role).** The token "OpEx" (also written "OPEX") refers to two unrelated things that both recur in a COO framework, and a board reader can read the same sentence two opposite ways. Never use the bare term. Always disambiguate:
- "OpEx (operating expense)" for the cost line, the run-rate spend a COO is often asked to reduce.
- "Operational Excellence (the discipline)" for the Lean/Six Sigma/continuous-improvement capability a COO is often asked to build and invest in.
Spell the discipline out as "Operational Excellence" in full; reserve "OpEx" for the cost line only, and even then prefer "operating expense." This rule lives in `style.md` and is checked during reconciliation. Related definitional traps to keep crisp (handle inline, not as separate rules): "operational resilience" as the specific regulatory regime (important business services, impact tolerances, EU DORA, UK PS21/3) versus "resilience" used loosely; and "BPM" as Business Process Management versus Business Performance Management (always write the intended term in full on first use).

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief Operating Officer (COO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major operations, quality, process, supply-chain, risk, resilience, and performance frameworks and authorities (ASCM/SCOR, APQC, ASQ and the Lean/Six Sigma and Theory of Constraints bodies of knowledge, ISO/IEC, COSO, NIST Baldrige, EFQM, the Balanced Scorecard tradition, PMI, MIT CISR, NACD, WEF, and the major management-consulting operations practices). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Heidrick & Struggles, and with the Bennett & Miles COO archetype research, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).

## OBJECTIVE
Build a rigorous, research-backed, world-class COO competency framework I can use to self-assess and develop as a sitting COO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** COOs, where "top-decile" is grounded in observable differentiators (operating performance and margin contribution, throughput and on-time reliability, cost-to-serve and working-capital efficiency, quality and customer experience, safety record, transformation and benefits realization, operating-model and talent maturity, and CEO/Board trust), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Heidrick & Struggles and the Bennett & Miles archetypes per the Integrity Protocol.
- Integrate insights from leading standards, governance bodies, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.

## CONTEXT AND AUDIENCE
- Primary audience: me, a sitting COO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CFO / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (mid-market to Fortune 500) and operating models (centralized / decentralized / federated / shared-services-and-GBS / business-unit-aligned).
- **The COO role is the least standardized seat in the C-suite.** Account for the full archetype spread documented by Bennett and Miles (the Executor, the Change Agent, the Mentor, the Other Half who complements the CEO, the Partner, the MVP retained from defection, and the Heir Apparent), and note where a competency weights differently across that spread. Also account for what "operations" means in different contexts: physical/industrial operations (plants, logistics, field), service and digital operations (shared services, GBS, customer operations), and enterprise/cross-functional operations (the integrator and "silo-buster" mandate). State which archetype(s) and which operations context a behavior most serves wherever it materially changes the answer.
- Where adjacent C-suite scope sits: keep the COO framework about owning execution and the operating model, not about absorbing peer functions. Treat technology as a CIO partnership (reference but do not re-derive an IT strategy), security as a CISO partnership, treasury/accounting and capital structure as a CFO partnership (the COO owns operating-P&L execution and working-capital operations, not treasury), enterprise HR as a CHRO partnership (the COO owns frontline and operational workforce execution and safety culture), and sustainability/financial reporting as a CFO/Chief Sustainability Officer partnership (the COO owns operational execution and the underlying operational data). Reference the relevant standards rather than rebuilding those programs.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Obey fair-use limits: prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2026, ..."). When authorities conflict (e.g., centralized shared services vs embedded business-unit operations, what counts as an "important business service," the scope boundary between Operational Excellence and cost-cutting, SCOR vs APQC process taxonomies), present both views and the practical implication for a COO.
- **De-duplicate by reference.** Each KPI is defined once in the locked registry (`_shared/kpi-registry.md`) and expanded in the central KPI/OKR Library (Section 7); competency tables reference KPIs by ID (e.g., `M-12`) rather than re-defining them. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12. Where a competency overlaps a later section (notably Operating Model and Regulatory Fluency), cross-reference instead of repeating.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the OpEx disambiguation rule (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate (the seminal COO archetype research dates to 2006 and remains the reference point). Verify the current status/version of each item before citing.

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions and dates live; several items below are mid-revision.
- **Standards / frameworks (operations, process, quality, performance):** ASCM SCOR Digital Standard (SCOR DS, formerly the APICS Supply Chain Operations Reference model; confirm current release, e.g. the 2025 SCOR DS / v14, and its seven processes Orchestrate, Plan, Order, Source, Transform, Fulfill, Return and its performance attributes including the added Sustainability attribute); APQC Process Classification Framework (PCF, confirm current cross-industry version); ISO 9001:2015 quality management systems (current edition; flag that ISO/FDIS 9001:2026 is at final-draft stage with publication expected H2 2026 and a roughly three-year transition, and note the 2024 climate-action amendment to ISO management-system standards); ISO 22301:2019 (business continuity management); ISO 31000:2018 (risk management); ISO 45001:2018 (occupational health and safety); ISO 14001:2015 (environmental management, confirm revision status); Lean and the Toyota Production System; Six Sigma and Lean Six Sigma (ASQ bodies of knowledge; ISO 13053 and ISO 18404 for quantitative-method and Lean/Six Sigma competence); Theory of Constraints (Goldratt); Sales and Operations Planning / Integrated Business Planning (Oliver Wight, Gartner); Business excellence models, the Baldrige Excellence Framework (NIST; confirm the 2026 edition staged release replacing 2023-2024, and the new Baldrige Maturity Pathways) and the EFQM Model (confirm current edition and its Direction / Execution / Results structure); the Balanced Scorecard (Kaplan and Norton); PMI standards for program and portfolio management where transformation context is needed.
- **Risk, resilience and continuity (COO co-owns operational risk and resilience):** COSO Enterprise Risk Management (2017) and COSO Internal Control - Integrated Framework (2013); Basel Committee Principles for Operational Resilience (2021); EU DORA, the Digital Operational Resilience Act (Regulation (EU) 2022/2554, applicable from 17 January 2025, ICT-focused, financial sector); UK operational resilience (FCA PS21/3 "Building operational resilience" and PRA SS1/21, with the 31 March 2025 deadline to operate important business services within impact tolerances; the critical-third-party regime under FCA/PRA SS6/24; and the operational-incident and third-party reporting policy statements published March 2026, e.g. BoE/PRA PS7/26); the FSB Format for Incident Reporting Exchange (FIRE). Disambiguate regulatory "operational resilience" from loose "resilience" per 0.5.
- **AI in operations (COO increasingly owns deployment and operational governance, partnering with CIO/CDO/CAIO):** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates). Frame as operational deployment of intelligent and agentic automation and its governance, not as ownership of the AI platform.
- **Sustainability and EHS operations (COO executes, CFO/CSO reports):** EU CSRD as amended by the Omnibus I simplification package (Council gave final approval on 24 February 2026; revised ESRS expected via delegated act around summer 2026 with application from FY2027, confirm); EU Corporate Sustainability Due Diligence Directive (CSDDD/CS3D, as amended by Omnibus); ISSB IFRS S1 and S2 and jurisdictional adoptions such as UK SRS S1/S2 (launched February 2026); the GHG Protocol; US OSHA and the EU Occupational Safety and Health framework; EU General Product Safety Regulation (GPSR) and product-safety regimes; supply-chain due-diligence laws (e.g. the German LkSG). Verify each status; this area is moving fast.
- **Governance / board and research:** NACD director guidance on operational risk and resilience oversight; MIT CISR research (operating-model archetypes and the "Future Ready" pathways); WEF outlooks; the operations practices and benchmark research of McKinsey, Deloitte, Bain, and BCG; APQC and The Hackett Group process and cost benchmarks; Gartner Supply Chain (the Supply Chain Top 25 and supply-chain maturity). Cite directly.
- **Executive-search / leadership (public only):** Bennett and Miles, "Second in Command: The Misunderstood Role of the Chief Operating Officer" (Harvard Business Review, May 2006) and the book "Riding Shotgun: The Role of the COO," which document the seven publicly named COO archetypes; Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the COO role and COO-to-CEO transitions and board readiness; Heidrick & Struggles public COO research (note Stephen A. Miles is a Heidrick alumnus and co-author of the seminal research). Handle all proprietary instruments per Protocol 0.4.

---

## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class COO." A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (operating performance and margin, throughput and on-time reliability, cost-to-serve and working-capital efficiency, quality and customer experience, safety, transformation and benefits realization, operating-model and talent maturity, CEO/Board trust), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (mid-market vs. Fortune 500), operating model (centralized / decentralized / federated / shared-services-and-GBS / business-unit-aligned), operations context (physical/industrial vs service/digital vs enterprise/cross-functional), and COO archetype (Executor through Heir Apparent). A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) COO Competency Framework** (core; ~3,500-5,000w)
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably #15 Operating Model with #17 Talent/Org Design and Section 9; #5 Operational Excellence with #6 Process Architecture/BPM; #2 Operating Performance Metrics with #3 Financial Acumen and Section 7; and the #11 Operational Risk, #12 Resilience, #14 Regulatory cluster with Section 10), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) Business Leadership and Operating Strategy; (B) Operational Excellence and the Value Chain; (C) Risk, Resilience and Continuity; (D) Organization, Transformation and People.

For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, audit and regulator outcomes, operating-review and business-review packs, quality and safety records, supply-chain and service performance, program-health indicators, benefits-realization reports).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants; compress to 12-14):
1. Operating Strategy and Execution (translating corporate strategy into the operating plan, strategy deployment / Hoshin Kanri, annual-operating-plan ownership)
2. Operating Performance and Business-Value Metrics (Balanced Scorecard, OKRs, operating-review and business-review cadence, benefits realization)
3. Financial and Commercial Acumen (operating P&L, working capital, cost-to-serve, margin, capital and operating-expense allocation, the pricing-and-operations interface)
4. CEO Partnership and Second-in-Command Effectiveness (the COO-CEO relationship, role clarity and complementarity, the integrator/silo-buster mandate, succession dynamics; COO-distinctive)
5. Operational Excellence and Continuous Improvement (Lean, Six Sigma, the Toyota Production System, Theory of Constraints, Kaizen, standard work)
6. Process Architecture and Business Process Management (APQC PCF, end-to-end process ownership, process mining, standardization and simplification)
7. Quality Management and Customer Experience (ISO 9001, quality systems, voice of the customer, service operations, NPS/CSAT)
8. Supply Chain, Procurement and Logistics (SCOR DS, S&OP/IBP, sourcing, inventory, fulfillment, network design; weights heavily for product and physical operations)
9. Service, Shared Services and Global Business Services (GBS and shared-services design and run, customer operations, service-level governance)
10. Digital Operations, Automation and AI (intelligent and agentic process automation, AI-enabled operations and its operational governance; partner with CIO/CDO/CAIO)
11. Operational Risk Management and Internal Control (COSO ERM, ISO 31000, operational risk appetite, control design, risk quantification)
12. Business Continuity and Operational Resilience (ISO 22301, regulatory operational-resilience regimes incl. EU DORA and UK PS21/3 for financial services, crisis management, BCM/DR)
13. Health, Safety, Environment and Sustainability Operations (ISO 45001, ISO 14001, EHS, decarbonization and ESG operational execution, supply-chain due-diligence operations; weights heavily for industrial and regulated sectors)
14. Regulatory and Compliance Fluency (sector operational regulation, product safety, supply-chain due-diligence laws, sustainability operational data, EU DORA)
15. Operating Model and Organization Design (spans and layers, centralized / federated / shared-services-and-GBS / embedded, RACI, process-owner structures)
16. Transformation, Program and Portfolio Leadership (large-scale operational transformation, PMO and portfolio governance, M&A integration / post-merger integration, change management)
17. Talent, Culture and Frontline Leadership (workforce planning, frontline and field leadership, safety and continuous-improvement culture, succession, engagement, span management)
18. Stakeholder Influence and Executive Communication (Board / CEO / CFO / business-unit leaders / customers / regulators / frontline, operating narrative, demand management)

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart / Heidrick & Struggles public COO and COO-to-CEO write-ups (role definitions, board-readiness and route-to-CEO traits) -> note + confidence + tag.
- Table C: Competency -> Bennett and Miles COO archetypes (the publicly named Executor, Change Agent, Mentor, Other Half, Partner, MVP, Heir Apparent set) -> which archetype(s) the competency most serves and how it re-weights by archetype + confidence + tag. This table replaces a Gartner-style "agenda" mapping, since there is no widely published COO equivalent of Gartner's CIO Agenda; if a defensible analyst COO construct exists, you may add it as an optional Table C-bis with full citation.
- Table D: Competency -> ASCM SCOR DS processes and performance attributes; APQC PCF process categories; ISO 9001 / 22301 / 31000 / 45001 clauses or themes; Lean and Six Sigma competence (ASQ; ISO 18404); COSO ERM components; and where useful Baldrige categories or EFQM criteria, and MIT CISR operating-model archetypes.
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (the operating plan and operating-review pack, process maps and the process architecture, S&OP/IBP records, quality and safety reports, supply-chain and service scorecards, business-continuity and resilience documentation, transformation/portfolio decks, board and CEO/CFO decks, talent and workforce plans).

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
20-30 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions (for example: Overall Equipment Effectiveness, OEE, as Availability x Performance x Quality; Cash Conversion Cycle as Days Inventory Outstanding plus Days Sales Outstanding minus Days Payables Outstanding; On-Time-In-Full, OTIF, or Perfect Order Rate; First-Pass Yield or Rolled Throughput Yield; cost-to-serve or cost per unit/transaction; Total Recordable Incident Rate, TRIR; benefits-realization rate against approved business cases; operating-cost or SG&A as a percent of revenue; S&OP forecast accuracy or schedule adherence; resilience impact-tolerance attainment or RTO/RPO performance). This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CFO reporting cadence, operating-plan and S&OP calibration, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
Centralized vs. decentralized vs. federated vs. shared-services-and-GBS vs. business-unit-aligned trade-offs; functional vs. end-to-end process ownership; the plan-source-make/transform-deliver structure; RACI, spans and layers. Budget and team benchmarks (operating-cost and SG&A ranges, span-of-control norms, automation and outsourcing ratios), sourcing mix (in-house FTE / managed services and BPO / automation), each cited.

**10) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens in manufacturing/industrial, healthcare/life sciences, financial services, retail/consumer, technology/SaaS, logistics/transportation, energy/utilities (critical infrastructure and OT), and public sector. Regulatory modifiers: EU DORA and UK operational resilience, OSHA and EU OSH, product safety (e.g. EU GPSR), supply-chain due diligence (CSDDD and national laws), sustainability operational requirements (CSRD post-Omnibus, ISSB/UK SRS), sector operating regulation (e.g. GMP/GxP in regulated manufacturing), and data-residency where operations touch regulated data. UK and APAC highlights.

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / operations- or risk-committee deck outline, an operating-review (MBR/QBR) and S&OP/IBP executive-cadence pack, an operational-risk-and-resilience narrative template, a transformation and program-portfolio status narrative, a quality-and-safety story, and a scenario/tabletop outline (a major operational disruption such as a supply shock, site or critical-service outage, or product recall, and a major-program go/no-go).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: role ambiguity and overlap or conflict with the CEO; the firefighter-only COO who adds no strategic value; cost-cutting that destroys capability, quality, or safety; local and silo optimization that ignores the system constraint; Lean and certification theater; activity-metrics and dashboard theater; serial reorganization and transformation fatigue; under-investing in resilience until a crisis forces it; ungoverned process and shadow-operations sprawl; failure to modernize with automation and AI; treating safety and quality as a compliance checkbox rather than a culture; neglected M&A integration; and an operating model misaligned with strategy (over-centralized or over-federated).

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (standards and frameworks, risk and resilience and regulators, governance and board, research and analyst and benchmark, executive-search and leadership insights, industry surveys). Minimum 15-25 high-quality sources; at least 50% primary/official or peer-reviewed/recognized bodies. Apply Protocol 0.1 (no fabricated citations).

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable industry and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; 12-14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1; mid-revision frameworks (ISO 9001, Baldrige, EFQM, SCOR DS, CSRD/CSDDD, ISSB adoptions) confirmed live.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]`/`[Inferred]`; no proprietary content reproduced; archetype names used only because they are publicly published.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; no duplicated failure-mode or operating-model content; OpEx disambiguation applied everywhere per 0.5.
- Global applicability: sector/geography modifiers present; regulatory status current.
- Style: no exotic dash codepoints; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; which crosswalks are weakest and why (note that the COO role's archetype variance and the absence of a single published COO "agenda" make some mappings inherently softer than the CIO/CISO equivalents); any figures or framework versions I should independently verify before using this with my Board, CEO, or CFO (call out the mid-revision items explicitly); and any places you inferred or estimated. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1 (e.g., my industry and operations type, company size, current operating model, and which COO archetype best fits my actual mandate). If I do not answer promptly, proceed on the global/general-enterprise assumptions above, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.