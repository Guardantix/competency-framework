# RESEARCH PROMPT: World-Class Chief Product Officer (CPO) Competency Framework (Claude Code edition)

> Run this in Claude Code. It is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing between steps.
>
> This prompt is assembled by the `competency` CLI as `core + delta`: the shared methodology below is role-agnostic; the role-specific seeds (persona, competency candidates, regulatory landscape, benchmark sources, disambiguation rules) come from `prompts/_deltas/cpo.md`; the run-config numbers come from `cpo-framework/role.yaml`. Do not hand-edit this file; edit the core, the delta, or `role.yaml` and re-run `competency prompt cpo`.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./cpo-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./cpo-framework/_scratch/` for individual sub-agent outputs
  - `./cpo-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./cpo-framework/output/cpo-framework-part1-framework-and-crosswalks.md` (Sections 1-4, target 6,000-8,000 words)
  - `./cpo-framework/output/cpo-framework-part2-assessment-and-metrics.md` (Sections 5-7, target 4,000-5,500 words)
  - `./cpo-framework/output/cpo-framework-part3-plans-toolkits-references.md` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs (M-01 to M-30) cited in Part 1 must resolve to their single definition in Part 2, Section 7. Competency IDs C-01 to C-14 are consistent across all three parts.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`. (In the migrated config-driven shape these three are rendered VIEWS of the spine via `competency render cpo`; author the spine and render rather than hand-writing them.)
  - `competencies.md`: the final 14 competencies grouped into the capability domains, each with a one-line definition and a stable ID (e.g., `C-01`). Merge known overlaps here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID, name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file.
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the role-specific disambiguation rules in 0.5) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent all the `_shared/` contracts plus its assignment, and require it to (a) use only the locked competency set and KPI IDs, (b) cite only from `sources.md`, recording any genuinely new, live-verified source in its manifest as `[NEW-n]` rather than editing `sources.md` (concurrent writes corrupt it), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return ONLY a short `=== MANIFEST ===` block (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files (stripping each manifest), then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; no duplicated failure-mode or operating-model content; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; every role-specific disambiguation rule (0.5) is applied everywhere; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, or CFO.

**0.4 Crosswalk Integrity Protocol (proprietary, gated instruments).** For every mapping to a proprietary instrument:
- Map only to the framework's **publicly documented structure** (publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 Role-specific integrity rules.**
**Product-role disambiguation rule (critical for this role).** Two acronym families recur in a CPO framework and both create genuine confusion. Never use the bare term; always disambiguate:
- "CPO" in this document always means **Chief Product Officer**. When referencing peers who share the acronym, write the full title: **Chief Procurement Officer**, **Chief People Officer** (or CHRO), **Chief Privacy Officer**. Never let a bare "CPO" stand for anything but the product role here.
- "PM" is ambiguous. Always write **Product Manager**, **Project Manager**, or **Product Marketing Manager (PMM)** in full. Likewise distinguish **product management** (the discipline this framework covers), **project management** (delivery coordination), and **product marketing** (positioning, messaging, launch, sales enablement).
- Secondary clause: "DORA" also collides. Use "DORA (DevOps, Four Keys)" for the DevOps Research and Assessment delivery metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time) when referenced in the engineering-partnership context, and "EU DORA (Digital Operational Resilience Act)" only if it surfaces in a fintech sector modifier.
This rule lives in `style.md` and is checked during reconciliation.

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief Product Officer (CPO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major product-leadership, discovery, growth, and operating-model authorities (Silicon Valley Product Group / Marty Cagan, Melissa Perri, Teresa Torres, the Jobs-to-be-Done school, Pragmatic Institute, Mind the Product, Reforge, the Lean Startup tradition, Amplitude's North Star Framework, OKR practice, Team Topologies, the Nielsen Norman Group, and the relevant standards and regulators). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).

## OBJECTIVE
Build a rigorous, research-backed, world-class CPO competency framework I can use to self-assess and develop as a sitting CPO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CPOs, where "top-decile" is grounded in observable differentiators (product-driven revenue and growth contribution, retention and net revenue retention, activation and time-to-value, discovery rigor and bet hit-rate, product-quality and trust outcomes, talent and operating-model maturity, stakeholder trust), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading product authorities, standards, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.

## CONTEXT AND AUDIENCE
- Primary audience: me, a sitting CPO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CFO / CRO / CTO / Head of Design / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (seed and early-stage to public-company and Fortune 500) and business models (B2B SaaS, B2C / consumer, marketplace and platform, fintech, healthtech, hardware/IoT, public sector) and go-to-market motions (product-led growth, sales-led, hybrid).
- The CPO mandate varies. Account for the full spread from zero-to-one (new product creation, product-market fit) to scale-and-optimize (growth, retention, monetization of an established portfolio) to turnaround / transformation (moving a feature factory to the product operating model), and note where a competency weights differently across that spread.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2025, ..."). When authorities conflict, present both views and the practical implication for the role.
- **De-duplicate by reference.** Each KPI is defined once in `_shared/kpi-registry.md` and expanded in the central KPI/OKR Library (Section 7); competency tables reference KPIs by ID. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12. Where a competency overlaps a later section, cross-reference instead of repeating.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the role-specific disambiguation rules (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate. Verify the current status/version of each item before citing.
- **Where engineering, design, and data sit (CPO-specific):** treat technology delivery as a CPO partnership competency (with the CTO as peer, the Head of Design as peer or report, and data/analytics as a shared capability), not as the spine of the role. Reference engineering delivery performance via DORA (DevOps, Four Keys) and Team Topologies, and security via the CISO partnership, rather than re-deriving an engineering or security program.

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions.
- **Product operating model and craft:** Silicon Valley Product Group (Marty Cagan and partners): INSPIRED, EMPOWERED, and TRANSFORMED (the product operating model and its product-first principles); Melissa Perri, Escaping the Build Trap (and the Product Thinking body of work); Teresa Torres, Continuous Discovery Habits (the opportunity solution tree, outcome-opportunity-solution structure); Pragmatic Institute Pragmatic Framework (the 37-box, market-driven product lifecycle model, confirm current structure); Mind the Product and the ProductTank community; Reforge product-strategy and growth curricula; Product School and ProductPlan reference material (use as secondary).
- **Discovery, design, and customer insight:** Jobs-to-be-Done (Clayton Christensen; Tony Ulwick / Outcome-Driven Innovation; Bob Moesta); Lean Startup (Eric Ries: build-measure-learn, MVP); the Nielsen Norman Group on usability and UX research; design-thinking and design-systems references; the Kano model for feature satisfaction.
- **Metrics, growth, and monetization:** Amplitude's North Star Framework (North Star metric plus input metrics); AARRR / Pirate Metrics (Dave McClure, 500 Global); Google's HEART framework with the Goals-Signals-Metrics method; OKRs (John Doerr, Measure What Matters; Christina Wodtke, Radical Focus); Lean Analytics (Croll and Yoskovitz); RICE prioritization (Intercom); product-led growth (Wes Bush / ProductLed; OpenView PLG research and benchmarks, confirm current publisher status); pricing and packaging (value-based pricing; Van Westendorp price sensitivity; ProfitWell / Paddle monetization research); SaaS economics benchmarks (Bessemer Cloud / state-of-cloud, KeyBanc / OpenView SaaS surveys, confirm latest editions).
- **Engineering and delivery partnership (referenced, not owned):** DORA (DevOps, Four Keys) delivery metrics from the Accelerate research and the annual State of DevOps / DORA reports; Team Topologies (Skelton and Pais) for team design and cognitive load; scaled-delivery references (agile, SAFe, dual-track) for product-and-delivery context only.
- **AI and data product strategy:** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates and the Article 5 prohibitions on manipulative and deceptive techniques); responsible-AI and model-risk references relevant to product features.
- **Regulators / authorities relevant to the CPO:** EU AI Act (Article 5 manipulation/deception prohibitions; phased application, confirm dates); GDPR (privacy by design and by default; EDPB guidelines on deceptive design patterns, 2022); EU Digital Services Act, DSA (Article 25 dark-patterns prohibition, transparency and advertising rules); EU Digital Markets Act, DMA (gatekeeper obligations, Article 5(2) consent, Article 13 anti-circumvention); the proposed EU Digital Fairness Act, DFA (dark patterns, addictive design, personalized pricing; confirm status, still a proposal as of 2025-2026); European Accessibility Act, EAA (Directive (EU) 2019/882, in force since 28 June 2025) with EN 301 549 and WCAG 2.1 AA as the operative baseline and WCAG 2.2 as recommended best practice; US ADA and Section 508 digital accessibility; FTC action on dark patterns / deceptive design and the negative-option / click-to-cancel rulemaking; COPPA (children's data; note the Epic Games and YouTube enforcement actions); UK Online Safety Act 2023 and the UK Age Appropriate Design Code (Children's Code); the California Age-Appropriate Design Code Act; sector rules where products touch them (HIPAA for health, PCI DSS for payments, financial-services rules, data residency and sovereignty). Disambiguate EU DORA from DORA (DevOps) per 0.5.
- **Governance / board:** NACD and comparable board guidance on product, innovation, and digital-growth oversight; board-readiness write-ups for product executives; WEF technology and consumer-trust outlooks where relevant.
- **Benchmarks / workforce / market:** product-organization and compensation benchmarks (Product-Manager-to-engineer and designer-to-PM ratios, product/R&D spend as a percent of revenue); product-analytics and adoption benchmarks (Pendo, Amplitude, Productboard, where published and dated); state-of-product and product-management surveys; SaaS metrics benchmarks (NRR, CAC payback, magic number, from cited surveys). Cite directly.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CPO and product-leadership role, product-organization design, and board readiness; Heidrick & Struggles and Russell Reynolds public insights on the product-officer role where available; Gartner public product-management and product-leadership research and press where available. Handle all per Protocol 0.4, and note where public structure is thin.

---

## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class cpo." A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (product-driven revenue and growth, retention and net revenue retention, activation and time-to-value, discovery rigor and bet hit-rate, product quality and customer trust, talent and operating-model maturity, stakeholder trust), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (seed/early-stage vs growth vs public-company), business model (B2B SaaS / B2C / marketplace and platform / fintech / healthtech / hardware), go-to-market motion (product-led vs sales-led vs hybrid), and mandate (zero-to-one vs scale-and-optimize vs turnaround/transformation). A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) CPO Competency Framework** (core; ~3,500-5,000w)
GROUP the competencies into the capability domains and resolve overlaps: where two competencies substantially overlap, either merge them or cross-reference rather than duplicating content. Aim for 14 distinct, fully developed competencies. For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, customer and market outcomes, retention and growth metrics, discovery and experiment records, launch and adoption results, product-quality and trust indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
1. Product Vision and Strategy (customer-centric vision, insight-driven strategy, portfolio strategy, where-to-play bets, product-market fit)
2. Market, Customer and Competitive Insight (market sensing, Jobs-to-be-Done, segmentation, voice of customer, competitive and category strategy)
3. Product Discovery and Validation (continuous discovery, opportunity solution trees, assumption and risk testing, experimentation, dual-track discovery and delivery)
4. Outcome-Based Roadmapping and Prioritization (outcomes over outputs, roadmaps as intent, RICE/Kano and other prioritization, OKRs, sequencing and tradeoffs)
5. Product Economics, Pricing and Monetization (business cases, pricing and packaging, unit economics, P&L and margin awareness, monetization models)
6. Growth and Lifecycle Management (acquisition/activation/retention/referral/expansion, PLG vs sales-led, funnel and lifecycle, churn and reactivation)
7. Product Analytics, Metrics and Experimentation (North Star and input metrics, instrumentation, A/B testing, metric trees, data literacy and judgment)
8. UX, Design and Product Craft (design and research partnership, usability, accessibility, design systems, quality and the bar for "good")
9. Technology and Architecture Fluency (engineering partnership, platform thinking, build/buy/partner, technical-debt and reliability tradeoffs)
10. AI and Data Product Strategy (AI-enabled products, data and model strategy, responsible-AI and AI-product risk; partner with CTO/CAIO/CDO)
11. Go-to-Market and Commercial Alignment (product marketing partnership, launch, sales enablement, pricing GTM, cross-functional commercial alignment)
12. Product Delivery and Operating Model (empowered product teams, product trios, agile and dual-track delivery, product operations, throughput and quality)
13. Product Organization, Talent and Coaching (org design and team topology, hiring and leveling, coaching Product Managers, succession, product culture)
14. Stakeholder Influence and Executive Communication (CEO / Board / CFO / CRO / CTO / customers, narrative and storytelling, demand and expectation management)
15. Product Governance, Trust and Responsible Design (privacy by design, safety, accessibility, avoidance of dark patterns and addictive design, product ethics)
16. Global Regulatory and Compliance Fluency (EU AI Act, GDPR, EU DSA and DMA, accessibility/EAA, children's-safety codes, consumer-protection and dark-pattern rules, data residency)
17. Portfolio and Lifecycle Governance (portfolio management, investment governance, build/buy/partner, end-of-life and sunset decisions)

Resolve the known overlaps when grouping into four domains: #12 Product Delivery and Operating Model with #13 Product Org/Talent and Section 9; #5 Product Economics and Pricing with #6 Growth and Monetization and Section 11; and #15 Product Governance and Trust with #16 Regulatory Fluency and Section 10. Merge or cross-reference rather than duplicate, landing on 12-14 competencies.

Suggested domains: (A) Product Strategy and Business Leadership; (B) Discovery, Design and Customer Insight; (C) Delivery, Growth and Operating Model; (D) Governance, Trust and People.

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart product-leadership / CPO archetypes and board-readiness traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner product-management / product-leadership constructs (publicly described research and press) -> note + confidence + tag.
- Table D: Competency -> product-craft frameworks: the SVPG product operating model dimensions (product, principles, people, process); the Pragmatic Framework boxes; Teresa Torres's outcome-opportunity-solution discovery structure; Jobs-to-be-Done; Google HEART with Goals-Signals-Metrics; OKR practice; and Team Topologies team types where useful.

Note that public, codified product-leadership constructs from Spencer Stuart and Gartner are thinner than their CIO/CISO equivalents; lean on `[Inferred]` with stated rationale and flag the weakness rather than overclaim (expect the Spencer Stuart and Gartner product-leadership mappings to be the weakest crosswalks, and call that out in the Limitations note).
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (product strategy and vision narrative, opportunity solution trees and discovery records, the roadmap and prioritization model, the North Star / metrics dashboard, the experiment backlog and results, pricing and packaging docs, GTM and launch plans, the org / leveling / competency matrix, and board and CEO/CFO product decks).

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
30 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions (for example: Net Revenue Retention (NRR) and Gross Revenue Retention (GRR); LTV:CAC ratio and CAC payback period; activation rate and time-to-value; retention curve and DAU/MAU stickiness; A/B test minimum detectable effect, sample size, and observed lift with significance; Net Promoter Score (NPS) and its limitations; feature adoption rate; product-qualified-lead (PQL) conversion; roadmap outcome attainment; cycle time and time-to-market, cross-referencing DORA (DevOps, Four Keys) for the delivery-partnership view). This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, product-review and board reporting cadence, outcome and OKR calibration, discovery cadence, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
Empowered product teams vs feature teams vs delivery/project teams; the product trio (Product Manager, design, engineering); product-led vs sales-led organizational implications; product operations; team topologies and platform vs stream-aligned teams; RACI, spans and layers. Benchmarks (cited): Product-Manager-to-engineer ratios, designer-to-PM and researcher-to-PM ratios, product and R&D spend as a percent of revenue, build/buy/partner mix. Present trade-offs, not a single prescribed model.

**10) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens in B2B SaaS, consumer/B2C, marketplaces and platforms, fintech, healthtech, hardware/IoT, and public sector. Regulatory modifiers: EU AI Act, GDPR, EU DSA and DMA, the European Accessibility Act and WCAG, children's-safety codes (COPPA, UK Children's Code, California Age-Appropriate Design), FTC dark-pattern and click-to-cancel rules, the proposed EU Digital Fairness Act, data residency and sovereignty, UK and APAC highlights.

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / product-review deck outline, product strategy and vision narrative, an outcome and portfolio dashboard pack, an investment and build-buy-partner narrative, a product-risk and customer-trust narrative, and a scenario outline (a major launch go/no-go and a product-market-fit or growth-stall review).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: the build trap and the feature factory; roadmaps managed as date-and-feature promises; output over outcome; the stakeholder-driven or HiPPO roadmap with no strategy; solution-first delivery with no discovery; vanity metrics and dashboard theater; local optimization absent a North Star; ungoverned or p-hacked experimentation; growth via dark patterns or addictive design that erodes trust; neglecting accessibility and product quality; pricing abdicated to sales; product-engineering-design misalignment; unmanaged platform and technical debt; AI feature theater with no realized value; and a weak Product-Manager organization with no leveling or coaching.

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (product authorities and frameworks, discovery and design, metrics and growth, governance and board, regulators, research and analyst, executive-search insights, industry surveys). Minimum 15-25 high-quality sources; at least 50% primary/official or recognized-body / peer-reviewed. Apply Protocol 0.1 (no fabricated citations).

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable industry and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; 14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]`/`[Inferred]`; no proprietary content reproduced.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; no duplicated failure-mode or operating-model content; role-specific disambiguation (0.5) applied everywhere.
- Global applicability: sector/geography modifiers present; regulatory status current.
- Style: no exotic dash codepoints; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; which crosswalks are weakest and why; any figures or framework versions I should independently verify before using this with my Board, CEO, or CFO; and any places you inferred or estimated. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1 (e.g., my industry, company size, current operating model, and whether my mandate leans run-the-business or transform-the-business). If I do not answer promptly, proceed on the global/general-enterprise assumptions, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.
