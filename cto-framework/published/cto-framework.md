# World-Class CTO Competency Framework
v1.0 · 2026-05-29

> This framework is delivered as three parts that form one document. Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across all three parts.

<details><summary>Provenance</summary>

- `cto-framework-part1-framework-and-crosswalks.md` `ce7d23729168`
- `cto-framework-part2-assessment-and-metrics.md` `d6dc465b9f26`
- `cto-framework-part3-plans-toolkits-references.md` `704542aa6f12`

</details>

**Contents**

- [Part 1 of 3 — Framework and Crosswalks](#part-1-of-3--framework-and-crosswalks)
  - [1) Cover and Snapshot](#1-cover-and-snapshot)
  - [2) Executive Summary](#2-executive-summary)
  - [3) CTO Competency Framework](#3-cto-competency-framework)
  - [4) Crosswalk Tables](#4-crosswalk-tables)
- [Part 2 of 3 — Assessment and Metrics](#part-2-of-3--assessment-and-metrics)
  - [5) Assessment Rubric and Self-Diagnostics](#5-assessment-rubric-and-self-diagnostics)
  - [6) Interview / Reflection Question Bank](#6-interview--reflection-question-bank)
  - [7) KPI/OKR and Formulas Library](#7-kpiokr-and-formulas-library)
- [Part 3 of 3 — Plans, Toolkits and References](#part-3-of-3--plans-toolkits-and-references)
  - [8) 90/180-Day Capability Plan](#8-90180-day-capability-plan)
  - [9) Operating Model Patterns and Benchmarks](#9-operating-model-patterns-and-benchmarks)
  - [10) Sector and Geography Modifiers](#10-sector-and-geography-modifiers)
  - [11) Board and Executive Engagement Toolkit](#11-board-and-executive-engagement-toolkit)
  - [12) Failure Modes and Anti-Patterns](#12-failure-modes-and-anti-patterns)
  - [13) Glossary and Abbreviations](#13-glossary-and-abbreviations)
  - [14) References](#14-references)
  - [Limitations and Confidence Note](#limitations-and-confidence-note)

## Part 1 of 3 — Framework and Crosswalks

*Sections 1–4*

### 1) Cover and Snapshot

**The World-Class CTO: A Competency Framework**
**Version v1.0 | 2026-05-29**

A reference for assessing, developing, and benchmarking the Chief Technology Officer role across in-scope company stages and types. The framework is read through an explicit four-archetype model (A-01 Product/Engineering, A-02 Visionary/Strategy, A-03 Infrastructure/Operations, A-04 Big-Thinker/R&D), synthesized from public taxonomies ([[47]](#14-references)[[49]](#14-references)) per the Crosswalk Integrity Protocol. The differentiators below are read through the chosen archetype, not as universal absolutes: the same outcome weights differently for an A-02 strategy CTO than for an A-03 operations CTO.

#### What "world-class" means (definition)

- **Translates technology into compounding business value.** The technology strategy demonstrably moves revenue, margin, or moat, and the board can see the line from a bet to its payoff.
- **Builds an engineering organization that gets durably faster and safer at once.** Throughput and reliability rise together rather than trading off, as AI-assisted development amplifies both signal and instability [[1]](#14-references).
- **Places asymmetric bets and kills losers early.** Capital and engineering effort flow to a small number of high-conviction bets; failed experiments are retired without ego cost.
- **Designs architecture and organization as one evolving system.** Structure, team boundaries, and platform follow strategy and adapt as the company scales [[16]](#14-references)[[18]](#14-references).
- **Earns trust as the technical truth-teller in the room.** The CEO, board, CPO, and CFO rely on the CTO's read of feasibility, risk, and timing, and that read proves right over time.
- **Makes the organization a talent magnet.** The best engineers want to join and stay; bench depth lets the CTO take strategic risk without single-person key-risk.
- **Governs risk by design, not by afterthought.** Security, reliability, and responsible-AI controls are built into the SDLC rather than bolted on after an incident [[19]](#14-references)[[27]](#14-references).

#### Differentiators as observable outcomes (8-12)

These are outcomes a world-class CTO produces, observable to an outside assessor, not adjectives:

1. **Bets that paid off:** a documented portfolio of technology bets with visible business outcomes and a clean record of killing losers ([M-18](#7-kpiokr-and-formulas-library), [M-26](#7-kpiokr-and-formulas-library)).
2. **Delivery throughput and reliability rising together:** strong deployment frequency and lead time alongside low change-failure and fast recovery ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library), [M-04](#7-kpiokr-and-formulas-library)).
3. **Time-to-market compression:** idea-to-production cycle time for meaningful capabilities trends down through growth ([M-25](#7-kpiokr-and-formulas-library)).
4. **Engineering cost-to-value:** value delivered per unit of engineering investment improves; cloud unit cost is understood and controlled ([M-18](#7-kpiokr-and-formulas-library), [M-14](#7-kpiokr-and-formulas-library)).
5. **Talent density and retention:** low regretted attrition and high critical-skills coverage; the org exports leaders ([M-22](#7-kpiokr-and-formulas-library), [M-23](#7-kpiokr-and-formulas-library)).
6. **Bench and succession depth:** ready successors exist for critical roles, observable as continuity through departures ([M-24](#7-kpiokr-and-formulas-library)).
7. **Platform and architecture health:** high platform adoption and architecture fitness-function pass rates; technical debt is measured and bounded ([M-20](#7-kpiokr-and-formulas-library), [M-19](#7-kpiokr-and-formulas-library), [M-17](#7-kpiokr-and-formulas-library)).
8. **Reliability against committed targets:** SLO attainment holds and error budgets are managed rather than silently overspent ([M-09](#7-kpiokr-and-formulas-library)).
9. **Security and supply-chain integrity by design:** fast critical-vulnerability remediation and verifiable supply-chain provenance ([M-12](#7-kpiokr-and-formulas-library), [M-13](#7-kpiokr-and-formulas-library)).
10. **Board and executive technology confidence:** a structured pulse from the board, CEO, CPO, and CFO shows rising trust in technology and delivery ([M-30](#7-kpiokr-and-formulas-library)).
11. **Roadmap reliability (say-do):** committed roadmap outcomes land on time at a high and stable rate ([M-31](#7-kpiokr-and-formulas-library)).
12. **Responsible-AI coverage:** AI systems carry documented risk assessment, model cards, and evals as a matter of course ([M-28](#7-kpiokr-and-formulas-library)).

Differentiators 1-12 are weighted by archetype (see Section 3). For an A-02 CTO the bet portfolio and board confidence dominate; for an A-03 CTO platform health, reliability, and cost-to-value carry most weight; for A-04 the IP and technology-readiness thread (folded into bets and time-to-market) weighs heaviest.

### 2) Executive Summary

#### Calibration (stated once, carried through)

This report is calibrated to a **blended A-01 / A-02 / A-03 CTO**: Product/Engineering plus Visionary/Strategy plus Infrastructure/Operations. **A-04 (Big-Thinker / R&D / Deep-Tech) is a weighting modifier, not the primary anchor.** The CTO role is the most heterogeneous in the technology C-suite; executive search frames it explicitly as no-one-size-fits-all [[44]](#14-references), which is why the framework reads every competency through the archetype model rather than a single ideal profile.

**In scope (treated equally):** seed / early-stage technology-is-the-product companies; growth-stage scaleup technology-is-the-product companies; and technology-supports-the-business enterprises of any size. **Out of scope as a primary calibration target:** large / public technology-is-the-product companies (mature public SaaS and platform giants); benchmarks and behaviors are not anchored there.

**Peer scope:** separate CIO, CISO, and CDO/CAIO roles exist and are treated as partnerships the CTO references but does not own. The CTO owns product technology, the engineering organization, security-by-design in the SDLC, and the engineering productization of data and AI. **At the seed/early-stage end of scope the CTO commonly absorbs CIO, CISO, and CDO/CAIO scope** until those functions are stood up.

#### Key findings

- **The role is archetype-dependent, not monolithic.** Assess a CTO against the blend the company actually needs at its stage, not a universal checklist; the public executive-search framing is explicit that functional lines blur [[44]](#14-references)[[46]](#14-references).
- **Throughput and reliability are now a joint outcome, not a trade-off.** The 2025 delivery research reframes around AI-assisted development and finds AI amplifies throughput while correlating with more instability and rework; world-class CTOs manage both sides as one system [[1]](#14-references)[[2]](#14-references).
- **Developer-productivity metrics must be read as a counterbalanced set.** Single numbers invite gaming (Goodhart's Law); the DX Core 4 and DORA families are read together, speed against quality against impact and experience [[6]](#14-references)[[2]](#14-references).
- **Organization design is a primary delivery lever.** Team Topologies and Conway's Law make structure a deliberate design choice that compounds or throttles delivery as headcount grows [[16]](#14-references)[[18]](#14-references).
- **Security, reliability, and responsible AI are owned by design in the SDLC.** The CTO partners with the CISO and CDO/CAIO but owns secure-by-design build practices and AI productization controls [[19]](#14-references)[[22]](#14-references)[[27]](#14-references).
- **Architecture and platform maturity are measurable.** Fitness functions, platform-adoption levels, and SLO attainment turn architecture and platform health from opinion into evidence [[14]](#14-references)[[42]](#14-references)[[20]](#14-references).
- **Talent density is the gating constraint at scaleup.** Leveling rigor, dual career tracks, bench, and developer experience determine whether the organization can absorb growth [[37]](#14-references).
- **Board and customer trust is an earned, measurable outcome.** A structured technology-confidence pulse and a high roadmap say-do ratio are the lagging proof that influence is real [[45]](#14-references)[[17]](#14-references).

#### What changes across scale, company type, and archetype

**By scale.** At **seed / early-stage product**, the CTO is typically a blended A-01 + A-04: bias toward shipping, technical differentiation, and survival, with lighter governance and platform formalism, and absorption of CIO/CISO/CDO scope. At **growth-stage scaleup product** (the primary anchor), the blend shifts to A-01 + A-02 + A-03: the CTO owns engineering and increasingly the AI product surface, delivery performance and platform maturity rise, talent scaling becomes the binding constraint, and CIO/CISO/CDO partnerships begin to form. (Large/public product companies are out of scope.)

**By company type.** In **technology-is-the-product** companies, product engineering leadership ([C-05](#c-05-product-engineering-leadership)) and software delivery ([C-06](#c-06-software-delivery-performance-and-engineering-excellence)) dominate the profile. In **technology-supports-the-business enterprises**, the CTO leans A-02 + A-03, partners closely with a CIO, and weight shifts toward enabling architecture, emerging-technology adoption, and governance over direct product-engineering ownership.

**By archetype.** A-01 weights product engineering and delivery performance very high; A-02 weights vision, external influence, and board narrative very high while often pairing with a strong VP Engineering who owns execution; A-03 weights platform, reliability, security-by-design, and engineering operations very high; A-04 weights R&D, technology-readiness, and IP/differentiation very high and is applied here as a modifier on top of the blended anchor.

#### Failure-mode preview (full detail deferred to Section 12)

Five to seven recurring failure modes, previewed in one line each: (1) **vision without delivery**, a compelling narrative the organization cannot ship; (2) **the bottleneck CTO**, who hoards technical decisions and becomes the single point of failure; (3) **metric gaming**, optimizing one delivery number while quality or experience quietly erodes (the Goodhart trap); (4) **architecture astronautics**, gold-plated platforms with no adoption and ballooning unrealized cost; (5) **governance as afterthought**, security and responsible-AI controls bolted on only after an incident; (6) **talent neglect**, treating attrition as a market problem rather than a leadership and developer-experience problem; (7) **lost board trust**, a broken say-do ratio that erodes executive confidence. Full treatment in Section 12.

---

### 3) CTO Competency Framework

This is the core of the framework: 14 competencies grouped into four capability domains. Overlapping candidate competencies have been merged (Operating Model into [C-11](#c-11-engineering-organization-design-and-operating-model), Regulatory awareness into [C-13](#c-13-technology-governance-risk-and-responsible-ai), Intellectual Property threaded through [C-01](#c-01-technology-vision-strategy-and-bets) and [C-14](#c-14-stakeholder-influence-and-executive-communication), External Influence and Developer Relations into [C-14](#c-14-stakeholder-influence-and-executive-communication)) so no content is duplicated; later sections are cross-referenced rather than repeated. Each competency follows the same eight-part structure: definition; archetype weighting (how A-01 through A-04 weight it); proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors; evidence signals; referenced KPIs by M-ID (defined in Part 2, Section 7); anti-patterns (full treatment in Section 12); a 30 to 60 day practice drill; and a "Try this next week" callout. Read every competency through your archetype blend (this report is calibrated to A-01 / A-02 / A-03).

The four domains: (A) Technology Strategy and Vision; (B) Architecture and Engineering Excellence; (C) Delivery, Platform and Operations; (D) Organization, Governance and Influence.

---

#### Domain A: Technology Strategy and Vision

This domain covers how the CTO sets technology direction, runs the innovation portfolio, and owns the economics of technology. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 (R&D / deep-tech) applied as a weighting modifier. The intellectual-property and differentiation thread is folded into [C-01](#c-01-technology-vision-strategy-and-bets) as a strategic moat (and surfaces again in the [C-14](#c-14-stakeholder-influence-and-executive-communication) narrative), per the merge ledger. Where these competencies overlap later sections, they cross-reference rather than duplicate: technology-economics benchmarks and the FinOps partnership live in Section 9, and cloud-cost optimization detail belongs to [C-08](#c-08-platform-and-infrastructure-engineering).

##### C-01 Technology Vision, Strategy and Bets

**1. Definition.** Sets the multi-horizon technology direction: a maintained technology radar, a north-star architecture, an explicit build-vs-buy-vs-partner posture, and clear criteria for where to place and where to kill bets. Intellectual property and differentiation run through this as a strategic moat, weighted up for A-04.

**2. Archetype weighting.** Weighted Very High for A-02 (the visionary archetype owns technology strategy and the technical narrative), High for A-01 and A-04, and Medium for A-03 (per archetypes.md). The IP and differentiation modifier weights Very High for A-04 and High for A-01 and A-02. At the seed end of scope strategy collapses into survival and technical differentiation; at scaleup the radar, north-star, and bet portfolio become a deliberate, board-visible discipline.

**3. Proficiency levels.**
- **Practitioner:** Articulates a one-year technology direction tied to product goals; makes build-vs-buy calls case by case; keeps an informal list of technologies to watch.
- **Advanced:** Maintains a living technology radar across horizons; defines a north-star architecture and a written build-vs-buy-vs-partner rubric; frames bets with explicit hypotheses, cost, and kill criteria rather than open-ended exploration.
- **Expert:** Runs a balanced bet portfolio across now/next/later horizons with funded options and disciplined stop decisions; ties technology strategy to differentiation and IP so the moat is named, not assumed; the strategy survives contact with the board and the market.
- **World-Class:** The technology strategy demonstrably shapes the company's competitive position and valuation; bets compound into durable advantage; killing a failing bet early is routine and unpunished, and the radar anticipates shifts (for example the AI-amplifier dynamics in delivery [[1]](#14-references)) before competitors react.

**4. Evidence signals.** A maintained technology radar with movement over time; a one-page north-star architecture; a written build-vs-buy-vs-partner rubric with real decisions logged against it; a bet portfolio with hypotheses, funding, and documented kills; a differentiation and IP story usable in diligence.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set).** [M-26](#7-kpiokr-and-formulas-library) Innovation Portfolio Yield (lagging and leading), [M-25](#7-kpiokr-and-formulas-library) Time-to-Market (lagging), [M-18](#7-kpiokr-and-formulas-library) Technology-Bet ROI / Engineering Cost-to-Value (lagging), [M-15](#7-kpiokr-and-formulas-library) R&D Spend as % of Revenue (lagging). Portfolio yield carries a leading horizon-mix signal; time-to-market, bet ROI, and R&D intensity are the lagging confirmation that strategy converted into value.

**6. Anti-patterns.** A technology radar that is a slide, not a decision tool; bets with no kill criteria, so dead options absorb funding indefinitely; confusing a technology preference for a strategy, with no link to differentiation or business outcome. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build or refresh a one-page technology radar, then attach to each active bet an explicit hypothesis, a funded cost, and a kill trigger. Review the portfolio against those triggers and actually stop one bet.

**8. Try this next week.** Take your three largest in-flight technology bets and write the single condition under which you would kill each. If you cannot state a kill condition, you are not running a bet, you are running a hope.

Load-bearing sources: [[1]](#14-references), [[47]](#14-references), [[49]](#14-references), [[14]](#14-references), [[52]](#14-references).

##### C-02 R&D, Innovation and Emerging-Technology Management

**1. Definition.** Runs the innovation portfolio: structured experimentation, horizon scanning, Technology Readiness Level (TRL) progression, and systems-engineering rigor where deep tech applies. Where a CDO/CAIO exists, AI productization is co-owned; the CTO owns the engineering path from experiment to product surface.

**2. Archetype weighting.** Weighted Very High for A-04 (the R&D / deep-tech archetype owns research, applied science, and technology readiness), High for A-02, Medium for A-01, and Low for A-03 (per archetypes.md). At seed stage the CTO is often a blended A-01 + A-04 and the innovation portfolio is the product; in a technology-supports-the-business enterprise the emphasis shifts toward disciplined emerging-tech adoption rather than original research.

**3. Proficiency levels.**
- **Practitioner:** Runs occasional spikes and proofs of concept; tracks emerging technologies informally; can describe TRL in principle [[11]](#14-references).
- **Advanced:** Operates a lightweight experimentation pipeline with entry and exit gates; scans horizons on a cadence and feeds the [C-01](#c-01-technology-vision-strategy-and-bets) radar; assigns TRL to deep-tech efforts and applies systems-engineering practice (ISO/IEC/IEEE 15288 life-cycle processes [[10]](#14-references); INCOSE handbook [[9]](#14-references)) where hardware or safety-critical work warrants.
- **Expert:** Manages a portfolio balanced across horizons with stage-gated funding; advances candidates through TRL bands with evidence, not optimism; integrates AI-assisted development deliberately, accounting for its tendency to amplify both throughput and instability [[1]](#14-references); graduates experiments into product on a predictable rhythm.
- **World-Class:** Innovation is a repeatable engine: a measurable share of revenue traces to recent bets, horizon mix is managed against strategy, and deep-tech programs move through TRL with the discipline of a systems-engineering organization rather than a research hobby.

**4. Evidence signals.** A documented experimentation pipeline with gates and graduation rate; a horizon-scanning cadence feeding the radar; TRL assessments on deep-tech efforts; systems-engineering artifacts (requirements, life-cycle reviews) where applicable; a traceable line from experiment to shipped capability.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies).** [M-26](#7-kpiokr-and-formulas-library) Innovation Portfolio Yield (lagging and leading, including TRL progression for deep tech), [M-27](#7-kpiokr-and-formulas-library) AI/ML Model Lifecycle Velocity (leading), [M-15](#7-kpiokr-and-formulas-library) R&D Spend as % of Revenue (lagging), [M-18](#7-kpiokr-and-formulas-library) Technology-Bet ROI / Engineering Cost-to-Value (lagging). Model lifecycle velocity and the TRL-progression component of portfolio yield lead; R&D intensity and bet ROI confirm the engine pays back.

**6. Anti-patterns.** An innovation theater of perpetual proofs of concept that never graduate; chasing emerging technology with no TRL or readiness assessment, then deploying immature tech into production; under-investing in horizon scanning until a competitor's bet has already reset the market. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, install a two-gate experimentation pipeline (entry hypothesis, exit decision) and assign a TRL to every active deep-tech or applied-research effort. Graduate or kill at least one experiment using the new gates.

**8. Try this next week.** List every active proof of concept and mark the date each one started. Any that have run more than a quarter without a graduation decision are candidates to graduate or stop now.

Load-bearing sources: [[11]](#14-references), [[10]](#14-references), [[9]](#14-references), [[1]](#14-references), [[47]](#14-references).

##### C-03 Technology Economics and Build-vs-Buy

**1. Definition.** Owns the economics of technology: the R&D budget, the capex/opex split and software capitalization, cloud unit economics (in partnership with FinOps), engineering efficiency, and the ROI of technology bets. Benchmarks and the FinOps partnership are detailed in Section 9; cloud-cost optimization mechanics live in [C-08](#c-08-platform-and-infrastructure-engineering).

**2. Archetype weighting.** Weighted High for A-01 and A-03 (both own the cost base of building and running technology) and Medium for A-02 and A-04 (per archetypes.md). At seed stage the CTO owns the burn directly and every dollar is survival capital; in a technology-supports-the-business enterprise the discipline shifts toward unit economics, capitalization rigor, and defensible ROI for the CFO.

**3. Proficiency levels.**
- **Practitioner:** Tracks the engineering budget and headcount; understands cloud spend at a total level; can explain build-vs-buy trade-offs qualitatively.
- **Advanced:** Manages a capex/opex split with a deliberate software-capitalization position; tracks cloud unit cost (cost per transaction or customer) with the FinOps partnership [[21]](#14-references); quantifies build-vs-buy with total cost of ownership, not just sticker price.
- **Expert:** Runs technology economics as a portfolio: R&D intensity benchmarked to stage and sector, technical-debt cost made visible and traded against feature spend, and bet ROI measured against value delivered; partners with the CFO so technology spend is legible in business terms.
- **World-Class:** Technology economics is a competitive lever: unit costs trend down as scale rises, capitalization and R&D-intensity choices are defensible to auditors and the board, and every major bet has a measured payoff that informs the next allocation cycle.

**4. Evidence signals.** A capex/opex and software-capitalization policy applied consistently; a cloud unit-cost trend (per transaction or customer) with the FinOps partnership; a technical-debt register with remediation cost quantified; build-vs-buy decisions logged with TCO; bet-level ROI tracked into the next planning cycle.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set).** [M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost / Cost-per-Transaction (lagging), [M-15](#7-kpiokr-and-formulas-library) R&D Spend as % of Revenue (lagging), [M-16](#7-kpiokr-and-formulas-library) Software Capitalization Ratio (lagging), [M-17](#7-kpiokr-and-formulas-library) Technical-Debt Ratio (lagging), [M-18](#7-kpiokr-and-formulas-library) Technology-Bet ROI / Engineering Cost-to-Value (lagging). These are predominantly lagging financial outcomes; pair them with leading delivery and platform signals (see [C-06](#c-06-software-delivery-performance-and-engineering-excellence) and [C-08](#c-08-platform-and-infrastructure-engineering)) so cost is read against value, not in isolation.

**6. Anti-patterns.** Optimizing cloud cost in a vacuum while ignoring the engineering-time cost of the optimization; capitalizing software aggressively to flatter near-term margins at the expense of an auditable, defensible policy; treating technical debt as invisible because it has no line item, so it compounds unpriced. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, define one cloud unit-cost metric (cost per transaction or per customer) with the FinOps partnership and instrument it, then put a dollar figure on your top three technical-debt items so they can be traded against feature work.

**8. Try this next week.** Pick your largest cloud cost line and divide it by a business unit (transactions, customers, or requests). That single ratio, tracked over time, turns an opaque bill into a metric the CFO and the board can reason about.

Load-bearing sources: [[21]](#14-references), [[40]](#14-references), [[14]](#14-references), [[41]](#14-references), [[26]](#14-references).

#### Domain B: Architecture and Engineering Excellence

This domain covers how the CTO sets architectural direction, leads the engineering of the product, drives delivery performance, and productizes data and AI. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections they cross-reference rather than duplicate: platform and reliability engineering live in Domain C ([C-08](#c-08-platform-and-infrastructure-engineering), [C-09](#c-09-technical-quality-reliability-and-security-by-design)), AI and technology governance lives in [C-13](#c-13-technology-governance-risk-and-responsible-ai), and the CISO and CDO/CAIO partnerships are referenced per style.md §7, not re-derived here. At the seed end of scope a single CTO commonly absorbs these adjacent roles.

##### C-04 Enterprise and Software Architecture

**1. Definition.** Sets and stewards architecture across senses: software and application architecture (the product's structure), solution architecture (a given system), and, where the company is enterprise-supporting, enterprise architecture (TOGAF, EA) in partnership with the CIO. Blends TOGAF-informed discipline with modern practice: evolutionary architecture, fitness functions, standards and interoperability, and deliberate technical-debt management.

**2. Archetype weighting.** Weighted High for A-01, A-03, and A-04 (per archetypes.md), Medium for A-02. Product CTOs own software architecture, infrastructure-operations CTOs own solution and platform shape, and deep-tech CTOs carry architecture under hard physical and systems constraints.

**3. Proficiency levels.**
- **Practitioner:** Documents the current architecture in a shared, navigable form (C4 model, arc42) [[15]](#14-references); can name the relevant architecture sense for a given decision and avoids blurring them [[8]](#14-references).
- **Advanced:** Records significant decisions as ADRs against quality attributes; writes architecture descriptions consistent with ISO/IEC/IEEE 42010 [[13]](#14-references); introduces a first set of automated fitness functions for the constraints that matter most [[14]](#14-references).
- **Expert:** Runs evolutionary architecture as a discipline: fitness functions gate the build, technical debt is tracked and serviced deliberately, and architecture decisions are traceable to business quality attributes [[14]](#14-references); applies TOGAF ADM selectively where enterprise alignment is needed rather than wholesale [[12]](#14-references).
- **World-Class:** The architecture demonstrably evolves without large rewrites; fitness functions catch drift before it reaches production; debt is a managed line item, not a recurring crisis; the architecture is a recognized enabler of speed rather than a brake.

**4. Evidence signals.** A current, navigable architecture map and a living ADR log; a fitness-function suite running in CI with a tracked pass rate; a quantified technical-debt register tied to remediation plans; few architecture-caused incidents or rewrites; quality attributes (scalability, security, evolvability) stated and tested, not assumed.

**5. KPIs/OKRs (M-IDs only).** [M-19](#7-kpiokr-and-formulas-library) Architecture Fitness-Function Pass Rate (leading), [M-17](#7-kpiokr-and-formulas-library) Technical-Debt Ratio (lagging), [M-10](#7-kpiokr-and-formulas-library) Escaped Defect and Rework Rate (lagging), [M-09](#7-kpiokr-and-formulas-library) SLO Attainment / Error-Budget Burn (leading and lagging). Fitness-function pass rate leads, signaling drift early; debt ratio and escaped-defect rate lag, confirming whether the architecture actually held.

**6. Anti-patterns.** Big-design-up-front that freezes the architecture before the product is understood; ivory-tower diagrams no team follows or maintains; treating technical debt as invisible until it forces an emergency rewrite. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, pick the three architectural constraints whose violation would hurt most (a latency budget, a dependency rule, a security boundary), encode each as an automated fitness function in CI, and start tracking the pass rate. Pair this with a one-page debt register for the same area.

**8. Try this next week.** Draw your product's real architecture in one C4 container diagram, then mark every place the running system already diverges from it. Each divergence is either a fitness function you are missing or a diagram you need to fix.

Load-bearing sources: [[14]](#14-references), [[13]](#14-references), [[12]](#14-references), [[8]](#14-references), [[15]](#14-references).

##### C-05 Product Engineering Leadership

**1. Definition.** Where technology is the product, leads the engineering of that product end to end: a tight partnership with the CPO, shipping cadence, time-to-market, and durable product quality and engineering craft. Owns how engineering converts product intent into shipped, reliable customer value, not the product strategy itself, which is co-owned with product.

**2. Archetype weighting.** Weighted Very High for A-01 (the product/engineering archetype, technology is the product), Medium for A-02 and A-03, Low for A-04 (per archetypes.md). This is the defining competency of the A-01 CTO and the one a deep-tech A-04 leans on least.

**3. Proficiency levels.**
- **Practitioner:** Ships agreed scope on a predictable cadence; works from a shared backlog with product; defines done to include basic quality, not just feature-complete.
- **Advanced:** Partners with the CPO on outcomes rather than feature lists; shortens time-to-market by removing handoffs and batch size; protects a meaningful share of capacity for new value rather than only maintenance [[6]](#14-references)[[17]](#14-references).
- **Expert:** Runs an empowered product operating model where teams own outcomes and discovery happens continuously [[17]](#14-references); balances shipping speed with craft so quality is built in, not inspected in; deployment frequency and lead time are healthy without sacrificing the product surface, and developer flow and satisfaction are managed as first-class signals [[6]](#14-references)[[4]](#14-references)[[5]](#14-references).
- **World-Class:** The organization ships frequently, with high craft, and converts a large share of engineering effort into new customer value; product and engineering operate as one motion; time-to-market is a durable competitive advantage rather than a quarterly scramble.

**4. Evidence signals.** A joint CPO/CTO operating rhythm with shared outcome metrics; shortening idea-to-production cycle time; a healthy split of time on new capabilities versus maintenance; low post-release defect and rework; engineers reporting low friction and high flow in experience surveys.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set rather than single numbers).** [M-01](#7-kpiokr-and-formulas-library) Deployment Frequency (leading), [M-02](#7-kpiokr-and-formulas-library) Lead Time for Changes (leading), [M-25](#7-kpiokr-and-formulas-library) Time-to-Market (lagging), [M-08](#7-kpiokr-and-formulas-library) Percent Time on New Capabilities (lagging), [M-07](#7-kpiokr-and-formulas-library) Developer Experience Index (leading). Deployment frequency, lead time, and DXI lead; time-to-market and percent time on new capabilities confirm whether speed translated into delivered value.

**6. Anti-patterns.** Feature-factory delivery that ships output nobody measures for outcome; sacrificing craft for a date so quality debt compounds into slower future delivery; CPO and CTO running parallel plans that collide at the team level. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument idea-to-production cycle time for one product stream end to end, find the single largest wait state (approval, handoff, environment, review), and remove or shrink it. Re-measure lead time and time-to-market on that stream.

**8. Try this next week.** Take your last shipped feature and trace its full timeline from first commit to customer availability. Mark where time was spent waiting versus working. The biggest wait is your first time-to-market fix.

Load-bearing sources: [[17]](#14-references), [[6]](#14-references), [[4]](#14-references), [[5]](#14-references).

##### C-06 Software Delivery Performance and Engineering Excellence

**1. Definition.** Builds and sustains high software-delivery performance and engineering excellence: DORA (DevOps, Four Keys) delivery metrics plus reliability, the DX Core 4 unification of DORA, SPACE, and DevEx, and the CI/CD, testing, and feedback-loop practices underneath. Owns throughput and quality together, never one at the expense of the other.

**2. Archetype weighting.** Weighted Very High for A-01 and High for A-03 (per archetypes.md), Medium for A-04, Low for A-02. Delivery performance is core to product and infrastructure-operations CTOs and least central to the externally facing visionary.

**3. Proficiency levels.**
- **Practitioner:** Measures the four delivery metrics honestly [[2]](#14-references); has CI with automated tests; deploys without heroics for routine changes.
- **Advanced:** Reads delivery as a counterbalanced set (speed against stability) rather than chasing one number [[1]](#14-references)[[3]](#14-references); shortens feedback loops and reduces cognitive load using DevEx and SPACE lenses [[5]](#14-references)[[4]](#14-references); raises deployment frequency while holding change failure rate flat.
- **Expert:** Operates the DX Core 4 model across speed, effectiveness, quality, and impact, with the Developer Experience Index as the leading effectiveness signal [[6]](#14-references); treats AI-assisted development as an amplifier that can raise throughput while increasing instability and rework, and counterbalances accordingly [[1]](#14-references).
- **World-Class:** Sustains top-tier throughput and stability simultaneously; deployment is boring and frequent; recovery is fast; AI assistance is governed so it adds speed without eroding quality; the metric set is trusted because it is never gamed.

**4. Evidence signals.** A published delivery-metric dashboard read as a set, not a leaderboard; trunk-based or short-lived-branch flow with automated testing gates; a DXI survey run on cadence with acted-on findings; falling change failure rate and recovery time as deployment frequency rises; AI-tooling adoption tracked against quality, not just volume.

**5. KPIs/OKRs (M-IDs only). Goodhart caution is central here: any single delivery number invites gaming, so read M-01 through M-06 as one counterbalanced set, pairing every speed metric with a stability metric.** [M-01](#7-kpiokr-and-formulas-library) Deployment Frequency (leading), [M-02](#7-kpiokr-and-formulas-library) Lead Time for Changes (leading), [M-06](#7-kpiokr-and-formulas-library) Diffs (PRs) per Engineer (leading), [M-03](#7-kpiokr-and-formulas-library) Change Failure Rate (lagging), [M-04](#7-kpiokr-and-formulas-library) Failed-Deployment Recovery Time (lagging). Deployment frequency, lead time, and diffs lead on speed; change failure rate and recovery time are the lagging stability counterweights that keep speed honest.

**6. Anti-patterns.** Optimizing a single metric (diffs per engineer, deployment frequency) into a target that teams game while quality quietly falls; using delivery metrics to rank or stack individuals rather than to improve the system; treating AI-assisted coding as pure throughput while change failure and rework climb unmeasured. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument all four delivery metrics plus reliability if you have not, then run them as a single dashboard with no individual rankings. Pick the one bottleneck that improves speed without hurting stability (test flakiness, deploy automation, review latency) and fix it.

**8. Try this next week.** Put your deployment frequency next to your change failure rate on one slide. If you only have one of the two, you cannot tell speed from recklessness. Closing that gap is the week's task.

Load-bearing sources: [[1]](#14-references), [[2]](#14-references), [[6]](#14-references), [[3]](#14-references), [[4]](#14-references).

##### C-07 Data, AI/ML Engineering and Productization

**1. Definition.** Owns the engineering productization of data and AI: the data platform, MLOps and the model lifecycle, AI in the product surface, model risk in practice, and the adoption of generative and agentic capabilities. Data and AI governance is co-owned with the CDO/CAIO where they exist and lives as a competency in [C-13](#c-13-technology-governance-risk-and-responsible-ai); this competency owns the engineering, not the governance charter. At seed stage the CTO commonly absorbs the CDO scope (style.md §7).

**2. Archetype weighting.** Weighted High for A-01, A-02, and A-04 (per archetypes.md), Medium for A-03. Product CTOs ship AI into the product, visionaries set the AI bet, and deep-tech CTOs carry model and data work as core R&D.

**3. Proficiency levels.**
- **Practitioner:** Stands up a basic data pipeline and a reproducible path from data to a deployed model; tracks where models run and on what data.
- **Advanced:** Operates MLOps with versioned data, models, and evaluations; ships AI features behind evaluation gates rather than vibes; partners with the CDO/CAIO on governance and applies the secure-SDLC extension for generative AI [[19]](#14-references)[[28]](#14-references).
- **Expert:** Runs a measured model lifecycle with eval-pass gates and a healthy deploy-to-production rate [[27]](#14-references); manages cloud unit economics of inference so AI features are economically viable at scale [[21]](#14-references); documents risk against the NIST AI RMF and, where adopted, ISO/IEC 42001 discipline [[27]](#14-references)[[29]](#14-references).
- **World-Class:** AI and data are a durable product advantage; the model lifecycle is fast, evaluated, and cost-aware; generative and agentic capabilities ship responsibly and economically; engineering productization and the CDO/CAIO governance partnership reinforce rather than block each other.

**4. Evidence signals.** A versioned data and model registry with reproducible pipelines; documented evaluations and model cards for production AI (governance detail in [C-13](#c-13-technology-governance-risk-and-responsible-ai)); inference cost tracked per unit and trending down; AI features behind eval gates; a clear, written CDO/CAIO partnership boundary.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to velocity metrics, read alongside quality and cost).** [M-27](#7-kpiokr-and-formulas-library) AI/ML Model Lifecycle Velocity (leading), [M-28](#7-kpiokr-and-formulas-library) AI Governance Coverage (leading), [M-25](#7-kpiokr-and-formulas-library) Time-to-Market (lagging), [M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost / Cost-per-Transaction (lagging). Lifecycle velocity and governance coverage lead; time-to-market and cloud unit cost lag, confirming that AI shipped fast was also viable and value-positive.

**6. Anti-patterns.** Shipping models with no evaluation gate or rollback, so quality is discovered in production; ignoring inference unit economics until the cloud bill forces a retreat; treating governance as a blocker bolted on after the model is built rather than engineered into the lifecycle (partner the CDO/CAIO per [C-13](#c-13-technology-governance-risk-and-responsible-ai)). (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, put one production AI capability behind a documented evaluation gate with a measured pass rate and a tracked per-inference cost, and confirm the governance boundary with the CDO/CAIO in writing. Use that capability as the template for the rest.

**8. Try this next week.** List every model or AI feature in production. For each, note whether an evaluation gate and a per-unit cost figure exist. The blanks are where you are shipping AI blind, and they are your backlog.

Load-bearing sources: [[27]](#14-references), [[28]](#14-references), [[29]](#14-references), [[19]](#14-references), [[21]](#14-references).

#### Domain C: Delivery, Platform and Operations

##### C-08 Platform and Infrastructure Engineering

**Definition.** Owns the substrate that engineering builds on: hybrid/multi-cloud (cloud platform, the IaaS/PaaS layer), infrastructure as code, site reliability engineering, and the internal developer platform (platform engineering sense, an internal developer platform that paves a golden path for stream-aligned teams [[16]](#14-references)). The goal is to lower cognitive load and shorten the path from commit to production.

**Archetype weighting.** Heaviest for A-03 (Infrastructure/Operations, Very High); Medium for A-01 and A-04; lightest for A-02. At seed stage the A-01/A-04 CTO often owns this personally and absorbs CIO scope; the dedicated platform investment is a scaleup signal.

**Proficiency levels.**
- **Practitioner.** Runs cloud and CI/CD reliably; provisions most infrastructure as code; can point to a shared toolchain even if it is a wiki of conventions rather than a product.
- **Advanced.** Treats the platform as a product with a roadmap and named owners; standardizes a golden path that a majority of teams adopt; maps to CNCF maturity (Operational to Scalable) and self-service provisioning is the default, not the exception.
- **Expert.** Platform measurably reduces lead time and onboarding friction across the org; capacity, cost, and reliability are engineered together (FinOps and SRE practices embedded); team interactions follow X-as-a-Service rather than ticket queues.
- **World-Class.** Platform is a durable competitive advantage: new teams reach production in days, adoption is near-universal because the paved road is the easiest road, and platform investment is justified to the board in unit-economics terms.

**Evidence signals.** Internal developer platform with a published catalog and SLAs; IaC coverage and drift reports; CNCF maturity self-assessment ([[42]](#14-references)); Well-Architected reviews ([[26]](#14-references)); platform adoption dashboards; cloud cost allocation by team and service.

**KPIs/OKRs (reference only; see Section 7).** [M-20](#7-kpiokr-and-formulas-library) Platform Adoption Rate (leading), [M-21](#7-kpiokr-and-formulas-library) Developer Onboarding Time-to-First-Commit (leading), [M-09](#7-kpiokr-and-formulas-library) SLO Attainment / Error-Budget Burn (leading and lagging), [M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost / Cost-per-Transaction (lagging). Read [M-20](#7-kpiokr-and-formulas-library) and [M-21](#7-kpiokr-and-formulas-library) as a counterbalanced pair: high adoption with rising onboarding time signals a heavy, not a helpful, platform.

**Anti-patterns.** Building a platform nobody adopts (a resume-driven internal product with no customer). Ticket-driven ops dressed up as a platform team. Multi-cloud as a slogan with no portability and double the operational toil.

**Practice drills (30 to 60 days).** Pick one painful workflow (new service bootstrap, secret rotation) and turn it into a self-service paved-path template; instrument adoption weekly. Stand up a thin platform-as-product feedback loop: a backlog, two named internal customers, and a satisfaction pulse.

**Try this next week.** Time how long it takes a brand-new engineer to ship a one-line production change end to end, then publish that number to your leadership team as the platform's headline metric.

Load-bearing sources: [[42]](#14-references), [[20]](#14-references), [[21]](#14-references), [[26]](#14-references), [[16]](#14-references).

##### C-09 Technical Quality, Reliability and Security-by-Design

**Definition.** Owns engineered quality and resilience and security-by-design inside the product and SDLC: SLOs and error budgets, incident discipline, and a secure software lifecycle built on NIST SSDF ([[19]](#14-references)), SLSA build provenance ([[22]](#14-references)), and OpenSSF practices ([[23]](#14-references)). The broad cybersecurity program (identity, GRC, SOC) is the CISO partnership; the CTO owns making quality and security a property of how software is built, not a gate bolted on afterward.

**Archetype weighting.** Heaviest for A-03 (Very High) with A-01 and A-04 High; lightest for A-02. At seed stage the CTO commonly absorbs CISO scope and must still meet a credible security-by-design bar for enterprise buyers and diligence.

**Proficiency levels.**
- **Practitioner.** Has SLOs for top services and runs blameless postmortems; security scanning (SAST/dependency) is in CI; critical vulnerabilities get fixed, if reactively.
- **Advanced.** Error budgets govern release decisions, not just dashboards; SSDF practice groups (PO, PS, PW, RV) are mapped to real controls; secure defaults and threat modeling are part of design review.
- **Expert.** Reliability and security are leading indicators that change behavior: error-budget burn pauses feature work, build provenance is attested (SLSA), and remediation SLAs for critical vulnerabilities are met consistently and measured.
- **World-Class.** Quality and security are an org-wide reflex and a sales asset: resilience is tested by design (chaos and game days), supply-chain integrity is continuously verified, and the CTO can evidence the posture to regulators, auditors, and the board on demand.

**Evidence signals.** SLO and error-budget policy; incident reviews with action-item closure; SSDF control mapping ([[19]](#14-references)); SLSA attestations and OpenSSF Scorecard runs ([[22]](#14-references), [[23]](#14-references)); SBOMs per release ([[25]](#14-references)); vulnerability remediation SLA reporting; chaos/game-day records.

**KPIs/OKRs (reference only; see Section 7).** [M-09](#7-kpiokr-and-formulas-library) SLO Attainment / Error-Budget Burn (leading and lagging), [M-04](#7-kpiokr-and-formulas-library) Failed-Deployment Recovery Time (lagging), [M-10](#7-kpiokr-and-formulas-library) Escaped Defect & Rework Rate (lagging), [M-11](#7-kpiokr-and-formulas-library) Incident Frequency / MTBF (lagging), [M-12](#7-kpiokr-and-formulas-library) Critical Vulnerability Remediation Time (leading), [M-13](#7-kpiokr-and-formulas-library) Software Supply-Chain Integrity (leading). Apply the Goodhart caution: never reward a single number such as low incident count, which invites under-reporting; read reliability and security as a counterbalanced set.

**Anti-patterns.** SLOs that exist on a wiki but never block a release. Security as a pre-launch gate rather than a design property (the "left of the gate is someone else's problem" trap). Heroic MTTR that masks chronic fragility nobody is funded to fix.

**Practice drills (30 to 60 days).** Adopt an error-budget policy for one tier-1 service and actually enforce one freeze when it burns. Map your SDLC to the four SSDF practice groups and close the single biggest gap (often provenance or third-party vulnerability SLAs).

**Try this next week.** Pull the current remediation time for your open critical and high vulnerabilities, set a written SLA, and put the breach count on the next engineering review agenda.

Load-bearing sources: [[19]](#14-references), [[20]](#14-references), [[22]](#14-references), [[23]](#14-references), [[25]](#14-references).

##### C-10 Sourcing, Vendor, Open Source and Ecosystem

**Definition.** Owns strategic technology sourcing: vendor selection and management, open-source strategy and the OSPO (open-source program office), software-supply-chain integrity (SBOM, provenance), partner and ecosystem relationships, and technology due diligence on what the org buys, consumes, or acquires.

**Archetype weighting.** Heaviest for A-02 and A-03 (both High), with A-01 and A-04 Medium. Ecosystem and partner leverage skews A-02 (external/strategy); vendor and supply-chain operations skew A-03 (operations). Early-stage CTOs make these calls personally with little procurement support.

**Proficiency levels.**
- **Practitioner.** Tracks major vendors and renewals; consumes open source pragmatically; maintains at least a dependency inventory and license awareness.
- **Advanced.** Build-vs-buy-vs-partner decisions are framed with explicit total-cost and exit criteria; an OSPO or equivalent policy governs OSS consumption and contribution; SBOMs are produced for shipped software ([[25]](#14-references)).
- **Expert.** Supply-chain integrity is continuously verified (SLSA build levels, OpenSSF Scorecard on key dependencies); vendor concentration and lock-in are managed risks with quantified exit paths; ecosystem partnerships create measurable distribution or capability leverage.
- **World-Class.** Sourcing is a strategic moat: the org shapes ecosystems it depends on (upstream contribution, standards influence), supply-chain assurance is a differentiator in enterprise sales, and bet-level ROI is evidenced rather than asserted.

**Evidence signals.** Vendor register with concentration and exit analysis; OSPO charter and contribution policy; SBOM coverage and SLSA/Scorecard reports ([[22]](#14-references), [[23]](#14-references), [[25]](#14-references)); technology due-diligence playbook; cloud and license cost benchmarks against market ([[40]](#14-references)); documented build-vs-buy decisions.

**KPIs/OKRs (reference only; see Section 7).** [M-13](#7-kpiokr-and-formulas-library) Software Supply-Chain Integrity (leading), [M-18](#7-kpiokr-and-formulas-library) Technology-Bet ROI / Engineering Cost-to-Value (lagging), [M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost / Cost-per-Transaction (lagging). Read [M-13](#7-kpiokr-and-formulas-library) alongside [M-18](#7-kpiokr-and-formulas-library): tightening supply-chain assurance has a cost that must be justified against the value and risk it offsets.

**Anti-patterns.** Single-vendor lock-in with no costed exit (discovered only at renewal leverage time). Open-source consumption with no provenance or license hygiene until a CVE or audit forces it. "Strategic partnerships" that generate logos and press but no measurable leverage.

**Practice drills (30 to 60 days).** Run an SBOM and Scorecard sweep on your top ten production dependencies and triage the riskiest. Take your two largest vendors and write a one-page costed exit scenario for each.

**Try this next week.** List your top five technology vendors by spend and by criticality, and flag any that score high on both with no documented alternative.

Load-bearing sources: [[22]](#14-references), [[23]](#14-references), [[25]](#14-references), [[40]](#14-references), [[19]](#14-references).

#### Domain D: Organization, Governance and Influence

This domain covers how the CTO shapes the engineering organization, governs technology and risk, and earns influence across the board, peer C-suite, and the external technical world. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections, they cross-reference rather than duplicate: operating-model patterns and benchmarks live in Section 9, and sector and geographic regulatory detail lives in Section 10.

##### C-11 Engineering Organization Design and Operating Model

**1. Definition.** Designs the engineering organization and its operating model: team boundaries and interaction modes (Team Topologies), the product operating model, Conway's Law as a deliberate design lever, spans and layers, and how structure scales with stage. Operating-model patterns and maturity benchmarks live in Section 9; this competency owns the design judgment, not the catalog.

**2. Archetype weighting.** Weighted High for A-01 (owns the engineering organization) and A-03 (internally facing, owns engineering operations). Medium for A-02 and A-04 (per archetypes.md). At the seed end of scope the CTO designs a single team by hand; at scaleup, deliberate topology and operating-model choices become the primary lever on throughput.

**3. Proficiency levels.**
- **Practitioner:** Organizes a small team around clear ownership; recognizes Conway's Law after the fact [[18]](#14-references). Can name the four Team Topologies team types and three interaction modes [[16]](#14-references).
- **Advanced:** Designs stream-aligned teams with explicit ownership and bounded cognitive load; introduces an enabling or platform team when friction warrants [[16]](#14-references). Aligns team boundaries to desired architecture (inverse Conway maneuver) [[18]](#14-references).
- **Expert:** Runs a coherent product operating model where empowered teams own outcomes, not output [[17]](#14-references); tunes spans, layers, and interaction modes as the org scales; sequences reorganizations to architecture seams rather than the reverse.
- **World-Class:** Treats organization design as a continuous discipline tied to strategy and architecture; the operating model demonstrably compounds delivery and developer experience across hundreds of engineers without a proportional rise in coordination cost.

**4. Evidence signals.** A documented team-topology map with ownership and interaction modes; a written operating-model definition (decision rights, funding, planning cadence); reorganizations that track architecture seams; falling cross-team dependency counts; stable or improving developer experience through growth.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to the delivery and experience metrics, read as a counterbalanced set).** [M-07](#7-kpiokr-and-formulas-library) Developer Experience Index (leading), [M-20](#7-kpiokr-and-formulas-library) Platform Adoption Rate (leading), [M-25](#7-kpiokr-and-formulas-library) Time-to-Market (lagging), [M-22](#7-kpiokr-and-formulas-library) Regretted Engineering Attrition (lagging). DXI and platform adoption lead; time-to-market and regretted attrition confirm whether the design actually compounds.

**6. Anti-patterns.** Reorganizing on the org chart while ignoring architecture seams (Conway's Law fights back); overloading stream-aligned teams past their cognitive-load ceiling; standing up a platform team with no adoption mandate or service posture. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, map every team to a Team Topologies type and interaction mode, then identify the one boundary causing the most cross-team handoffs and redesign it. Re-measure dependency count and DXI on the affected teams.

**8. Try this next week.** Pick your highest-friction feature stream, draw its current team and service boundaries beside the architecture it touches, and mark every place a handoff crosses both. Those overlaps are your first redesign targets.

Load-bearing sources: [[16]](#14-references), [[18]](#14-references), [[17]](#14-references), [[41]](#14-references), [[42]](#14-references).

##### C-12 Engineering Talent, Culture and Leadership Bench

**1. Definition.** Builds and retains the engineering organization: hiring and leveling, an SFIA-informed view of critical skills, parallel staff-plus and management tracks, succession and leadership bench, retention, and developer experience used as a talent lever rather than only a delivery lever.

**2. Archetype weighting.** Weighted High for A-01 and A-03 (both own people and bench), Medium for A-02 and A-04 (per archetypes.md). At seed stage the CTO hires personally and the bench is shallow; at scaleup, leveling rigor, dual career tracks, and succession depth become the gating constraint on growth.

**3. Proficiency levels.**
- **Practitioner:** Hires competently against a role; uses a basic leveling rubric; relies on a single (usually management) advancement path.
- **Advanced:** Maps critical skills to demand using an SFIA-informed framework (147 skills, 7 responsibility levels in SFIA 9) [[37]](#14-references); runs distinct staff-plus and management tracks so senior individual contributors advance without managing [[50]](#14-references)[[51]](#14-references); treats developer experience as a retention driver [[6]](#14-references).
- **Expert:** Maintains a living skills-coverage and succession map; named successors exist for critical roles; calibrated leveling holds across teams; regretted attrition is low and understood by cause.
- **World-Class:** The organization is a recognized talent magnet and exporter; bench depth lets the CTO take strategic bets without single-person key-risk; culture and DevEx are durable competitive advantages, not slogans.

**4. Evidence signals.** A calibrated leveling matrix and published staff-plus track; an SFIA-mapped critical-skills inventory with coverage gaps named; a succession plan with ready-now and ready-later successors; declining regretted attrition; shortening onboarding time-to-first-commit.

**5. KPIs/OKRs (M-IDs only).** [M-22](#7-kpiokr-and-formulas-library) Regretted Engineering Attrition (lagging), [M-23](#7-kpiokr-and-formulas-library) Talent Density and Critical-Skills Coverage (lagging), [M-24](#7-kpiokr-and-formulas-library) Succession / Bench Coverage (leading), [M-21](#7-kpiokr-and-formulas-library) Developer Onboarding Time-to-First-Commit (leading), [M-07](#7-kpiokr-and-formulas-library) Developer Experience Index (leading). Bench coverage, onboarding speed, and DXI lead; attrition and skills coverage are the lagging confirmation.

**6. Anti-patterns.** A management-only ladder that pushes the best engineers into roles they neither want nor are suited for; hero dependence with no successor for critical-path people; treating attrition as a market problem rather than a leadership and DevEx problem. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build a one-page succession map for your five most critical roles, mark which have no ready successor, and start one concrete development action per gap. Pair this with a single DXI-driven friction fix.

**8. Try this next week.** List the three people whose sudden departure would most disrupt delivery. For each, write who would step in tomorrow. Empty answers are your bench plan's first entries.

Load-bearing sources: [[37]](#14-references), [[50]](#14-references), [[51]](#14-references), [[6]](#14-references), [[38]](#14-references).

##### C-13 Technology Governance, Risk and Responsible AI

**1. Definition.** Establishes architecture and technology governance, technical risk management, AI governance, and regulatory awareness across the SDLC. Per the merge ledger this folds in the regulatory and compliance thread; sector and geographic detail lives in Section 10. The CTO owns governance of product technology, security-by-design, and the engineering productization of AI, and partners with the CIO (corporate IT), CISO (broad security program), and CDO/CAIO (enterprise data and AI governance). At seed stage the CTO commonly absorbs all three.

**2. Archetype weighting.** Weighted High for A-02, A-03, and A-04 (governance, internal controls, and deep-tech risk respectively), Medium for A-01 (per archetypes.md). Regulatory exposure rises sharply for regulated-sector and EU-facing companies regardless of archetype.

**3. Proficiency levels.**
- **Practitioner:** Knows which regimes apply; runs lightweight architecture review; keeps an informal risk list.
- **Advanced:** Operates an architecture and technology governance forum with clear decision rights; adopts a recognized control backbone (NIST CSF 2.0, including the Govern function added in 2024 [[24]](#14-references)); applies the NIST AI RMF functions Govern, Map, Measure, Manage to AI systems [[27]](#14-references), with model cards and evals for generative AI per the GenAI Profile [[28]](#14-references).
- **Expert:** Runs a risk-tiered AI governance program (ISO/IEC 42001 management-system discipline [[29]](#14-references)); maps controls to applicable regulation (EU AI Act phased obligations from 2025 to 2027 [[30]](#14-references)) in partnership with the CISO and CAIO; governance accelerates rather than blocks delivery.
- **World-Class:** Governance is largely automated and continuous (policy-as-code, evidence on demand); the organization can demonstrate control coverage to a regulator or acquirer with little scramble; responsible-AI practice is a differentiator in enterprise sales.

**4. Evidence signals.** A governance charter with decision rights and escalation paths; an AI system inventory with risk tiers, model cards, and documented evals; a control-coverage map against applicable regimes; named CIO/CISO/CAIO partnership boundaries; remediation SLAs met for critical vulnerabilities.

**5. KPIs/OKRs (M-IDs only).** [M-28](#7-kpiokr-and-formulas-library) AI Governance Coverage (leading), [M-29](#7-kpiokr-and-formulas-library) Regulatory and Compliance Readiness (leading), [M-12](#7-kpiokr-and-formulas-library) Critical Vulnerability Remediation Time (leading), [M-13](#7-kpiokr-and-formulas-library) Software Supply-Chain Integrity (leading). All four are leading indicators: governance is judged by readiness ahead of an event, not by counting breaches after one.

**6. Anti-patterns.** Governance theater (forums and documents with no decision rights or teeth); bolt-on AI governance that ignores the model lifecycle and produces no evals or model cards; treating regulation as a one-time legal sign-off rather than an engineered, continuous control set. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build an AI system inventory, assign each a risk tier, and ensure every high-tier system has a model card and a documented evaluation. Confirm the CISO and CAIO partnership boundaries in writing.

**8. Try this next week.** List every AI or ML capability touching a customer or a regulated decision. For each, note whether a risk assessment and a model card exist. The blanks are your governance backlog, in priority order.

Load-bearing sources: [[27]](#14-references), [[28]](#14-references), [[29]](#14-references), [[24]](#14-references), [[30]](#14-references).

##### C-14 Stakeholder Influence and Executive Communication

**1. Definition.** Earns influence across the CEO, board, CPO, CFO, peer C-suite, and customers by translating technology into business value, negotiating roadmap and demand, and carrying the technical narrative. Per the merge ledger this folds in External Technology Influence and Developer Relations (weighted up for A-02) and the intellectual-property and differentiation narrative (weighted up for A-04).

**2. Archetype weighting.** Weighted Very High for A-02 (the externally and forward-facing archetype owns the technical narrative and ecosystem) and High for A-01 and A-04. The external-influence and DevRel modifier weights Very High for A-02; the IP and differentiation narrative weights Very High for A-04 (per archetypes.md). A-03 sits Medium, since the role is internally facing.

**3. Proficiency levels.**
- **Practitioner:** Reports status clearly to the CEO and CPO; explains technical constraints without jargon; presents to the board on request.
- **Advanced:** Negotiates roadmap and demand against capacity with a defensible say-do ratio; frames technology choices in business terms for the CFO and board; represents the company credibly to customers and at the occasional external venue.
- **Expert:** Sets the technical narrative the board and market hear; runs a deliberate external-influence and developer-relations posture (community, standards participation, field engagement) [[39]](#14-references); articulates the IP and differentiation story that underwrites valuation [[52]](#14-references).
- **World-Class:** Is a trusted technology voice to the board and the market; the company's technical brand attracts talent, partners, and customers; the differentiation and IP narrative is a recognized moat in fundraising, sales, and any diligence (board-governance expectations per [[45]](#14-references)).

**4. Evidence signals.** A board-ready technology narrative tied to business outcomes; a tracked roadmap say-do ratio; a rising executive technology confidence pulse; measurable external reach (talks, contributions, standards roles, customer references); a written differentiation and IP story usable in diligence.

**5. KPIs/OKRs (M-IDs only).** [M-30](#7-kpiokr-and-formulas-library) Executive Technology Confidence Index (leading), [M-31](#7-kpiokr-and-formulas-library) Roadmap Commitment Reliability (leading), [M-32](#7-kpiokr-and-formulas-library) External Technology Influence / DevRel Reach (lagging), [M-26](#7-kpiokr-and-formulas-library) Innovation Portfolio Yield (lagging and leading). Confidence and commitment reliability lead; external reach and portfolio yield confirm influence converted into outcomes.

**6. Anti-patterns.** Speaking to the board in engineering detail rather than business outcomes; over-committing the roadmap to keep peers happy, then eroding the say-do ratio; chasing external visibility (conference circuit, social reach) while internal delivery confidence falls. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, rewrite your next board technology update as three business outcomes with the technology underneath, not the reverse, and pre-test it with the CFO. Separately, track roadmap commitments made versus delivered for one planning cycle.

**8. Try this next week.** Take your last all-hands or board technology slide and cut every metric that does not map to a business outcome a non-engineer cares about. What remains is your narrative; the rest is appendix.

Load-bearing sources: [[45]](#14-references), [[39]](#14-references), [[52]](#14-references), [[17]](#14-references), [[47]](#14-references).

---

### 4) Crosswalk Tables

Each table maps the 14 competencies ([C-01](#c-01-technology-vision-strategy-and-bets)..[C-14](#c-14-stakeholder-influence-and-executive-communication)) to an external framework. Per the Crosswalk Integrity Protocol, mappings cite only publicly documented structure, paraphrase within fair use, reproduce no proprietary definitions or rubrics, and carry a confidence rating plus `[Public-documented]` or `[Inferred]`. Where structure is not publicly verifiable, the row says so and skips.

#### Table A: Competency -> Korn Ferry Leadership Architect public structure [43]

Korn Ferry Leadership Architect publicly describes 38 competencies organized into 12 clusters and 4 factors (Thought, Results, People, Self), plus career stallers and stoppers [[43]](#14-references). The 38 competency definitions and the cluster content are proprietary and gated, so mappings below align to the **public four-factor structure only** and reproduce no proprietary competency or cluster names. Alignment to a factor is reasoned, not stated in a public document, so rows are tagged [Inferred]; the factor structure itself is [Public-documented].

| Competency | Korn Ferry public factor alignment | Confidence | Tag |
|---|---|---|---|
| [C-01](#c-01-technology-vision-strategy-and-bets) Technology Vision, Strategy and Bets | Thought factor (strategic, conceptual judgment) | High | [Inferred] |
| [C-02](#c-02-rd-innovation-and-emerging-technology-management) R&D, Innovation and Emerging-Technology Management | Thought factor (creating and dealing with ambiguity) | High | [Inferred] |
| [C-03](#c-03-technology-economics-and-build-vs-buy) Technology Economics and Build-vs-Buy | Results factor (business and financial acumen) | Medium | [Inferred] |
| [C-04](#c-04-enterprise-and-software-architecture) Enterprise and Software Architecture | Thought factor (technical/functional depth, decision quality) | Medium | [Inferred] |
| [C-05](#c-05-product-engineering-leadership) Product Engineering Leadership | Results factor (execution and accountability) | High | [Inferred] |
| [C-06](#c-06-software-delivery-performance-and-engineering-excellence) Software Delivery Performance and Engineering Excellence | Results factor (process and execution) | High | [Inferred] |
| [C-07](#c-07-data-aiml-engineering-and-productization) Data, AI/ML Engineering and Productization | Thought plus Results factors (innovation applied to execution) | Medium | [Inferred] |
| [C-08](#c-08-platform-and-infrastructure-engineering) Platform and Infrastructure Engineering | Results factor (operational execution) | Medium | [Inferred] |
| [C-09](#c-09-technical-quality-reliability-and-security-by-design) Technical Quality, Reliability and Security-by-Design | Results plus Self factors (accountability and trust) | Medium | [Inferred] |
| [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem) Sourcing, Vendor, Open Source and Ecosystem | People plus Results factors (relationships and resourcefulness) | Medium | [Inferred] |
| [C-11](#c-11-engineering-organization-design-and-operating-model) Engineering Organization Design and Operating Model | People factor (organizational and team leadership) | High | [Inferred] |
| [C-12](#c-12-engineering-talent-culture-and-leadership-bench) Engineering Talent, Culture and Leadership Bench | People factor (developing talent and teams) | High | [Inferred] |
| [C-13](#c-13-technology-governance-risk-and-responsible-ai) Technology Governance, Risk and Responsible AI | Self plus Thought factors (courage, trust, managing complexity) | Medium | [Inferred] |
| [C-14](#c-14-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | People factor (influence and communication) | High | [Inferred] |

Most load-bearing sources: [[43]](#14-references).

#### Table B: Competency -> Spencer Stuart / Heidrick public CTO/technology-officer constructs [44][45][46]

Spencer Stuart's public CTO framing is explicit that there is **no one-size-fits-all** for engineering and technology leadership as functional lines blur [[44]](#14-references); its annual U.S. Technology Board Index treats technology and board composition at a governance level [[45]](#14-references); Heidrick & Struggles publicly frames a combined technology and AI officer practice [[46]](#14-references). Because these houses publish role framing rather than a codified competency model, mappings are construct-level and many are `[Inferred]`. The no-one-size-fits-all framing is the reason each row is read through the archetype model rather than against a fixed profile.

| Competency | Spencer Stuart / Heidrick public construct alignment | Confidence | Tag |
|---|---|---|---|
| [C-01](#c-01-technology-vision-strategy-and-bets) Technology Vision, Strategy and Bets | Technology-officer strategic mandate; role varies by archetype (no-one-size-fits-all) [[44]](#14-references) | High | [Public-documented] |
| [C-02](#c-02-rd-innovation-and-emerging-technology-management) R&D, Innovation and Emerging-Technology Management | AI/emerging-tech officer scope in the technology-and-AI practice [[46]](#14-references) | Medium | [Inferred] |
| [C-03](#c-03-technology-economics-and-build-vs-buy) Technology Economics and Build-vs-Buy | Business-aligned technology leadership; not separately codified publicly | Low | [Inferred] |
| [C-04](#c-04-enterprise-and-software-architecture) Enterprise and Software Architecture | Technical depth expectation within the technology-officer role [[44]](#14-references) | Medium | [Inferred] |
| [C-05](#c-05-product-engineering-leadership) Product Engineering Leadership | Product-and-engineering technology-officer profile (A-01 analog) [[44]](#14-references) | Medium | [Inferred] |
| [C-06](#c-06-software-delivery-performance-and-engineering-excellence) Software Delivery Performance and Engineering Excellence | Execution dimension of the engineering-leadership role [[44]](#14-references) | Low | [Inferred] |
| [C-07](#c-07-data-aiml-engineering-and-productization) Data, AI/ML Engineering and Productization | AI-officer dimension of the technology-and-AI practice [[46]](#14-references) | Medium | [Inferred] |
| [C-08](#c-08-platform-and-infrastructure-engineering) Platform and Infrastructure Engineering | Infrastructure/operations technology-officer profile (A-03 analog) [[44]](#14-references) | Medium | [Inferred] |
| [C-09](#c-09-technical-quality-reliability-and-security-by-design) Technical Quality, Reliability and Security-by-Design | Risk and resilience expectation; not separately codified publicly | Low | [Inferred] |
| [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem) Sourcing, Vendor, Open Source and Ecosystem | Ecosystem/partnership scope; not separately codified publicly | Low | [Inferred] |
| [C-11](#c-11-engineering-organization-design-and-operating-model) Engineering Organization Design and Operating Model | Organizational leadership expectation within the role [[44]](#14-references) | Medium | [Inferred] |
| [C-12](#c-12-engineering-talent-culture-and-leadership-bench) Engineering Talent, Culture and Leadership Bench | Talent and succession focus central to executive-search practice [[44]](#14-references)[[46]](#14-references) | Medium | [Inferred] |
| [C-13](#c-13-technology-governance-risk-and-responsible-ai) Technology Governance, Risk and Responsible AI | Board-level technology and AI oversight [[45]](#14-references)[[46]](#14-references) | High | [Public-documented] |
| [C-14](#c-14-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | Board and C-suite engagement; board-index governance framing [[45]](#14-references) | High | [Public-documented] |

Most load-bearing sources: [[44]](#14-references), [[45]](#14-references), [[46]](#14-references).

#### Table C: Competency -> Gartner [48] and public CTO archetype taxonomies [47][49]

Gartner publishes CTO and software-engineering-leadership research at a public level [[48]](#14-references); specific figures are not reproduced here and would need WebFetch verification before citing per the source-registry note. Archetype taxonomies are the McKinsey Challenger/Owner/Influencer/Enabler model tied to control and resource environment [[47]](#14-references) and the editorial Visionary/Product/Infrastructure-Operational/Big-Thinker groupings [[49]](#14-references). The McKinsey set [[47]](#14-references) is publicly documented; the editorial groupings [[49]](#14-references) are editorial and not authoritative, so any row that relies on [[49]](#14-references) is tagged `[Inferred]` per the source registry. Archetype anchors below use the framework's A-IDs.

| Competency | Gartner / archetype-taxonomy alignment | Confidence | Tag |
|---|---|---|---|
| [C-01](#c-01-technology-vision-strategy-and-bets) Technology Vision, Strategy and Bets | McKinsey Challenger/Influencer (external, strategy); Visionary grouping; anchors A-02 [[47]](#14-references)[[49]](#14-references) | Medium | [Inferred] |
| [C-02](#c-02-rd-innovation-and-emerging-technology-management) R&D, Innovation and Emerging-Technology Management | McKinsey Challenger (R&D scrutiny); Big-Thinker grouping; anchors A-04 [[47]](#14-references)[[49]](#14-references) | Medium | [Inferred] |
| [C-03](#c-03-technology-economics-and-build-vs-buy) Technology Economics and Build-vs-Buy | McKinsey Owner (centralized R&D, resource control) [[47]](#14-references) | Medium | [Inferred] |
| [C-04](#c-04-enterprise-and-software-architecture) Enterprise and Software Architecture | Owner/Enabler (centralized technical control vs enabling) [[47]](#14-references) | Medium | [Inferred] |
| [C-05](#c-05-product-engineering-leadership) Product Engineering Leadership | McKinsey Owner (single product, centralized R&D); Product grouping; anchors A-01 [[47]](#14-references)[[49]](#14-references) | Medium | [Inferred] |
| [C-06](#c-06-software-delivery-performance-and-engineering-excellence) Software Delivery Performance and Engineering Excellence | Enabler/Owner (delivery and execution environment) [[47]](#14-references) | Medium | [Inferred] |
| [C-07](#c-07-data-aiml-engineering-and-productization) Data, AI/ML Engineering and Productization | Gartner AI-in-engineering research themes; Challenger (emerging-tech) [[48]](#14-references)[[47]](#14-references) | Medium | [Inferred] |
| [C-08](#c-08-platform-and-infrastructure-engineering) Platform and Infrastructure Engineering | McKinsey Enabler (internal, enabling); Infrastructure-Operational grouping; anchors A-03 [[47]](#14-references)[[49]](#14-references) | Medium | [Inferred] |
| [C-09](#c-09-technical-quality-reliability-and-security-by-design) Technical Quality, Reliability and Security-by-Design | Enabler (operational reliability) [[47]](#14-references) | Medium | [Inferred] |
| [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem) Sourcing, Vendor, Open Source and Ecosystem | Influencer (external ecosystem) [[47]](#14-references) | Medium | [Inferred] |
| [C-11](#c-11-engineering-organization-design-and-operating-model) Engineering Organization Design and Operating Model | Owner/Enabler (organizational control vs enablement) [[47]](#14-references) | Medium | [Inferred] |
| [C-12](#c-12-engineering-talent-culture-and-leadership-bench) Engineering Talent, Culture and Leadership Bench | Gartner engineering-leadership talent research themes [[48]](#14-references) | Low | [Inferred] |
| [C-13](#c-13-technology-governance-risk-and-responsible-ai) Technology Governance, Risk and Responsible AI | Gartner AI-governance research themes; Challenger (scrutiny) [[48]](#14-references)[[47]](#14-references) | Medium | [Inferred] |
| [C-14](#c-14-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | McKinsey Influencer (external-facing, persuasion); Visionary grouping; anchors A-02 [[47]](#14-references)[[49]](#14-references) | Medium | [Inferred] |

Most load-bearing sources: [[47]](#14-references), [[49]](#14-references), [[48]](#14-references).

#### Table D: Competency -> standards and bodies of knowledge

Each competency maps to the most relevant publicly documented standard or body of knowledge: SFIA 9 [[37]](#14-references), SWEBOK v4 [[8]](#14-references), TOGAF 10 [[12]](#14-references), Team Topologies [[16]](#14-references), DORA (DevOps, Four Keys) [[2]](#14-references) and DX Core 4 [[6]](#14-references), CNCF Platform Engineering Maturity Model [[42]](#14-references), INCOSE / ISO-IEC-IEEE 15288 [[9]](#14-references)[[10]](#14-references), NIST SSDF [[19]](#14-references) and NIST AI RMF [[27]](#14-references). All are publicly documented structures.

| Competency | Standard / BoK alignment | Confidence | Tag |
|---|---|---|---|
| [C-01](#c-01-technology-vision-strategy-and-bets) Technology Vision, Strategy and Bets | TOGAF 10 ADM strategy/vision phases [[12]](#14-references); SFIA 9 strategy skills [[37]](#14-references) | High | [Public-documented] |
| [C-02](#c-02-rd-innovation-and-emerging-technology-management) R&D, Innovation and Emerging-Technology Management | INCOSE / ISO-IEC-IEEE 15288 life-cycle and readiness [[9]](#14-references)[[10]](#14-references); NIST AI RMF for emerging AI [[27]](#14-references) | High | [Public-documented] |
| [C-03](#c-03-technology-economics-and-build-vs-buy) Technology Economics and Build-vs-Buy | SFIA 9 financial/sourcing skills [[37]](#14-references); TOGAF 10 build-vs-buy in ADM [[12]](#14-references) | Medium | [Inferred] |
| [C-04](#c-04-enterprise-and-software-architecture) Enterprise and Software Architecture | TOGAF 10 ADM and modular structure [[12]](#14-references); SWEBOK v4 Software Architecture KA [[8]](#14-references) | High | [Public-documented] |
| [C-05](#c-05-product-engineering-leadership) Product Engineering Leadership | SWEBOK v4 (engineering KAs) [[8]](#14-references); DX Core 4 impact dimension [[6]](#14-references) | High | [Public-documented] |
| [C-06](#c-06-software-delivery-performance-and-engineering-excellence) Software Delivery Performance and Engineering Excellence | DORA five delivery metrics [[2]](#14-references); DX Core 4 speed/quality/effectiveness [[6]](#14-references) | High | [Public-documented] |
| [C-07](#c-07-data-aiml-engineering-and-productization) Data, AI/ML Engineering and Productization | NIST AI RMF four functions (Govern/Map/Measure/Manage) [[27]](#14-references); SWEBOK v4 operations KA [[8]](#14-references) | High | [Public-documented] |
| [C-08](#c-08-platform-and-infrastructure-engineering) Platform and Infrastructure Engineering | CNCF Platform Engineering Maturity Model (five aspects, four levels) [[42]](#14-references); Team Topologies platform team type [[16]](#14-references) | High | [Public-documented] |
| [C-09](#c-09-technical-quality-reliability-and-security-by-design) Technical Quality, Reliability and Security-by-Design | NIST SSDF (PO/PS/PW/RV practice groups) [[19]](#14-references); SWEBOK v4 Software Security KA [[8]](#14-references) | High | [Public-documented] |
| [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem) Sourcing, Vendor, Open Source and Ecosystem | SFIA 9 sourcing/supplier skills [[37]](#14-references); NIST SSDF supply-chain practices [[19]](#14-references) | Medium | [Public-documented] |
| [C-11](#c-11-engineering-organization-design-and-operating-model) Engineering Organization Design and Operating Model | Team Topologies (four team types, three interaction modes) [[16]](#14-references); SFIA 9 responsibility levels [[37]](#14-references) | High | [Public-documented] |
| [C-12](#c-12-engineering-talent-culture-and-leadership-bench) Engineering Talent, Culture and Leadership Bench | SFIA 9 (147 skills, 7 responsibility levels) [[37]](#14-references); DX Core 4 developer-experience leading signal [[6]](#14-references) | High | [Public-documented] |
| [C-13](#c-13-technology-governance-risk-and-responsible-ai) Technology Governance, Risk and Responsible AI | NIST AI RMF (Govern function) [[27]](#14-references); NIST SSDF governance practices [[19]](#14-references) | High | [Public-documented] |
| [C-14](#c-14-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | SFIA 9 behavioural factors and senior responsibility levels [[37]](#14-references) | Medium | [Inferred] |

Most load-bearing sources: [[37]](#14-references), [[2]](#14-references), [[6]](#14-references), [[12]](#14-references), [[16]](#14-references).

## Part 2 of 3 — Assessment and Metrics

*Sections 5–7*

### 5) Assessment Rubric and Self-Diagnostics

This section gives you a portable way to score any of the fourteen competencies, re-weight by archetype, visualize the result, and turn gaps into a plan. It is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see Section 1).

#### 5.1 The 0-4 proficiency scale (behavioral anchors)

Score each competency on a single 0-4 scale. The anchors below describe behavior, not credentials, and apply across all fourteen competencies. They map onto the Section 3 proficiency ladder so the two stay consistent: levels 2, 3, and 4 align to Advanced, Expert, and World-Class respectively.

- **0, Absent.** No evidence the competency is exercised. The work is delegated and unmonitored, avoided, or performed reactively with no deliberate method. The CTO cannot describe the current state in their own words and has no artifacts to point to.
- **1, Emerging (Practitioner).** Aware of the competency and acting on it case by case. Can name the relevant concepts and standards but applies them inconsistently and after the fact. Decisions are intuition-led, rarely documented, and not yet tied to outcomes. Roughly the Practitioner band in Section 3.
- **2, Established (Advanced).** A repeatable method is in place and used by default. The CTO produces the expected artifacts, references the right frameworks, and ties activity to leading indicators. Practice holds within their direct span but is not yet self-sustaining across the wider organization.
- **3, Strong (Expert).** The competency is systematized and measured. Leading and lagging metrics are tracked as a counterbalanced set, decision rights are clear, and the practice scales beyond the CTO's personal involvement. Outcomes are demonstrably improving and the CTO can explain trade-offs with evidence.
- **4, Exemplary (World-Class).** The competency is a durable organizational capability and, in several areas, a competitive advantage. It compounds without proportional cost, survives the CTO's absence, and can withstand external scrutiny (board, regulator, acquirer) with little scramble. The CTO sets practice others adopt.

Score against demonstrated behavior and artifacts, not aspiration. A half-step (for example 2.5) is acceptable when evidence is mixed; round down for board-facing summaries.

#### 5.2 Weighted scoring and archetype re-weighting

Raw scores are not equally important. Weight each competency by how much it matters for the specific role, then compute a weighted average. Convert the archetypes.md emphasis bands to numeric weights:

| Emphasis (archetypes.md) | Weight |
|---|---|
| Very High | 1.00 |
| High | 0.75 |
| Medium | 0.50 |
| Low | 0.25 |

Procedure: (1) pick the archetype blend for the role (default: blended A-01 / A-02 / A-03, A-04 as modifier); (2) read each competency's emphasis from the archetypes.md weighting profile, blending across the chosen archetypes (average their weights); (3) multiply each 0-4 score by its weight; (4) divide the sum of weighted scores by the sum of weights. The result is a weighted proficiency on the same 0-4 scale, comparable across candidates or across time. Re-running the same scores under a different archetype blend (for example A-03-heavy for a technology-supports-the-business enterprise, or A-04-heavy for deep tech) re-ranks the gaps without re-scoring. Always state the blend used; the weights, not the scores, encode the calibration.

#### 5.3 Heatmap template

Fill one row per competency. Weight comes from 5.2; Gap is Target minus Score.

| Competency | Score (0-4) | Weight | Weighted (Score x Weight) | Target | Gap |
|---|---|---|---|---|---|
| [C-01](#c-01-technology-vision-strategy-and-bets) Technology Vision, Strategy and Bets | | | | | |
| [C-02](#c-02-rd-innovation-and-emerging-technology-management) R&D, Innovation and Emerging-Technology Management | | | | | |
| [C-03](#c-03-technology-economics-and-build-vs-buy) Technology Economics and Build-vs-Buy | | | | | |
| [C-04](#c-04-enterprise-and-software-architecture) Enterprise and Software Architecture | | | | | |
| [C-05](#c-05-product-engineering-leadership) Product Engineering Leadership | | | | | |
| [C-06](#c-06-software-delivery-performance-and-engineering-excellence) Software Delivery Performance and Engineering Excellence | | | | | |
| [C-07](#c-07-data-aiml-engineering-and-productization) Data, AI/ML Engineering and Productization | | | | | |
| [C-08](#c-08-platform-and-infrastructure-engineering) Platform and Infrastructure Engineering | | | | | |
| [C-09](#c-09-technical-quality-reliability-and-security-by-design) Technical Quality, Reliability and Security-by-Design | | | | | |
| [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem) Sourcing, Vendor, Open Source and Ecosystem | | | | | |
| [C-11](#c-11-engineering-organization-design-and-operating-model) Engineering Organization Design and Operating Model | | | | | |
| [C-12](#c-12-engineering-talent-culture-and-leadership-bench) Engineering Talent, Culture and Leadership Bench | | | | | |
| [C-13](#c-13-technology-governance-risk-and-responsible-ai) Technology Governance, Risk and Responsible AI | | | | | |
| [C-14](#c-14-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | | | | | |
| **Weighted average** | | | | | |

Read the heatmap as a set, not a leaderboard. The priorities are the largest Gap times Weight cells, not the lowest raw scores.

#### 5.4 Gap-to-goal plan template

For each high-priority gap, complete one block:

| Field | Entry |
|---|---|
| Competency (C-ID) | |
| Current level (0-4) and evidence | |
| Target level (0-4) and why this role needs it (archetype weight) | |
| One level-up behavior to install | |
| 30-60 day practice drill (from Section 3) | |
| Leading metric to move (M-ID) | |
| Lagging metric to confirm (M-ID) | |
| Owner, partner (CIO/CISO/CDO where relevant), review date | |

Sequence by weighted gap, cap work in progress at two or three competencies at once, and re-score on a fixed cadence (quarterly is typical at scaleup).

#### 5.5 Artifacts to review (evidence checklist)

Scores are only as credible as the artifacts behind them. Request and inspect:

- **Technology strategy and multi-horizon roadmap** (technology radar, North-star architecture, bet ledger with kill criteria).
- **Architecture decision records (ADRs) and fitness-function reports** (architecture pass rates, technical-debt and modernization plans).
- **Delivery and reliability dashboards** (DORA (DevOps, Four Keys) metrics, DX Core 4, SLO and error-budget reports).
- **Technical-debt and modernization plans** (debt ratio trend, remediation roadmap, decommissioning schedule).
- **Platform adoption reports** (internal developer platform adoption, CNCF platform-maturity self-assessment).
- **Board and CEO/CPO decks** (technology narrative tied to business outcomes; roadmap say-do tracking).
- **Talent and skills plans** (leveling matrix, SFIA-informed skills coverage, succession and bench map).
- **Build-vs-buy and technology due-diligence memos** (economics, supply-chain and IP posture, vendor and open-source decisions).

Cross-check what the artifacts claim against the heatmap scores; unsupported scores drop a level.

Load-bearing sources: [[1]](#14-references), [[2]](#14-references), [[6]](#14-references), [[20]](#14-references), [[37]](#14-references).

### 6) Interview / Reflection Question Bank

*(competencies C-01 to C-07; C-08 to C-14 continue in the next file)*

Use these as an interview guide for hiring, a 360 prompt set, or a self-reflection log. Each competency carries five questions (behavioral, situational, and case prompts mixed), then what a great answer includes, red-flag answers, and the evidence portfolio to request. Listen for behavior and artifacts, not vocabulary.

##### C-01 Technology Vision, Strategy and Bets

1. Walk me through a multi-horizon technology strategy you authored. How did you decide where to place bets and where to kill them? (behavioral)
2. Your CEO wants to commit publicly to a major platform direction next quarter; you think the evidence is thin. How do you handle it? (situational)
3. Case: a competitor ships a feature on an architecture you deliberately did not pursue. Walk me through your reassessment. (case)
4. Tell me about a bet you killed. What was the kill criterion, and who disagreed? (behavioral)
5. How do you fold differentiation and IP into strategy rather than treating it as a legal afterthought? (situational)

**What a great answer includes.** A defensible method for multi-horizon allocation; explicit, pre-committed kill criteria rather than sunk-cost persistence; a North-star architecture the strategy serves; build-vs-buy-vs-partner reasoning grounded in economics; differentiation framed as a moat. Strong answers cite leading signals ([M-26](#7-kpiokr-and-formulas-library) Innovation Portfolio Yield, leading) and tie bets to value ([M-18](#7-kpiokr-and-formulas-library) Technology-Bet ROI, lagging; [M-15](#7-kpiokr-and-formulas-library) R&D Spend as percent of Revenue, lagging) and to [M-25](#7-kpiokr-and-formulas-library) Time-to-Market (lagging).

**Red-flag answers.** Strategy as a tool list or a vendor roadmap; no bet ever killed; "we follow the market"; conflating a roadmap with a strategy; differentiation reduced to "we move fast." Inability to name a single explicit kill criterion is the strongest red flag.

**Evidence portfolio to request.** Technology radar, North-star architecture diagram, a bet ledger with stated hypotheses and kill criteria, and one post-mortem on a killed bet.

*Archetype note.* A-02 answers lead with narrative, ecosystem, and external signal; A-04 answers lead with TRL progression and IP defensibility; A-01 answers lead with how the strategy translates into shippable product.

##### C-02 R&D, Innovation and Emerging-Technology Management

1. How do you run an innovation portfolio so experiments either graduate or die cleanly? (behavioral)
2. Describe your horizon-scanning process. How does a signal become a funded experiment? (situational)
3. Case: a promising prototype is at low technology readiness but sales is already selling it. What do you do? (case)
4. Tell me about an emerging technology you chose not to adopt, and how that aged. (behavioral)
5. How do you size and protect R&D investment when the business is under cost pressure? (situational)

**What a great answer includes.** A staged experimentation model with explicit graduation and exit gates; horizon scanning that feeds a managed pipeline rather than ad hoc enthusiasm; for deep tech, fluent use of Technology Readiness Levels and systems-engineering discipline; honest "no-go" decisions. Strong answers reference [M-26](#7-kpiokr-and-formulas-library) Innovation Portfolio Yield (leading and lagging) and [M-27](#7-kpiokr-and-formulas-library) AI/ML Model Lifecycle Velocity (leading), with [M-15](#7-kpiokr-and-formulas-library) and [M-18](#7-kpiokr-and-formulas-library) (both lagging) framing the investment case.

**Red-flag answers.** Innovation as a perpetual lab with no graduation path; chasing every trend; no method for retiring dead experiments; selling capability that is nowhere near production-ready without flagging the gap.

**Evidence portfolio to request.** An experiment or innovation pipeline with stage gates, a horizon-scanning artifact (radar or watchlist), TRL assessments where deep tech applies, and one example of a graduated experiment plus one retired cleanly.

*Archetype note.* A-04 weights this very high and should show TRL rigor and applied-science depth; A-02 should show ecosystem and trend synthesis; A-03 typically weights it lighter and should at least show disciplined evaluation of operational tech.

##### C-03 Technology Economics and Build-vs-Buy

1. Walk me through a build-vs-buy decision you owned end to end. (behavioral)
2. How do you manage cloud unit economics with the CFO and the FinOps partnership? (situational)
3. Case: cloud spend is up forty percent year on year while revenue grew ten percent. Diagnose and act. (case)
4. How do you decide what engineering cost to capitalize versus expense, and why does it matter? (behavioral)
5. How do you express the ROI of a technology bet to a CFO who distrusts engineering estimates? (situational)

**What a great answer includes.** Total-cost-of-ownership reasoning including opportunity cost and switching cost, not just sticker price; cloud cost normalized to a business unit ([M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost, lagging); fluency on software capitalization ([M-16](#7-kpiokr-and-formulas-library), lagging) and its capex/opex consequences; technical-debt cost framed as a financial liability ([M-17](#7-kpiokr-and-formulas-library), lagging); R&D intensity benchmarking ([M-15](#7-kpiokr-and-formulas-library), lagging) and bet payoff ([M-18](#7-kpiokr-and-formulas-library), lagging). The best answers speak the CFO's language without losing engineering truth.

**Red-flag answers.** Build-everything or buy-everything as a reflex; cloud cost discussed only in absolute dollars with no unit denominator; no view on capitalization; treating technical debt as an engineering inconvenience rather than a balance-sheet item.

**Evidence portfolio to request.** A build-vs-buy memo, a cloud unit-economics dashboard, the capitalization policy and how it is applied, and a technical-debt register with cost estimates.

*Archetype note.* A-01 and A-03 weight this high and should show operational cost discipline; A-02 should at least connect economics to strategic narrative; the CFO partnership intensity rises at scaleup.

##### C-04 Enterprise and Software Architecture

1. How do you keep architecture evolvable rather than letting it ossify? (behavioral)
2. Describe how you use fitness functions to govern architecture without slowing teams. (situational)
3. Case: a critical system is a monolith blocking delivery; the team wants a full rewrite. What is your move? (case)
4. Tell me about a time you let technical debt accumulate deliberately, and how you tracked the bill. (behavioral)
5. How do you decide what to standardize centrally versus leave to team autonomy? (situational)

**What a great answer includes.** Disambiguation of architecture senses (enterprise, solution, software) per house style; evolutionary architecture with automated fitness functions ([M-19](#7-kpiokr-and-formulas-library) Architecture Fitness-Function Pass Rate, leading); deliberate, tracked technical-debt management ([M-17](#7-kpiokr-and-formulas-library), lagging) tied to escaped-defect and rework signals ([M-10](#7-kpiokr-and-formulas-library), lagging) and reliability ([M-09](#7-kpiokr-and-formulas-library) SLO Attainment, leading and lagging); standards and interoperability framed as enablers. Strong answers reject reflexive rewrites in favor of incremental modernization with measurable gates.

**Red-flag answers.** Architecture as a static diagram or an ivory-tower review board; "rewrite it all" as the default; no fitness functions or any automated architectural guardrail; debt that is acknowledged but never quantified or scheduled.

**Evidence portfolio to request.** ADRs, a fitness-function report with pass rates, a technical-debt register with a modernization plan, and an architecture description consistent with a recognized notation (C4, arc42, or 42010).

*Archetype note.* A-01, A-03, and A-04 all weight this high; A-04 should show standards and safety-regime fluency where the domain demands it; A-03 should connect architecture to reliability and platform decisions.

##### C-05 Product Engineering Leadership

1. Describe your working partnership with the CPO. Where does your authority end and theirs begin? (behavioral)
2. How do you balance shipping speed against product quality and craft? (situational)
3. Case: time-to-market is slipping and the CPO blames engineering; engineers blame shifting requirements. Diagnose. (case)
4. Tell me about a launch that taught you the most about product engineering. (behavioral)
5. How do you keep engineers connected to the customer and the "why" of the product? (situational)

**What a great answer includes.** A genuine CPO partnership with clear, non-defensive decision rights; speed and quality treated as joint outcomes, not a trade war; time-to-market ([M-25](#7-kpiokr-and-formulas-library), lagging) and delivery throughput ([M-01](#7-kpiokr-and-formulas-library) Deployment Frequency, leading; [M-02](#7-kpiokr-and-formulas-library) Lead Time for Changes, leading) read alongside developer experience ([M-07](#7-kpiokr-and-formulas-library) DXI, leading) and the share of time spent on new value ([M-08](#7-kpiokr-and-formulas-library) Percent Time on New Capabilities, lagging). The best answers show empowered teams owning outcomes, not feature factories shipping output.

**Red-flag answers.** Engineering as an order-taking function downstream of product; "quality versus speed" framed as a zero-sum fight; no shared metrics with product; customers and the product "why" absent from how engineers spend their week.

**Evidence portfolio to request.** A product operating-model description, shared product-and-engineering OKRs, a time-to-market trend, and a recent launch retrospective.

*Archetype note.* A-01 weights this very highest and should anchor the whole answer in product ownership; A-02 and A-03 weight it medium and should at least show a credible CPO partnership rather than ownership.

##### C-06 Software Delivery Performance and Engineering Excellence

1. How do you measure delivery performance without inviting gaming? (behavioral)
2. Walk me through how you improved a struggling delivery pipeline. (situational)
3. Case: deployment frequency is high but change failure rate is climbing, and AI-assisted coding was just rolled out. Diagnose. (case)
4. Tell me about a quality or reliability regression you caught early because of how you instrument delivery. (behavioral)
5. How do you read developer-productivity metrics for a leadership audience without misleading them? (situational)

**What a great answer includes.** DORA (DevOps, Four Keys) and DX Core 4 used as a counterbalanced set with explicit Goodhart caution: [M-01](#7-kpiokr-and-formulas-library) Deployment Frequency (leading) and [M-02](#7-kpiokr-and-formulas-library) Lead Time for Changes (leading) read against [M-03](#7-kpiokr-and-formulas-library) Change Failure Rate (lagging) and [M-04](#7-kpiokr-and-formulas-library) Failed-Deployment Recovery Time (lagging), with [M-06](#7-kpiokr-and-formulas-library) Diffs per Engineer (leading) never read alone. Awareness of the 2025 DORA finding that AI amplifies throughput while correlating with more instability and rework is a strong positive signal.

**Red-flag answers.** A single "productivity number" (lines, diffs, or velocity points) used as a verdict; speed celebrated while failure rate and recovery time are ignored; metrics weaponized against individuals; no recognition that AI assistance can raise throughput and instability together.

**Evidence portfolio to request.** A DORA and DX Core 4 dashboard, a CI/CD and test-strategy overview, an example of a metric-driven improvement, and evidence the metrics are read as a set.

*Archetype note.* A-01 and A-03 weight this very high and high respectively and should own it directly; A-02 weights it low and should at minimum avoid metric naivety in front of the board.

##### C-07 Data, AI/ML Engineering and Productization

1. How do you take a model from prototype to a reliable, monitored production capability? (behavioral)
2. Describe your data platform and MLOps approach and how it serves product teams. (situational)
3. Case: a generative-AI feature performs well in demos but hallucinates in production. Walk me through your response. (case)
4. Tell me about an AI product bet, including how you bounded model risk. (behavioral)
5. Where does your ownership stop and the CDO/CAIO partnership begin? (situational)

**What a great answer includes.** A real model lifecycle with evaluations, monitoring, and rollback ([M-27](#7-kpiokr-and-formulas-library) AI/ML Model Lifecycle Velocity, leading); a data platform that reduces friction for product teams; AI product strategy tied to value and unit cost ([M-25](#7-kpiokr-and-formulas-library) Time-to-Market, lagging; [M-14](#7-kpiokr-and-formulas-library) Cloud Unit Cost, lagging); model risk handled with evals and documented coverage ([M-28](#7-kpiokr-and-formulas-library) AI Governance Coverage, leading, with governance itself living in [C-13](#c-13-technology-governance-risk-and-responsible-ai)). The best answers draw a clean boundary with the CDO/CAIO: the CTO owns engineering productization, the partner owns enterprise data and AI governance, and at seed stage the CTO absorbs both.

**Red-flag answers.** AI as demo-ware with no evaluation harness, monitoring, or rollback; no data-platform foundation under the models; model risk hand-waved; no clear CDO/CAIO boundary; chasing generative or agentic features with no view of unit cost or reliability.

**Evidence portfolio to request.** An MLOps pipeline description, model cards and evaluation reports, a data-platform architecture, and an AI product roadmap with risk tiers and the CDO/CAIO partnership boundary in writing.

*Archetype note.* A-01, A-02, and A-04 weight this high; A-04 should show research and model depth; A-02 should connect AI to strategy and narrative; all should keep governance referenced to [C-13](#c-13-technology-governance-risk-and-responsible-ai) rather than re-derived here.

##### C-08 Platform and Infrastructure Engineering

1. (Behavioral) Walk me through a time you stood up or overhauled an internal developer platform. What did adoption look like 90 days in, and how did you measure it?
2. (Situational) Three teams each run their own bespoke deployment pipeline. You want a paved road without grinding delivery to a halt. What is your sequence?
3. (Case) We are single-cloud today and the board is asking about resilience and lock-in. Sketch how you would decide whether multi-cloud or hybrid is worth the cost.
4. (Behavioral) Describe a reliability or capacity failure you owned. What did the infrastructure-as-code and SRE posture look like before versus after?
5. (Situational) Cloud spend is rising faster than revenue. Where do you look first, and what do you change without hurting reliability?

**What a great answer includes.** Treats the platform as a product with internal customers, an explicit service posture, and an adoption mandate rather than a mandate to migrate (Team Topologies platform team, X-as-a-Service [[16]](#14-references)). References CNCF platform maturity aspects and levels [[42]](#14-references), infrastructure as code, and SRE primitives (SLOs, error budgets, toil [[20]](#14-references)). Connects to [M-20](#7-kpiokr-and-formulas-library) platform adoption rate (leading) and [M-21](#7-kpiokr-and-formulas-library) onboarding time-to-first-commit (leading) as evidence the road is paved, and [M-09](#7-kpiokr-and-formulas-library) SLO attainment (leading and lagging) plus [M-14](#7-kpiokr-and-formulas-library) cloud unit cost (lagging) as the reliability and economics counterweights. On cost, names FinOps as a partnership and normalizes spend to a business unit, not absolute dollars [[21]](#14-references).

**Red-flag answers.** Platform as a top-down rewrite with no adoption measure; multi-cloud chosen for resume value rather than a named risk; cost cut by throttling reliability; "platform" used as a bare term across cloud substrate, internal developer platform, and platform business model without distinguishing them (style.md jargon discipline).

**Evidence portfolio to request.** Platform maturity self-assessment, adoption curve by eligible team, IaC coverage, SLO dashboards with error-budget burn, and a cloud unit-economics trend.

*Archetype note.* This is the home competency for A-03 (Very High); A-01 cares about it as a delivery multiplier (Medium); A-02 weights it lightly and should be able to delegate convincingly.

##### C-09 Technical Quality, Reliability and Security-by-Design

1. (Behavioral) Tell me about a major production incident on your watch. What did the blameless postmortem change, structurally, not just the one fix?
2. (Situational) Security wants a hard gate in the pipeline; product wants to ship Friday. How do you resolve it without theater on either side?
3. (Case) You inherit a codebase with no SLOs, sporadic testing, and an unknown dependency tree. What are your first three reliability and security moves?
4. (Behavioral) Describe how you embedded security into the SDLC rather than bolting it on. What did developers actually do differently?
5. (Situational) A critical vulnerability lands in a widely used dependency. Walk me through the first 24 hours.

**What a great answer includes.** Reliability framed as engineered, not heroic: SLOs and error budgets governing release pace [[20]](#14-references), [M-09](#7-kpiokr-and-formulas-library) SLO attainment and [M-04](#7-kpiokr-and-formulas-library) failed-deployment recovery time as the operational pair, [M-11](#7-kpiokr-and-formulas-library) incident frequency and [M-10](#7-kpiokr-and-formulas-library) escaped-defect and rework rate as quality lag. Security-by-design owned in the product and SDLC (NIST SSDF practice groups [[19]](#14-references), SLSA build provenance [[22]](#14-references), OpenSSF Scorecard [[23]](#14-references)) with the broad security program named as a CISO partnership. Tracks [M-12](#7-kpiokr-and-formulas-library) critical-vulnerability remediation time (leading) and [M-13](#7-kpiokr-and-formulas-library) supply-chain integrity (leading: SBOM coverage, SLSA level, Scorecard). A strong vulnerability answer assumes an SBOM already exists [[25]](#14-references) so blast radius is known in minutes, not days.

**Red-flag answers.** MTTR worship with no error-budget discipline; security gates that the team routes around; postmortems that name a person, not a system; claiming to own the whole security program rather than security-by-design plus a CISO partnership (calibration boundary).

**Evidence portfolio to request.** SLO and error-budget reports, incident and postmortem records with structural actions closed, secure-pipeline configuration, SBOM and Scorecard outputs, and a remediation-SLA attainment trend.

*Archetype note.* Very High for A-03, High for A-01 and A-04; A-02 weights it Low and should partner rather than perform here.

##### C-10 Sourcing, Vendor, Open Source and Ecosystem

1. (Behavioral) Describe your most consequential build-versus-buy-versus-partner decision. What did you get right, and what would you redo?
2. (Situational) Engineering wants to adopt a fast-moving open-source project at the core of the product. How do you decide, and how do you de-risk it?
3. (Case) Run me through technology due diligence on a target you would acquire: what would make you walk away?
4. (Behavioral) Tell me about a vendor relationship you renegotiated or exited. What leverage did you build beforehand?
5. (Situational) Legal flags license risk in your dependency tree the week before a fundraise. What do you do?

**What a great answer includes.** Sourcing as portfolio economics, not procurement: [M-18](#7-kpiokr-and-formulas-library) technology-bet ROI and [M-14](#7-kpiokr-and-formulas-library) cloud unit cost (both lagging) framing the decision, [M-13](#7-kpiokr-and-formulas-library) supply-chain integrity (leading) governing what enters the estate. Open-source strategy with an OSPO posture, contribution as well as consumption, and supply-chain integrity via SBOM, SLSA, and Scorecard [[22]](#14-references)[[23]](#14-references)[[25]](#14-references). Due diligence that probes architecture debt, key-person risk, license exposure, and security posture, not just feature lists. License risk handled as a continuous engineered control, not a fire drill.

**Red-flag answers.** Buy decisions justified only by upfront price with no exit cost or lock-in analysis; open source treated as free with no provenance or maintenance plan; vendor lock-in entered with no leverage or exit; license risk discovered, not monitored.

**Evidence portfolio to request.** A build-versus-buy decision log with stated assumptions and outcomes, an OSPO policy and contribution record, SBOM and license-scan coverage, vendor scorecards, and a due-diligence template with go and no-go criteria.

*Archetype note.* High for A-02 (ecosystem) and A-03 (vendor and operations); Medium for A-01 and A-04. Deep-tech A-04 leans on the IP and partner-ecosystem angle.

##### C-11 Engineering Organization Design and Operating Model

1. (Behavioral) Describe a reorganization you led. Did you start from the org chart or the architecture, and what happened?
2. (Situational) Cross-team dependencies are throttling delivery. How do you redraw boundaries without a disruptive big-bang reorg?
3. (Case) We are going from 30 to 120 engineers in a year. Design the operating model you would grow into.
4. (Behavioral) Tell me about a stream-aligned team you overloaded. How did you detect the cognitive-load ceiling and recover?
5. (Situational) Two senior leaders both claim ownership of a critical platform. How do you resolve decision rights?

**What a great answer includes.** Conway's Law used deliberately as a design lever (inverse Conway maneuver) [[18]](#14-references), boundaries set by Team Topologies team types and interaction modes with explicit cognitive-load limits [[16]](#14-references), and a product operating model where teams own outcomes [[17]](#14-references). Reorgs sequenced to architecture seams. Metrics: [M-07](#7-kpiokr-and-formulas-library) DXI and [M-20](#7-kpiokr-and-formulas-library) platform adoption (leading), [M-25](#7-kpiokr-and-formulas-library) time-to-market and [M-22](#7-kpiokr-and-formulas-library) regretted attrition (lagging) as the counterbalanced confirmation that the design compounds. Operating-model patterns cross-reference Section 9 rather than being recited.

**Red-flag answers.** Reorg on the chart while ignoring architecture seams; standing up a platform team with no service posture; overloading stream-aligned teams; ownership disputes resolved by politics rather than written decision rights.

**Evidence portfolio to request.** A team-topology map with ownership and interaction modes, a written operating-model definition (decision rights, funding, planning cadence), dependency-count trends, and DXI by team through a growth period.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04.

##### C-12 Engineering Talent, Culture and Leadership Bench

1. (Behavioral) Tell me about your strongest engineer who did not want to manage. How did you grow and retain them?
2. (Situational) Regretted attrition just spiked in one group. Diagnose it: where do you look first?
3. (Case) Map the critical skills you would need 12 months out and how you would close the largest gap.
4. (Behavioral) Describe building a leadership bench. Who did you develop, and how deep was your succession when you left?
5. (Situational) You must cut hiring 30 percent but protect growth. What do you protect, and what do you cut?

**What a great answer includes.** Parallel staff-plus and management tracks so senior individual contributors advance without managing [[50]](#14-references)[[51]](#14-references), calibrated leveling, and an SFIA-informed critical-skills map [[37]](#14-references). Developer experience treated as a retention lever, not only a delivery lever [[6]](#14-references). Metrics: [M-24](#7-kpiokr-and-formulas-library) succession and bench coverage, [M-21](#7-kpiokr-and-formulas-library) onboarding time-to-first-commit, and [M-07](#7-kpiokr-and-formulas-library) DXI (leading); [M-22](#7-kpiokr-and-formulas-library) regretted attrition and [M-23](#7-kpiokr-and-formulas-library) talent density and critical-skills coverage (lagging). Attrition diagnosed as a leadership and DevEx problem, with named causes, not blamed on the market.

**Red-flag answers.** A management-only ladder; hero dependence with no successor; attrition explained away by "the market"; hiring cuts that gut the bench or the platform that protects everyone else's velocity.

**Evidence portfolio to request.** A calibrated leveling matrix and published staff-plus track, an SFIA-mapped skills inventory with named gaps, a succession map with ready-now and ready-later successors, and attrition-by-cause and onboarding-time trends.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04. At seed stage the CTO hires personally and the bench is thin.

##### C-13 Technology Governance, Risk and Responsible AI

1. (Behavioral) Describe a governance forum you built that engineers respected rather than routed around. What gave it teeth?
2. (Situational) Sales wants to ship an AI feature that makes high-stakes decisions about customers. What must be true first?
3. (Case) An enterprise buyer demands evidence of responsible-AI and supply-chain controls. What can you show today, and what is missing?
4. (Behavioral) Tell me about a technical risk you escalated to the board. How did you frame it?
5. (Situational) New regulation lands with phased deadlines. How do you turn it into an engineered control set, not a legal sign-off?

**What a great answer includes.** A control backbone (NIST CSF 2.0 with the Govern function [[24]](#14-references)) and the NIST AI RMF functions applied to AI systems with model cards and evals for generative AI [[27]](#14-references)[[28]](#14-references), ideally with ISO/IEC 42001 management-system discipline [[29]](#14-references) and a control map against applicable regimes (EU AI Act phased obligations [[30]](#14-references)). Metrics: [M-28](#7-kpiokr-and-formulas-library) AI governance coverage, [M-29](#7-kpiokr-and-formulas-library) regulatory and compliance readiness, [M-12](#7-kpiokr-and-formulas-library) vulnerability remediation time, and [M-13](#7-kpiokr-and-formulas-library) supply-chain integrity, all leading. Governance that accelerates delivery, with CIO, CISO, and CAIO partnership boundaries named in writing.

**Red-flag answers.** Governance theater with forums but no decision rights; bolt-on AI governance with no evals or model cards; regulation treated as one-time legal sign-off; claiming sole ownership of enterprise AI and security governance rather than the partnership model.

**Evidence portfolio to request.** A governance charter with decision rights and escalation, an AI system inventory with risk tiers, model cards, and evals, a control-coverage map against applicable regimes, and remediation-SLA attainment.

*Archetype note.* High for A-02, A-03, and A-04; Medium for A-01. Exposure rises for regulated-sector and EU-facing companies regardless of archetype.

##### C-14 Stakeholder Influence and Executive Communication

1. (Behavioral) Tell me about a time you changed the board's mind on a technology bet. What evidence moved them?
2. (Situational) The CFO sees engineering as a cost center. How do you reframe the conversation in one meeting?
3. (Case) Translate your current platform reliability work into a board narrative the CEO can carry to investors.
4. (Behavioral) Describe a roadmap commitment you had to renegotiate. How did you protect your say-do ratio?
5. (Situational) A flagship launch will slip a quarter. How and when do you tell the board?

**What a great answer includes.** Technology framed as business outcomes for the CEO, board, CPO, and CFO, with a defensible roadmap say-do ratio. Metrics: [M-30](#7-kpiokr-and-formulas-library) executive technology confidence index and [M-31](#7-kpiokr-and-formulas-library) roadmap commitment reliability (leading), [M-32](#7-kpiokr-and-formulas-library) external technology influence and DevRel reach and [M-26](#7-kpiokr-and-formulas-library) innovation portfolio yield (lagging and leading) as confirmation influence converts to outcomes [[45]](#14-references). For A-02, a deliberate external-influence and developer-relations posture (community, standards, field engagement) [[39]](#14-references); for A-04, an IP and differentiation narrative usable in diligence [[52]](#14-references).

**Red-flag answers.** Board updates in engineering detail rather than business outcomes; over-committing the roadmap to please peers, then eroding say-do; chasing external visibility while internal delivery confidence falls; surfacing a slip late rather than early.

**Evidence portfolio to request.** A board-ready technology narrative tied to outcomes, a tracked say-do ratio, an executive technology confidence pulse trend, external-reach evidence (talks, contributions, standards roles, references), and a written differentiation and IP story.

*Archetype note.* Very High for A-02 (owns the narrative and ecosystem), High for A-01 and A-04, Medium for A-03. External-influence modifier weights Very High for A-02; the IP narrative weights Very High for A-04.

---

### 7) KPI/OKR and Formulas Library

This section is the single source of truth for every metric ID (M-ID) referenced anywhere in this report. Section 3 references metrics by M-ID only and never redefines them. Each M-ID below carries a stable identifier, name, definition, formula, unit, operational data source, a leading-versus-lagging tag, and a typical range with citation where one exists. The leading/lagging tags are carried verbatim from the locked kpi-registry; some metrics legitimately serve as both (for example [M-09](#7-kpiokr-and-formulas-library) and [M-26](#7-kpiokr-and-formulas-library)).

A note on the "Typical range" column. The master source registry documents the structure of recognized frameworks (DORA, SPACE, DevEx, DX Core 4, SRE, FinOps, NIST, and others); it does not contain numeric benchmark thresholds. The widely quoted DORA Elite/High/Medium/Low performance tiers (for example "lead time under one hour") were dropped in the 2025 DORA edition, which reframed around AI-assisted software development and seven team archetypes ([[1]](#14-references)). For that reason most ranges below are tagged [UNVERIFIED - confirm before use]: state your own current, locally relevant target at cite-time rather than importing a remembered industry number. The exceptions are the few metrics backed by the DX Core 4 2024 benchmark release ([M-03](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library)), which carry verified 2024 figures ([[7]](#14-references)). Definitions and formulas, by contrast, trace cleanly to the framework sources.

#### Goodhart's Law caution (read before using any single metric)

When a measure becomes a target, it ceases to be a good measure. This applies most sharply to the developer-productivity and delivery metrics (M-01 through M-08). A single number such as deploys per week, diffs per engineer, or change failure rate invites gaming: engineers optimize the metric rather than the outcome the metric was meant to approximate. The discipline is to read these as a counterbalanced set, never as isolated targets. Pair throughput ([M-01](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library)) with quality ([M-03](#7-kpiokr-and-formulas-library), [M-10](#7-kpiokr-and-formulas-library)) and experience ([M-07](#7-kpiokr-and-formulas-library)); pair speed ([M-02](#7-kpiokr-and-formulas-library), [M-25](#7-kpiokr-and-formulas-library)) with stability ([M-04](#7-kpiokr-and-formulas-library), [M-09](#7-kpiokr-and-formulas-library)). The DX Core 4 model is explicitly constructed this way, unifying DORA, SPACE, and DevEx so that speed, quality, effectiveness, and impact are read together ([[6]](#14-references)[[4]](#14-references)). Treat any single-number developer-productivity claim, especially one used for individual performance management, as a misuse.

#### Delivery (DORA (DevOps, Four Keys) plus DX Core 4 throughput)

These are DORA (DevOps, Four Keys) delivery metrics and DX Core 4 throughput proxies. Read as a counterbalanced set per the Goodhart caution above.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-01](#7-kpiokr-and-formulas-library) | Deployment Frequency | How often the org successfully releases to production ([[2]](#14-references)). | Count of successful production deployments / time window | deploys / time | CI/CD pipeline plus deployment/release tooling | L | [UNVERIFIED - confirm before use]; 2025 DORA dropped the Elite/High tiers ([[1]](#14-references)) |
| [M-02](#7-kpiokr-and-formulas-library) | Lead Time for Changes | Time from code committed to that change running in production ([[2]](#14-references)). | Median or P50 of (production-release timestamp - commit timestamp) across changes in window | hours / days | VCS commit data joined to CI/CD deploy events | L | [UNVERIFIED - confirm before use] ([[1]](#14-references)) |
| [M-03](#7-kpiokr-and-formulas-library) | Change Failure Rate | Share of deployments that cause a production failure requiring remediation (hotfix, rollback, patch) ([[2]](#14-references)[[6]](#14-references)). | Failed deployments / total deployments x 100 | % | CI/CD deploy log joined to incident/rollback tracker | Lag | Mean 2.8% to 4.6% across demographic groups, 2024 ([[7]](#14-references)); 2025 DORA dropped the Elite/High tiers ([[1]](#14-references)) |
| [M-04](#7-kpiokr-and-formulas-library) | Failed-Deployment Recovery Time | Time to restore service after a failed deployment (formerly MTTR) ([[2]](#14-references)). | Median of (service-restored timestamp - failure-detected timestamp) across failed deployments | hours | Incident tracker plus deploy log | Lag | [UNVERIFIED - confirm before use] ([[1]](#14-references)) |
| [M-05](#7-kpiokr-and-formulas-library) | Reliability / Operational Performance | Degree to which the service meets its reliability targets; the DORA fifth metric ([[2]](#14-references)). | Composite of SLO attainment (see [M-09](#7-kpiokr-and-formulas-library)) and availability against target | % / composite | SLO/monitoring platform | Lag | [UNVERIFIED - confirm before use] |
| [M-06](#7-kpiokr-and-formulas-library) | Diffs (PRs) per Engineer | Throughput proxy: merged changes per engineer per period; DX Core 4 speed dimension ([[6]](#14-references)). | Merged pull requests in window / active engineers / weeks | diffs / eng / wk | VCS / code-review platform plus HRIS headcount | L | Top quartile 4.3 (small/medium tech) and 3.3 (large non-tech) per eng per week, 2024; use P75 as target ([[7]](#14-references)) |
| [M-25](#7-kpiokr-and-formulas-library) | Time-to-Market | Idea-to-production cycle time for a meaningful capability ([[6]](#14-references)). | Production-launch date - idea/commit-to-build date, for a defined capability | days / weeks | Product/portfolio tracker joined to release tooling | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[2]](#14-references), [[6]](#14-references), [[1]](#14-references), [[4]](#14-references).

#### Reliability and Quality

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-07](#7-kpiokr-and-formulas-library) | Developer Experience Index (DXI) | 14-item survey score of friction and experience; DX Core 4 effectiveness, SPACE satisfaction, DevEx ([[6]](#14-references)[[4]](#14-references)[[5]](#14-references)). | Normalized aggregate of 14 survey items rescaled to 0-100 | index 0-100 | Developer survey instrument (DXI) | L | [UNVERIFIED - confirm before use] |
| [M-08](#7-kpiokr-and-formulas-library) | Percent Time on New Capabilities | Share of engineering time on new value versus maintenance; DX Core 4 impact ([[6]](#14-references)). | Hours (or capacity) on new-capability work / total engineering hours x 100 | % | Work-tracking / time-allocation system | Lag | No single benchmark; DX Core 4 2024 reports company-type spreads of roughly 2.5 hours per developer per week ([[7]](#14-references)) |
| [M-09](#7-kpiokr-and-formulas-library) | SLO Attainment / Error-Budget Burn | Attainment of service-level objectives and the rate at which the error budget is consumed ([[20]](#14-references)). | Attainment = good events / valid events x 100. Error budget = (1 - SLO target). Burn rate = observed error rate / (1 - SLO target) | % / burn rate | SLO/observability platform (SLI time series) | L & Lag | [UNVERIFIED - confirm before use] |
| [M-10](#7-kpiokr-and-formulas-library) | Escaped Defect and Rework Rate | Defects found after release; share of effort that is rework ([[3]](#14-references)). | Escaped defects / KLOC (or per release); rework = rework hours / total hours x 100 | defects/KLOC; % | Defect/issue tracker plus VCS churn analysis | Lag | [UNVERIFIED - confirm before use] |
| [M-11](#7-kpiokr-and-formulas-library) | Incident Frequency / MTBF | Rate of production incidents; mean time between failures ([[20]](#14-references)). | Incident count / period; MTBF = total operating time / number of failures | count/period; hrs | Incident-management / on-call platform | Lag | [UNVERIFIED - confirm before use] |
| [M-19](#7-kpiokr-and-formulas-library) | Architecture Fitness-Function Pass Rate | Share of automated architecture fitness functions passing ([[14]](#14-references)). | Passing fitness functions / total fitness functions x 100 | % | CI pipeline fitness-function test results | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[20]](#14-references), [[6]](#14-references), [[3]](#14-references), [[14]](#14-references), [[5]](#14-references).

#### Security and Supply Chain

CTO ownership here is security-by-design in the product and SDLC, partnering with the CISO on the broader program. EU DORA (Digital Operational Resilience Act) regulatory readiness is tracked separately under [M-29](#7-kpiokr-and-formulas-library) in Governance.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-12](#7-kpiokr-and-formulas-library) | Critical Vulnerability Remediation Time | Time to remediate critical/high vulnerabilities in the product and SDLC ([[19]](#14-references)). | Median of (remediation/patch timestamp - vulnerability-disclosure timestamp) for critical/high findings | hours / days | Vulnerability scanner / SCA plus ticketing | L | [UNVERIFIED - confirm before use] |
| [M-13](#7-kpiokr-and-formulas-library) | Software Supply-Chain Integrity | Composite of SBOM coverage, SLSA build level, and OpenSSF Scorecard ([[22]](#14-references)[[23]](#14-references)[[25]](#14-references)). | Composite: SBOM coverage = artifacts with SBOM / total artifacts x 100; SLSA build level (L1-L3); Scorecard score 0-10 | % / level / 0-10 | Build/CI provenance, SBOM tooling, Scorecard | L | [UNVERIFIED - confirm before use]; Scorecard checks scored 0-10 ([[23]](#14-references)) |

Load-bearing sources: [[19]](#14-references), [[22]](#14-references), [[23]](#14-references), [[25]](#14-references).

#### Economics

CTO owns technology economics in partnership with the CFO and the FinOps practice ([[21]](#14-references)). Cross-reference Section 9 for benchmark detail.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-14](#7-kpiokr-and-formulas-library) | Cloud Unit Cost / Cost-per-Transaction | Cloud cost normalized to a business unit such as a transaction, customer, or request ([[21]](#14-references)). | Total attributed cloud cost in window / count of business units (transactions, customers, requests) | $ / unit | Cloud billing/cost-management API plus business-volume metric | Lag | [UNVERIFIED - confirm before use] |
| [M-15](#7-kpiokr-and-formulas-library) | R&D Spend as % of Revenue | Engineering/R&D spend over revenue ([[40]](#14-references)). | Total R&D (engineering) spend in period / total revenue in period x 100 | % | Finance/ERP (cost ledger) joined to revenue | Lag | [UNVERIFIED - confirm before use] ([[40]](#14-references)) |
| [M-16](#7-kpiokr-and-formulas-library) | Software Capitalization Ratio | Share of engineering cost capitalized versus expensed (capex/opex split). | Capitalized software development cost / total software development cost x 100 | % | Finance/ERP capitalization ledger plus timesheet allocation | Lag | [UNVERIFIED - confirm before use] [confirm authority at cite-time] |
| [M-17](#7-kpiokr-and-formulas-library) | Technical-Debt Ratio | Remediation cost over development cost, or debt as a share of the estate ([[14]](#14-references)). | Estimated remediation cost / estimated development (rebuild) cost x 100 | % / ratio | Static-analysis / code-quality platform estimates | Lag | [UNVERIFIED - confirm before use] |
| [M-18](#7-kpiokr-and-formulas-library) | Technology-Bet ROI / Engineering Cost-to-Value | Value delivered per unit of engineering investment; bet payoff ([[41]](#14-references)). | Value attributed to the bet (revenue, cost saved, risk reduced) / engineering investment in the bet | ratio / $ | Finance plus product-analytics value attribution | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[21]](#14-references), [[40]](#14-references), [[14]](#14-references), [[41]](#14-references).

#### Platform and Talent

"Platform" here means an internal developer platform (platform engineering sense), not a platform business model or a cloud platform.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-20](#7-kpiokr-and-formulas-library) | Platform Adoption Rate | Share of eligible teams or services using the internal developer platform ([[42]](#14-references)). | Eligible teams/services using the platform / total eligible teams/services x 100 | % | Platform telemetry / service catalog | L | [UNVERIFIED - confirm before use] |
| [M-21](#7-kpiokr-and-formulas-library) | Developer Onboarding Time-to-First-Commit | Time for a new engineer to ship their first production change ([[6]](#14-references)). | Median of (first merged-to-production commit date - start date) across new hires | days | HRIS start dates joined to VCS/deploy events | L | [UNVERIFIED - confirm before use] |
| [M-22](#7-kpiokr-and-formulas-library) | Regretted Engineering Attrition | Annualized voluntary loss of engineers the org wanted to keep ([[38]](#14-references)). | Regretted voluntary leavers in period / average headcount, annualized x 100 | % / yr | HRIS plus manager-flagged regret coding | Lag | [UNVERIFIED - confirm before use] |
| [M-23](#7-kpiokr-and-formulas-library) | Talent Density and Critical-Skills Coverage | Coverage of critical skills versus demand, SFIA-informed ([[37]](#14-references)). | Critical-skill positions adequately covered / critical-skill positions required x 100 | % / index | Skills inventory mapped to SFIA 9 (147 skills, 7 levels) ([[37]](#14-references)) | Lag | [UNVERIFIED - confirm before use] |
| [M-24](#7-kpiokr-and-formulas-library) | Succession / Bench Coverage | Share of critical roles with a ready successor ([[37]](#14-references)). | Critical roles with a ready-now/ready-later successor / total critical roles x 100 | % | Succession plan / talent-review records | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[42]](#14-references), [[6]](#14-references), [[38]](#14-references), [[37]](#14-references).

#### Strategy, Innovation and AI

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-26](#7-kpiokr-and-formulas-library) | Innovation Portfolio Yield | Revenue from new bets; horizon mix; TRL progression for deep tech ([[11]](#14-references)[[47]](#14-references)). | New-bet revenue / total revenue x 100; plus horizon-mix split and count of TRL-stage advances | % / mix | Product-analytics, finance, portfolio/TRL tracker | Lag & L | [UNVERIFIED - confirm before use]; TRL is a 1-9 scale ([[11]](#14-references)) |
| [M-27](#7-kpiokr-and-formulas-library) | AI/ML Model Lifecycle Velocity | Model evaluation pass rate; deploy-to-production rate for ML/AI ([[27]](#14-references)). | Models passing eval gate / models evaluated x 100; deploy rate = models promoted to prod / models trained x 100 | % / rate | MLOps/model registry plus evaluation harness | L | [UNVERIFIED - confirm before use] |
| [M-28](#7-kpiokr-and-formulas-library) | AI Governance Coverage | Share of AI systems with documented risk assessment, model cards, and evals ([[28]](#14-references)[[29]](#14-references)). | AI systems with risk assessment + model card + evals / total AI systems x 100 | % | AI system inventory / governance register | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[27]](#14-references), [[28]](#14-references), [[29]](#14-references), [[11]](#14-references), [[47]](#14-references).

#### Governance and Influence

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| [M-29](#7-kpiokr-and-formulas-library) | Regulatory and Compliance Readiness | Control coverage against applicable regimes including EU AI Act, EU DORA (Digital Operational Resilience Act), the EU Cyber Resilience Act, and sector regimes ([[30]](#14-references)[[31]](#14-references)[[32]](#14-references)). | Controls implemented and evidenced / controls required by applicable regimes x 100 | % | GRC / control-management platform | L | [UNVERIFIED - confirm before use] |
| [M-30](#7-kpiokr-and-formulas-library) | Executive Technology Confidence Index | Structured board/CEO/CPO/CFO pulse on technology trust and delivery confidence ([[45]](#14-references)). | Normalized aggregate of structured pulse-survey responses rescaled to 0-100 | index 0-100 | Executive/board pulse-survey instrument | L | [UNVERIFIED - confirm before use] |
| [M-31](#7-kpiokr-and-formulas-library) | Roadmap Commitment Reliability | Say-do ratio: committed roadmap outcomes delivered on time ([[17]](#14-references)). | Committed outcomes delivered on time / committed outcomes x 100 | % | Roadmap/portfolio tracker | L | [UNVERIFIED - confirm before use] |
| [M-32](#7-kpiokr-and-formulas-library) | External Technology Influence / DevRel Reach | Technical brand reach: community contribution, standards participation, field and customer engagement ([[39]](#14-references)). | Composite of contribution counts, standards-body roles, talks, and reference engagements | composite | DevRel analytics, contribution and event records | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [[30]](#14-references), [[31]](#14-references), [[32]](#14-references), [[45]](#14-references), [[17]](#14-references), [[39]](#14-references).

#### Worked Examples

All inputs below are stated assumptions, not benchmark claims. All outputs are illustrative computations to show method and units, not target values.

##### Example 1: M-02 Lead Time for Changes

Assume a two-week window with five changes reaching production. The elapsed time from commit to production for each: 3.0, 5.5, 9.0, 14.0, and 40.0 hours. Lead time is reported as the median (P50) to resist skew from the one long tail.

Sorted: 3.0, 5.5, 9.0, 14.0, 40.0 hours. The median is the middle value: 9.0 hours.

Result: median lead time for changes = 9.0 hours (illustrative). Note that the arithmetic mean would be (3.0 + 5.5 + 9.0 + 14.0 + 40.0) / 5 = 14.3 hours, inflated by the 40-hour outlier. This is why the median is the preferred reporting statistic.

##### Example 2: M-03 Change Failure Rate

Assume 50 production deployments in a month. Of these, 4 required remediation (a rollback, hotfix, or patch) to recover from a production failure.

Change failure rate = failed deployments / total deployments x 100 = 4 / 50 x 100 = 8.0%.

Result: change failure rate = 8.0% (illustrative). Read alongside [M-01](#7-kpiokr-and-formulas-library) deployment frequency: a low failure rate achieved by deploying rarely is not an improvement, which is why this metric must travel with throughput per the Goodhart caution.

##### Example 3: M-09 SLO Error-Budget Burn

Assume an availability SLO of 99.9% over a 30-day window. The error budget is the allowed unavailability: 1 - 0.999 = 0.001, or 0.1% of the window.

Total minutes in 30 days = 30 x 24 x 60 = 43,200 minutes. Error budget in minutes = 0.001 x 43,200 = 43.2 minutes of allowed downtime for the month.

Now assume that 8 days (a little over one quarter) into the window, the service has already accumulated 30 minutes of downtime. Budget consumed = 30 / 43.2 = 69.4% of the monthly budget used in roughly 27% of the window.

Burn rate (normalized) = (fraction of budget consumed) / (fraction of window elapsed) = 0.694 / 0.267 = 2.6x. A sustained burn rate above 1.0x means the budget will be exhausted before the window closes; at 2.6x it will exhaust at roughly day 11.5 of 30.

Result: 69.4% of the error budget consumed, burn rate 2.6x (illustrative). Action: a burn rate well above 1.0x triggers a freeze on risky changes and a shift of effort to reliability, per error-budget policy ([[20]](#14-references)).

##### Example 4: M-04 Failed-Deployment Recovery Time

Assume 3 failed deployments in a quarter, with recovery durations (failure detected to service restored) of 0.5, 2.0, and 6.0 hours.

Reported as the median: sorted values 0.5, 2.0, 6.0 hours; median = 2.0 hours.

Result: failed-deployment recovery time (median) = 2.0 hours (illustrative). Read with [M-03](#7-kpiokr-and-formulas-library): a higher change failure rate is more tolerable when recovery is fast and automated, so these two lagging metrics are interpreted together.

##### Example 5: M-14 Cloud Unit Cost / Cost-per-Transaction

Assume a monthly cloud bill, attributed to one service, of $48,000. That service processed 12,000,000 billable transactions in the month.

Cost per transaction = total attributed cloud cost / transactions = $48,000 / 12,000,000 = $0.004 per transaction (0.4 cents).

Result: cloud unit cost = $0.004 per transaction (illustrative). The value of this metric is the trend: if transaction volume grows 25% next month to 15,000,000 while the bill rises only to $52,000, unit cost falls to $52,000 / 15,000,000 = $0.00347, evidence of improving cloud efficiency at scale ([[21]](#14-references)). Absolute spend rising while unit cost falls is a healthy pattern that a raw bill alone would hide.

##### Example 6: M-17 Technical-Debt Ratio

Assume a static-analysis platform estimates the cost to remediate all outstanding maintainability issues in a codebase at 90 engineer-days, and estimates the cost to develop (rebuild) the affected codebase at 1,500 engineer-days.

Technical-debt ratio = remediation cost / development cost x 100 = 90 / 1,500 x 100 = 6.0%.

Result: technical-debt ratio = 6.0% (illustrative). Interpreted as a trend rather than an absolute: a ratio that climbs release over release signals that debt is accruing faster than it is being paid down, which is the leading-versus-lagging insight that pairs [M-17](#7-kpiokr-and-formulas-library) with [M-19](#7-kpiokr-and-formulas-library) architecture fitness-function pass rate.

##### Bonus check: M-15 R&D Spend as % of Revenue

Assume annual R&D (fully loaded engineering) spend of $9.0M and annual revenue of $30.0M.

R&D as % of revenue = R&D spend / revenue x 100 = 9.0 / 30.0 x 100 = 30.0%.

Result: R&D intensity = 30.0% of revenue (illustrative). This figure is meaningful only against a peer cohort at comparable stage and model; do not import a remembered cross-industry benchmark. State the locally relevant comparator at cite-time ([[40]](#14-references)).

## Part 3 of 3 — Plans, Toolkits and References

*Sections 8–14*

### 8) 90/180-Day Capability Plan

This plan is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see style.md §1). It assumes the three in-scope profiles: seed/early-stage product, growth-stage scaleup product (the primary anchor), and technology-supports-the-business enterprise. Do not anchor it to a large/public technology-is-the-product profile. Where you absorb CIO, CISO, or CDO/CAIO scope (common at seed), the first 30 days must also surface those obligations.

#### First 30 days: quick wins (listen, baseline, stabilize)

Spend the first weeks listening and instrumenting before changing anything structural. Concrete quick wins:

- Establish a delivery and reliability baseline using DORA (DevOps, Four Keys) [[2]](#14-references): deployment frequency ([M-01](#7-kpiokr-and-formulas-library)), lead time for changes ([M-02](#7-kpiokr-and-formulas-library)), change failure rate ([M-03](#7-kpiokr-and-formulas-library)), failed-deployment recovery time ([M-04](#7-kpiokr-and-formulas-library)), and SLO attainment ([M-09](#7-kpiokr-and-formulas-library)). Read these as a counterbalanced set, never single numbers (Goodhart caution).
- Run a developer-experience pulse to seed the Developer Experience Index ([M-07](#7-kpiokr-and-formulas-library)) and surface top friction.
- Take an executive technology confidence reading ([M-30](#7-kpiokr-and-formulas-library)) from the CEO, CPO, and CFO so you know where trust currently sits.
- Fix one or two visible reliability or pipeline pain points to build credibility.
- Inventory regulatory exposure ([M-29](#7-kpiokr-and-formulas-library)) and AI systems ([M-28](#7-kpiokr-and-formulas-library)). At seed stage, confirm in writing who owns security and data while you absorb that scope.

Stakeholder map to build in week one: CEO (mandate, business bets), CPO (roadmap and demand, the [C-05](#c-05-product-engineering-leadership) partnership), CFO (R&D budget, capitalization, unit economics), board (technology narrative and risk), plus the CIO, CISO, and CDO/CAIO partnerships where they exist (per style.md §7). Name each boundary explicitly.

#### 60 days: foundational enablers

- Stand up the operating rhythm: weekly delivery and reliability review, a fortnightly architecture and technology governance forum with real decision rights (not theater), and a monthly portfolio and bet review.
- Set the reporting cadence: monthly CEO/CPO delivery-and-risk readout, quarterly board technology narrative framed as business outcomes with the technology underneath ([M-30](#7-kpiokr-and-formulas-library), [M-31](#7-kpiokr-and-formulas-library)), not engineering detail.
- Publish a draft North-star architecture and a build-vs-buy-vs-partner posture ([C-01](#c-01-technology-vision-strategy-and-bets)); name the one or two technology bets you will fund and the one you will kill.
- Define team boundaries and interaction modes using Team Topologies [[16]](#14-references) and align them to architecture seams (inverse Conway maneuver) [[18]](#14-references). Detailed patterns live in Section 9.
- Begin talent actions: a calibrated leveling rubric, an SFIA-informed critical-skills gap view ([M-23](#7-kpiokr-and-formulas-library)) [[37]](#14-references), and a one-page succession map for the most critical roles ([M-24](#7-kpiokr-and-formulas-library)).

#### 90 and 180 days: systemic changes (numbered action plan)

1. **Lock the technology strategy and bet portfolio.** Ratify the North-star architecture and a horizon-balanced bet portfolio with explicit kill criteria; tie each bet to a value hypothesis ([M-18](#7-kpiokr-and-formulas-library)) and report portfolio yield ([M-26](#7-kpiokr-and-formulas-library)).
2. **Calibrate the operating model.** Move from plan-build-run toward a product operating model where it fits [[17]](#14-references); confirm centralized, embedded, or platform-and-enabling-team patterns per Section 9; set spans and layers.
3. **Institutionalize delivery and reliability discipline.** Make the DORA (DevOps, Four Keys) set and SLO/error-budget practice [[20]](#14-references) the standing language of the org (M-01 through M-04, [M-09](#7-kpiokr-and-formulas-library)); set targets, not vanity numbers.
4. **Mature platform and security-by-design.** Sequence an internal developer platform against measured friction ([M-20](#7-kpiokr-and-formulas-library)) using the CNCF maturity aspects [[42]](#14-references); embed secure-SDLC practice (SSDF [[19]](#14-references), SLSA [[22]](#14-references), OpenSSF [[23]](#14-references)) and supply-chain integrity ([M-13](#7-kpiokr-and-formulas-library)) in partnership with the CISO.
5. **Operationalize governance.** Adopt a control backbone (NIST CSF 2.0, Govern function [[24]](#14-references)) and the NIST AI RMF functions [[27]](#14-references) with risk-tiered AI governance ([M-28](#7-kpiokr-and-formulas-library), [M-29](#7-kpiokr-and-formulas-library)); make governance accelerate delivery, not block it.
6. **Build the bench.** Stand up dual staff-plus and management tracks, close the top critical-skills gaps, and reduce key-person risk ([M-22](#7-kpiokr-and-formulas-library), [M-24](#7-kpiokr-and-formulas-library)).
7. **Set the board and CEO/CPO narrative as a habit.** Make the say-do ratio ([M-31](#7-kpiokr-and-formulas-library)) and confidence index ([M-30](#7-kpiokr-and-formulas-library)) recurring board metrics so technology trust compounds.

#### How the plan shifts by archetype and stage

- **A-01 (Product/Engineering):** weight items 3, 5 (delivery, talent) earliest; the engineering org and shipping cadence are the mandate.
- **A-02 (Visionary/Strategy):** weight items 1 and 7 (strategy, narrative) first; pair with a strong VP Engineering who owns execution items 2 to 6.
- **A-03 (Infrastructure/Operations):** weight items 3 and 4 (reliability, platform) earliest.
- **A-04 (Deep-Tech modifier):** add Technology Readiness Level tracking [[11]](#14-references) and systems-engineering rigor to item 1; portfolio yield reads as TRL progression ([M-26](#7-kpiokr-and-formulas-library)).
- **Seed:** compress to items 1, 3, and a thin version of 5; bias to shipping and differentiation; you absorb CIO/CISO/CDO scope, so governance is lightweight but explicit.
- **Scaleup (anchor):** run the full numbered plan; items 2, 4, and 6 are the gating constraints on scaling.
- **Tech-supports-the-business enterprise:** lead with items 1, 2, and 5 in close CIO partnership; enabling architecture and governance outweigh product-engineering ownership.

Load-bearing sources: [[16]](#14-references), [[17]](#14-references), [[18]](#14-references), [[2]](#14-references), [[42]](#14-references).

### 9) Operating Model Patterns and Benchmarks

This section is the catalog that Section 3 competency [C-11](#c-11-engineering-organization-design-and-operating-model) references rather than duplicates. It is calibrated to the in-scope profiles (seed, scaleup, tech-supports-the-business), not to large/public tech-is-product organizations.

#### Structural patterns and trade-offs

Three recurring structures, framed through Team Topologies [[16]](#14-references):

- **Centralized engineering.** One pool, functional leads, central prioritization. Cheap to coordinate at small scale and easy to govern; becomes a throughput bottleneck as the org grows because every decision routes through the center. Best at seed and in a small tech-supports-the-business function.
- **Embedded / stream-aligned.** Cross-functional teams aligned to a value stream, owning outcomes end to end [[16]](#14-references)[[17]](#14-references). Maximizes flow and ownership; risks duplicated effort and drift without strong platform support. The default for scaleup product organizations.
- **Platform-and-enabling-team.** Stream-aligned teams sit on an internal developer platform (platform team, X-as-a-Service) with enabling teams that coach rather than do the work [[16]](#14-references). Reduces the cognitive load on stream teams and standardizes the paved road; only justified once platform demand and team count warrant it (CNCF maturity aspects: Investment, Adoption, Interfaces, Operations, Measurement [[42]](#14-references)).

The deeper shift is from **plan-build-run** (projects funded, handed off, then operated by a separate group) to a **product operating model** where empowered, durable teams own outcomes and run what they build [[17]](#14-references). **Conway's Law** [[18]](#14-references) is the binding constraint throughout: the system architecture will mirror your team communication structure, so design team boundaries to the architecture you want, not the one you have (the inverse Conway maneuver). Use **platform engineering / internal developer platform** teams to remove undifferentiated heavy lifting, and **enabling teams** to raise capability without becoming a permanent dependency.

#### RACI snippet (illustrative core technology decisions)

| Decision | CTO | VP Eng | CPO | CISO | CFO |
|---|---|---|---|---|---|
| North-star architecture and tech bets | A/R | C | C | C | I |
| Roadmap and delivery commitments | C | R | A | I | I |
| Security-by-design in the SDLC | A/R | R | I | C | I |
| Broad security program | C | I | I | A/R | I |
| R&D budget and capitalization | A | C | C | I | R |

(A = Accountable, R = Responsible, C = Consulted, I = Informed. CISO, CIO, and CDO/CAIO are peer partnerships per style.md §7; at seed the CTO absorbs the CISO/CIO/CDO columns.)

#### Spans, layers, and ratios

Keep layers few (commonly three to four between the CTO and an individual engineer at scaleup) and managerial spans wide enough to force delegation but narrow enough to coach. The following are typical industry reference ranges; none is verified against a cited source in this build, so each is tagged for confirmation:

- Manager span of control: roughly 5 to 8 engineers per engineering manager [UNVERIFIED - confirm before use].
- Engineer-to-manager ratio across the org: roughly 6:1 to 10:1 [UNVERIFIED - confirm before use].
- Platform-and-enabling headcount as a share of engineering: often cited around 10 to 20 percent at scaleup, rising with platform maturity [UNVERIFIED - confirm before use]; read alongside platform adoption ([M-20](#7-kpiokr-and-formulas-library)) [[42]](#14-references).

#### Budget and team benchmarks

These economic benchmarks must each cite a verified figure or be tagged. The cited domains are canonical, but none carries a session-verified specific number, so the ranges below are tagged for confirmation:

- R&D / engineering spend as percent of revenue ([M-15](#7-kpiokr-and-formulas-library)): varies widely by stage and sector; commonly far higher at seed (can exceed revenue) and compressing as the company scales [UNVERIFIED - confirm before use] [[40]](#14-references).
- Software capitalization ratio ([M-16](#7-kpiokr-and-formulas-library)): the capex/opex split depends on accounting policy and stage [UNVERIFIED - confirm before use].
- Build-vs-buy mix: bias to buy/partner for undifferentiated capability and build only the differentiating core ([C-01](#c-01-technology-vision-strategy-and-bets), [C-10](#c-10-sourcing-vendor-open-source-and-ecosystem)); no single ratio is universal [UNVERIFIED - confirm before use].
- Cloud unit cost ([M-14](#7-kpiokr-and-formulas-library)): manage as a FinOps partnership using the framework domains (Understand, Optimize, Quantify, Continuous improvement) [[21]](#14-references); benchmark per-unit, not absolute spend.

#### Sourcing mix

Blend FTE (the differentiating core and anything needing institutional memory), contractors (elastic or specialist capacity), managed services (commodity operations), open source (leverage with an OSPO and supply-chain controls, [M-13](#7-kpiokr-and-formulas-library) [[22]](#14-references)[[23]](#14-references)), and automation/AI-assisted development (an amplifier of throughput that also correlates with more instability and rework, so pair it with the quality metrics [[1]](#14-references)). Keep the differentiating core in-house; outsource the undifferentiated.

By stage: seed runs lean FTE plus heavy open source and buy; scaleup builds the platform and OSPO and tightens the FTE/contractor balance; the tech-supports-the-business enterprise leans on managed services and packaged software in close CIO partnership.

Load-bearing sources: [[16]](#14-references), [[17]](#14-references), [[18]](#14-references), [[42]](#14-references), [[21]](#14-references).

### 10) Sector and Geography Modifiers

The base calibration (blended A-01 / A-02 / A-03, A-04 modifier) tightens or loosens by sector and geography. This section supplies the detail that competency [C-13](#c-13-technology-governance-risk-and-responsible-ai) references. Sector raises the governance, safety, and evidence bar; geography sets which regulatory clocks are running. The CTO owns security-by-design and the engineering productization of compliance controls; the broad program and legal interpretation are CISO, CIO, and CDO/CAIO partnerships (style.md §7).

#### Sector modifiers (what tightens or loosens)

- **Software / SaaS:** the loosest baseline. Emphasis on delivery performance, multi-tenant reliability, and accessibility; few sector-specific safety regimes. The A-01 weighting dominates.
- **Fintech / financial services:** tightens sharply on operational resilience. EU DORA (Digital Operational Resilience Act) applies from 17 January 2025 with no grace period and covers ICT risk management, incident reporting, resilience testing, and third-party/ICT-provider oversight [[31]](#14-references). Plan for evidence on demand, not point-in-time audits.
- **Healthtech / medtech:** medical-device software follows IEC 62304 lifecycle requirements [[34]](#14-references); the bar is design controls, traceability, and verification rigor that a SaaS team rarely carries. Weights up A-04 and governance ([C-13](#c-13-technology-governance-risk-and-responsible-ai)).
- **Deep tech / hardware / semiconductors / aerospace-defense:** track Technology Readiness Levels (TRL 1 to 9) for maturity gating [[11]](#14-references) and apply systems-engineering discipline; export controls (US EAR / ITAR) constrain who can access technology and where it can ship [[36]](#14-references). This is the A-04 heartland; portfolio yield reads as TRL progression ([M-26](#7-kpiokr-and-formulas-library)).
- **Automotive / industrial / IoT:** functional safety under ISO 26262 and automotive cybersecurity under ISO/SAE 21434 [[34]](#14-references) impose safety cases and cybersecurity management across the lifecycle. Tightens [C-09](#c-09-technical-quality-reliability-and-security-by-design) (quality, reliability, security-by-design) substantially.
- **Consumer / marketplace:** lighter safety regime but heavier on privacy, accessibility, trust-and-safety, and platform-scale reliability; data-protection exposure (GDPR [[33]](#14-references)) is the main tightening force.
- **Public sector:** accessibility is mandatory (WCAG, Section 508/ADA [[35]](#14-references)), procurement and data-residency rules are strict, and audit expectations are high. Loosens on speed, tightens on evidence and accessibility.

#### Regulatory modifiers (the clocks to watch as of 2025)

- **EU AI Act (Regulation (EU) 2024/1689):** in force since 1 August 2024; prohibited practices and AI-literacy duties from 2 February 2025, general-purpose AI rules from 2 August 2025, high-risk (Annex III) and transparency obligations originally from 2 August 2026 under the base Regulation. The Digital Omnibus (European Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026) would defer the Annex III high-risk date to 2 December 2027 [Volatile - verified June 2026, reverify before use], but as of the access date it is not yet adopted or published in the Official Journal, so confirm the final text before relying on the deferred date [[30]](#14-references) [[53]](#14-references). Track via AI governance coverage ([M-28](#7-kpiokr-and-formulas-library)) and regulatory readiness ([M-29](#7-kpiokr-and-formulas-library)).
- **GDPR (Regulation (EU) 2016/679):** the cross-sector privacy baseline for any EU personal data; drives data-protection-by-design and minimization in the SDLC [[33]](#14-references).
- **EU DORA (Digital Operational Resilience Act):** financial-sector operational resilience, applicable from 17 January 2025 [[31]](#14-references) (see fintech above).
- **EU Cyber Resilience Act (Regulation (EU) 2024/2847):** for products with digital elements; vulnerability and incident reporting obligations from 11 September 2026 and main obligations from 11 December 2027, so security-by-design and SBOM ([M-13](#7-kpiokr-and-formulas-library)) become product-market-access requirements, not optional hygiene [[32]](#14-references).
- **Accessibility:** WCAG conformance, the EU Accessibility Act, and US Section 508/ADA make accessibility a shippable requirement, heaviest in public sector and consumer [[35]](#14-references).
- **Data residency / sovereignty:** where data may be stored and processed shapes architecture (region selection, data-plane isolation); a first-class constraint for fintech, healthtech, and public sector.

#### Geography highlights

- **EU:** the densest regime (AI Act, GDPR, DORA, CRA, EAA stacked together). Sequence readiness to the earliest binding clock for your sector.
- **UK:** post-Brexit divergence; UK GDPR plus a more principles-based, sector-regulator-led AI approach rather than a single horizontal AI act as of 2025 [UNVERIFIED - confirm before use]. Treat UK and EU as separate compliance targets.
- **US:** sectoral and state-level patchwork (no single federal privacy law as of 2025 [UNVERIFIED - confirm before use]); export controls bind deep tech [[36]](#14-references); accessibility via Section 508/ADA [[35]](#14-references).
- **APAC:** heterogeneous; several jurisdictions enforce data-residency and localization rules that directly shape cloud-region architecture [UNVERIFIED - confirm before use]. Confirm the specific jurisdiction's regime before committing an architecture.

Net effect on the plan (Section 8): regulated sectors and EU exposure pull governance items 4 and 5 earlier and raise the readiness bar ([M-29](#7-kpiokr-and-formulas-library)); a pure-SaaS, single-region company can run the lighter sequence.

Load-bearing sources: [[31]](#14-references), [[30]](#14-references), [[34]](#14-references), [[36]](#14-references), [[32]](#14-references).

---

### 11) Board and Executive Engagement Toolkit

This toolkit equips a blended A-01 / A-02 / A-03 CTO to govern technology at the board level, calibrated to seed and scaleup product companies and to technology-supports-the-business enterprises (style.md §1). Where the CTO partners rather than owns (CIO for corporate IT, CISO for the broad security program, CDO/CAIO for enterprise data and AI governance), the templates name the partner. Metrics are referenced by M-ID only; definitions live in Section 7.

#### Quarterly board / technology-committee deck outline
Eight slides, business-outcome first: (1) headline technology narrative tied to company strategy; (2) delivery and reliability health (the engineering-health pack below); (3) roadmap commitment reliability, [M-31](#7-kpiokr-and-formulas-library), with variance explained; (4) technical-debt and modernization runway with the investment ask; (5) AI strategy and responsible-AI posture; (6) talent and capacity; (7) top technology risks and regulatory readiness, [M-29](#7-kpiokr-and-formulas-library); (8) the one decision or bet you need the board to weigh in on. Open with outcomes, keep solution-architecture detail in an appendix, and end every section with a "so what" for a non-engineer.

#### Engineering-health pack (with anti-Goodhart guidance)
Frame throughput and quality for the board as a counterbalanced set, never a single number. Throughput: deployment frequency, [M-01](#7-kpiokr-and-formulas-library), and lead time for changes, [M-02](#7-kpiokr-and-formulas-library) (both leading), plus time-to-market, [M-25](#7-kpiokr-and-formulas-library). Quality and stability: change failure rate, [M-03](#7-kpiokr-and-formulas-library), failed-deployment recovery time, [M-04](#7-kpiokr-and-formulas-library), and SLO attainment, [M-09](#7-kpiokr-and-formulas-library). Effectiveness and impact: Developer Experience Index, [M-07](#7-kpiokr-and-formulas-library), and percent time on new capabilities, [M-08](#7-kpiokr-and-formulas-library). Use the DORA (DevOps, Four Keys) framing per the 2025 edition: AI raises throughput but can raise instability, so always pair a speed metric with a stability metric.

Anti-Goodhart guidance for the board: any single delivery metric invites gaming once it becomes a target. Present M-01 through M-08 as a balanced scorecard; if throughput rises while [M-03](#7-kpiokr-and-formulas-library) or [M-07](#7-kpiokr-and-formulas-library) degrade, the gain is illusory. Never rank teams by diffs per engineer, [M-06](#7-kpiokr-and-formulas-library); read it only inside the set, and tell the board what each metric cannot see.

#### Technical-debt and modernization investment narrative
Quantify debt with the technical-debt ratio, [M-17](#7-kpiokr-and-formulas-library), and tie the ask to outcomes the board values: slower time-to-market, [M-25](#7-kpiokr-and-formulas-library), rising change failure rate, [M-03](#7-kpiokr-and-formulas-library), or reliability risk, [M-09](#7-kpiokr-and-formulas-library). Frame modernization as a runway with milestones and a fitness-function pass rate, [M-19](#7-kpiokr-and-formulas-library), not an open-ended rewrite. State the cost of inaction in delivery and risk terms.

#### Build-vs-buy and major-bet go/no-go template
A one-page decision record: the bet and its strategic thesis; build, buy, or partner options with total cost of ownership and cloud unit economics, [M-14](#7-kpiokr-and-formulas-library); expected technology-bet ROI, [M-18](#7-kpiokr-and-formulas-library); reversibility (one-way vs two-way door); kill criteria and the date you will re-decide; and named owner. Require explicit go, no-go, or defer with the evidence that would flip the call.

#### AI strategy and responsible-AI posture narrative
Anchor the posture in the NIST AI RMF functions Govern, Map, Measure, Manage [[27]](#14-references), the GenAI Profile risk categories and suggested actions [[28]](#14-references), and ISO/IEC 42001 management-system discipline [[29]](#14-references). Report AI governance coverage, [M-28](#7-kpiokr-and-formulas-library) (share of AI systems with documented risk assessment, model cards, and evals), and AI/ML model lifecycle velocity, [M-27](#7-kpiokr-and-formulas-library). Distinguish AI used internally for engineering productivity from AI shipped in the product surface, and name the CDO/CAIO governance partnership. State where you are out of pilot purgatory and into production with controls.

#### Technology due-diligence pack (M&A or fundraising)
A diligence-ready bundle an acquirer or investor can review without a scramble: architecture overview (software/application and solution architecture senses, per style.md §6); delivery health (M-01 through M-04); reliability posture, [M-09](#7-kpiokr-and-formulas-library); software supply-chain integrity, [M-13](#7-kpiokr-and-formulas-library) (SBOM coverage, SLSA build level, OpenSSF Scorecard); security-by-design evidence; technical-debt ratio, [M-17](#7-kpiokr-and-formulas-library); key-person and bench risk; and regulatory readiness, [M-29](#7-kpiokr-and-formulas-library). Maintain it continuously, not only when a deal appears.

#### Architecture, scalability, and reliability story
Tell the board a North-star software/application architecture story in business terms: what the system must do at the next order of magnitude, where the scaling limits are, and the reliability targets expressed as SLO attainment and error-budget posture, [M-09](#7-kpiokr-and-formulas-library), with incident frequency, [M-11](#7-kpiokr-and-formulas-library). Keep enterprise-architecture and solution-architecture senses distinct (style.md §6).

#### Engineering-capacity and talent narrative
Show capacity against roadmap demand, critical-skills coverage, [M-23](#7-kpiokr-and-formulas-library), succession and bench coverage, [M-24](#7-kpiokr-and-formulas-library), regretted engineering attrition, [M-22](#7-kpiokr-and-formulas-library), and onboarding time-to-first-commit, [M-21](#7-kpiokr-and-formulas-library). Translate hiring asks into roadmap outcomes the board can fund or defund.

#### Scenario / tabletop outline
Run three board-level tabletops: (1) **major-program go/no-go**, exercising the build-vs-buy template, kill criteria, and reversibility; (2) **scaling or reliability event**, walking error-budget burn, [M-09](#7-kpiokr-and-formulas-library), incident response, and the customer and revenue consequences; (3) **key-person / attrition shock**, testing bench coverage, [M-24](#7-kpiokr-and-formulas-library), against the sudden loss of critical-path people. Each tabletop ends with a decision, an owner, and a follow-up date.

Load-bearing sources: [[27]](#14-references), [[28]](#14-references), [[29]](#14-references), [[1]](#14-references).

### 12) Failure Modes and Anti-Patterns

This is the only section treating failure modes in full. Each entry names the pattern, why it bites, and the early signal.

**Vision without execution (or execution without vision).** A roadmap that never ships, or relentless shipping with no thesis. The first erodes board confidence, [M-30](#7-kpiokr-and-formulas-library); the second burns capacity on low-value work, depressing [M-08](#7-kpiokr-and-formulas-library). Pair every vision with a commitment and every delivery with a "why".

**Resume-driven development and shiny-object architecture.** Technology chosen for novelty or the CV, not the problem: unjustified frameworks, microservices with no scaling need, rising technical-debt ratio, [M-17](#7-kpiokr-and-formulas-library), and toil. Require a thesis and TCO before adoption.

**Unmanaged technical debt with no modernization runway.** Debt accrues with no plan until velocity collapses. Watch [M-17](#7-kpiokr-and-formulas-library) alongside slowing time-to-market, [M-25](#7-kpiokr-and-formulas-library), and rising change failure rate, [M-03](#7-kpiokr-and-formulas-library). Fund a runway with milestones, not a someday rewrite.

**Hero culture and bus-factor risk.** Delivery depends on a few who hold critical knowledge; it looks like high output until one leaves. Signals: low succession/bench coverage, [M-24](#7-kpiokr-and-formulas-library), and concentrated on-call load. Document, pair, and build successors.

**The big rewrite and second-system effect.** Replacing a working system wholesale and gold-plating it with every deferred wish; rewrites overrun while value stalls. Prefer incremental strangler-pattern modernization with fitness functions, [M-19](#7-kpiokr-and-formulas-library).

**An internal developer platform built with no internal customers.** A platform-engineering effort (internal developer platform) built to a vision no team asked for. Signal: low platform adoption rate, [M-20](#7-kpiokr-and-formulas-library). Treat it as a product with real internal customers, or do not build it.

**Ignoring developer experience.** Friction, slow feedback loops, and high cognitive load tolerated as normal: DXI, [M-07](#7-kpiokr-and-formulas-library), sags, onboarding time-to-first-commit, [M-21](#7-kpiokr-and-formulas-library), lengthens, regretted attrition, [M-22](#7-kpiokr-and-formulas-library), climbs. DevEx is a delivery and retention lever.

**Throughput theater and vanity velocity metrics (Goodhart).** Optimizing a single number (story points, diffs per engineer, [M-06](#7-kpiokr-and-formulas-library)) that has become a target, so it stops measuring reality; throughput rises while [M-03](#7-kpiokr-and-formulas-library) and [M-07](#7-kpiokr-and-formulas-library) degrade. Read M-01 through M-08 only as a counterbalanced set.

**Under-investing in reliability and quality.** Treating reliability as someone else's job until incidents mount. Signals: poor SLO attainment, [M-09](#7-kpiokr-and-formulas-library), rising incident frequency, [M-11](#7-kpiokr-and-formulas-library), escaped-defect and rework rate, [M-10](#7-kpiokr-and-formulas-library). Adopt error budgets first.

**AI pilot purgatory and ungoverned AI in the product.** Endless pilots that never reach production, or AI shipped with no governance. Watch model lifecycle velocity, [M-27](#7-kpiokr-and-formulas-library), and AI governance coverage, [M-28](#7-kpiokr-and-formulas-library). Govern with the NIST AI RMF and ISO/IEC 42001 [[27]](#14-references)[[29]](#14-references); productionize with controls.

**Build-everything vs buy-everything.** Building commodity capability that erodes focus, or buying core differentiators and losing the moat; both distort technology-bet ROI, [M-18](#7-kpiokr-and-formulas-library), and cloud unit economics, [M-14](#7-kpiokr-and-formulas-library). Decide each case against differentiation, not habit.

**An org design that fights the architecture (ignoring Conway's Law).** Team boundaries cutting across the system force constant cross-team handoffs, because organizations ship their communication structure [[18]](#14-references). Align teams to architecture seams (inverse Conway maneuver) rather than reorganizing on the chart.

**CTO-CIO-CISO turf conflict.** Unclear ownership between product technology (CTO), corporate IT (CIO), and the broad security program (CISO) produces duplicated effort, gaps, and slow decisions. Name the boundaries in writing; the CTO owns security-by-design in the SDLC and partners on the rest.

**Failing to scale yourself.** Staying chief engineer instead of becoming an executive: hoarding the deepest decisions, under-investing in the bench, never building the board narrative. The org caps at your bandwidth. Delegate depth, build successors, [M-24](#7-kpiokr-and-formulas-library), lead through others.

Load-bearing sources: [[18]](#14-references), [[27]](#14-references), [[29]](#14-references).

### 13) Glossary and Abbreviations

**Anti-Goodhart caution.** Reading delivery and productivity metrics (M-01 through M-08) as a counterbalanced set, because any single metric used as a target invites gaming (Goodhart's Law).

**Architecture (three senses, never blurred per style.md §6).** *Enterprise architecture*: the firm-wide structure of business, data, application, and technology (TOGAF, EA). *Solution architecture*: the design of a specific solution across components and integrations. *Software/application architecture*: the internal structure of a single system.

**Bus factor.** The number of people who, if suddenly unavailable, would stall delivery; a low one signals hero culture and key-person risk.

**CAIO / CDO.** Chief AI Officer / Chief Data Officer; own enterprise data and AI governance. The CTO owns engineering productization of data and AI and partners on governance.

**CISO.** Chief Information Security Officer; owns the broad security program. The CTO owns security-by-design in the SDLC and partners on the rest.

**CIO.** Chief Information Officer; owns internal corporate IT, enterprise systems, and ITSM. At seed and early stage the CTO commonly absorbs this scope.

**CI/CD.** Continuous integration and continuous delivery/deployment; automated build, test, and release pipelines.

**Conway's Law.** Organizations design systems that mirror their communication structures [[18]](#14-references).

**DevEx / DXI.** Developer experience (feedback loops, cognitive load, flow state) and the Developer Experience Index, [M-07](#7-kpiokr-and-formulas-library), a 14-item survey score.

**DORA (DevOps, Four Keys) vs EU DORA (style.md §6, never bare).** *DORA (DevOps, Four Keys)* is the delivery-performance research and its metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability); the 2025 edition reframed around AI-assisted development, introduced seven team archetypes, and dropped the Elite/High/Medium/Low tiers [[1]](#14-references). *EU DORA* is the EU Digital Operational Resilience Act, a financial-sector regulation [[31]](#14-references).

**Error budget.** The allowed unreliability under an SLO; consuming it (burn) governs the trade-off between shipping and stabilizing.

**Fitness function.** An automated check that an architectural characteristic still holds; pass rate tracked as [M-19](#7-kpiokr-and-formulas-library).

**Inverse Conway maneuver.** Shaping team boundaries to produce a desired architecture, rather than letting the existing org dictate it.

**MLOps.** Engineering practices for the ML model lifecycle (training, evaluation, deployment, monitoring); velocity tracked as [M-27](#7-kpiokr-and-formulas-library).

**Platform (three senses, never bare per style.md §6).** *Platform engineering / internal developer platform*: the internal product serving engineering teams (adoption tracked as [M-20](#7-kpiokr-and-formulas-library)). *Platform business model / platform product*: a market-facing multi-sided product. *Cloud platform*: the IaaS/PaaS substrate.

**Responsible AI.** Governance of AI risk and impact across the lifecycle, anchored in the NIST AI RMF [[27]](#14-references), its GenAI Profile [[28]](#14-references), and ISO/IEC 42001 [[29]](#14-references); coverage tracked as [M-28](#7-kpiokr-and-formulas-library).

**SBOM.** Software bill of materials; a component inventory, part of supply-chain integrity, [M-13](#7-kpiokr-and-formulas-library).

**Second-system effect.** The tendency to over-engineer a replacement with every feature deferred from the first, common in big rewrites.

**SLO / SLA.** Service-level objective (internal reliability target) and service-level agreement (contractual); attainment tracked as [M-09](#7-kpiokr-and-formulas-library).

**Strangler pattern.** Incremental replacement of a legacy system by routing functions to new components over time, preferred over a big rewrite.

**TCO.** Total cost of ownership; the full lifetime cost of a build, buy, or partner choice.

**Time-to-first-commit.** Onboarding-speed term; see [M-21](#7-kpiokr-and-formulas-library).

**TRL.** Technology Readiness Level; a 1-to-9 maturity scale for emerging technology, weighted up for A-04 deep-tech contexts.

---

### 14) References

Numbered endnotes grouped by source type. Inline citations throughout this report use the endnote number (for example [[7]](#14-references)); each endnote below is numbered so any inline citation traces directly here. All URLs accessed 2026-05-29. Type: P = primary/official or recognized standards body; S = secondary.


**Developer-productivity & delivery research**

1. DORA 2025 State of DevOps / State of AI-Assisted Software Development (Google Cloud / DORA). https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report [P] Accessed 2026-05-29.
2. DORA core program (dora.dev). https://dora.dev/ [P] Accessed 2026-05-29.
3. Accelerate (Forsgren, Humble, Kim, 2018, IT Revolution). https://itrevolution.com/product/accelerate/ [P] Accessed 2026-05-29.
4. SPACE framework (Forsgren, Storey, Maddila, Zimmermann, Houck, Butler, 2021). https://cacm.acm.org/practice/the-space-of-developer-productivity/ [P] Accessed 2026-05-29.
5. DevEx framework (Noda, Storey, Forsgren, Butler, 2023, ACM Queue). https://queue.acm.org/detail.cfm?id=3595878 [P] Accessed 2026-05-29.
6. DX Core 4 (DX; Tacho, Noda, with DORA/SPACE/DevEx authors, 2024). https://getdx.com/research/measuring-developer-productivity-with-the-dx-core-4/ [P] Accessed 2026-05-29.
7. DX Core 4 2024 Benchmarks (DX / getdx). https://newsletter.getdx.com/p/2024-benchmarks-for-the-dx-core-4 [P] Accessed 2026-05-29.

**Software/systems engineering bodies of knowledge**

8. SWEBOK Guide v4.0 (IEEE Computer Society, 2024). https://www.computer.org/education/bodies-of-knowledge/software-engineering [P] Accessed 2026-05-29.
9. INCOSE Systems Engineering Handbook, 5th ed. (2023). https://www.incose.org/products-and-publications/se-handbook [P] Accessed 2026-05-29.
10. ISO/IEC/IEEE 15288:2023 (system life-cycle processes). https://www.iso.org/standard/81702.html [P] Accessed 2026-05-29.
11. Technology Readiness Levels (NASA / US DoD; ISO 16290 for space). https://www.nasa.gov/directorates/heo/scan/engineering/technology/technology_readiness_level [P] Accessed 2026-05-29.

**Architecture**

12. TOGAF Standard, 10th Edition (The Open Group, 2022; 2025 Update exists). https://pubs.opengroup.org/togaf-standard/ [P] Accessed 2026-05-29.
13. ISO/IEC/IEEE 42010 (architecture description). https://www.iso.org/standard/74393.html [P] Accessed 2026-05-29.
14. Building Evolutionary Architectures (Ford, Parsons, Kua; practitioner reference). https://www.thoughtworks.com/insights/books/building-evolutionary-architectures [S] Accessed 2026-05-29.
15. C4 model (Brown) & arc42 (community/practitioner references). https://c4model.com/ [S] Accessed 2026-05-29.

**Engineering org & operating model**

16. Team Topologies (Skelton & Pais, 2019, IT Revolution). https://teamtopologies.com/key-concepts [P] Accessed 2026-05-29.
17. Product operating model (Cagan / SVPG: INSPIRED, EMPOWERED, TRANSFORMED). https://www.svpg.com/books/ [S] Accessed 2026-05-29.
18. Conway's Law (Conway, 1968). https://www.melconway.com/Home/Conways_Law.html [S] Accessed 2026-05-29.

**Cloud, reliability, security-by-design, supply chain**

19. NIST SSDF, SP 800-218 v1.1 (2022); SP 800-218A (2024, GenAI). https://csrc.nist.gov/pubs/sp/800/218/final [P] Accessed 2026-05-29.
20. Google SRE Book & SRE Workbook (O'Reilly / sre.google). https://sre.google/books/ [P] Accessed 2026-05-29.
21. FinOps Framework (FinOps Foundation). https://www.finops.org/framework/ [P] Accessed 2026-05-29.
22. SLSA - Supply-chain Levels for Software Artifacts (OpenSSF). https://slsa.dev/ [P] Accessed 2026-05-29.
23. OpenSSF Scorecard (OpenSSF). https://openssf.org/projects/scorecard/ [P] Accessed 2026-05-29.
24. NIST CSF 2.0 (2024). https://www.nist.gov/cyberframework [P] Accessed 2026-05-29.
25. SBOM standards: SPDX (ISO/IEC 5962:2021) & CycloneDX (OWASP). https://spdx.dev/ [P] Accessed 2026-05-29.
26. Cloud Well-Architected Frameworks (AWS, Azure, Google Cloud). https://aws.amazon.com/architecture/well-architected/ [P] Accessed 2026-05-29.

**Data, AI/ML governance**

27. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), January 2023. https://www.nist.gov/itl/ai-risk-management-framework [P] Accessed 2026-05-29. Voluntary framework structured around Govern, Map, Measure, Manage; the de facto US AI governance baseline cited by reference.
28. NIST AI RMF Generative AI Profile (NIST-AI-600-1, Jul 2024). https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence [P] Accessed 2026-05-29.
29. ISO/IEC 42001:2023 (AI management system). https://www.iso.org/standard/42001 [P] Accessed 2026-05-29.

**Regulators / authorities (CTO awareness/partnership)**

30. EU AI Act (Regulation (EU) 2024/1689). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai [P] Accessed 2026-05-29. In force August 2024; phased application, with Annex III high-risk obligations from 2 August 2026 under the base Regulation. High-risk dates would be deferred by the pending Digital Omnibus; see separate entry.
31. EU DORA - Digital Operational Resilience Act (Reg (EU) 2022/2554). https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/digital-operational-resilience-act-dora [P] Accessed 2026-05-29.
32. EU Cyber Resilience Act (Reg (EU) 2024/2847). https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act [P] Accessed 2026-05-29.
33. GDPR (Regulation (EU) 2016/679). https://gdpr.eu/ [P] Accessed 2026-05-29.
34. Sector software-safety regimes: IEC 62304 (medical device SW); ISO 26262 (automotive functional safety); ISO/SAE 21434 (automotive cybersecurity). https://www.iso.org/standard/68383.html [P] Accessed 2026-05-29.
35. Digital accessibility: WCAG (W3C); EU Accessibility Act; US Section 508/ADA. https://www.w3.org/WAI/standards-guidelines/wcag/ [P] Accessed 2026-05-29.
36. Export controls: US EAR / ITAR. https://www.bis.gov/ [P] Accessed 2026-05-29.

**Skills, workforce, market benchmarks**

37. SFIA 9 (SFIA Foundation, 2024). https://sfia-online.org/en/sfia-9 [P] Accessed 2026-05-29.
38. Stack Overflow Developer Survey. https://survey.stackoverflow.co/ [S] Accessed 2026-05-29.
39. GitHub Octoverse. https://octoverse.github.com/ [S] Accessed 2026-05-29.
40. Flexera State of the Cloud. https://www.flexera.com/about-us/press-center [S] Accessed 2026-05-29.

**Governance / board**

41. MIT CISR research (operating-model archetypes; digitally savvy boards/executives). https://cisr.mit.edu/ [S] Accessed 2026-05-29.

**Platform engineering maturity**

42. CNCF Platform Engineering Maturity Model (2023). https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/ [P] Accessed 2026-05-29.

**Executive-search / leadership & CTO archetype taxonomies (handle per Protocol 0.4)**

43. Korn Ferry Leadership Architect (public structure). https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect [S] Accessed 2026-05-29.
44. Spencer Stuart - Chief Technology Officer practice (public). https://www.spencerstuart.com/what-we-do/functional-roles/technology-officer/chief-technology-officer [S] Accessed 2026-05-29.
45. Spencer Stuart 2025 U.S. Technology Board Index. https://www.spencerstuart.com/research-and-insight/tech-board-index [P] Accessed 2026-05-29.
46. Heidrick & Struggles - Technology & AI Officers practice (public). https://www.heidrick.com/en/services/executive-search/technology-ai-officers [S] Accessed 2026-05-29.
47. McKinsey - CTO archetypes & "A new dawn for the technology officer". https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/a-new-dawn-for-the-technology-officer [S] Accessed 2026-05-29.
48. Gartner - public CTO & engineering-leadership research/press. https://www.gartner.com/en/information-technology [S] Accessed 2026-05-29.
49. Common editorial CTO archetype groupings (Visionary / Product / Infrastructure-Operational / Big-Thinker). https://www.codemotion.com/magazine/dev-life/cto/different-types-cto/ [S] Accessed 2026-05-29.

**Engineering-leadership practitioner references**

50. Larson - An Elegant Puzzle; Staff Engineer. https://lethain.com/ [S] Accessed 2026-05-29.
51. Fournier - The Manager's Path. https://www.oreilly.com/library/view/the-managers-path/9781491973882/ [S] Accessed 2026-05-29.
52. IP strategy: USPTO & WIPO public guidance. https://www.uspto.gov/ [P] Accessed 2026-05-29.

**EU AI Act Digital Omnibus (proposed amendment)**

53. Digital Omnibus AI Regulation proposal (COM/2025/836). https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal [P] Accessed 2026-05-29. Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.

---

### Limitations and Confidence Note

This framework is most defensible in its competency architecture (Sections 3, 5, 6) and its KPI definitions and formulas (Section 7), which trace to recognized standards and bodies of knowledge (SWEBOK v4, TOGAF 10, SFIA 9, DORA (DevOps, Four Keys), DX Core 4, SPACE, CNCF, NIST, ISO). It is least defensible in two areas. First, the crosswalks (Section 4): the executive-search instruments (Korn Ferry, Spencer Stuart, Heidrick) and the editorial CTO archetype taxonomies are proprietary, gated, or editorial, so those mappings are deliberately confined to publicly documented structure and most are tagged [Inferred] at Medium or Low confidence. Treat them as directional, not authoritative. Second, quantitative benchmarks: most KPI typical ranges in Section 7 and the team and budget ratios in Section 9 are tagged [UNVERIFIED] because no single authoritative public source carries a citable current number, and the DORA performance tiers (Elite/High/Medium/Low) were retired in the 2025 edition. The exceptions are the DX Core 4 2024 figures ([M-03](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library)), which are verified.

Before using this with your Board, CEO, CPO, or investors, independently verify: the current DORA report edition and framing; framework version numbers; and regulatory dates (the EU AI Act high-risk timeline, which faced simplification and possible-delay discussion in 2025; EU DORA; the EU Cyber Resilience Act). The archetype weightings in the model are reasoned defaults, not measured, and the in-scope calibration deliberately excludes large/public technology-is-the-product companies; recalibrate both to your context. All web facts were verified on 2026-05-29.
