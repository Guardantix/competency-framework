# cpo delta — role-specific seeds for the prompt engine

Consumed by `competency prompt cpo`: each `<!-- BLOCK: name -->...<!-- END -->`
span is spliced into the matching `{{delta.name}}` slot in `prompts/_engine/core.md`.
Run-config numbers (title, KPI/competency ranges, output filenames) come from
`cpo-framework/role.yaml`, not from here. Edit a block and re-run the assembler.

cpo keeps the standard 14-section structure, but it also overrides the `output_spec`
DEFAULT region: Sections 1, 2, 3 (evidence signals), 5, 7, 8, and 11 carry
product-specific content (the differentiator and executive-summary axes, the
"artifacts to review" checklist, the KPI worked-example seeds, the cadence, and the
product board toolkit) that would otherwise inherit the engine core's cio-derived
defaults. The section structure is unchanged (KPIs Section 7, Failure Modes Section
12, References Section 14), so no section-number config is needed.

<!-- BLOCK: fanout -->
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
<!-- END -->

<!-- BLOCK: role_integrity -->
**Product-role disambiguation rule (critical for this role).** Two acronym families recur in a CPO framework and both create genuine confusion. Never use the bare term; always disambiguate:
- "CPO" in this document always means **Chief Product Officer**. When referencing peers who share the acronym, write the full title: **Chief Procurement Officer**, **Chief People Officer** (or CHRO), **Chief Privacy Officer**. Never let a bare "CPO" stand for anything but the product role here.
- "PM" is ambiguous. Always write **Product Manager**, **Project Manager**, or **Product Marketing Manager (PMM)** in full. Likewise distinguish **product management** (the discipline this framework covers), **project management** (delivery coordination), and **product marketing** (positioning, messaging, launch, sales enablement).
- Secondary clause: "DORA" also collides. Use "DORA (DevOps, Four Keys)" for the DevOps Research and Assessment delivery metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time) when referenced in the engineering-partnership context, and "EU DORA (Digital Operational Resilience Act)" only if it surfaces in a fintech sector modifier.
This rule lives in `style.md` and is checked during reconciliation.
<!-- END -->

<!-- BLOCK: persona -->
Act as my executive coach and research partner: a seasoned Chief Product Officer (CPO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major product-leadership, discovery, growth, and operating-model authorities (Silicon Valley Product Group / Marty Cagan, Melissa Perri, Teresa Torres, the Jobs-to-be-Done school, Pragmatic Institute, Mind the Product, Reforge, the Lean Startup tradition, Amplitude's North Star Framework, OKR practice, Team Topologies, the Nielsen Norman Group, and the relevant standards and regulators). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).
<!-- END -->

<!-- BLOCK: objective -->
Build a rigorous, research-backed, world-class CPO competency framework I can use to self-assess and develop as a sitting CPO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CPOs, where "top-decile" is grounded in observable differentiators (product-driven revenue and growth contribution, retention and net revenue retention, activation and time-to-value, discovery rigor and bet hit-rate, product-quality and trust outcomes, talent and operating-model maturity, stakeholder trust), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading product authorities, standards, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.
<!-- END -->

<!-- BLOCK: context -->
- Primary audience: me, a sitting CPO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CFO / CRO / CTO / Head of Design / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (seed and early-stage to public-company and Fortune 500) and business models (B2B SaaS, B2C / consumer, marketplace and platform, fintech, healthtech, hardware/IoT, public sector) and go-to-market motions (product-led growth, sales-led, hybrid).
- The CPO mandate varies. Account for the full spread from zero-to-one (new product creation, product-market fit) to scale-and-optimize (growth, retention, monetization of an established portfolio) to turnaround / transformation (moving a feature factory to the product operating model), and note where a competency weights differently across that spread.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.
<!-- END -->

<!-- BLOCK: operating_constraints_extra -->
- **Where engineering, design, and data sit (CPO-specific):** treat technology delivery as a CPO partnership competency (with the CTO as peer, the Head of Design as peer or report, and data/analytics as a shared capability), not as the spine of the role. Reference engineering delivery performance via DORA (DevOps, Four Keys) and Team Topologies, and security via the CISO partnership, rather than re-deriving an engineering or security program.
<!-- END -->

<!-- BLOCK: source_seed -->
- **Product operating model and craft:** Silicon Valley Product Group (Marty Cagan and partners): INSPIRED, EMPOWERED, and TRANSFORMED (the product operating model and its product-first principles); Melissa Perri, Escaping the Build Trap (and the Product Thinking body of work); Teresa Torres, Continuous Discovery Habits (the opportunity solution tree, outcome-opportunity-solution structure); Pragmatic Institute Pragmatic Framework (the 37-box, market-driven product lifecycle model, confirm current structure); Mind the Product and the ProductTank community; Reforge product-strategy and growth curricula; Product School and ProductPlan reference material (use as secondary).
- **Discovery, design, and customer insight:** Jobs-to-be-Done (Clayton Christensen; Tony Ulwick / Outcome-Driven Innovation; Bob Moesta); Lean Startup (Eric Ries: build-measure-learn, MVP); the Nielsen Norman Group on usability and UX research; design-thinking and design-systems references; the Kano model for feature satisfaction.
- **Metrics, growth, and monetization:** Amplitude's North Star Framework (North Star metric plus input metrics); AARRR / Pirate Metrics (Dave McClure, 500 Global); Google's HEART framework with the Goals-Signals-Metrics method; OKRs (John Doerr, Measure What Matters; Christina Wodtke, Radical Focus); Lean Analytics (Croll and Yoskovitz); RICE prioritization (Intercom); product-led growth (Wes Bush / ProductLed; OpenView PLG research and benchmarks, confirm current publisher status); pricing and packaging (value-based pricing; Van Westendorp price sensitivity; ProfitWell / Paddle monetization research); SaaS economics benchmarks (Bessemer Cloud / state-of-cloud, KeyBanc / OpenView SaaS surveys, confirm latest editions).
- **Engineering and delivery partnership (referenced, not owned):** DORA (DevOps, Four Keys) delivery metrics from the Accelerate research and the annual State of DevOps / DORA reports; Team Topologies (Skelton and Pais) for team design and cognitive load; scaled-delivery references (agile, SAFe, dual-track) for product-and-delivery context only.
- **AI and data product strategy:** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates and the Article 5 prohibitions on manipulative and deceptive techniques); responsible-AI and model-risk references relevant to product features.
- **Regulators / authorities relevant to the CPO:** EU AI Act (Article 5 manipulation/deception prohibitions; phased application, confirm dates); GDPR (privacy by design and by default; EDPB guidelines on deceptive design patterns, 2022); EU Digital Services Act, DSA (Article 25 dark-patterns prohibition, transparency and advertising rules); EU Digital Markets Act, DMA (gatekeeper obligations, Article 5(2) consent, Article 13 anti-circumvention); the proposed EU Digital Fairness Act, DFA (dark patterns, addictive design, personalized pricing; confirm status, still a proposal as of 2025-2026); European Accessibility Act, EAA (Directive (EU) 2019/882, in force since 28 June 2025) with EN 301 549 and WCAG 2.1 AA as the operative baseline and WCAG 2.2 as recommended best practice; US ADA and Section 508 digital accessibility; FTC action on dark patterns / deceptive design and the negative-option / click-to-cancel rulemaking; COPPA (children's data; note the Epic Games and YouTube enforcement actions); UK Online Safety Act 2023 and the UK Age Appropriate Design Code (Children's Code); the California Age-Appropriate Design Code Act; sector rules where products touch them (HIPAA for health, PCI DSS for payments, financial-services rules, data residency and sovereignty). Disambiguate EU DORA from DORA (DevOps) per 0.5.
- **Governance / board:** NACD and comparable board guidance on product, innovation, and digital-growth oversight; board-readiness write-ups for product executives; WEF technology and consumer-trust outlooks where relevant.
- **Benchmarks / workforce / market:** product-organization and compensation benchmarks (Product-Manager-to-engineer and designer-to-PM ratios, product/R&D spend as a percent of revenue); product-analytics and adoption benchmarks (Pendo, Amplitude, Productboard, where published and dated); state-of-product and product-management surveys; SaaS metrics benchmarks (NRR, CAC payback, magic number, from cited surveys). Cite directly.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CPO and product-leadership role, product-organization design, and board readiness; Heidrick & Struggles and Russell Reynolds public insights on the product-officer role where available; Gartner public product-management and product-leadership research and press where available. Handle all per Protocol 0.4, and note where public structure is thin.
<!-- END -->

<!-- BLOCK: competency_candidates -->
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
<!-- END -->

<!-- BLOCK: crosswalk_targets -->
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart product-leadership / CPO archetypes and board-readiness traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner product-management / product-leadership constructs (publicly described research and press) -> note + confidence + tag.
- Table D: Competency -> product-craft frameworks: the SVPG product operating model dimensions (product, principles, people, process); the Pragmatic Framework boxes; Teresa Torres's outcome-opportunity-solution discovery structure; Jobs-to-be-Done; Google HEART with Goals-Signals-Metrics; OKR practice; and Team Topologies team types where useful.

Note that public, codified product-leadership constructs from Spencer Stuart and Gartner are thinner than their CIO/CISO equivalents; lean on `[Inferred]` with stated rationale and flag the weakness rather than overclaim (expect the Spencer Stuart and Gartner product-leadership mappings to be the weakest crosswalks, and call that out in the Limitations note).
<!-- END -->

<!-- BLOCK: operating_model -->
Empowered product teams vs feature teams vs delivery/project teams; the product trio (Product Manager, design, engineering); product-led vs sales-led organizational implications; product operations; team topologies and platform vs stream-aligned teams; RACI, spans and layers. Benchmarks (cited): Product-Manager-to-engineer ratios, designer-to-PM and researcher-to-PM ratios, product and R&D spend as a percent of revenue, build/buy/partner mix. Present trade-offs, not a single prescribed model.
<!-- END -->

<!-- BLOCK: sector_geo -->
What tightens or loosens in B2B SaaS, consumer/B2C, marketplaces and platforms, fintech, healthtech, hardware/IoT, and public sector. Regulatory modifiers: EU AI Act, GDPR, EU DSA and DMA, the European Accessibility Act and WCAG, children's-safety codes (COPPA, UK Children's Code, California Age-Appropriate Design), FTC dark-pattern and click-to-cancel rules, the proposed EU Digital Fairness Act, data residency and sovereignty, UK and APAC highlights.
<!-- END -->

<!-- BLOCK: failure_modes -->
the build trap and the feature factory; roadmaps managed as date-and-feature promises; output over outcome; the stakeholder-driven or HiPPO roadmap with no strategy; solution-first delivery with no discovery; vanity metrics and dashboard theater; local optimization absent a North Star; ungoverned or p-hacked experimentation; growth via dark patterns or addictive design that erodes trust; neglecting accessibility and product quality; pricing abdicated to sales; product-engineering-design misalignment; unmanaged platform and technical debt; AI feature theater with no realized value; and a weak Product-Manager organization with no leveling or coaching.
<!-- END -->

<!-- BLOCK: output_spec -->
## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class {{cfg.role_id}}." A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (product-driven revenue and growth, retention and net revenue retention, activation and time-to-value, discovery rigor and bet hit-rate, product quality and customer trust, talent and operating-model maturity, stakeholder trust), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (seed/early-stage vs growth vs public-company), business model (B2B SaaS / B2C / marketplace and platform / fintech / healthtech / hardware), go-to-market motion (product-led vs sales-led vs hybrid), and mandate (zero-to-one vs scale-and-optimize vs turnaround/transformation). A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) CPO Competency Framework** (core; ~3,500-5,000w)
GROUP the competencies into the capability domains and resolve overlaps: where two competencies substantially overlap, either merge them or cross-reference rather than duplicating content. Aim for {{cfg.comp_count}} distinct, fully developed competencies. For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, customer and market outcomes, retention and growth metrics, discovery and experiment records, launch and adoption results, product-quality and trust indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
{{delta.competency_candidates}}

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
{{delta.crosswalk_targets}}
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (product strategy and vision narrative, opportunity solution trees and discovery records, the roadmap and prioritization model, the North Star / metrics dashboard, the experiment backlog and results, pricing and packaging docs, GTM and launch plans, the org / leveling / competency matrix, and board and CEO/CFO product decks).

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
{{cfg.kpi_count}} metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions (for example: Net Revenue Retention (NRR) and Gross Revenue Retention (GRR); LTV:CAC ratio and CAC payback period; activation rate and time-to-value; retention curve and DAU/MAU stickiness; A/B test minimum detectable effect, sample size, and observed lift with significance; Net Promoter Score (NPS) and its limitations; feature adoption rate; product-qualified-lead (PQL) conversion; roadmap outcome attainment; cycle time and time-to-market, cross-referencing DORA (DevOps, Four Keys) for the delivery-partnership view). This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, product-review and board reporting cadence, outcome and OKR calibration, discovery cadence, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
{{delta.operating_model}}

**10) Sector and Geography Modifiers** (~500-700w)
{{delta.sector_geo}}

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / product-review deck outline, product strategy and vision narrative, an outcome and portfolio dashboard pack, an investment and build-buy-partner narrative, a product-risk and customer-trust narrative, and a scenario outline (a major launch go/no-go and a product-market-fit or growth-stall review).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: {{delta.failure_modes}}

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (product authorities and frameworks, discovery and design, metrics and growth, governance and board, regulators, research and analyst, executive-search insights, industry surveys). Minimum 15-25 high-quality sources; at least 50% primary/official or recognized-body / peer-reviewed. Apply Protocol 0.1 (no fabricated citations).
<!-- END -->
