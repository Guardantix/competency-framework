# 8) 90/180-Day Capability Plan

This plan is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see style.md §1). It assumes the three in-scope profiles: seed/early-stage product, growth-stage scaleup product (the primary anchor), and technology-supports-the-business enterprise. Do not anchor it to a large/public technology-is-the-product profile. Where you absorb CIO, CISO, or CDO/CAIO scope (common at seed), the first 30 days must also surface those obligations.

## First 30 days: quick wins (listen, baseline, stabilize)

Spend the first weeks listening and instrumenting before changing anything structural. Concrete quick wins:

- Establish a delivery and reliability baseline using DORA (DevOps, Four Keys) [S-02]: deployment frequency (M-01), lead time for changes (M-02), change failure rate (M-03), failed-deployment recovery time (M-04), and SLO attainment (M-09). Read these as a counterbalanced set, never single numbers (Goodhart caution).
- Run a developer-experience pulse to seed the Developer Experience Index (M-07) and surface top friction.
- Take an executive technology confidence reading (M-30) from the CEO, CPO, and CFO so you know where trust currently sits.
- Fix one or two visible reliability or pipeline pain points to build credibility.
- Inventory regulatory exposure (M-29) and AI systems (M-28). At seed stage, confirm in writing who owns security and data while you absorb that scope.

Stakeholder map to build in week one: CEO (mandate, business bets), CPO (roadmap and demand, the C-05 partnership), CFO (R&D budget, capitalization, unit economics), board (technology narrative and risk), plus the CIO, CISO, and CDO/CAIO partnerships where they exist (per style.md §7). Name each boundary explicitly.

## 60 days: foundational enablers

- Stand up the operating rhythm: weekly delivery and reliability review, a fortnightly architecture and technology governance forum with real decision rights (not theater), and a monthly portfolio and bet review.
- Set the reporting cadence: monthly CEO/CPO delivery-and-risk readout, quarterly board technology narrative framed as business outcomes with the technology underneath (M-30, M-31), not engineering detail.
- Publish a draft North-star architecture and a build-vs-buy-vs-partner posture (C-01); name the one or two technology bets you will fund and the one you will kill.
- Define team boundaries and interaction modes using Team Topologies [S-15] and align them to architecture seams (inverse Conway maneuver) [S-17]. Detailed patterns live in Section 9.
- Begin talent actions: a calibrated leveling rubric, an SFIA-informed critical-skills gap view (M-23) [S-36], and a one-page succession map for the most critical roles (M-24).

## 90 and 180 days: systemic changes (numbered action plan)

1. **Lock the technology strategy and bet portfolio.** Ratify the North-star architecture and a horizon-balanced bet portfolio with explicit kill criteria; tie each bet to a value hypothesis (M-18) and report portfolio yield (M-26).
2. **Calibrate the operating model.** Move from plan-build-run toward a product operating model where it fits [S-16]; confirm centralized, embedded, or platform-and-enabling-team patterns per Section 9; set spans and layers.
3. **Institutionalize delivery and reliability discipline.** Make the DORA (DevOps, Four Keys) set and SLO/error-budget practice [S-19] the standing language of the org (M-01 through M-04, M-09); set targets, not vanity numbers.
4. **Mature platform and security-by-design.** Sequence an internal developer platform against measured friction (M-20) using the CNCF maturity aspects [S-43]; embed secure-SDLC practice (SSDF [S-18], SLSA [S-21], OpenSSF [S-22]) and supply-chain integrity (M-13) in partnership with the CISO.
5. **Operationalize governance.** Adopt a control backbone (NIST CSF 2.0, Govern function [S-23]) and the NIST AI RMF functions [S-26] with risk-tiered AI governance (M-28, M-29); make governance accelerate delivery, not block it.
6. **Build the bench.** Stand up dual staff-plus and management tracks, close the top critical-skills gaps, and reduce key-person risk (M-22, M-24).
7. **Set the board and CEO/CPO narrative as a habit.** Make the say-do ratio (M-31) and confidence index (M-30) recurring board metrics so technology trust compounds.

## How the plan shifts by archetype and stage

- **A-01 (Product/Engineering):** weight items 3, 5 (delivery, talent) earliest; the engineering org and shipping cadence are the mandate.
- **A-02 (Visionary/Strategy):** weight items 1 and 7 (strategy, narrative) first; pair with a strong VP Engineering who owns execution items 2 to 6.
- **A-03 (Infrastructure/Operations):** weight items 3 and 4 (reliability, platform) earliest.
- **A-04 (Deep-Tech modifier):** add Technology Readiness Level tracking [S-10] and systems-engineering rigor to item 1; portfolio yield reads as TRL progression (M-26).
- **Seed:** compress to items 1, 3, and a thin version of 5; bias to shipping and differentiation; you absorb CIO/CISO/CDO scope, so governance is lightweight but explicit.
- **Scaleup (anchor):** run the full numbered plan; items 2, 4, and 6 are the gating constraints on scaling.
- **Tech-supports-the-business enterprise:** lead with items 1, 2, and 5 in close CIO partnership; enabling architecture and governance outweigh product-engineering ownership.

Load-bearing S-IDs: [S-15], [S-16], [S-17], [S-02], [S-43].

# 9) Operating Model Patterns and Benchmarks

This section is the catalog that Section 3 competency C-11 references rather than duplicates. It is calibrated to the in-scope profiles (seed, scaleup, tech-supports-the-business), not to large/public tech-is-product organizations.

## Structural patterns and trade-offs

Three recurring structures, framed through Team Topologies [S-15]:

- **Centralized engineering.** One pool, functional leads, central prioritization. Cheap to coordinate at small scale and easy to govern; becomes a throughput bottleneck as the org grows because every decision routes through the center. Best at seed and in a small tech-supports-the-business function.
- **Embedded / stream-aligned.** Cross-functional teams aligned to a value stream, owning outcomes end to end [S-15][S-16]. Maximizes flow and ownership; risks duplicated effort and drift without strong platform support. The default for scaleup product organizations.
- **Platform-and-enabling-team.** Stream-aligned teams sit on an internal developer platform (platform team, X-as-a-Service) with enabling teams that coach rather than do the work [S-15]. Reduces the cognitive load on stream teams and standardizes the paved road; only justified once platform demand and team count warrant it (CNCF maturity aspects: Investment, Adoption, Interfaces, Operations, Measurement [S-43]).

The deeper shift is from **plan-build-run** (projects funded, handed off, then operated by a separate group) to a **product operating model** where empowered, durable teams own outcomes and run what they build [S-16]. **Conway's Law** [S-17] is the binding constraint throughout: the system architecture will mirror your team communication structure, so design team boundaries to the architecture you want, not the one you have (the inverse Conway maneuver). Use **platform engineering / internal developer platform** teams to remove undifferentiated heavy lifting, and **enabling teams** to raise capability without becoming a permanent dependency.

## RACI snippet (illustrative core technology decisions)

| Decision | CTO | VP Eng | CPO | CISO | CFO |
|---|---|---|---|---|---|
| North-star architecture and tech bets | A/R | C | C | C | I |
| Roadmap and delivery commitments | C | R | A | I | I |
| Security-by-design in the SDLC | A/R | R | I | C | I |
| Broad security program | C | I | I | A/R | I |
| R&D budget and capitalization | A | C | C | I | R |

(A = Accountable, R = Responsible, C = Consulted, I = Informed. CISO, CIO, and CDO/CAIO are peer partnerships per style.md §7; at seed the CTO absorbs the CISO/CIO/CDO columns.)

## Spans, layers, and ratios

Keep layers few (commonly three to four between the CTO and an individual engineer at scaleup) and managerial spans wide enough to force delegation but narrow enough to coach. The following are typical industry reference ranges; none is verified against a cited S-ID in this build, so each is tagged for confirmation:

- Manager span of control: roughly 5 to 8 engineers per engineering manager [UNVERIFIED - confirm before use].
- Engineer-to-manager ratio across the org: roughly 6:1 to 10:1 [UNVERIFIED - confirm before use].
- Platform-and-enabling headcount as a share of engineering: often cited around 10 to 20 percent at scaleup, rising with platform maturity [UNVERIFIED - confirm before use]; read alongside platform adoption (M-20) [S-43].

## Budget and team benchmarks

These economic benchmarks must each cite a verified figure or be tagged. The cited domains are canonical, but none carries a session-verified specific number, so the ranges below are tagged for confirmation:

- R&D / engineering spend as percent of revenue (M-15): varies widely by stage and sector; commonly far higher at seed (can exceed revenue) and compressing as the company scales [UNVERIFIED - confirm before use] [S-39].
- Software capitalization ratio (M-16): the capex/opex split depends on accounting policy and stage [UNVERIFIED - confirm before use].
- Build-vs-buy mix: bias to buy/partner for undifferentiated capability and build only the differentiating core (C-01, C-10); no single ratio is universal [UNVERIFIED - confirm before use].
- Cloud unit cost (M-14): manage as a FinOps partnership using the framework domains (Understand, Optimize, Quantify, Continuous improvement) [S-20]; benchmark per-unit, not absolute spend.

## Sourcing mix

Blend FTE (the differentiating core and anything needing institutional memory), contractors (elastic or specialist capacity), managed services (commodity operations), open source (leverage with an OSPO and supply-chain controls, M-13 [S-21][S-22]), and automation/AI-assisted development (an amplifier of throughput that also correlates with more instability and rework, so pair it with the quality metrics [S-01]). Keep the differentiating core in-house; outsource the undifferentiated.

By stage: seed runs lean FTE plus heavy open source and buy; scaleup builds the platform and OSPO and tightens the FTE/contractor balance; the tech-supports-the-business enterprise leans on managed services and packaged software in close CIO partnership.

Load-bearing S-IDs: [S-15], [S-16], [S-17], [S-43], [S-20].

# 10) Sector and Geography Modifiers

The base calibration (blended A-01 / A-02 / A-03, A-04 modifier) tightens or loosens by sector and geography. This section supplies the detail that competency C-13 references. Sector raises the governance, safety, and evidence bar; geography sets which regulatory clocks are running. The CTO owns security-by-design and the engineering productization of compliance controls; the broad program and legal interpretation are CISO, CIO, and CDO/CAIO partnerships (style.md §7).

## Sector modifiers (what tightens or loosens)

- **Software / SaaS:** the loosest baseline. Emphasis on delivery performance, multi-tenant reliability, and accessibility; few sector-specific safety regimes. The A-01 weighting dominates.
- **Fintech / financial services:** tightens sharply on operational resilience. EU DORA (Digital Operational Resilience Act) applies from 17 January 2025 with no grace period and covers ICT risk management, incident reporting, resilience testing, and third-party/ICT-provider oversight [S-30]. Plan for evidence on demand, not point-in-time audits.
- **Healthtech / medtech:** medical-device software follows IEC 62304 lifecycle requirements [S-33]; the bar is design controls, traceability, and verification rigor that a SaaS team rarely carries. Weights up A-04 and governance (C-13).
- **Deep tech / hardware / semiconductors / aerospace-defense:** track Technology Readiness Levels (TRL 1 to 9) for maturity gating [S-10] and apply systems-engineering discipline; export controls (US EAR / ITAR) constrain who can access technology and where it can ship [S-35]. This is the A-04 heartland; portfolio yield reads as TRL progression (M-26).
- **Automotive / industrial / IoT:** functional safety under ISO 26262 and automotive cybersecurity under ISO/SAE 21434 [S-33] impose safety cases and cybersecurity management across the lifecycle. Tightens C-09 (quality, reliability, security-by-design) substantially.
- **Consumer / marketplace:** lighter safety regime but heavier on privacy, accessibility, trust-and-safety, and platform-scale reliability; data-protection exposure (GDPR [S-32]) is the main tightening force.
- **Public sector:** accessibility is mandatory (WCAG, Section 508/ADA [S-34]), procurement and data-residency rules are strict, and audit expectations are high. Loosens on speed, tightens on evidence and accessibility.

## Regulatory modifiers (the clocks to watch as of 2025)

- **EU AI Act (Regulation (EU) 2024/1689):** in force since 1 August 2024; prohibited practices and AI-literacy duties from 2 February 2025, general-purpose AI rules from 2 August 2025, high-risk (Annex III) and transparency obligations from 2 August 2026, full application (including AI in regulated products) 2 August 2027. A simplification and possible-delay discussion was ongoing in 2025, so confirm current dates at cite-time [S-29]. Track via AI governance coverage (M-28) and regulatory readiness (M-29).
- **GDPR (Regulation (EU) 2016/679):** the cross-sector privacy baseline for any EU personal data; drives data-protection-by-design and minimization in the SDLC [S-32].
- **EU DORA (Digital Operational Resilience Act):** financial-sector operational resilience, applicable from 17 January 2025 [S-30] (see fintech above).
- **EU Cyber Resilience Act (Regulation (EU) 2024/2847):** for products with digital elements; vulnerability and incident reporting obligations from 11 September 2026 and main obligations from 11 December 2027, so security-by-design and SBOM (M-13) become product-market-access requirements, not optional hygiene [S-31].
- **Accessibility:** WCAG conformance, the EU Accessibility Act, and US Section 508/ADA make accessibility a shippable requirement, heaviest in public sector and consumer [S-34].
- **Data residency / sovereignty:** where data may be stored and processed shapes architecture (region selection, data-plane isolation); a first-class constraint for fintech, healthtech, and public sector.

## Geography highlights

- **EU:** the densest regime (AI Act, GDPR, DORA, CRA, EAA stacked together). Sequence readiness to the earliest binding clock for your sector.
- **UK:** post-Brexit divergence; UK GDPR plus a more principles-based, sector-regulator-led AI approach rather than a single horizontal AI act as of 2025 [UNVERIFIED - confirm before use]. Treat UK and EU as separate compliance targets.
- **US:** sectoral and state-level patchwork (no single federal privacy law as of 2025 [UNVERIFIED - confirm before use]); export controls bind deep tech [S-35]; accessibility via Section 508/ADA [S-34].
- **APAC:** heterogeneous; several jurisdictions enforce data-residency and localization rules that directly shape cloud-region architecture [UNVERIFIED - confirm before use]. Confirm the specific jurisdiction's regime before committing an architecture.

Net effect on the plan (Section 8): regulated sectors and EU exposure pull governance items 4 and 5 earlier and raise the readiness bar (M-29); a pure-SaaS, single-region company can run the lighter sequence.

Load-bearing S-IDs: [S-30], [S-29], [S-33], [S-35], [S-31].
