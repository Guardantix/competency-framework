## 8) 90/180-Day Capability Plan

This plan is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see style.md §1). It assumes the three in-scope profiles: seed/early-stage product, growth-stage scaleup product (the primary anchor), and technology-supports-the-business enterprise. Do not anchor it to a large/public technology-is-the-product profile. Where you absorb CIO, CISO, or CDO/CAIO scope (common at seed), the first 30 days must also surface those obligations.

### First 30 days: quick wins (listen, baseline, stabilize)

Spend the first weeks listening and instrumenting before changing anything structural. Concrete quick wins:

- Establish a delivery and reliability baseline using DORA (DevOps, Four Keys) [dora-dev]: deployment frequency (M-01), lead time for changes (M-02), change failure rate (M-03), failed-deployment recovery time (M-04), and SLO attainment (M-09). Read these as a counterbalanced set, never single numbers (Goodhart caution).
- Run a developer-experience pulse to seed the Developer Experience Index (M-07) and surface top friction.
- Take an executive technology confidence reading (M-30) from the CEO, CPO, and CFO so you know where trust currently sits.
- Fix one or two visible reliability or pipeline pain points to build credibility.
- Inventory regulatory exposure (M-29) and AI systems (M-28). At seed stage, confirm in writing who owns security and data while you absorb that scope.

Stakeholder map to build in week one: CEO (mandate, business bets), CPO (roadmap and demand, the C-05 partnership), CFO (R&D budget, capitalization, unit economics), board (technology narrative and risk), plus the CIO, CISO, and CDO/CAIO partnerships where they exist (per style.md §7). Name each boundary explicitly.

### 60 days: foundational enablers

- Stand up the operating rhythm: weekly delivery and reliability review, a fortnightly architecture and technology governance forum with real decision rights (not theater), and a monthly portfolio and bet review.
- Set the reporting cadence: monthly CEO/CPO delivery-and-risk readout, quarterly board technology narrative framed as business outcomes with the technology underneath (M-30, M-31), not engineering detail.
- Publish a draft North-star architecture and a build-vs-buy-vs-partner posture (C-01); name the one or two technology bets you will fund and the one you will kill.
- Define team boundaries and interaction modes using Team Topologies [team-topologies] and align them to architecture seams (inverse Conway maneuver) [conways-law]. Detailed patterns live in Section 9.
- Begin talent actions: a calibrated leveling rubric, an SFIA-informed critical-skills gap view (M-23) [sfia-9], and a one-page succession map for the most critical roles (M-24).

### 90 and 180 days: systemic changes (numbered action plan)

1. **Lock the technology strategy and bet portfolio.** Ratify the North-star architecture and a horizon-balanced bet portfolio with explicit kill criteria; tie each bet to a value hypothesis (M-18) and report portfolio yield (M-26).
2. **Calibrate the operating model.** Move from plan-build-run toward a product operating model where it fits [product-operating-model]; confirm centralized, embedded, or platform-and-enabling-team patterns per Section 9; set spans and layers.
3. **Institutionalize delivery and reliability discipline.** Make the DORA (DevOps, Four Keys) set and SLO/error-budget practice [google-sre] the standing language of the org (M-01 through M-04, M-09); set targets, not vanity numbers.
4. **Mature platform and security-by-design.** Sequence an internal developer platform against measured friction (M-20) using the CNCF maturity aspects [cncf-platform-maturity]; embed secure-SDLC practice (SSDF [nist-ssdf], SLSA [slsa], OpenSSF [openssf-scorecard]) and supply-chain integrity (M-13) in partnership with the CISO.
5. **Operationalize governance.** Adopt a control backbone (NIST CSF 2.0, Govern function [nist-csf-2]) and the NIST AI RMF functions [nist-ai-rmf] with risk-tiered AI governance (M-28, M-29); make governance accelerate delivery, not block it.
6. **Build the bench.** Stand up dual staff-plus and management tracks, close the top critical-skills gaps, and reduce key-person risk (M-22, M-24).
7. **Set the board and CEO/CPO narrative as a habit.** Make the say-do ratio (M-31) and confidence index (M-30) recurring board metrics so technology trust compounds.

### How the plan shifts by archetype and stage

- **A-01 (Product/Engineering):** weight items 3, 5 (delivery, talent) earliest; the engineering org and shipping cadence are the mandate.
- **A-02 (Visionary/Strategy):** weight items 1 and 7 (strategy, narrative) first; pair with a strong VP Engineering who owns execution items 2 to 6.
- **A-03 (Infrastructure/Operations):** weight items 3 and 4 (reliability, platform) earliest.
- **A-04 (Deep-Tech modifier):** add Technology Readiness Level tracking [trl] and systems-engineering rigor to item 1; portfolio yield reads as TRL progression (M-26).
- **Seed:** compress to items 1, 3, and a thin version of 5; bias to shipping and differentiation; you absorb CIO/CISO/CDO scope, so governance is lightweight but explicit.
- **Scaleup (anchor):** run the full numbered plan; items 2, 4, and 6 are the gating constraints on scaling.
- **Tech-supports-the-business enterprise:** lead with items 1, 2, and 5 in close CIO partnership; enabling architecture and governance outweigh product-engineering ownership.

Load-bearing sources: [team-topologies], [product-operating-model], [conways-law], [dora-dev], [cncf-platform-maturity].

## 9) Operating Model Patterns and Benchmarks

This section is the catalog that Section 3 competency C-11 references rather than duplicates. It is calibrated to the in-scope profiles (seed, scaleup, tech-supports-the-business), not to large/public tech-is-product organizations.

### Structural patterns and trade-offs

Three recurring structures, framed through Team Topologies [team-topologies]:

- **Centralized engineering.** One pool, functional leads, central prioritization. Cheap to coordinate at small scale and easy to govern; becomes a throughput bottleneck as the org grows because every decision routes through the center. Best at seed and in a small tech-supports-the-business function.
- **Embedded / stream-aligned.** Cross-functional teams aligned to a value stream, owning outcomes end to end [team-topologies][product-operating-model]. Maximizes flow and ownership; risks duplicated effort and drift without strong platform support. The default for scaleup product organizations.
- **Platform-and-enabling-team.** Stream-aligned teams sit on an internal developer platform (platform team, X-as-a-Service) with enabling teams that coach rather than do the work [team-topologies]. Reduces the cognitive load on stream teams and standardizes the paved road; only justified once platform demand and team count warrant it (CNCF maturity aspects: Investment, Adoption, Interfaces, Operations, Measurement [cncf-platform-maturity]).

The deeper shift is from **plan-build-run** (projects funded, handed off, then operated by a separate group) to a **product operating model** where empowered, durable teams own outcomes and run what they build [product-operating-model]. **Conway's Law** [conways-law] is the binding constraint throughout: the system architecture will mirror your team communication structure, so design team boundaries to the architecture you want, not the one you have (the inverse Conway maneuver). Use **platform engineering / internal developer platform** teams to remove undifferentiated heavy lifting, and **enabling teams** to raise capability without becoming a permanent dependency.

### RACI snippet (illustrative core technology decisions)

| Decision | CTO | VP Eng | CPO | CISO | CFO |
|---|---|---|---|---|---|
| North-star architecture and tech bets | A/R | C | C | C | I |
| Roadmap and delivery commitments | C | R | A | I | I |
| Security-by-design in the SDLC | A/R | R | I | C | I |
| Broad security program | C | I | I | A/R | I |
| R&D budget and capitalization | A | C | C | I | R |

(A = Accountable, R = Responsible, C = Consulted, I = Informed. CISO, CIO, and CDO/CAIO are peer partnerships per style.md §7; at seed the CTO absorbs the CISO/CIO/CDO columns.)

### Spans, layers, and ratios

Keep layers few (commonly three to four between the CTO and an individual engineer at scaleup) and managerial spans wide enough to force delegation but narrow enough to coach. The following are typical industry reference ranges; none is verified against a cited source in this build, so each is tagged for confirmation:

- Manager span of control: roughly 5 to 8 engineers per engineering manager [UNVERIFIED - confirm before use].
- Engineer-to-manager ratio across the org: roughly 6:1 to 10:1 [UNVERIFIED - confirm before use].
- Platform-and-enabling headcount as a share of engineering: often cited around 10 to 20 percent at scaleup, rising with platform maturity [UNVERIFIED - confirm before use]; read alongside platform adoption (M-20) [cncf-platform-maturity].

### Budget and team benchmarks

These economic benchmarks must each cite a verified figure or be tagged. The cited domains are canonical, but none carries a session-verified specific number, so the ranges below are tagged for confirmation:

- R&D / engineering spend as percent of revenue (M-15): varies widely by stage and sector; commonly far higher at seed (can exceed revenue) and compressing as the company scales [UNVERIFIED - confirm before use] [flexera-cloud].
- Software capitalization ratio (M-16): the capex/opex split depends on accounting policy and stage [UNVERIFIED - confirm before use].
- Build-vs-buy mix: bias to buy/partner for undifferentiated capability and build only the differentiating core (C-01, C-10); no single ratio is universal [UNVERIFIED - confirm before use].
- Cloud unit cost (M-14): manage as a FinOps partnership using the framework domains (Understand, Optimize, Quantify, Continuous improvement) [finops-framework]; benchmark per-unit, not absolute spend.

### Sourcing mix

Blend FTE (the differentiating core and anything needing institutional memory), contractors (elastic or specialist capacity), managed services (commodity operations), open source (leverage with an OSPO and supply-chain controls, M-13 [slsa][openssf-scorecard]), and automation/AI-assisted development (an amplifier of throughput that also correlates with more instability and rework, so pair it with the quality metrics [dora-2025]). Keep the differentiating core in-house; outsource the undifferentiated.

By stage: seed runs lean FTE plus heavy open source and buy; scaleup builds the platform and OSPO and tightens the FTE/contractor balance; the tech-supports-the-business enterprise leans on managed services and packaged software in close CIO partnership.

Load-bearing sources: [team-topologies], [product-operating-model], [conways-law], [cncf-platform-maturity], [finops-framework].

## 10) Sector and Geography Modifiers

The base calibration (blended A-01 / A-02 / A-03, A-04 modifier) tightens or loosens by sector and geography. This section supplies the detail that competency C-13 references. Sector raises the governance, safety, and evidence bar; geography sets which regulatory clocks are running. The CTO owns security-by-design and the engineering productization of compliance controls; the broad program and legal interpretation are CISO, CIO, and CDO/CAIO partnerships (style.md §7).

### Sector modifiers (what tightens or loosens)

- **Software / SaaS:** the loosest baseline. Emphasis on delivery performance, multi-tenant reliability, and accessibility; few sector-specific safety regimes. The A-01 weighting dominates.
- **Fintech / financial services:** tightens sharply on operational resilience. EU DORA (Digital Operational Resilience Act) applies from 17 January 2025 with no grace period and covers ICT risk management, incident reporting, resilience testing, and third-party/ICT-provider oversight [eu-dora]. Plan for evidence on demand, not point-in-time audits.
- **Healthtech / medtech:** medical-device software follows IEC 62304 lifecycle requirements [sector-safety-regimes]; the bar is design controls, traceability, and verification rigor that a SaaS team rarely carries. Weights up A-04 and governance (C-13).
- **Deep tech / hardware / semiconductors / aerospace-defense:** track Technology Readiness Levels (TRL 1 to 9) for maturity gating [trl] and apply systems-engineering discipline; export controls (US EAR / ITAR) constrain who can access technology and where it can ship [export-controls]. This is the A-04 heartland; portfolio yield reads as TRL progression (M-26).
- **Automotive / industrial / IoT:** functional safety under ISO 26262 and automotive cybersecurity under ISO/SAE 21434 [sector-safety-regimes] impose safety cases and cybersecurity management across the lifecycle. Tightens C-09 (quality, reliability, security-by-design) substantially.
- **Consumer / marketplace:** lighter safety regime but heavier on privacy, accessibility, trust-and-safety, and platform-scale reliability; data-protection exposure (GDPR [gdpr]) is the main tightening force.
- **Public sector:** accessibility is mandatory (WCAG, Section 508/ADA [accessibility]), procurement and data-residency rules are strict, and audit expectations are high. Loosens on speed, tightens on evidence and accessibility.

### Regulatory modifiers (the clocks to watch as of 2025)

- **EU AI Act (Regulation (EU) 2024/1689):** in force since 1 August 2024; prohibited practices and AI-literacy duties from 2 February 2025, general-purpose AI rules from 2 August 2025, high-risk (Annex III) and transparency obligations originally from 2 August 2026 under the base Regulation. The Digital Omnibus (European Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026) would defer the Annex III high-risk date to {{fact:eu-ai-act-annex3-date}} {{fact:eu-ai-act-annex3-date:tag}}, but as of the access date it is not yet adopted or published in the Official Journal, so confirm the final text before relying on the deferred date [eu-ai-act] [eu-ai-act-digital-omnibus]. Track via AI governance coverage (M-28) and regulatory readiness (M-29).
- **GDPR (Regulation (EU) 2016/679):** the cross-sector privacy baseline for any EU personal data; drives data-protection-by-design and minimization in the SDLC [gdpr].
- **EU DORA (Digital Operational Resilience Act):** financial-sector operational resilience, applicable from 17 January 2025 [eu-dora] (see fintech above).
- **EU Cyber Resilience Act (Regulation (EU) 2024/2847):** for products with digital elements; vulnerability and incident reporting obligations from 11 September 2026 and main obligations from 11 December 2027, so security-by-design and SBOM (M-13) become product-market-access requirements, not optional hygiene [eu-cra].
- **Accessibility:** WCAG conformance, the EU Accessibility Act, and US Section 508/ADA make accessibility a shippable requirement, heaviest in public sector and consumer [accessibility].
- **Data residency / sovereignty:** where data may be stored and processed shapes architecture (region selection, data-plane isolation); a first-class constraint for fintech, healthtech, and public sector.

### Geography highlights

- **EU:** the densest regime (AI Act, GDPR, DORA, CRA, EAA stacked together). Sequence readiness to the earliest binding clock for your sector.
- **UK:** post-Brexit divergence; UK GDPR plus a more principles-based, sector-regulator-led AI approach rather than a single horizontal AI act as of 2025 [UNVERIFIED - confirm before use]. Treat UK and EU as separate compliance targets.
- **US:** sectoral and state-level patchwork (no single federal privacy law as of 2025 [UNVERIFIED - confirm before use]); export controls bind deep tech [export-controls]; accessibility via Section 508/ADA [accessibility].
- **APAC:** heterogeneous; several jurisdictions enforce data-residency and localization rules that directly shape cloud-region architecture [UNVERIFIED - confirm before use]. Confirm the specific jurisdiction's regime before committing an architecture.

Net effect on the plan (Section 8): regulated sectors and EU exposure pull governance items 4 and 5 earlier and raise the readiness bar (M-29); a pure-SaaS, single-region company can run the lighter sequence.

Load-bearing sources: [eu-dora], [eu-ai-act], [sector-safety-regimes], [export-controls], [eu-cra].

---

## 11) Board and Executive Engagement Toolkit

This toolkit equips a blended A-01 / A-02 / A-03 CTO to govern technology at the board level, calibrated to seed and scaleup product companies and to technology-supports-the-business enterprises (style.md §1). Where the CTO partners rather than owns (CIO for corporate IT, CISO for the broad security program, CDO/CAIO for enterprise data and AI governance), the templates name the partner. Metrics are referenced by M-ID only; definitions live in Section 7.

### Quarterly board / technology-committee deck outline
Eight slides, business-outcome first: (1) headline technology narrative tied to company strategy; (2) delivery and reliability health (the engineering-health pack below); (3) roadmap commitment reliability, M-31, with variance explained; (4) technical-debt and modernization runway with the investment ask; (5) AI strategy and responsible-AI posture; (6) talent and capacity; (7) top technology risks and regulatory readiness, M-29; (8) the one decision or bet you need the board to weigh in on. Open with outcomes, keep solution-architecture detail in an appendix, and end every section with a "so what" for a non-engineer.

### Engineering-health pack (with anti-Goodhart guidance)
Frame throughput and quality for the board as a counterbalanced set, never a single number. Throughput: deployment frequency, M-01, and lead time for changes, M-02 (both leading), plus time-to-market, M-25. Quality and stability: change failure rate, M-03, failed-deployment recovery time, M-04, and SLO attainment, M-09. Effectiveness and impact: Developer Experience Index, M-07, and percent time on new capabilities, M-08. Use the DORA (DevOps, Four Keys) framing per the 2025 edition: AI raises throughput but can raise instability, so always pair a speed metric with a stability metric.

Anti-Goodhart guidance for the board: any single delivery metric invites gaming once it becomes a target. Present M-01 through M-08 as a balanced scorecard; if throughput rises while M-03 or M-07 degrade, the gain is illusory. Never rank teams by diffs per engineer, M-06; read it only inside the set, and tell the board what each metric cannot see.

### Technical-debt and modernization investment narrative
Quantify debt with the technical-debt ratio, M-17, and tie the ask to outcomes the board values: slower time-to-market, M-25, rising change failure rate, M-03, or reliability risk, M-09. Frame modernization as a runway with milestones and a fitness-function pass rate, M-19, not an open-ended rewrite. State the cost of inaction in delivery and risk terms.

### Build-vs-buy and major-bet go/no-go template
A one-page decision record: the bet and its strategic thesis; build, buy, or partner options with total cost of ownership and cloud unit economics, M-14; expected technology-bet ROI, M-18; reversibility (one-way vs two-way door); kill criteria and the date you will re-decide; and named owner. Require explicit go, no-go, or defer with the evidence that would flip the call.

### AI strategy and responsible-AI posture narrative
Anchor the posture in the NIST AI RMF functions Govern, Map, Measure, Manage [nist-ai-rmf], the GenAI Profile risk categories and suggested actions [nist-ai-rmf-genai], and ISO/IEC 42001 management-system discipline [iso-42001]. Report AI governance coverage, M-28 (share of AI systems with documented risk assessment, model cards, and evals), and AI/ML model lifecycle velocity, M-27. Distinguish AI used internally for engineering productivity from AI shipped in the product surface, and name the CDO/CAIO governance partnership. State where you are out of pilot purgatory and into production with controls.

### Technology due-diligence pack (M&A or fundraising)
A diligence-ready bundle an acquirer or investor can review without a scramble: architecture overview (software/application and solution architecture senses, per style.md §6); delivery health (M-01 through M-04); reliability posture, M-09; software supply-chain integrity, M-13 (SBOM coverage, SLSA build level, OpenSSF Scorecard); security-by-design evidence; technical-debt ratio, M-17; key-person and bench risk; and regulatory readiness, M-29. Maintain it continuously, not only when a deal appears.

### Architecture, scalability, and reliability story
Tell the board a North-star software/application architecture story in business terms: what the system must do at the next order of magnitude, where the scaling limits are, and the reliability targets expressed as SLO attainment and error-budget posture, M-09, with incident frequency, M-11. Keep enterprise-architecture and solution-architecture senses distinct (style.md §6).

### Engineering-capacity and talent narrative
Show capacity against roadmap demand, critical-skills coverage, M-23, succession and bench coverage, M-24, regretted engineering attrition, M-22, and onboarding time-to-first-commit, M-21. Translate hiring asks into roadmap outcomes the board can fund or defund.

### Scenario / tabletop outline
Run three board-level tabletops: (1) **major-program go/no-go**, exercising the build-vs-buy template, kill criteria, and reversibility; (2) **scaling or reliability event**, walking error-budget burn, M-09, incident response, and the customer and revenue consequences; (3) **key-person / attrition shock**, testing bench coverage, M-24, against the sudden loss of critical-path people. Each tabletop ends with a decision, an owner, and a follow-up date.

Load-bearing sources: [nist-ai-rmf], [nist-ai-rmf-genai], [iso-42001], [dora-2025].

## 12) Failure Modes and Anti-Patterns

This is the only section treating failure modes in full. Each entry names the pattern, why it bites, and the early signal.

**Vision without execution (or execution without vision).** A roadmap that never ships, or relentless shipping with no thesis. The first erodes board confidence, M-30; the second burns capacity on low-value work, depressing M-08. Pair every vision with a commitment and every delivery with a "why".

**Resume-driven development and shiny-object architecture.** Technology chosen for novelty or the CV, not the problem: unjustified frameworks, microservices with no scaling need, rising technical-debt ratio, M-17, and toil. Require a thesis and TCO before adoption.

**Unmanaged technical debt with no modernization runway.** Debt accrues with no plan until velocity collapses. Watch M-17 alongside slowing time-to-market, M-25, and rising change failure rate, M-03. Fund a runway with milestones, not a someday rewrite.

**Hero culture and bus-factor risk.** Delivery depends on a few who hold critical knowledge; it looks like high output until one leaves. Signals: low succession/bench coverage, M-24, and concentrated on-call load. Document, pair, and build successors.

**The big rewrite and second-system effect.** Replacing a working system wholesale and gold-plating it with every deferred wish; rewrites overrun while value stalls. Prefer incremental strangler-pattern modernization with fitness functions, M-19.

**An internal developer platform built with no internal customers.** A platform-engineering effort (internal developer platform) built to a vision no team asked for. Signal: low platform adoption rate, M-20. Treat it as a product with real internal customers, or do not build it.

**Ignoring developer experience.** Friction, slow feedback loops, and high cognitive load tolerated as normal: DXI, M-07, sags, onboarding time-to-first-commit, M-21, lengthens, regretted attrition, M-22, climbs. DevEx is a delivery and retention lever.

**Throughput theater and vanity velocity metrics (Goodhart).** Optimizing a single number (story points, diffs per engineer, M-06) that has become a target, so it stops measuring reality; throughput rises while M-03 and M-07 degrade. Read M-01 through M-08 only as a counterbalanced set.

**Under-investing in reliability and quality.** Treating reliability as someone else's job until incidents mount. Signals: poor SLO attainment, M-09, rising incident frequency, M-11, escaped-defect and rework rate, M-10. Adopt error budgets first.

**AI pilot purgatory and ungoverned AI in the product.** Endless pilots that never reach production, or AI shipped with no governance. Watch model lifecycle velocity, M-27, and AI governance coverage, M-28. Govern with the NIST AI RMF and ISO/IEC 42001 [nist-ai-rmf][iso-42001]; productionize with controls.

**Build-everything vs buy-everything.** Building commodity capability that erodes focus, or buying core differentiators and losing the moat; both distort technology-bet ROI, M-18, and cloud unit economics, M-14. Decide each case against differentiation, not habit.

**An org design that fights the architecture (ignoring Conway's Law).** Team boundaries cutting across the system force constant cross-team handoffs, because organizations ship their communication structure [conways-law]. Align teams to architecture seams (inverse Conway maneuver) rather than reorganizing on the chart.

**CTO-CIO-CISO turf conflict.** Unclear ownership between product technology (CTO), corporate IT (CIO), and the broad security program (CISO) produces duplicated effort, gaps, and slow decisions. Name the boundaries in writing; the CTO owns security-by-design in the SDLC and partners on the rest.

**Failing to scale yourself.** Staying chief engineer instead of becoming an executive: hoarding the deepest decisions, under-investing in the bench, never building the board narrative. The org caps at your bandwidth. Delegate depth, build successors, M-24, lead through others.

Load-bearing sources: [conways-law], [nist-ai-rmf], [iso-42001].

## 13) Glossary and Abbreviations

**Anti-Goodhart caution.** Reading delivery and productivity metrics (M-01 through M-08) as a counterbalanced set, because any single metric used as a target invites gaming (Goodhart's Law).

**Architecture (three senses, never blurred per style.md §6).** *Enterprise architecture*: the firm-wide structure of business, data, application, and technology (TOGAF, EA). *Solution architecture*: the design of a specific solution across components and integrations. *Software/application architecture*: the internal structure of a single system.

**Bus factor.** The number of people who, if suddenly unavailable, would stall delivery; a low one signals hero culture and key-person risk.

**CAIO / CDO.** Chief AI Officer / Chief Data Officer; own enterprise data and AI governance. The CTO owns engineering productization of data and AI and partners on governance.

**CISO.** Chief Information Security Officer; owns the broad security program. The CTO owns security-by-design in the SDLC and partners on the rest.

**CIO.** Chief Information Officer; owns internal corporate IT, enterprise systems, and ITSM. At seed and early stage the CTO commonly absorbs this scope.

**CI/CD.** Continuous integration and continuous delivery/deployment; automated build, test, and release pipelines.

**Conway's Law.** Organizations design systems that mirror their communication structures [conways-law].

**DevEx / DXI.** Developer experience (feedback loops, cognitive load, flow state) and the Developer Experience Index, M-07, a 14-item survey score.

**DORA (DevOps, Four Keys) vs EU DORA (style.md §6, never bare).** *DORA (DevOps, Four Keys)* is the delivery-performance research and its metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability); the 2025 edition reframed around AI-assisted development, introduced seven team archetypes, and dropped the Elite/High/Medium/Low tiers [dora-2025]. *EU DORA* is the EU Digital Operational Resilience Act, a financial-sector regulation [eu-dora].

**Error budget.** The allowed unreliability under an SLO; consuming it (burn) governs the trade-off between shipping and stabilizing.

**Fitness function.** An automated check that an architectural characteristic still holds; pass rate tracked as M-19.

**Inverse Conway maneuver.** Shaping team boundaries to produce a desired architecture, rather than letting the existing org dictate it.

**MLOps.** Engineering practices for the ML model lifecycle (training, evaluation, deployment, monitoring); velocity tracked as M-27.

**Platform (three senses, never bare per style.md §6).** *Platform engineering / internal developer platform*: the internal product serving engineering teams (adoption tracked as M-20). *Platform business model / platform product*: a market-facing multi-sided product. *Cloud platform*: the IaaS/PaaS substrate.

**Responsible AI.** Governance of AI risk and impact across the lifecycle, anchored in the NIST AI RMF [nist-ai-rmf], its GenAI Profile [nist-ai-rmf-genai], and ISO/IEC 42001 [iso-42001]; coverage tracked as M-28.

**SBOM.** Software bill of materials; a component inventory, part of supply-chain integrity, M-13.

**Second-system effect.** The tendency to over-engineer a replacement with every feature deferred from the first, common in big rewrites.

**SLO / SLA.** Service-level objective (internal reliability target) and service-level agreement (contractual); attainment tracked as M-09.

**Strangler pattern.** Incremental replacement of a legacy system by routing functions to new components over time, preferred over a big rewrite.

**TCO.** Total cost of ownership; the full lifetime cost of a build, buy, or partner choice.

**Time-to-first-commit.** Onboarding-speed term; see M-21.

**TRL.** Technology Readiness Level; a 1-to-9 maturity scale for emerging technology, weighted up for A-04 deep-tech contexts.

---
