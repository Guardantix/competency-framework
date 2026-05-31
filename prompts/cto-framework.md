# RESEARCH PROMPT: World-Class CTO Competency Framework (v2, Claude Code edition)

> **LEGACY PROMPT — DO NOT RUN AS-IS.** Since the Phase 2 migration, the **cto** framework is produced by the **spine + prose render pipeline** (`cto-framework/{role.yaml,spine/,prose/}` → `tools/competency_tools`), not by this prompt: the `output/` parts and `_shared/*.md` views are **rendered** and audited (`render cto`, `audit cto`, `validate cto`, from `tools/`), and `cto-framework/_scratch/` has been retired. Running the orchestrator + `_scratch` fan-out below would regenerate outside that pipeline and **overwrite the rendered, byte-exact canonical artifacts.** This file is retained only as the research-methodology of record until the prompt-engine migration (engine core + delta, as done for cio) lands.

> Run this in Claude Code. It is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing for me between steps.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./cto-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./cto-framework/_scratch/` for individual sub-agent outputs
  - `./cto-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./cto-framework/output/cto-framework-part1-framework-and-crosswalks.md` (Sections 1-4, target 6,000-8,000 words)
  - `./cto-framework/output/cto-framework-part2-assessment-and-metrics.md` (Sections 5-7, target 4,000-5,500 words)
  - `./cto-framework/output/cto-framework-part3-plans-toolkits-references.md` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs cited in Part 1 must resolve to definitions in Part 2.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`:
  - `archetypes.md`: the CTO archetype model (see 0.5), with a stable ID per archetype (e.g., `A-02`), a one-line definition, and a default competency-weighting profile. This is locked first because every downstream agent must weight competencies against it.
  - `competencies.md`: the final 12-14 competencies grouped into the four domains, each with a one-line definition and a stable ID (e.g., `C-03`). Merge the known overlaps (Operating Model vs Org Design, Technology Economics vs FinOps/benchmarks, Governance vs Regulatory, IP vs External Influence) here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID (e.g., `M-12`), name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into full formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file. An agent needing a new source appends it here rather than citing ad hoc.
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the terminology disambiguation rules in 0.6) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent the five `_shared/` contracts plus its assignment, and require it to (a) use only the locked archetype model, competency set, and KPI IDs, (b) cite only from `sources.md` (appending new verified sources as needed), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return a short manifest (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files, then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; archetype IDs and weightings are consistent everywhere; no duplicated failure-mode or operating-model content; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; the terminology disambiguation rules are applied everywhere; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, CPO, or investors.

**0.4 Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Heidrick / Gartner / public archetype taxonomies).** These are proprietary or gated instruments, or third-party editorial taxonomies. For every mapping:
- Map only to the framework's **publicly documented structure** (e.g., publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the framework's structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 CTO archetype model (critical for this role).** The CTO is the most heterogeneous of the technology C-suite roles. A product/engineering CTO at a software company, an architecture-and-emerging-tech CTO who reports to a CIO inside a non-tech enterprise, and a research/deep-tech CTO are nearly different jobs, and executive-search practice explicitly treats this as a no-one-size-fits-all role where functional lines blur. Do not write a single flat framework. Instead:
- In `archetypes.md`, lock a small archetype set (aim for 4) synthesized from publicly documented taxonomies (for example the McKinsey general-tech CTO types, and the common Visionary / Product / Infrastructure-Operational / Big-Thinker groupings), handled per Protocol 0.4. A defensible default set, which you may refine after research:
  - **A-01 Product / Engineering CTO:** technology is the product; owns the engineering organization and product technology; common in software, SaaS, and product companies.
  - **A-02 Visionary / Strategy CTO:** externally and forward facing; owns technology strategy, innovation, ecosystem, and the technical narrative; often paired with a strong VP Engineering who owns execution.
  - **A-03 Infrastructure / Operations CTO:** internally facing; owns platforms, reliability, and engineering operations; overlaps the CIO where both roles exist.
  - **A-04 Big-Thinker / R&D / Deep-Tech CTO:** owns research, applied science, IP, and technology readiness; common in deep tech, hardware, semiconductors, life sciences, and aerospace-defense.
- These archetypes are not mutually exclusive, and a single CTO usually blends two. Every competency in Section 3 must note **how its weight shifts across archetypes** (one short line: which archetypes weight it heavily, which lightly). The Executive Summary must state which archetype(s) the report is calibrated to (from my answers in "IF INFO MISSING", or the default below).
- Default if I do not answer: calibrate to a **blended A-01/A-02 scaleup CTO** (technology-is-the-product, growth stage, owns engineering and increasingly the AI product surface), and label that assumption explicitly.

**0.6 Terminology disambiguation rules (critical for this role).** Several terms in a CTO framework are ambiguous. Never use the bare term. Always disambiguate. These rules live in `style.md` and are checked during reconciliation.
- **DORA.** "DORA (DevOps, Four Keys)" for the DevOps Research and Assessment delivery-performance metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability). "EU DORA (Digital Operational Resilience Act)" for the EU financial-sector resilience regulation. Note that the annual DORA report has evolved: confirm the current edition and its framing before citing (the 2024 edition marked a decade of the research and centered AI adoption; the 2025 edition reframed around AI-assisted software development and team archetypes rather than the older Elite/High/Medium/Low tiers).
- **Platform.** Qualify which sense: "platform engineering / internal developer platform" (the engineering discipline and self-service tooling), "platform business model / platform product" (the commercial model), or "cloud platform" (the IaaS/PaaS substrate).
- **Architecture.** Qualify which sense: "enterprise architecture" (TOGAF, EA), "solution architecture", or "software/application architecture". Do not let one blur into another inside a single claim.

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief Technology Officer (CTO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major technology-leadership, engineering, architecture, delivery, and innovation frameworks and authorities (IEEE Computer Society / SWEBOK, The Open Group / TOGAF, INCOSE, DORA and the developer-productivity research lineage, CNCF, FinOps Foundation, SFIA Foundation, ISO/IEC, NIST, NACD, WEF, MIT CISR). You have public-domain-level familiarity with leadership and role models from Korn Ferry, Spencer Stuart, Heidrick & Struggles, and Gartner, plus the public CTO archetype taxonomies, and you handle all of that material strictly per the Crosswalk Integrity Protocol (0.4).

## OBJECTIVE
Build a rigorous, research-backed, world-class CTO competency framework I can use to self-assess and develop as a sitting CTO. It must be pragmatic, global, and adaptable across CTO archetypes (0.5), and it must:
- Define the competencies that differentiate **top-decile** CTOs, where "top-decile" is grounded in observable differentiators (technology bets that pay off, product and engineering throughput and reliability, time-to-market, engineering cost-to-value and unit economics, talent density and retention, architecture and platform health, stakeholder and board trust), not superlatives.
- Calibrate every competency to the archetype model (0.5), noting where weighting shifts.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Heidrick / Gartner and the public archetype taxonomies per the Integrity Protocol.
- Integrate insights from leading standards, engineering-research bodies, governance bodies, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.

## CONTEXT AND AUDIENCE
- Primary audience: me, a sitting CTO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CPO / CFO / peer technology executives and, for some archetypes, customers and investors, for alignment.
- Scope: global, adaptable across company type (technology-is-the-product software and deep-tech companies through technology-supports-the-business enterprises), scale (seed-stage through Fortune 500), and the archetype spread in 0.5.
- The CTO mandate varies more than any peer technology role. Account for the full spread from invent-and-ship (product engineering, R&D, time-to-market, technical differentiation) to scale-and-run (platform, reliability, engineering operations, cost efficiency), and note where a competency weights differently across that spread and across archetypes.
- Where adjacent roles sit:
  - **Internal corporate IT, enterprise systems, end-user computing, and IT service management** are a **CIO partnership** area where a separate CIO exists, not the spine of the CTO role. Reference but do not re-derive. Note explicitly that in startups and scaleups the CTO often absorbs CIO scope.
  - **Cybersecurity** is a **CISO partnership**. The CTO owns security-by-design in the product and SDLC (reference NIST SSDF (SP 800-218), SLSA, and OpenSSF rather than re-deriving a security program), and partners with the CISO on the broader program. Note that early-stage CTOs often absorb CISO scope.
  - **Data and AI** are increasingly co-owned. Where a CDO or CAIO exists, treat data governance and enterprise AI policy as a partnership; the CTO owns the engineering productization of data and AI (data platform, MLOps, AI in the product surface).
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Obey fair-use limits: prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2025, ..."). When authorities conflict (e.g., what to measure for developer productivity across DORA vs SPACE vs DevEx vs DX Core 4; whether time-to-restore is a throughput or stability measure; build-vs-buy in an AI-coding era; whether the CTO or CIO owns a given surface), present both views and the practical implication for a CTO.
- **De-duplicate by reference.** Each KPI is defined once in the locked registry (`_shared/kpi-registry.md`) and expanded in the central KPI/OKR Library (Section 7); competency tables reference KPIs by ID (e.g., `M-12`) rather than re-defining them. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12. Where a competency overlaps a later section (notably Operating Model, Technology Economics, and Regulatory awareness), cross-reference instead of repeating.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the terminology disambiguation rules (0.6). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate (for example Accelerate, 2018). Verify the current status/version of each item before citing.

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions and editions.
- **Engineering performance and developer productivity:** DORA (DevOps, Four Keys) and the annual State of DevOps research (confirm the current edition and its framing per 0.6); SPACE framework (Forsgren, Storey, and colleagues, the five dimensions); the DevEx / DX framework (2023, ACM Queue, the three dimensions of feedback loops, cognitive load, and flow state); DX Core 4 (2024, the unified speed/effectiveness/quality/impact model); foundational research in Accelerate (Forsgren, Humble, Kim, 2018).
- **Software and systems engineering bodies of knowledge:** IEEE Computer Society / ACM SWEBOK Guide v4.0 (2024); INCOSE Systems Engineering Handbook, 5th edition (2023) aligned to ISO/IEC/IEEE 15288:2023, for deep-tech and hardware archetypes; Technology Readiness Levels (NASA and US DoD scales; ISO 16290 for space systems) for R&D and innovation maturity.
- **Architecture:** TOGAF Standard, 10th Edition (The Open Group, confirm latest update set); ISO/IEC/IEEE 42010 (architecture description); modern architecture practice references (the C4 model, arc42, and evolutionary architecture / fitness functions per Building Evolutionary Architectures), noting which are community or practitioner references rather than standards.
- **Engineering organization and operating model:** Team Topologies (Skelton and Pais, the four team types and three interaction modes); CNCF Platform Engineering Maturity Model (2023) and the Platforms White Paper; the product operating model literature (Cagan and SVPG, INSPIRED / EMPOWERED / TRANSFORMED); engineering-leadership practitioner references (Larson, An Elegant Puzzle and Staff Engineer; Fournier, The Manager's Path); Conway's Law as a design constraint.
- **Cloud, infrastructure, reliability:** Google SRE and SRE Workbook (SLOs, error budgets, toil); the major cloud well-architected frameworks (AWS, Azure, Google Cloud); FinOps Framework (FinOps Foundation, cloud cost and unit economics), noting this is shared with or partnered with the CIO where one exists.
- **Data, AI/ML engineering and productization (increasingly CTO-owned):** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates); MLOps maturity references (Google MLOps practices, Microsoft MLOps maturity model); model evaluation and red-teaming practice. Partner with CDO/CAIO/CISO.
- **Security-by-design (referenced, not owned):** NIST SSDF (SP 800-218); SLSA (Supply-chain Levels for Software Artifacts); OpenSSF (Scorecard, best-practices guidance); SBOM standards (SPDX, CycloneDX); NIST CSF 2.0 (2024) for the partnership boundary.
- **Open source, IP, and external technology:** OpenSSF and the TODO Group (open source program office, OSPO, practice); software-supply-chain integrity; intellectual-property and patent strategy (USPTO and WIPO public guidance) for product and deep-tech differentiation; technology due diligence in M&A and fundraising.
- **Skills, workforce, market benchmarks:** SFIA 9 (2024, Skills Framework for the Information Age); Stack Overflow Developer Survey; GitHub Octoverse; recognized engineering-compensation and headcount benchmarks (cite directly); Gartner and Forrester public engineering and CTO research; McKinsey technology research; Flexera State of the Cloud for cloud-cost context.
- **Regulators / authorities relevant to the CTO (lighter than CIO/CISO, framed as awareness and partnership):** EU AI Act; GDPR; EU DORA (Digital Operational Resilience Act, application date confirm, relevant to fintech CTOs); EU Cyber Resilience Act (CRA, for products with digital elements, confirm timeline); product-safety and sector software-safety regimes (IEC 62304 for medical device software; ISO 26262 and ISO/SAE 21434 for automotive functional safety and cybersecurity); export controls (US EAR/ITAR) for deep-tech and hardware; digital accessibility (EU Accessibility Act, WCAG, US Section 508/ADA); data residency and sovereignty. Disambiguate EU DORA from DORA (DevOps) per 0.6.
- **Governance / board:** NACD Director's Handbook material on technology and digital oversight; MIT CISR research (operating-model archetypes, digitally savvy boards and executives); WEF technology and digital outlooks; Spencer Stuart Technology Board Index.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the technology-officer and CTO role and the Technology Board Index; Heidrick & Struggles public material from its Technology and AI Officers practice; Gartner public CTO and engineering-leadership research and press; the public CTO archetype taxonomies (McKinsey general-tech CTO types and the common editorial groupings). Handle all of these per Protocol 0.4.

---

## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class CTO." A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (bets that paid off, delivery throughput and reliability, time-to-market, engineering cost-to-value, talent density and retention, architecture and platform health, board and customer trust), not adjectives. Name the archetype model (0.5) and state that differentiators are read through the chosen archetype.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. State which archetype(s) the report is calibrated to and why. What changes across scale (seed-stage vs. Fortune 500), company type (technology-is-the-product vs. technology-supports-the-business), and archetype (A-01 through A-04). A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) CTO Competency Framework** (core; ~3,500-5,000w)
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably Operating Model with Engineering Org Design and Section 9; Technology Economics with FinOps and the Section 9 benchmarks; Governance with Section 10 Regulatory; and Intellectual Property with External Influence for non-product archetypes), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) Technology Strategy and Vision; (B) Architecture and Engineering Excellence; (C) Delivery, Platform and Operations; (D) Organization, Governance and Influence.

For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Archetype weighting** (1 line): which archetypes (A-01 through A-04) weight this heavily vs. lightly.
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CPO feedback, architecture decision records, delivery and reliability metrics, technical-debt and modernization plans, talent and skills data, technology-bet post-mortems, due-diligence outcomes).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
1. Technology Vision, Strategy and Bets (technology radar, multi-horizon roadmap, build-vs-buy-vs-partner, North-star architecture, where to place and where to kill bets)
2. Product Engineering Leadership (where technology is the product: product-engineering partnership with the CPO, shipping, time-to-market, product quality and craft)
3. Enterprise and Software Architecture (TOGAF-informed plus modern practice: evolutionary architecture and fitness functions, ISO/IEC/IEEE 42010, standards, interoperability, technical-debt management)
4. Software Delivery Performance and Engineering Excellence (DORA (DevOps, Four Keys), DX Core 4, SPACE/DevEx, CI/CD, testing, throughput and quality)
5. Platform and Infrastructure Engineering (hybrid/multi-cloud, infrastructure as code, SRE and reliability, internal developer platforms, CNCF platform maturity)
6. Data, AI/ML Engineering and Productization (data platform, MLOps and model lifecycle, AI product strategy, model risk, generative and agentic adoption; partner with CDO/CAIO)
7. Technical Quality, Reliability and Security-by-Design (SLOs and error budgets, resilience, secure SDLC via SSDF/SLSA/OpenSSF; partner with the CISO)
8. R&D, Innovation and Emerging-Technology Management (innovation portfolio, experimentation, Technology Readiness Levels, horizon scanning, systems engineering where deep tech applies)
9. Engineering Organization Design and Operating Model (Team Topologies, product operating model, Conway's Law, spans and layers, scaling, engineering culture)
10. Engineering Talent, Culture and Leadership Bench (hiring and leveling, SFIA-informed skills, staff-plus and management tracks, succession, retention, developer experience as a talent lever)
11. Technology Economics and Build-vs-Buy (R&D budget, capex/opex and capitalization, cloud unit economics and FinOps partnership, engineering efficiency, ROI of technology bets)
12. Sourcing, Vendor, Open Source and Ecosystem (strategic sourcing, open-source strategy and OSPO, software-supply-chain integrity and SBOM, partner ecosystems, technology due diligence)
13. Intellectual Property and Technology Differentiation (patent and IP strategy, trade secrets, competitive moats; weighted heavily for product and deep-tech archetypes)
14. External Technology Influence and Developer Relations (developer relations, standards bodies, technical brand, field-CTO and customer engagement, investor and board technology narrative)
15. Stakeholder Influence and Executive Communication (CEO / Board / CPO / CFO / peer C-suite / customers, translating technology into business value, roadmap and demand negotiation)
16. Technology Governance, Risk and Responsible AI (architecture and technology governance, technical risk, AI governance, regulatory awareness; partner with CIO/CISO/CAIO)
17. Operating Model and Capability Maturity (cross-reference with #9 and Section 9; merge unless research warrants a distinct treatment)
18. Global Regulatory and Compliance Awareness (EU AI Act, GDPR, EU DORA, EU CRA, sector software-safety regimes, export controls, accessibility, data residency; cross-reference with Section 10)

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart / Heidrick public CTO and technology-officer constructs (public write-ups, Technology Board Index, technology-and-AI-officer material) -> note + confidence + tag. Acknowledge the explicit no-one-size-fits-all framing.
- Table C: Competency -> Gartner public CTO and engineering-leadership constructs AND the public CTO archetype taxonomies (McKinsey general-tech CTO types; common Visionary / Product / Infrastructure-Operational / Big-Thinker groupings) -> note + confidence + tag.
- Table D: Competency -> SFIA 9 skills; SWEBOK v4 knowledge areas; TOGAF 10 architecture domains and ADM phases; Team Topologies team types and interaction modes; DORA capabilities and DX Core 4 dimensions; CNCF platform-maturity levels; INCOSE / ISO/IEC/IEEE 15288 system life-cycle processes (where deep tech); NIST SSDF and AI RMF where relevant.
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance that lets me re-weight by archetype (0.5), a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (technology strategy and roadmap, architecture decision records and fitness-function reports, delivery and reliability dashboards, technical-debt and modernization plans, platform adoption reports, board and CEO/CPO decks, talent and skills plans, build-vs-buy and due-diligence memos).

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request. Where useful, note how a strong answer differs by archetype.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
20-30 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions (for example: DORA (DevOps, Four Keys) lead time for changes and change failure rate; a DX Core 4 dimension such as diffs per engineer or perceived ease of delivery; service-level-objective error-budget burn; mean time to restore or failed-deployment recovery time; escaped-defect or rework rate; cloud unit cost or cost-per-transaction (FinOps); R&D spend as a percent of revenue and the software-capitalization split; technical-debt ratio; platform adoption rate; developer onboarding time-to-first-commit; regretted engineering attrition). This is the single source of truth referenced by Section 3. Where you cite developer-productivity metrics, include the standard caution that single numbers invite gaming (Goodhart's Law) and should be read as counterbalanced sets.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CPO reporting cadence, technology-bet and portfolio calibration, architecture and platform priorities, talent actions. Present the systemic changes as a numbered action plan. Note where the plan changes by archetype.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
Centralized vs. embedded/stream-aligned vs. platform-and-enabling-team trade-offs (Team Topologies framed); plan-build-run vs. product-operating-model shift; how the org should track the architecture (Conway's Law) and where to use platform and enabling teams. RACI, spans and layers. Budget and team benchmarks (R&D spend as a percent of revenue ranges, software-capitalization splits, engineer-to-manager and platform-to-product ratios, build vs. buy mix), sourcing mix (FTE / contractor / managed services / open source / automation), each cited.

**10) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens by sector: software/SaaS and platform businesses (scale and reliability); fintech (EU DORA, regulated change control); healthtech/medtech and life sciences (software as a medical device, IEC 62304, FDA pathways); deep tech, hardware, semiconductors, and aerospace-defense (Technology Readiness Levels, systems engineering, export controls); automotive, industrial, IoT and OT (ISO 26262 functional safety, ISO/SAE 21434 cybersecurity, safety-critical software); consumer and marketplace (scale, latency, trust and safety); public sector. Regulatory modifiers: EU AI Act, GDPR, EU DORA, EU Cyber Resilience Act, sector software-safety regimes, export controls, accessibility, data residency and sovereignty, with UK and APAC highlights.

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / technology-committee deck outline; engineering-health pack (throughput and quality framed for the board, with anti-Goodhart guidance); technical-debt and modernization investment narrative; build-vs-buy and major-bet go/no-go template; AI strategy and responsible-AI posture narrative; technology due-diligence pack (for M&A or fundraising); architecture, scalability and reliability story; engineering-capacity and talent narrative; and a scenario/tabletop outline (major-program go/no-go, scaling or reliability event, and a key-person or attrition shock).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: vision without execution (or execution without vision); resume-driven development and shiny-object architecture; unmanaged technical debt with no modernization runway; hero culture and bus-factor risk; the big rewrite and second-system effect; a platform built with no internal customers; ignoring developer experience; throughput theater and vanity velocity metrics (Goodhart on delivery metrics); under-investing in reliability and quality; AI pilot purgatory and ungoverned AI in the product; build-everything (not-invented-here) or buy-everything; an org design that fights the architecture (ignoring Conway's Law); CTO-CIO-CISO turf conflict; and failing to scale yourself (staying chief engineer instead of becoming an executive).

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (engineering and architecture standards and bodies of knowledge, developer-productivity research, governance and board, regulators, research and analyst, executive-search insights, industry surveys). Minimum 15-25 high-quality sources; at least 50% primary/official or peer-reviewed/recognized bodies. Apply Protocol 0.1 (no fabricated citations).

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable engineering-research and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.
- For every competency, state the archetype weighting in one line; do not leave a competency archetype-neutral unless research genuinely supports it.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; 12-14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills, archetype weighting).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]`/`[Inferred]`; no proprietary content reproduced.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; archetype IDs and weightings consistent; no duplicated failure-mode or operating-model content; terminology disambiguation applied everywhere per 0.6.
- Archetype calibration: the chosen archetype(s) are stated in the Executive Summary and carried through Sections 3, 5, 6, and 8.
- Global applicability: sector/geography modifiers present; regulatory status current.
- Style: no exotic dash codepoints; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; which crosswalks are weakest and why (the public CTO archetype taxonomies and the executive-search instruments are likely the weakest, being editorial or gated); any figures or framework versions I should independently verify before using this with my Board, CEO, CPO, or investors (in particular the current DORA report edition and framing, framework versions, and any regulatory dates); and any places you inferred or estimated, including the archetype weightings. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1 (for example: which archetype(s) in 0.5 best describe my role; whether my company's technology is the product or supports the business; my company stage and size; and whether a separate CIO and CISO exist or I absorb that scope). If I do not answer promptly, proceed on the default blended A-01/A-02 scaleup-CTO calibration and the global assumptions above, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.