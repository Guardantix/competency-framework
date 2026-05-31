# 1) Cover and Snapshot

**The World-Class CTO: A Competency Framework**
**Version v1.0 | 2026-05-29**

A reference for assessing, developing, and benchmarking the Chief Technology Officer role across in-scope company stages and types. The framework is read through an explicit four-archetype model (A-01 Product/Engineering, A-02 Visionary/Strategy, A-03 Infrastructure/Operations, A-04 Big-Thinker/R&D), synthesized from public taxonomies ([mckinsey-cto][editorial-cto-archetypes]) per the Crosswalk Integrity Protocol. The differentiators below are read through the chosen archetype, not as universal absolutes: the same outcome weights differently for an A-02 strategy CTO than for an A-03 operations CTO.

## What "world-class" means (definition)

- **Translates technology into compounding business value.** The technology strategy demonstrably moves revenue, margin, or moat, and the board can see the line from a bet to its payoff.
- **Builds an engineering organization that gets durably faster and safer at once.** Throughput and reliability rise together rather than trading off, as AI-assisted development amplifies both signal and instability [dora-2025].
- **Places asymmetric bets and kills losers early.** Capital and engineering effort flow to a small number of high-conviction bets; failed experiments are retired without ego cost.
- **Designs architecture and organization as one evolving system.** Structure, team boundaries, and platform follow strategy and adapt as the company scales [team-topologies][conways-law].
- **Earns trust as the technical truth-teller in the room.** The CEO, board, CPO, and CFO rely on the CTO's read of feasibility, risk, and timing, and that read proves right over time.
- **Makes the organization a talent magnet.** The best engineers want to join and stay; bench depth lets the CTO take strategic risk without single-person key-risk.
- **Governs risk by design, not by afterthought.** Security, reliability, and responsible-AI controls are built into the SDLC rather than bolted on after an incident [nist-ssdf][nist-ai-rmf].

## Differentiators as observable outcomes (8-12)

These are outcomes a world-class CTO produces, observable to an outside assessor, not adjectives:

1. **Bets that paid off:** a documented portfolio of technology bets with visible business outcomes and a clean record of killing losers (M-18, M-26).
2. **Delivery throughput and reliability rising together:** strong deployment frequency and lead time alongside low change-failure and fast recovery (M-01, M-02, M-03, M-04).
3. **Time-to-market compression:** idea-to-production cycle time for meaningful capabilities trends down through growth (M-25).
4. **Engineering cost-to-value:** value delivered per unit of engineering investment improves; cloud unit cost is understood and controlled (M-18, M-14).
5. **Talent density and retention:** low regretted attrition and high critical-skills coverage; the org exports leaders (M-22, M-23).
6. **Bench and succession depth:** ready successors exist for critical roles, observable as continuity through departures (M-24).
7. **Platform and architecture health:** high platform adoption and architecture fitness-function pass rates; technical debt is measured and bounded (M-20, M-19, M-17).
8. **Reliability against committed targets:** SLO attainment holds and error budgets are managed rather than silently overspent (M-09).
9. **Security and supply-chain integrity by design:** fast critical-vulnerability remediation and verifiable supply-chain provenance (M-12, M-13).
10. **Board and executive technology confidence:** a structured pulse from the board, CEO, CPO, and CFO shows rising trust in technology and delivery (M-30).
11. **Roadmap reliability (say-do):** committed roadmap outcomes land on time at a high and stable rate (M-31).
12. **Responsible-AI coverage:** AI systems carry documented risk assessment, model cards, and evals as a matter of course (M-28).

Differentiators 1-12 are weighted by archetype (see Section 3). For an A-02 CTO the bet portfolio and board confidence dominate; for an A-03 CTO platform health, reliability, and cost-to-value carry most weight; for A-04 the IP and technology-readiness thread (folded into bets and time-to-market) weighs heaviest.

# 2) Executive Summary

## Calibration (stated once, carried through)

This report is calibrated to a **blended A-01 / A-02 / A-03 CTO**: Product/Engineering plus Visionary/Strategy plus Infrastructure/Operations. **A-04 (Big-Thinker / R&D / Deep-Tech) is a weighting modifier, not the primary anchor.** The CTO role is the most heterogeneous in the technology C-suite; executive search frames it explicitly as no-one-size-fits-all [spencer-stuart-cto], which is why the framework reads every competency through the archetype model rather than a single ideal profile.

**In scope (treated equally):** seed / early-stage technology-is-the-product companies; growth-stage scaleup technology-is-the-product companies; and technology-supports-the-business enterprises of any size. **Out of scope as a primary calibration target:** large / public technology-is-the-product companies (mature public SaaS and platform giants); benchmarks and behaviors are not anchored there.

**Peer scope:** separate CIO, CISO, and CDO/CAIO roles exist and are treated as partnerships the CTO references but does not own. The CTO owns product technology, the engineering organization, security-by-design in the SDLC, and the engineering productization of data and AI. **At the seed/early-stage end of scope the CTO commonly absorbs CIO, CISO, and CDO/CAIO scope** until those functions are stood up.

## Key findings

- **The role is archetype-dependent, not monolithic.** Assess a CTO against the blend the company actually needs at its stage, not a universal checklist; the public executive-search framing is explicit that functional lines blur [spencer-stuart-cto][heidrick-tech-ai-officers].
- **Throughput and reliability are now a joint outcome, not a trade-off.** The 2025 delivery research reframes around AI-assisted development and finds AI amplifies throughput while correlating with more instability and rework; world-class CTOs manage both sides as one system [dora-2025][dora-dev].
- **Developer-productivity metrics must be read as a counterbalanced set.** Single numbers invite gaming (Goodhart's Law); the DX Core 4 and DORA families are read together, speed against quality against impact and experience [dx-core-4][dora-dev].
- **Organization design is a primary delivery lever.** Team Topologies and Conway's Law make structure a deliberate design choice that compounds or throttles delivery as headcount grows [team-topologies][conways-law].
- **Security, reliability, and responsible AI are owned by design in the SDLC.** The CTO partners with the CISO and CDO/CAIO but owns secure-by-design build practices and AI productization controls [nist-ssdf][slsa][nist-ai-rmf].
- **Architecture and platform maturity are measurable.** Fitness functions, platform-adoption levels, and SLO attainment turn architecture and platform health from opinion into evidence [evolutionary-architecture][cncf-platform-maturity][google-sre].
- **Talent density is the gating constraint at scaleup.** Leveling rigor, dual career tracks, bench, and developer experience determine whether the organization can absorb growth [sfia-9].
- **Board and customer trust is an earned, measurable outcome.** A structured technology-confidence pulse and a high roadmap say-do ratio are the lagging proof that influence is real [spencer-stuart-tech-board-index][product-operating-model].

## What changes across scale, company type, and archetype

**By scale.** At **seed / early-stage product**, the CTO is typically a blended A-01 + A-04: bias toward shipping, technical differentiation, and survival, with lighter governance and platform formalism, and absorption of CIO/CISO/CDO scope. At **growth-stage scaleup product** (the primary anchor), the blend shifts to A-01 + A-02 + A-03: the CTO owns engineering and increasingly the AI product surface, delivery performance and platform maturity rise, talent scaling becomes the binding constraint, and CIO/CISO/CDO partnerships begin to form. (Large/public product companies are out of scope.)

**By company type.** In **technology-is-the-product** companies, product engineering leadership (C-05) and software delivery (C-06) dominate the profile. In **technology-supports-the-business enterprises**, the CTO leans A-02 + A-03, partners closely with a CIO, and weight shifts toward enabling architecture, emerging-technology adoption, and governance over direct product-engineering ownership.

**By archetype.** A-01 weights product engineering and delivery performance very high; A-02 weights vision, external influence, and board narrative very high while often pairing with a strong VP Engineering who owns execution; A-03 weights platform, reliability, security-by-design, and engineering operations very high; A-04 weights R&D, technology-readiness, and IP/differentiation very high and is applied here as a modifier on top of the blended anchor.

## Failure-mode preview (full detail deferred to Section 12)

Five to seven recurring failure modes, previewed in one line each: (1) **vision without delivery**, a compelling narrative the organization cannot ship; (2) **the bottleneck CTO**, who hoards technical decisions and becomes the single point of failure; (3) **metric gaming**, optimizing one delivery number while quality or experience quietly erodes (the Goodhart trap); (4) **architecture astronautics**, gold-plated platforms with no adoption and ballooning unrealized cost; (5) **governance as afterthought**, security and responsible-AI controls bolted on only after an incident; (6) **talent neglect**, treating attrition as a market problem rather than a leadership and developer-experience problem; (7) **lost board trust**, a broken say-do ratio that erodes executive confidence. Full treatment in Section 12.

---

# 3) CTO Competency Framework

This is the core of the framework: 14 competencies grouped into four capability domains. Overlapping candidate competencies have been merged (Operating Model into C-11, Regulatory awareness into C-13, Intellectual Property threaded through C-01 and C-14, External Influence and Developer Relations into C-14) so no content is duplicated; later sections are cross-referenced rather than repeated. Each competency follows the same eight-part structure: definition; archetype weighting (how A-01 through A-04 weight it); proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors; evidence signals; referenced KPIs by M-ID (defined in Part 2, Section 7); anti-patterns (full treatment in Section 12); a 30 to 60 day practice drill; and a "Try this next week" callout. Read every competency through your archetype blend (this report is calibrated to A-01 / A-02 / A-03).

The four domains: (A) Technology Strategy and Vision; (B) Architecture and Engineering Excellence; (C) Delivery, Platform and Operations; (D) Organization, Governance and Influence.

---

## Domain A: Technology Strategy and Vision

This domain covers how the CTO sets technology direction, runs the innovation portfolio, and owns the economics of technology. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 (R&D / deep-tech) applied as a weighting modifier. The intellectual-property and differentiation thread is folded into C-01 as a strategic moat (and surfaces again in the C-14 narrative), per the merge ledger. Where these competencies overlap later sections, they cross-reference rather than duplicate: technology-economics benchmarks and the FinOps partnership live in Section 9, and cloud-cost optimization detail belongs to C-08.

### C-01 Technology Vision, Strategy and Bets

**1. Definition.** Sets the multi-horizon technology direction: a maintained technology radar, a north-star architecture, an explicit build-vs-buy-vs-partner posture, and clear criteria for where to place and where to kill bets. Intellectual property and differentiation run through this as a strategic moat, weighted up for A-04.

**2. Archetype weighting.** Weighted Very High for A-02 (the visionary archetype owns technology strategy and the technical narrative), High for A-01 and A-04, and Medium for A-03 (per archetypes.md). The IP and differentiation modifier weights Very High for A-04 and High for A-01 and A-02. At the seed end of scope strategy collapses into survival and technical differentiation; at scaleup the radar, north-star, and bet portfolio become a deliberate, board-visible discipline.

**3. Proficiency levels.**
- **Practitioner:** Articulates a one-year technology direction tied to product goals; makes build-vs-buy calls case by case; keeps an informal list of technologies to watch.
- **Advanced:** Maintains a living technology radar across horizons; defines a north-star architecture and a written build-vs-buy-vs-partner rubric; frames bets with explicit hypotheses, cost, and kill criteria rather than open-ended exploration.
- **Expert:** Runs a balanced bet portfolio across now/next/later horizons with funded options and disciplined stop decisions; ties technology strategy to differentiation and IP so the moat is named, not assumed; the strategy survives contact with the board and the market.
- **World-Class:** The technology strategy demonstrably shapes the company's competitive position and valuation; bets compound into durable advantage; killing a failing bet early is routine and unpunished, and the radar anticipates shifts (for example the AI-amplifier dynamics in delivery [dora-2025]) before competitors react.

**4. Evidence signals.** A maintained technology radar with movement over time; a one-page north-star architecture; a written build-vs-buy-vs-partner rubric with real decisions logged against it; a bet portfolio with hypotheses, funding, and documented kills; a differentiation and IP story usable in diligence.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set).** M-26 Innovation Portfolio Yield (lagging and leading), M-25 Time-to-Market (lagging), M-18 Technology-Bet ROI / Engineering Cost-to-Value (lagging), M-15 R&D Spend as % of Revenue (lagging). Portfolio yield carries a leading horizon-mix signal; time-to-market, bet ROI, and R&D intensity are the lagging confirmation that strategy converted into value.

**6. Anti-patterns.** A technology radar that is a slide, not a decision tool; bets with no kill criteria, so dead options absorb funding indefinitely; confusing a technology preference for a strategy, with no link to differentiation or business outcome. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build or refresh a one-page technology radar, then attach to each active bet an explicit hypothesis, a funded cost, and a kill trigger. Review the portfolio against those triggers and actually stop one bet.

**8. Try this next week.** Take your three largest in-flight technology bets and write the single condition under which you would kill each. If you cannot state a kill condition, you are not running a bet, you are running a hope.

Load-bearing S-IDs: [dora-2025], [mckinsey-cto], [editorial-cto-archetypes], [evolutionary-architecture], [ip-strategy].

### C-02 R&D, Innovation and Emerging-Technology Management

**1. Definition.** Runs the innovation portfolio: structured experimentation, horizon scanning, Technology Readiness Level (TRL) progression, and systems-engineering rigor where deep tech applies. Where a CDO/CAIO exists, AI productization is co-owned; the CTO owns the engineering path from experiment to product surface.

**2. Archetype weighting.** Weighted Very High for A-04 (the R&D / deep-tech archetype owns research, applied science, and technology readiness), High for A-02, Medium for A-01, and Low for A-03 (per archetypes.md). At seed stage the CTO is often a blended A-01 + A-04 and the innovation portfolio is the product; in a technology-supports-the-business enterprise the emphasis shifts toward disciplined emerging-tech adoption rather than original research.

**3. Proficiency levels.**
- **Practitioner:** Runs occasional spikes and proofs of concept; tracks emerging technologies informally; can describe TRL in principle [trl].
- **Advanced:** Operates a lightweight experimentation pipeline with entry and exit gates; scans horizons on a cadence and feeds the C-01 radar; assigns TRL to deep-tech efforts and applies systems-engineering practice (ISO/IEC/IEEE 15288 life-cycle processes [iso-15288]; INCOSE handbook [incose-handbook]) where hardware or safety-critical work warrants.
- **Expert:** Manages a portfolio balanced across horizons with stage-gated funding; advances candidates through TRL bands with evidence, not optimism; integrates AI-assisted development deliberately, accounting for its tendency to amplify both throughput and instability [dora-2025]; graduates experiments into product on a predictable rhythm.
- **World-Class:** Innovation is a repeatable engine: a measurable share of revenue traces to recent bets, horizon mix is managed against strategy, and deep-tech programs move through TRL with the discipline of a systems-engineering organization rather than a research hobby.

**4. Evidence signals.** A documented experimentation pipeline with gates and graduation rate; a horizon-scanning cadence feeding the radar; TRL assessments on deep-tech efforts; systems-engineering artifacts (requirements, life-cycle reviews) where applicable; a traceable line from experiment to shipped capability.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies).** M-26 Innovation Portfolio Yield (lagging and leading, including TRL progression for deep tech), M-27 AI/ML Model Lifecycle Velocity (leading), M-15 R&D Spend as % of Revenue (lagging), M-18 Technology-Bet ROI / Engineering Cost-to-Value (lagging). Model lifecycle velocity and the TRL-progression component of portfolio yield lead; R&D intensity and bet ROI confirm the engine pays back.

**6. Anti-patterns.** An innovation theater of perpetual proofs of concept that never graduate; chasing emerging technology with no TRL or readiness assessment, then deploying immature tech into production; under-investing in horizon scanning until a competitor's bet has already reset the market. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, install a two-gate experimentation pipeline (entry hypothesis, exit decision) and assign a TRL to every active deep-tech or applied-research effort. Graduate or kill at least one experiment using the new gates.

**8. Try this next week.** List every active proof of concept and mark the date each one started. Any that have run more than a quarter without a graduation decision are candidates to graduate or stop now.

Load-bearing S-IDs: [trl], [iso-15288], [incose-handbook], [dora-2025], [mckinsey-cto].

### C-03 Technology Economics and Build-vs-Buy

**1. Definition.** Owns the economics of technology: the R&D budget, the capex/opex split and software capitalization, cloud unit economics (in partnership with FinOps), engineering efficiency, and the ROI of technology bets. Benchmarks and the FinOps partnership are detailed in Section 9; cloud-cost optimization mechanics live in C-08.

**2. Archetype weighting.** Weighted High for A-01 and A-03 (both own the cost base of building and running technology) and Medium for A-02 and A-04 (per archetypes.md). At seed stage the CTO owns the burn directly and every dollar is survival capital; in a technology-supports-the-business enterprise the discipline shifts toward unit economics, capitalization rigor, and defensible ROI for the CFO.

**3. Proficiency levels.**
- **Practitioner:** Tracks the engineering budget and headcount; understands cloud spend at a total level; can explain build-vs-buy trade-offs qualitatively.
- **Advanced:** Manages a capex/opex split with a deliberate software-capitalization position; tracks cloud unit cost (cost per transaction or customer) with the FinOps partnership [finops-framework]; quantifies build-vs-buy with total cost of ownership, not just sticker price.
- **Expert:** Runs technology economics as a portfolio: R&D intensity benchmarked to stage and sector, technical-debt cost made visible and traded against feature spend, and bet ROI measured against value delivered; partners with the CFO so technology spend is legible in business terms.
- **World-Class:** Technology economics is a competitive lever: unit costs trend down as scale rises, capitalization and R&D-intensity choices are defensible to auditors and the board, and every major bet has a measured payoff that informs the next allocation cycle.

**4. Evidence signals.** A capex/opex and software-capitalization policy applied consistently; a cloud unit-cost trend (per transaction or customer) with the FinOps partnership; a technical-debt register with remediation cost quantified; build-vs-buy decisions logged with TCO; bet-level ROI tracked into the next planning cycle.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set).** M-14 Cloud Unit Cost / Cost-per-Transaction (lagging), M-15 R&D Spend as % of Revenue (lagging), M-16 Software Capitalization Ratio (lagging), M-17 Technical-Debt Ratio (lagging), M-18 Technology-Bet ROI / Engineering Cost-to-Value (lagging). These are predominantly lagging financial outcomes; pair them with leading delivery and platform signals (see C-06 and C-08) so cost is read against value, not in isolation.

**6. Anti-patterns.** Optimizing cloud cost in a vacuum while ignoring the engineering-time cost of the optimization; capitalizing software aggressively to flatter near-term margins at the expense of an auditable, defensible policy; treating technical debt as invisible because it has no line item, so it compounds unpriced. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, define one cloud unit-cost metric (cost per transaction or per customer) with the FinOps partnership and instrument it, then put a dollar figure on your top three technical-debt items so they can be traded against feature work.

**8. Try this next week.** Pick your largest cloud cost line and divide it by a business unit (transactions, customers, or requests). That single ratio, tracked over time, turns an opaque bill into a metric the CFO and the board can reason about.

Load-bearing S-IDs: [finops-framework], [flexera-cloud], [evolutionary-architecture], [mit-cisr], [well-architected].

## Domain B: Architecture and Engineering Excellence

This domain covers how the CTO sets architectural direction, leads the engineering of the product, drives delivery performance, and productizes data and AI. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections they cross-reference rather than duplicate: platform and reliability engineering live in Domain C (C-08, C-09), AI and technology governance lives in C-13, and the CISO and CDO/CAIO partnerships are referenced per style.md §7, not re-derived here. At the seed end of scope a single CTO commonly absorbs these adjacent roles.

### C-04 Enterprise and Software Architecture

**1. Definition.** Sets and stewards architecture across senses: software and application architecture (the product's structure), solution architecture (a given system), and, where the company is enterprise-supporting, enterprise architecture (TOGAF, EA) in partnership with the CIO. Blends TOGAF-informed discipline with modern practice: evolutionary architecture, fitness functions, standards and interoperability, and deliberate technical-debt management.

**2. Archetype weighting.** Weighted High for A-01, A-03, and A-04 (per archetypes.md), Medium for A-02. Product CTOs own software architecture, infrastructure-operations CTOs own solution and platform shape, and deep-tech CTOs carry architecture under hard physical and systems constraints.

**3. Proficiency levels.**
- **Practitioner:** Documents the current architecture in a shared, navigable form (C4 model, arc42) [c4-arc42]; can name the relevant architecture sense for a given decision and avoids blurring them [swebok-v4].
- **Advanced:** Records significant decisions as ADRs against quality attributes; writes architecture descriptions consistent with ISO/IEC/IEEE 42010 [iso-42010]; introduces a first set of automated fitness functions for the constraints that matter most [evolutionary-architecture].
- **Expert:** Runs evolutionary architecture as a discipline: fitness functions gate the build, technical debt is tracked and serviced deliberately, and architecture decisions are traceable to business quality attributes [evolutionary-architecture]; applies TOGAF ADM selectively where enterprise alignment is needed rather than wholesale [togaf-10th].
- **World-Class:** The architecture demonstrably evolves without large rewrites; fitness functions catch drift before it reaches production; debt is a managed line item, not a recurring crisis; the architecture is a recognized enabler of speed rather than a brake.

**4. Evidence signals.** A current, navigable architecture map and a living ADR log; a fitness-function suite running in CI with a tracked pass rate; a quantified technical-debt register tied to remediation plans; few architecture-caused incidents or rewrites; quality attributes (scalability, security, evolvability) stated and tested, not assumed.

**5. KPIs/OKRs (M-IDs only).** M-19 Architecture Fitness-Function Pass Rate (leading), M-17 Technical-Debt Ratio (lagging), M-10 Escaped Defect and Rework Rate (lagging), M-09 SLO Attainment / Error-Budget Burn (leading and lagging). Fitness-function pass rate leads, signaling drift early; debt ratio and escaped-defect rate lag, confirming whether the architecture actually held.

**6. Anti-patterns.** Big-design-up-front that freezes the architecture before the product is understood; ivory-tower diagrams no team follows or maintains; treating technical debt as invisible until it forces an emergency rewrite. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, pick the three architectural constraints whose violation would hurt most (a latency budget, a dependency rule, a security boundary), encode each as an automated fitness function in CI, and start tracking the pass rate. Pair this with a one-page debt register for the same area.

**8. Try this next week.** Draw your product's real architecture in one C4 container diagram, then mark every place the running system already diverges from it. Each divergence is either a fitness function you are missing or a diagram you need to fix.

Load-bearing S-IDs: [evolutionary-architecture], [iso-42010], [togaf-10th], [swebok-v4], [c4-arc42].

### C-05 Product Engineering Leadership

**1. Definition.** Where technology is the product, leads the engineering of that product end to end: a tight partnership with the CPO, shipping cadence, time-to-market, and durable product quality and engineering craft. Owns how engineering converts product intent into shipped, reliable customer value, not the product strategy itself, which is co-owned with product.

**2. Archetype weighting.** Weighted Very High for A-01 (the product/engineering archetype, technology is the product), Medium for A-02 and A-03, Low for A-04 (per archetypes.md). This is the defining competency of the A-01 CTO and the one a deep-tech A-04 leans on least.

**3. Proficiency levels.**
- **Practitioner:** Ships agreed scope on a predictable cadence; works from a shared backlog with product; defines done to include basic quality, not just feature-complete.
- **Advanced:** Partners with the CPO on outcomes rather than feature lists; shortens time-to-market by removing handoffs and batch size; protects a meaningful share of capacity for new value rather than only maintenance [dx-core-4][product-operating-model].
- **Expert:** Runs an empowered product operating model where teams own outcomes and discovery happens continuously [product-operating-model]; balances shipping speed with craft so quality is built in, not inspected in; deployment frequency and lead time are healthy without sacrificing the product surface, and developer flow and satisfaction are managed as first-class signals [dx-core-4][space-framework][devex-framework].
- **World-Class:** The organization ships frequently, with high craft, and converts a large share of engineering effort into new customer value; product and engineering operate as one motion; time-to-market is a durable competitive advantage rather than a quarterly scramble.

**4. Evidence signals.** A joint CPO/CTO operating rhythm with shared outcome metrics; shortening idea-to-production cycle time; a healthy split of time on new capabilities versus maintenance; low post-release defect and rework; engineers reporting low friction and high flow in experience surveys.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set rather than single numbers).** M-01 Deployment Frequency (leading), M-02 Lead Time for Changes (leading), M-25 Time-to-Market (lagging), M-08 Percent Time on New Capabilities (lagging), M-07 Developer Experience Index (leading). Deployment frequency, lead time, and DXI lead; time-to-market and percent time on new capabilities confirm whether speed translated into delivered value.

**6. Anti-patterns.** Feature-factory delivery that ships output nobody measures for outcome; sacrificing craft for a date so quality debt compounds into slower future delivery; CPO and CTO running parallel plans that collide at the team level. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument idea-to-production cycle time for one product stream end to end, find the single largest wait state (approval, handoff, environment, review), and remove or shrink it. Re-measure lead time and time-to-market on that stream.

**8. Try this next week.** Take your last shipped feature and trace its full timeline from first commit to customer availability. Mark where time was spent waiting versus working. The biggest wait is your first time-to-market fix.

Load-bearing S-IDs: [product-operating-model], [dx-core-4], [space-framework], [devex-framework].

### C-06 Software Delivery Performance and Engineering Excellence

**1. Definition.** Builds and sustains high software-delivery performance and engineering excellence: DORA (DevOps, Four Keys) delivery metrics plus reliability, the DX Core 4 unification of DORA, SPACE, and DevEx, and the CI/CD, testing, and feedback-loop practices underneath. Owns throughput and quality together, never one at the expense of the other.

**2. Archetype weighting.** Weighted Very High for A-01 and High for A-03 (per archetypes.md), Medium for A-04, Low for A-02. Delivery performance is core to product and infrastructure-operations CTOs and least central to the externally facing visionary.

**3. Proficiency levels.**
- **Practitioner:** Measures the four delivery metrics honestly [dora-dev]; has CI with automated tests; deploys without heroics for routine changes.
- **Advanced:** Reads delivery as a counterbalanced set (speed against stability) rather than chasing one number [dora-2025][accelerate]; shortens feedback loops and reduces cognitive load using DevEx and SPACE lenses [devex-framework][space-framework]; raises deployment frequency while holding change failure rate flat.
- **Expert:** Operates the DX Core 4 model across speed, effectiveness, quality, and impact, with the Developer Experience Index as the leading effectiveness signal [dx-core-4]; treats AI-assisted development as an amplifier that can raise throughput while increasing instability and rework, and counterbalances accordingly [dora-2025].
- **World-Class:** Sustains top-tier throughput and stability simultaneously; deployment is boring and frequent; recovery is fast; AI assistance is governed so it adds speed without eroding quality; the metric set is trusted because it is never gamed.

**4. Evidence signals.** A published delivery-metric dashboard read as a set, not a leaderboard; trunk-based or short-lived-branch flow with automated testing gates; a DXI survey run on cadence with acted-on findings; falling change failure rate and recovery time as deployment frequency rises; AI-tooling adoption tracked against quality, not just volume.

**5. KPIs/OKRs (M-IDs only). Goodhart caution is central here: any single delivery number invites gaming, so read M-01 through M-06 as one counterbalanced set, pairing every speed metric with a stability metric.** M-01 Deployment Frequency (leading), M-02 Lead Time for Changes (leading), M-06 Diffs (PRs) per Engineer (leading), M-03 Change Failure Rate (lagging), M-04 Failed-Deployment Recovery Time (lagging). Deployment frequency, lead time, and diffs lead on speed; change failure rate and recovery time are the lagging stability counterweights that keep speed honest.

**6. Anti-patterns.** Optimizing a single metric (diffs per engineer, deployment frequency) into a target that teams game while quality quietly falls; using delivery metrics to rank or stack individuals rather than to improve the system; treating AI-assisted coding as pure throughput while change failure and rework climb unmeasured. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument all four delivery metrics plus reliability if you have not, then run them as a single dashboard with no individual rankings. Pick the one bottleneck that improves speed without hurting stability (test flakiness, deploy automation, review latency) and fix it.

**8. Try this next week.** Put your deployment frequency next to your change failure rate on one slide. If you only have one of the two, you cannot tell speed from recklessness. Closing that gap is the week's task.

Load-bearing S-IDs: [dora-2025], [dora-dev], [dx-core-4], [accelerate], [space-framework].

### C-07 Data, AI/ML Engineering and Productization

**1. Definition.** Owns the engineering productization of data and AI: the data platform, MLOps and the model lifecycle, AI in the product surface, model risk in practice, and the adoption of generative and agentic capabilities. Data and AI governance is co-owned with the CDO/CAIO where they exist and lives as a competency in C-13; this competency owns the engineering, not the governance charter. At seed stage the CTO commonly absorbs the CDO scope (style.md §7).

**2. Archetype weighting.** Weighted High for A-01, A-02, and A-04 (per archetypes.md), Medium for A-03. Product CTOs ship AI into the product, visionaries set the AI bet, and deep-tech CTOs carry model and data work as core R&D.

**3. Proficiency levels.**
- **Practitioner:** Stands up a basic data pipeline and a reproducible path from data to a deployed model; tracks where models run and on what data.
- **Advanced:** Operates MLOps with versioned data, models, and evaluations; ships AI features behind evaluation gates rather than vibes; partners with the CDO/CAIO on governance and applies the secure-SDLC extension for generative AI [nist-ssdf][nist-ai-rmf-genai].
- **Expert:** Runs a measured model lifecycle with eval-pass gates and a healthy deploy-to-production rate [nist-ai-rmf]; manages cloud unit economics of inference so AI features are economically viable at scale [finops-framework]; documents risk against the NIST AI RMF and, where adopted, ISO/IEC 42001 discipline [nist-ai-rmf][iso-42001].
- **World-Class:** AI and data are a durable product advantage; the model lifecycle is fast, evaluated, and cost-aware; generative and agentic capabilities ship responsibly and economically; engineering productization and the CDO/CAIO governance partnership reinforce rather than block each other.

**4. Evidence signals.** A versioned data and model registry with reproducible pipelines; documented evaluations and model cards for production AI (governance detail in C-13); inference cost tracked per unit and trending down; AI features behind eval gates; a clear, written CDO/CAIO partnership boundary.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to velocity metrics, read alongside quality and cost).** M-27 AI/ML Model Lifecycle Velocity (leading), M-28 AI Governance Coverage (leading), M-25 Time-to-Market (lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Lifecycle velocity and governance coverage lead; time-to-market and cloud unit cost lag, confirming that AI shipped fast was also viable and value-positive.

**6. Anti-patterns.** Shipping models with no evaluation gate or rollback, so quality is discovered in production; ignoring inference unit economics until the cloud bill forces a retreat; treating governance as a blocker bolted on after the model is built rather than engineered into the lifecycle (partner the CDO/CAIO per C-13). (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, put one production AI capability behind a documented evaluation gate with a measured pass rate and a tracked per-inference cost, and confirm the governance boundary with the CDO/CAIO in writing. Use that capability as the template for the rest.

**8. Try this next week.** List every model or AI feature in production. For each, note whether an evaluation gate and a per-unit cost figure exist. The blanks are where you are shipping AI blind, and they are your backlog.

Load-bearing S-IDs: [nist-ai-rmf], [nist-ai-rmf-genai], [iso-42001], [nist-ssdf], [finops-framework].

## Domain C: Delivery, Platform and Operations

### C-08 Platform and Infrastructure Engineering

**Definition.** Owns the substrate that engineering builds on: hybrid/multi-cloud (cloud platform, the IaaS/PaaS layer), infrastructure as code, site reliability engineering, and the internal developer platform (platform engineering sense, an internal developer platform that paves a golden path for stream-aligned teams [team-topologies]). The goal is to lower cognitive load and shorten the path from commit to production.

**Archetype weighting.** Heaviest for A-03 (Infrastructure/Operations, Very High); Medium for A-01 and A-04; lightest for A-02. At seed stage the A-01/A-04 CTO often owns this personally and absorbs CIO scope; the dedicated platform investment is a scaleup signal.

**Proficiency levels.**
- **Practitioner.** Runs cloud and CI/CD reliably; provisions most infrastructure as code; can point to a shared toolchain even if it is a wiki of conventions rather than a product.
- **Advanced.** Treats the platform as a product with a roadmap and named owners; standardizes a golden path that a majority of teams adopt; maps to CNCF maturity (Operational to Scalable) and self-service provisioning is the default, not the exception.
- **Expert.** Platform measurably reduces lead time and onboarding friction across the org; capacity, cost, and reliability are engineered together (FinOps and SRE practices embedded); team interactions follow X-as-a-Service rather than ticket queues.
- **World-Class.** Platform is a durable competitive advantage: new teams reach production in days, adoption is near-universal because the paved road is the easiest road, and platform investment is justified to the board in unit-economics terms.

**Evidence signals.** Internal developer platform with a published catalog and SLAs; IaC coverage and drift reports; CNCF maturity self-assessment ([cncf-platform-maturity]); Well-Architected reviews ([well-architected]); platform adoption dashboards; cloud cost allocation by team and service.

**KPIs/OKRs (reference only; see Section 7).** M-20 Platform Adoption Rate (leading), M-21 Developer Onboarding Time-to-First-Commit (leading), M-09 SLO Attainment / Error-Budget Burn (leading and lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Read M-20 and M-21 as a counterbalanced pair: high adoption with rising onboarding time signals a heavy, not a helpful, platform.

**Anti-patterns.** Building a platform nobody adopts (a resume-driven internal product with no customer). Ticket-driven ops dressed up as a platform team. Multi-cloud as a slogan with no portability and double the operational toil.

**Practice drills (30 to 60 days).** Pick one painful workflow (new service bootstrap, secret rotation) and turn it into a self-service paved-path template; instrument adoption weekly. Stand up a thin platform-as-product feedback loop: a backlog, two named internal customers, and a satisfaction pulse.

**Try this next week.** Time how long it takes a brand-new engineer to ship a one-line production change end to end, then publish that number to your leadership team as the platform's headline metric.

Load-bearing sources: [cncf-platform-maturity], [google-sre], [finops-framework], [well-architected], [team-topologies].

### C-09 Technical Quality, Reliability and Security-by-Design

**Definition.** Owns engineered quality and resilience and security-by-design inside the product and SDLC: SLOs and error budgets, incident discipline, and a secure software lifecycle built on NIST SSDF ([nist-ssdf]), SLSA build provenance ([slsa]), and OpenSSF practices ([openssf-scorecard]). The broad cybersecurity program (identity, GRC, SOC) is the CISO partnership; the CTO owns making quality and security a property of how software is built, not a gate bolted on afterward.

**Archetype weighting.** Heaviest for A-03 (Very High) with A-01 and A-04 High; lightest for A-02. At seed stage the CTO commonly absorbs CISO scope and must still meet a credible security-by-design bar for enterprise buyers and diligence.

**Proficiency levels.**
- **Practitioner.** Has SLOs for top services and runs blameless postmortems; security scanning (SAST/dependency) is in CI; critical vulnerabilities get fixed, if reactively.
- **Advanced.** Error budgets govern release decisions, not just dashboards; SSDF practice groups (PO, PS, PW, RV) are mapped to real controls; secure defaults and threat modeling are part of design review.
- **Expert.** Reliability and security are leading indicators that change behavior: error-budget burn pauses feature work, build provenance is attested (SLSA), and remediation SLAs for critical vulnerabilities are met consistently and measured.
- **World-Class.** Quality and security are an org-wide reflex and a sales asset: resilience is tested by design (chaos and game days), supply-chain integrity is continuously verified, and the CTO can evidence the posture to regulators, auditors, and the board on demand.

**Evidence signals.** SLO and error-budget policy; incident reviews with action-item closure; SSDF control mapping ([nist-ssdf]); SLSA attestations and OpenSSF Scorecard runs ([slsa], [openssf-scorecard]); SBOMs per release ([sbom-standards]); vulnerability remediation SLA reporting; chaos/game-day records.

**KPIs/OKRs (reference only; see Section 7).** M-09 SLO Attainment / Error-Budget Burn (leading and lagging), M-04 Failed-Deployment Recovery Time (lagging), M-10 Escaped Defect & Rework Rate (lagging), M-11 Incident Frequency / MTBF (lagging), M-12 Critical Vulnerability Remediation Time (leading), M-13 Software Supply-Chain Integrity (leading). Apply the Goodhart caution: never reward a single number such as low incident count, which invites under-reporting; read reliability and security as a counterbalanced set.

**Anti-patterns.** SLOs that exist on a wiki but never block a release. Security as a pre-launch gate rather than a design property (the "left of the gate is someone else's problem" trap). Heroic MTTR that masks chronic fragility nobody is funded to fix.

**Practice drills (30 to 60 days).** Adopt an error-budget policy for one tier-1 service and actually enforce one freeze when it burns. Map your SDLC to the four SSDF practice groups and close the single biggest gap (often provenance or third-party vulnerability SLAs).

**Try this next week.** Pull the current remediation time for your open critical and high vulnerabilities, set a written SLA, and put the breach count on the next engineering review agenda.

Load-bearing sources: [nist-ssdf], [google-sre], [slsa], [openssf-scorecard], [sbom-standards].

### C-10 Sourcing, Vendor, Open Source and Ecosystem

**Definition.** Owns strategic technology sourcing: vendor selection and management, open-source strategy and the OSPO (open-source program office), software-supply-chain integrity (SBOM, provenance), partner and ecosystem relationships, and technology due diligence on what the org buys, consumes, or acquires.

**Archetype weighting.** Heaviest for A-02 and A-03 (both High), with A-01 and A-04 Medium. Ecosystem and partner leverage skews A-02 (external/strategy); vendor and supply-chain operations skew A-03 (operations). Early-stage CTOs make these calls personally with little procurement support.

**Proficiency levels.**
- **Practitioner.** Tracks major vendors and renewals; consumes open source pragmatically; maintains at least a dependency inventory and license awareness.
- **Advanced.** Build-vs-buy-vs-partner decisions are framed with explicit total-cost and exit criteria; an OSPO or equivalent policy governs OSS consumption and contribution; SBOMs are produced for shipped software ([sbom-standards]).
- **Expert.** Supply-chain integrity is continuously verified (SLSA build levels, OpenSSF Scorecard on key dependencies); vendor concentration and lock-in are managed risks with quantified exit paths; ecosystem partnerships create measurable distribution or capability leverage.
- **World-Class.** Sourcing is a strategic moat: the org shapes ecosystems it depends on (upstream contribution, standards influence), supply-chain assurance is a differentiator in enterprise sales, and bet-level ROI is evidenced rather than asserted.

**Evidence signals.** Vendor register with concentration and exit analysis; OSPO charter and contribution policy; SBOM coverage and SLSA/Scorecard reports ([slsa], [openssf-scorecard], [sbom-standards]); technology due-diligence playbook; cloud and license cost benchmarks against market ([flexera-cloud]); documented build-vs-buy decisions.

**KPIs/OKRs (reference only; see Section 7).** M-13 Software Supply-Chain Integrity (leading), M-18 Technology-Bet ROI / Engineering Cost-to-Value (lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Read M-13 alongside M-18: tightening supply-chain assurance has a cost that must be justified against the value and risk it offsets.

**Anti-patterns.** Single-vendor lock-in with no costed exit (discovered only at renewal leverage time). Open-source consumption with no provenance or license hygiene until a CVE or audit forces it. "Strategic partnerships" that generate logos and press but no measurable leverage.

**Practice drills (30 to 60 days).** Run an SBOM and Scorecard sweep on your top ten production dependencies and triage the riskiest. Take your two largest vendors and write a one-page costed exit scenario for each.

**Try this next week.** List your top five technology vendors by spend and by criticality, and flag any that score high on both with no documented alternative.

Load-bearing sources: [slsa], [openssf-scorecard], [sbom-standards], [flexera-cloud], [nist-ssdf].

## Domain D: Organization, Governance and Influence

This domain covers how the CTO shapes the engineering organization, governs technology and risk, and earns influence across the board, peer C-suite, and the external technical world. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections, they cross-reference rather than duplicate: operating-model patterns and benchmarks live in Section 9, and sector and geographic regulatory detail lives in Section 10.

### C-11 Engineering Organization Design and Operating Model

**1. Definition.** Designs the engineering organization and its operating model: team boundaries and interaction modes (Team Topologies), the product operating model, Conway's Law as a deliberate design lever, spans and layers, and how structure scales with stage. Operating-model patterns and maturity benchmarks live in Section 9; this competency owns the design judgment, not the catalog.

**2. Archetype weighting.** Weighted High for A-01 (owns the engineering organization) and A-03 (internally facing, owns engineering operations). Medium for A-02 and A-04 (per archetypes.md). At the seed end of scope the CTO designs a single team by hand; at scaleup, deliberate topology and operating-model choices become the primary lever on throughput.

**3. Proficiency levels.**
- **Practitioner:** Organizes a small team around clear ownership; recognizes Conway's Law after the fact [conways-law]. Can name the four Team Topologies team types and three interaction modes [team-topologies].
- **Advanced:** Designs stream-aligned teams with explicit ownership and bounded cognitive load; introduces an enabling or platform team when friction warrants [team-topologies]. Aligns team boundaries to desired architecture (inverse Conway maneuver) [conways-law].
- **Expert:** Runs a coherent product operating model where empowered teams own outcomes, not output [product-operating-model]; tunes spans, layers, and interaction modes as the org scales; sequences reorganizations to architecture seams rather than the reverse.
- **World-Class:** Treats organization design as a continuous discipline tied to strategy and architecture; the operating model demonstrably compounds delivery and developer experience across hundreds of engineers without a proportional rise in coordination cost.

**4. Evidence signals.** A documented team-topology map with ownership and interaction modes; a written operating-model definition (decision rights, funding, planning cadence); reorganizations that track architecture seams; falling cross-team dependency counts; stable or improving developer experience through growth.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to the delivery and experience metrics, read as a counterbalanced set).** M-07 Developer Experience Index (leading), M-20 Platform Adoption Rate (leading), M-25 Time-to-Market (lagging), M-22 Regretted Engineering Attrition (lagging). DXI and platform adoption lead; time-to-market and regretted attrition confirm whether the design actually compounds.

**6. Anti-patterns.** Reorganizing on the org chart while ignoring architecture seams (Conway's Law fights back); overloading stream-aligned teams past their cognitive-load ceiling; standing up a platform team with no adoption mandate or service posture. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, map every team to a Team Topologies type and interaction mode, then identify the one boundary causing the most cross-team handoffs and redesign it. Re-measure dependency count and DXI on the affected teams.

**8. Try this next week.** Pick your highest-friction feature stream, draw its current team and service boundaries beside the architecture it touches, and mark every place a handoff crosses both. Those overlaps are your first redesign targets.

Load-bearing S-IDs: [team-topologies], [conways-law], [product-operating-model], [mit-cisr], [cncf-platform-maturity].

### C-12 Engineering Talent, Culture and Leadership Bench

**1. Definition.** Builds and retains the engineering organization: hiring and leveling, an SFIA-informed view of critical skills, parallel staff-plus and management tracks, succession and leadership bench, retention, and developer experience used as a talent lever rather than only a delivery lever.

**2. Archetype weighting.** Weighted High for A-01 and A-03 (both own people and bench), Medium for A-02 and A-04 (per archetypes.md). At seed stage the CTO hires personally and the bench is shallow; at scaleup, leveling rigor, dual career tracks, and succession depth become the gating constraint on growth.

**3. Proficiency levels.**
- **Practitioner:** Hires competently against a role; uses a basic leveling rubric; relies on a single (usually management) advancement path.
- **Advanced:** Maps critical skills to demand using an SFIA-informed framework (147 skills, 7 responsibility levels in SFIA 9) [sfia-9]; runs distinct staff-plus and management tracks so senior individual contributors advance without managing [larson-staff-engineer][fournier-managers-path]; treats developer experience as a retention driver [dx-core-4].
- **Expert:** Maintains a living skills-coverage and succession map; named successors exist for critical roles; calibrated leveling holds across teams; regretted attrition is low and understood by cause.
- **World-Class:** The organization is a recognized talent magnet and exporter; bench depth lets the CTO take strategic bets without single-person key-risk; culture and DevEx are durable competitive advantages, not slogans.

**4. Evidence signals.** A calibrated leveling matrix and published staff-plus track; an SFIA-mapped critical-skills inventory with coverage gaps named; a succession plan with ready-now and ready-later successors; declining regretted attrition; shortening onboarding time-to-first-commit.

**5. KPIs/OKRs (M-IDs only).** M-22 Regretted Engineering Attrition (lagging), M-23 Talent Density and Critical-Skills Coverage (lagging), M-24 Succession / Bench Coverage (leading), M-21 Developer Onboarding Time-to-First-Commit (leading), M-07 Developer Experience Index (leading). Bench coverage, onboarding speed, and DXI lead; attrition and skills coverage are the lagging confirmation.

**6. Anti-patterns.** A management-only ladder that pushes the best engineers into roles they neither want nor are suited for; hero dependence with no successor for critical-path people; treating attrition as a market problem rather than a leadership and DevEx problem. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build a one-page succession map for your five most critical roles, mark which have no ready successor, and start one concrete development action per gap. Pair this with a single DXI-driven friction fix.

**8. Try this next week.** List the three people whose sudden departure would most disrupt delivery. For each, write who would step in tomorrow. Empty answers are your bench plan's first entries.

Load-bearing S-IDs: [sfia-9], [larson-staff-engineer], [fournier-managers-path], [dx-core-4], [stack-overflow-survey].

### C-13 Technology Governance, Risk and Responsible AI

**1. Definition.** Establishes architecture and technology governance, technical risk management, AI governance, and regulatory awareness across the SDLC. Per the merge ledger this folds in the regulatory and compliance thread; sector and geographic detail lives in Section 10. The CTO owns governance of product technology, security-by-design, and the engineering productization of AI, and partners with the CIO (corporate IT), CISO (broad security program), and CDO/CAIO (enterprise data and AI governance). At seed stage the CTO commonly absorbs all three.

**2. Archetype weighting.** Weighted High for A-02, A-03, and A-04 (governance, internal controls, and deep-tech risk respectively), Medium for A-01 (per archetypes.md). Regulatory exposure rises sharply for regulated-sector and EU-facing companies regardless of archetype.

**3. Proficiency levels.**
- **Practitioner:** Knows which regimes apply; runs lightweight architecture review; keeps an informal risk list.
- **Advanced:** Operates an architecture and technology governance forum with clear decision rights; adopts a recognized control backbone (NIST CSF 2.0, including the Govern function added in 2024 [nist-csf-2]); applies the NIST AI RMF functions Govern, Map, Measure, Manage to AI systems [nist-ai-rmf], with model cards and evals for generative AI per the GenAI Profile [nist-ai-rmf-genai].
- **Expert:** Runs a risk-tiered AI governance program (ISO/IEC 42001 management-system discipline [iso-42001]); maps controls to applicable regulation (EU AI Act phased obligations from 2025 to 2027 [eu-ai-act]) in partnership with the CISO and CAIO; governance accelerates rather than blocks delivery.
- **World-Class:** Governance is largely automated and continuous (policy-as-code, evidence on demand); the organization can demonstrate control coverage to a regulator or acquirer with little scramble; responsible-AI practice is a differentiator in enterprise sales.

**4. Evidence signals.** A governance charter with decision rights and escalation paths; an AI system inventory with risk tiers, model cards, and documented evals; a control-coverage map against applicable regimes; named CIO/CISO/CAIO partnership boundaries; remediation SLAs met for critical vulnerabilities.

**5. KPIs/OKRs (M-IDs only).** M-28 AI Governance Coverage (leading), M-29 Regulatory and Compliance Readiness (leading), M-12 Critical Vulnerability Remediation Time (leading), M-13 Software Supply-Chain Integrity (leading). All four are leading indicators: governance is judged by readiness ahead of an event, not by counting breaches after one.

**6. Anti-patterns.** Governance theater (forums and documents with no decision rights or teeth); bolt-on AI governance that ignores the model lifecycle and produces no evals or model cards; treating regulation as a one-time legal sign-off rather than an engineered, continuous control set. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build an AI system inventory, assign each a risk tier, and ensure every high-tier system has a model card and a documented evaluation. Confirm the CISO and CAIO partnership boundaries in writing.

**8. Try this next week.** List every AI or ML capability touching a customer or a regulated decision. For each, note whether a risk assessment and a model card exist. The blanks are your governance backlog, in priority order.

Load-bearing S-IDs: [nist-ai-rmf], [nist-ai-rmf-genai], [iso-42001], [nist-csf-2], [eu-ai-act].

### C-14 Stakeholder Influence and Executive Communication

**1. Definition.** Earns influence across the CEO, board, CPO, CFO, peer C-suite, and customers by translating technology into business value, negotiating roadmap and demand, and carrying the technical narrative. Per the merge ledger this folds in External Technology Influence and Developer Relations (weighted up for A-02) and the intellectual-property and differentiation narrative (weighted up for A-04).

**2. Archetype weighting.** Weighted Very High for A-02 (the externally and forward-facing archetype owns the technical narrative and ecosystem) and High for A-01 and A-04. The external-influence and DevRel modifier weights Very High for A-02; the IP and differentiation narrative weights Very High for A-04 (per archetypes.md). A-03 sits Medium, since the role is internally facing.

**3. Proficiency levels.**
- **Practitioner:** Reports status clearly to the CEO and CPO; explains technical constraints without jargon; presents to the board on request.
- **Advanced:** Negotiates roadmap and demand against capacity with a defensible say-do ratio; frames technology choices in business terms for the CFO and board; represents the company credibly to customers and at the occasional external venue.
- **Expert:** Sets the technical narrative the board and market hear; runs a deliberate external-influence and developer-relations posture (community, standards participation, field engagement) [github-octoverse]; articulates the IP and differentiation story that underwrites valuation [ip-strategy].
- **World-Class:** Is a trusted technology voice to the board and the market; the company's technical brand attracts talent, partners, and customers; the differentiation and IP narrative is a recognized moat in fundraising, sales, and any diligence (board-governance expectations per [spencer-stuart-tech-board-index]).

**4. Evidence signals.** A board-ready technology narrative tied to business outcomes; a tracked roadmap say-do ratio; a rising executive technology confidence pulse; measurable external reach (talks, contributions, standards roles, customer references); a written differentiation and IP story usable in diligence.

**5. KPIs/OKRs (M-IDs only).** M-30 Executive Technology Confidence Index (leading), M-31 Roadmap Commitment Reliability (leading), M-32 External Technology Influence / DevRel Reach (lagging), M-26 Innovation Portfolio Yield (lagging and leading). Confidence and commitment reliability lead; external reach and portfolio yield confirm influence converted into outcomes.

**6. Anti-patterns.** Speaking to the board in engineering detail rather than business outcomes; over-committing the roadmap to keep peers happy, then eroding the say-do ratio; chasing external visibility (conference circuit, social reach) while internal delivery confidence falls. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, rewrite your next board technology update as three business outcomes with the technology underneath, not the reverse, and pre-test it with the CFO. Separately, track roadmap commitments made versus delivered for one planning cycle.

**8. Try this next week.** Take your last all-hands or board technology slide and cut every metric that does not map to a business outcome a non-engineer cares about. What remains is your narrative; the rest is appendix.

Load-bearing S-IDs: [spencer-stuart-tech-board-index], [github-octoverse], [ip-strategy], [product-operating-model], [mckinsey-cto].

---

# 4) Crosswalk Tables

Each table maps the 14 competencies (C-01..C-14) to an external framework. Per the Crosswalk Integrity Protocol, mappings cite only publicly documented structure, paraphrase within fair use, reproduce no proprietary definitions or rubrics, and carry a confidence rating plus `[Public-documented]` or `[Inferred]`. Where structure is not publicly verifiable, the row says so and skips.

## Table A: Competency -> Korn Ferry Leadership Architect public structure [korn-ferry-leadership-architect]

Korn Ferry Leadership Architect publicly describes 38 competencies organized into 12 clusters and 4 factors (Thought, Results, People, Self), plus career stallers and stoppers [korn-ferry-leadership-architect]. The 38 competency definitions and the cluster content are proprietary and gated, so mappings below align to the **public four-factor structure only** and reproduce no proprietary competency or cluster names. Alignment to a factor is reasoned, not stated in a public document, so rows are tagged [Inferred]; the factor structure itself is [Public-documented].

| Competency | Korn Ferry public factor alignment | Confidence | Tag |
|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | Thought factor (strategic, conceptual judgment) | High | [Inferred] |
| C-02 R&D, Innovation and Emerging-Tech | Thought factor (creating and dealing with ambiguity) | High | [Inferred] |
| C-03 Technology Economics and Build-vs-Buy | Results factor (business and financial acumen) | Medium | [Inferred] |
| C-04 Enterprise and Software Architecture | Thought factor (technical/functional depth, decision quality) | Medium | [Inferred] |
| C-05 Product Engineering Leadership | Results factor (execution and accountability) | High | [Inferred] |
| C-06 Software Delivery Performance | Results factor (process and execution) | High | [Inferred] |
| C-07 Data, AI/ML Engineering and Productization | Thought plus Results factors (innovation applied to execution) | Medium | [Inferred] |
| C-08 Platform and Infrastructure Engineering | Results factor (operational execution) | Medium | [Inferred] |
| C-09 Technical Quality, Reliability, Security-by-Design | Results plus Self factors (accountability and trust) | Medium | [Inferred] |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | People plus Results factors (relationships and resourcefulness) | Medium | [Inferred] |
| C-11 Engineering Org Design and Operating Model | People factor (organizational and team leadership) | High | [Inferred] |
| C-12 Engineering Talent, Culture and Bench | People factor (developing talent and teams) | High | [Inferred] |
| C-13 Technology Governance, Risk and Responsible AI | Self plus Thought factors (courage, trust, managing complexity) | Medium | [Inferred] |
| C-14 Stakeholder Influence and Exec Communication | People factor (influence and communication) | High | [Inferred] |

Most load-bearing S-IDs: [korn-ferry-leadership-architect].

## Table B: Competency -> Spencer Stuart / Heidrick public CTO/technology-officer constructs [spencer-stuart-cto][spencer-stuart-tech-board-index][heidrick-tech-ai-officers]

Spencer Stuart's public CTO framing is explicit that there is **no one-size-fits-all** for engineering and technology leadership as functional lines blur [spencer-stuart-cto]; its annual U.S. Technology Board Index treats technology and board composition at a governance level [spencer-stuart-tech-board-index]; Heidrick & Struggles publicly frames a combined technology and AI officer practice [heidrick-tech-ai-officers]. Because these houses publish role framing rather than a codified competency model, mappings are construct-level and many are `[Inferred]`. The no-one-size-fits-all framing is the reason each row is read through the archetype model rather than against a fixed profile.

| Competency | Spencer Stuart / Heidrick public construct alignment | Confidence | Tag |
|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | Technology-officer strategic mandate; role varies by archetype (no-one-size-fits-all) [spencer-stuart-cto] | High | [Public-documented] |
| C-02 R&D, Innovation and Emerging-Tech | AI/emerging-tech officer scope in the technology-and-AI practice [heidrick-tech-ai-officers] | Medium | [Inferred] |
| C-03 Technology Economics and Build-vs-Buy | Business-aligned technology leadership; not separately codified publicly | Low | [Inferred] |
| C-04 Enterprise and Software Architecture | Technical depth expectation within the technology-officer role [spencer-stuart-cto] | Medium | [Inferred] |
| C-05 Product Engineering Leadership | Product-and-engineering technology-officer profile (A-01 analog) [spencer-stuart-cto] | Medium | [Inferred] |
| C-06 Software Delivery Performance | Execution dimension of the engineering-leadership role [spencer-stuart-cto] | Low | [Inferred] |
| C-07 Data, AI/ML Engineering and Productization | AI-officer dimension of the technology-and-AI practice [heidrick-tech-ai-officers] | Medium | [Inferred] |
| C-08 Platform and Infrastructure Engineering | Infrastructure/operations technology-officer profile (A-03 analog) [spencer-stuart-cto] | Medium | [Inferred] |
| C-09 Technical Quality, Reliability, Security-by-Design | Risk and resilience expectation; not separately codified publicly | Low | [Inferred] |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | Ecosystem/partnership scope; not separately codified publicly | Low | [Inferred] |
| C-11 Engineering Org Design and Operating Model | Organizational leadership expectation within the role [spencer-stuart-cto] | Medium | [Inferred] |
| C-12 Engineering Talent, Culture and Bench | Talent and succession focus central to executive-search practice [spencer-stuart-cto][heidrick-tech-ai-officers] | Medium | [Inferred] |
| C-13 Technology Governance, Risk and Responsible AI | Board-level technology and AI oversight [spencer-stuart-tech-board-index][heidrick-tech-ai-officers] | High | [Public-documented] |
| C-14 Stakeholder Influence and Exec Communication | Board and C-suite engagement; board-index governance framing [spencer-stuart-tech-board-index] | High | [Public-documented] |

Most load-bearing S-IDs: [spencer-stuart-cto], [spencer-stuart-tech-board-index], [heidrick-tech-ai-officers].

## Table C: Competency -> Gartner [gartner-cto-research] and public CTO archetype taxonomies [mckinsey-cto][editorial-cto-archetypes]

Gartner publishes CTO and software-engineering-leadership research at a public level [gartner-cto-research]; specific figures are not reproduced here and would need WebFetch verification before citing per the source-registry note. Archetype taxonomies are the McKinsey Challenger/Owner/Influencer/Enabler model tied to control and resource environment [mckinsey-cto] and the editorial Visionary/Product/Infrastructure-Operational/Big-Thinker groupings [editorial-cto-archetypes]. The McKinsey set [mckinsey-cto] is publicly documented; the editorial groupings [editorial-cto-archetypes] are editorial and not authoritative, so any row that relies on [editorial-cto-archetypes] is tagged `[Inferred]` per the source registry. Archetype anchors below use the framework's A-IDs.

| Competency | Gartner / archetype-taxonomy alignment | Confidence | Tag |
|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | McKinsey Challenger/Influencer (external, strategy); Visionary grouping; anchors A-02 [mckinsey-cto][editorial-cto-archetypes] | Medium | [Inferred] |
| C-02 R&D, Innovation and Emerging-Tech | McKinsey Challenger (R&D scrutiny); Big-Thinker grouping; anchors A-04 [mckinsey-cto][editorial-cto-archetypes] | Medium | [Inferred] |
| C-03 Technology Economics and Build-vs-Buy | McKinsey Owner (centralized R&D, resource control) [mckinsey-cto] | Medium | [Inferred] |
| C-04 Enterprise and Software Architecture | Owner/Enabler (centralized technical control vs enabling) [mckinsey-cto] | Medium | [Inferred] |
| C-05 Product Engineering Leadership | McKinsey Owner (single product, centralized R&D); Product grouping; anchors A-01 [mckinsey-cto][editorial-cto-archetypes] | Medium | [Inferred] |
| C-06 Software Delivery Performance | Enabler/Owner (delivery and execution environment) [mckinsey-cto] | Medium | [Inferred] |
| C-07 Data, AI/ML Engineering and Productization | Gartner AI-in-engineering research themes; Challenger (emerging-tech) [gartner-cto-research][mckinsey-cto] | Medium | [Inferred] |
| C-08 Platform and Infrastructure Engineering | McKinsey Enabler (internal, enabling); Infrastructure-Operational grouping; anchors A-03 [mckinsey-cto][editorial-cto-archetypes] | Medium | [Inferred] |
| C-09 Technical Quality, Reliability, Security-by-Design | Enabler (operational reliability) [mckinsey-cto] | Medium | [Inferred] |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | Influencer (external ecosystem) [mckinsey-cto] | Medium | [Inferred] |
| C-11 Engineering Org Design and Operating Model | Owner/Enabler (organizational control vs enablement) [mckinsey-cto] | Medium | [Inferred] |
| C-12 Engineering Talent, Culture and Bench | Gartner engineering-leadership talent research themes [gartner-cto-research] | Low | [Inferred] |
| C-13 Technology Governance, Risk and Responsible AI | Gartner AI-governance research themes; Challenger (scrutiny) [gartner-cto-research][mckinsey-cto] | Medium | [Inferred] |
| C-14 Stakeholder Influence and Exec Communication | McKinsey Influencer (external-facing, persuasion); Visionary grouping; anchors A-02 [mckinsey-cto][editorial-cto-archetypes] | Medium | [Inferred] |

Most load-bearing S-IDs: [mckinsey-cto], [editorial-cto-archetypes], [gartner-cto-research].

## Table D: Competency -> standards and bodies of knowledge

Each competency maps to the most relevant publicly documented standard or body of knowledge: SFIA 9 [sfia-9], SWEBOK v4 [swebok-v4], TOGAF 10 [togaf-10th], Team Topologies [team-topologies], DORA (DevOps, Four Keys) [dora-dev] and DX Core 4 [dx-core-4], CNCF Platform Engineering Maturity Model [cncf-platform-maturity], INCOSE / ISO-IEC-IEEE 15288 [incose-handbook][iso-15288], NIST SSDF [nist-ssdf] and NIST AI RMF [nist-ai-rmf]. All are publicly documented structures.

| Competency | Standard / BoK alignment | Confidence | Tag |
|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | TOGAF 10 ADM strategy/vision phases [togaf-10th]; SFIA 9 strategy skills [sfia-9] | High | [Public-documented] |
| C-02 R&D, Innovation and Emerging-Tech | INCOSE / ISO-IEC-IEEE 15288 life-cycle and readiness [incose-handbook][iso-15288]; NIST AI RMF for emerging AI [nist-ai-rmf] | High | [Public-documented] |
| C-03 Technology Economics and Build-vs-Buy | SFIA 9 financial/sourcing skills [sfia-9]; TOGAF 10 build-vs-buy in ADM [togaf-10th] | Medium | [Inferred] |
| C-04 Enterprise and Software Architecture | TOGAF 10 ADM and modular structure [togaf-10th]; SWEBOK v4 Software Architecture KA [swebok-v4] | High | [Public-documented] |
| C-05 Product Engineering Leadership | SWEBOK v4 (engineering KAs) [swebok-v4]; DX Core 4 impact dimension [dx-core-4] | High | [Public-documented] |
| C-06 Software Delivery Performance | DORA five delivery metrics [dora-dev]; DX Core 4 speed/quality/effectiveness [dx-core-4] | High | [Public-documented] |
| C-07 Data, AI/ML Engineering and Productization | NIST AI RMF four functions (Govern/Map/Measure/Manage) [nist-ai-rmf]; SWEBOK v4 operations KA [swebok-v4] | High | [Public-documented] |
| C-08 Platform and Infrastructure Engineering | CNCF Platform Engineering Maturity Model (five aspects, four levels) [cncf-platform-maturity]; Team Topologies platform team type [team-topologies] | High | [Public-documented] |
| C-09 Technical Quality, Reliability, Security-by-Design | NIST SSDF (PO/PS/PW/RV practice groups) [nist-ssdf]; SWEBOK v4 Software Security KA [swebok-v4] | High | [Public-documented] |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | SFIA 9 sourcing/supplier skills [sfia-9]; NIST SSDF supply-chain practices [nist-ssdf] | Medium | [Public-documented] |
| C-11 Engineering Org Design and Operating Model | Team Topologies (four team types, three interaction modes) [team-topologies]; SFIA 9 responsibility levels [sfia-9] | High | [Public-documented] |
| C-12 Engineering Talent, Culture and Bench | SFIA 9 (147 skills, 7 responsibility levels) [sfia-9]; DX Core 4 developer-experience leading signal [dx-core-4] | High | [Public-documented] |
| C-13 Technology Governance, Risk and Responsible AI | NIST AI RMF (Govern function) [nist-ai-rmf]; NIST SSDF governance practices [nist-ssdf] | High | [Public-documented] |
| C-14 Stakeholder Influence and Exec Communication | SFIA 9 behavioural factors and senior responsibility levels [sfia-9] | Medium | [Inferred] |

Most load-bearing S-IDs: [sfia-9], [dora-dev], [dx-core-4], [togaf-10th], [team-topologies].
