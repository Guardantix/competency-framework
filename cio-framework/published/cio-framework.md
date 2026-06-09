# The World-Class CIO Competency Framework
v1.0 · 2026-05-29

> This framework is delivered as three parts that form one document. Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across all three parts.

<details><summary>Provenance</summary>

- `cio-framework-part1-framework-and-crosswalks.md` `0a5cebcc90b3`
- `cio-framework-part2-assessment-and-metrics.md` `0954ad19af4a`
- `cio-framework-part3-plans-toolkits-references.md` `82845543cd1d`

</details>

**Contents**

- [Part 1 of 3 — Framework and Crosswalks](#part-1-of-3--framework-and-crosswalks)
  - [1) Cover and Snapshot](#1-cover-and-snapshot)
  - [2) Executive Summary](#2-executive-summary)
  - [3) CIO Competency Framework](#3-cio-competency-framework)
  - [4) Crosswalk Tables](#4-crosswalk-tables)
- [Part 2 of 3 — Assessment and Metrics](#part-2-of-3--assessment-and-metrics)
  - [5) Assessment Rubric and Self-Diagnostics](#5-assessment-rubric-and-self-diagnostics)
  - [6) Interview and Reflection Question Bank](#6-interview-and-reflection-question-bank)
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

**The World-Class CIO Competency Framework**
Version v1.0. Date 2026-05-29.

A structured self-assessment and development instrument for a sitting CIO, built for alignment with the CEO, Board, CFO, and CHRO. It defines fourteen competencies across four domains (C-01 to C-14), references a locked metric registry (M-01 to M-31), and grades proficiency by observable outcomes rather than adjectives.

#### What "world-class CIO" means

- Runs technology as a business: every major commitment carries a value case, and benefits are proven against it ([C-02](#c-02-it-financial-management-and-value-realization); [M-03](#7-kpiokr-and-formulas-library) benefits realization, lagging).
- Co-owns enterprise strategy rather than taking orders: the technology roadmap is set with business leaders and the Board and shapes where the company competes ([C-01](#c-01-enterprise-technology-strategy-and-roadmapping), [C-04](#c-04-stakeholder-influence-and-executive-communication)).
- Converts digital and AI ambition into realized revenue or cost outcomes, moving initiatives out of pilot purgatory into production value ([C-03](#c-03-digital-transformation-and-innovation); [M-07](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library), [M-09](#7-kpiokr-and-formulas-library)).
- Delivers as a continuous product-and-platform engine with measured throughput and reliability, not a queue of projects ([C-09](#c-09-delivery-operating-model-and-engineering-culture); DORA (DevOps, Four Keys) metrics M-15 to M-18).
- Governs risk, resilience, and compliance as a peer of the CISO and the regulators, so audits, incidents, and recovery are managed, not feared ([C-12](#c-12-cybersecurity-technology-risk-and-resilience), [C-13](#c-13-governance-compliance-and-regulatory-fluency)).
- Builds the workforce, leadership bench, and culture the operating model needs, with successors ready and critical skills covered ([C-14](#c-14-talent-culture-and-org-design); [M-30](#7-kpiokr-and-formulas-library) succession coverage, leading).
- Holds executive trust earned through credible delivery and a clear value narrative, measured rather than assumed ([C-04](#c-04-stakeholder-influence-and-executive-communication); [M-31](#7-kpiokr-and-formulas-library) business-partner satisfaction, lagging).

#### Differentiators: what great looks like versus the median

Each line is an observable signal, top-decile versus typical, not a trait.

1. **Value proven, not promised.** Reports realized benefits against approved business cases each cycle ([M-03](#7-kpiokr-and-formulas-library)); the median reports activity and spend with no trace back to the case.
2. **Digital and AI initiatives that land.** A majority of initiatives meet or exceed predefined business targets ([M-08](#7-kpiokr-and-formulas-library)); the cross-industry benchmark sits near 48 percent, so clearing that bar consistently is the differentiator [[37]](#14-references).
3. **Digital revenue visible in the P&L.** Digital channels, products, or models contribute a rising, board-reported share of revenue ([M-07](#7-kpiokr-and-formulas-library)); the median cannot separate digital revenue from the rest.
4. **Elite delivery throughput and stability.** Lead time ([M-16](#7-kpiokr-and-formulas-library)) and deployment frequency ([M-15](#7-kpiokr-and-formulas-library)) sit in the upper tier while change failure rate ([M-17](#7-kpiokr-and-formulas-library)) and recovery time ([M-18](#7-kpiokr-and-formulas-library)) stay low; roughly 19 percent of teams reached the elite tier in 2024, so sustained elite performance is rare and visible [[9]](#14-references).
5. **Reliability the Board can read.** Critical-service availability holds to a top-quartile target with a standing reliability report ([M-20](#7-kpiokr-and-formulas-library), lagging); the median surfaces reliability only after a major incident.
6. **Cost-to-value transparency.** Spend is mapped to outcomes via TBM and FinOps, with unit cost and cloud waste actively driven down ([M-01](#7-kpiokr-and-formulas-library), [M-05](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library)); self-reported cloud waste runs in the high-twenties-percent range industry-wide, so a measurably lower figure is the signal [[42]](#14-references)[[49]](#14-references).
7. **An estate that gets simpler.** Applications are retired and consolidated on a published cadence and technical debt is burned down on plan ([M-10](#7-kpiokr-and-formulas-library), [M-11](#7-kpiokr-and-formulas-library)); the median estate grows and ages.
8. **Stakeholder trust, measured.** Business-partner satisfaction or IT NPS is tracked and rising ([M-31](#7-kpiokr-and-formulas-library)); the median relies on anecdote and the last escalation.
9. **Strategic mandate, recognized.** Peers and the Board treat the CIO as a business leader shaping outcomes; in current survey data a minority of CIOs are seen this way, so the recognition itself is the signal [[46]](#14-references).
10. **Talent depth that holds.** Critical roles have ready successors and engagement is high with low regretted attrition ([M-29](#7-kpiokr-and-formulas-library), [M-30](#7-kpiokr-and-formulas-library)); the median runs on key-person risk.
11. **Resilience that is exercised.** Recovery-time and recovery-point objectives are met and tested ([M-27](#7-kpiokr-and-formulas-library)) and audit and regulatory findings close on time ([M-26](#7-kpiokr-and-formulas-library)); the median discovers gaps during the event or the audit.
12. **Above-peer enterprise performance.** Firms that complete genuine digital-business transformation show revenue growth and net margins materially above their industry average, on the order of 17 and 14 percentage points in MIT CISR research [[20]](#14-references); the world-class CIO is a primary engine of that gap.

### 2) Executive Summary

#### Key findings

- The role has split into run-the-business and transform-the-business mandates, and competency weightings shift with it; the framework flags those shifts per competency rather than assuming one posture.
- Execution, not ambition, is the binding constraint. With roughly 48 percent of digital initiatives meeting or exceeding targets across the market [[37]](#14-references), the differentiator is a disciplined value chain from business case to realized benefit ([C-01](#c-01-enterprise-technology-strategy-and-roadmapping), [C-02](#c-02-it-financial-management-and-value-realization), [C-03](#c-03-digital-transformation-and-innovation); [M-03](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library)).
- Delivery performance is now a leadership metric, not an engineering one. The DORA (DevOps, Four Keys) measures (M-15 to M-18) and reliability ([M-20](#7-kpiokr-and-formulas-library)) belong on the Board page, and only about 19 percent of teams reach the elite tier [[9]](#14-references).
- Cost-to-value transparency is table stakes for credibility. TBM plus FinOps connect spend to outcomes and expose waste ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-05](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library)); cloud waste in the high-twenties-percent range is common, so disciplined optimization shows [[42]](#14-references)[[49]](#14-references).
- The CIO increasingly owns AI enablement with the CDO or CAIO, including AI governance coverage ([M-14](#7-kpiokr-and-formulas-library)), making [C-08](#c-08-data-analytics-and-ai-enablement) and [C-13](#c-13-governance-compliance-and-regulatory-fluency) fast-rising competencies.
- Trust is an outcome you can measure. Business-partner satisfaction ([M-31](#7-kpiokr-and-formulas-library)) and the share of CIOs recognized as strategic business leaders [[46]](#14-references) track whether IT has moved from order-taker to partner ([C-04](#c-04-stakeholder-influence-and-executive-communication)).
- Talent and operating-model maturity gate everything else. Without ready successors, covered critical skills ([M-30](#7-kpiokr-and-formulas-library)), and an operating model matched to the mandate, the other competencies cannot compound ([C-09](#c-09-delivery-operating-model-and-engineering-culture), [C-14](#c-14-talent-culture-and-org-design)).
- Security and resilience are governance and partnership competencies, referenced through NIST CSF 2.0 and ISO/IEC 27001:2022 with the CISO as peer or report, not re-derived as the spine of the role ([C-12](#c-12-cybersecurity-technology-risk-and-resilience)).

#### What changes across scale, operating model, and mandate

Across **scale**, mid-market CIOs run leaner portfolios, broader personal spans, and benchmarks toward the higher end of IT-spend-as-percent-of-revenue ranges, while Fortune 500 CIOs manage federation, decision rights, and concentration risk at far greater complexity; benchmarks are therefore given as ranges, not points. Across **operating model**, the centralized pattern optimizes control and standards, the business-unit-aligned pattern optimizes local responsiveness, the federated pattern balances the two, and the product-and-platform pattern optimizes flow and ownership; each shifts the RACI, spans and layers, and the weighting of [C-09](#c-09-delivery-operating-model-and-engineering-culture). Across **mandate**, a run-the-business tilt raises reliability, cost, and service competencies ([C-06](#c-06-infrastructure-cloud-and-platform-engineering), [C-10](#c-10-it-service-management-and-operational-excellence), [C-12](#c-12-cybersecurity-technology-risk-and-resilience)), while a transform-the-business tilt raises strategy, digital, data and AI, and delivery-operating-model competencies ([C-01](#c-01-enterprise-technology-strategy-and-roadmapping), [C-03](#c-03-digital-transformation-and-innovation), [C-08](#c-08-data-analytics-and-ai-enablement), [C-09](#c-09-delivery-operating-model-and-engineering-culture)); most CIOs sit on a spread, and the rubric is meant to be re-weighted to match.

#### Scope assumptions (adjustable defaults)

The commissioning CIO did not specify industry, scale, operating model, or mandate, so this framework runs on documented defaults that the reader should adjust to their context:

- **Industry: agnostic.** General and cross-industry; sector-specific tightening lives only in Section 10.
- **Scale: agnostic.** Benchmarks are presented as ranges spanning mid-market to Fortune 500, not single figures.
- **Operating model: all four covered.** Centralized, federated, business-unit-aligned, and product-and-platform, with federated/hybrid as the reference default where one is needed.
- **Mandate: balanced.** A balanced run-the-business and transform-the-business posture, with per-competency notes where the weighting shifts.

Treat each as a dial: set your industry, scale, operating model, and mandate, then re-weight the rubric in Section 5 accordingly.

Failure modes, previewed here and detailed in Section 12, are: keep-the-lights-on with no business value, order-taker IT, big-bang transformation or ERP failure, shadow IT and ungoverned SaaS sprawl, project-centric delivery, AI pilot purgatory, and a misaligned operating model.


### 3) CIO Competency Framework

Domain A (Business Leadership and Value) covers how the CIO sets technology direction, runs IT as an investment portfolio, drives digital growth, and commands the executive room. Domain B (Technology and Architecture) covers the engineering substance behind that direction: the reference architecture, the cloud and platform foundation, the application estate, and the data and AI capability. Together they separate CIOs who can articulate intent from those who can also build the machine that delivers it.

A boundary worth stating up front: [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) owns the "where and why" (the technology vision, the sequenced roadmap, the named bets), while [C-03](#c-03-digital-transformation-and-innovation) owns the "build and prove" (executing new digital business models and running the experimentation portfolio that converts pilots into realized outcomes). Setting the roadmap is [C-01](#c-01-enterprise-technology-strategy-and-roadmapping); graduating a funded experiment into scaled revenue or cost benefit is [C-03](#c-03-digital-transformation-and-innovation).

---

#### Domain A: Business Leadership and Value

##### C-01 Enterprise Technology Strategy and Roadmapping

**Definition.** Translates enterprise strategy into a coherent, sequenced technology vision, roadmap, and set of bets owned with the business, not for it. This competency governs the "where and why," not the build (see [C-03](#c-03-digital-transformation-and-innovation)). Weighting: balanced, tilting transform-the-business for bets and digital strategy.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a 12-month roadmap mapped to stated business objectives; can name the sponsoring strategy behind each initiative; refreshes the roadmap on a fixed cadence rather than ad hoc. |
| Advanced | Runs a multi-horizon roadmap (now, next, later) with explicit sequencing logic and dependency mapping; defers or kills initiatives that lose strategic fit and states the diagnosis behind the call [[37]](#14-references). |
| Expert | Frames 3-5 named technology bets with predefined success criteria and review gates; uses MIT CISR operating-model and pathway logic [[20]](#14-references) to align the roadmap to enterprise strategy; the roadmap survives a CFO challenge on opportunity cost. |
| World-Class | Sets a technology strategy the board adopts as enterprise strategy, not an IT annex; reallocates capital across horizons as bets pay off or fail; analysts and peers cite the firm's technology stance as a market signal [[37]](#14-references)[[45]](#14-references). |

**Evidence signals.** Board-endorsed strategy with an explicit point of view; roadmap traceability matrix linking every funded initiative to a business objective; documented bet theses with success criteria and post-review verdicts; CEO and chair referencing the strategy in off-sites; analyst commentary on the firm's technology posture; the rising share of CIOs reporting a primarily strategic remit as context [[46]](#14-references).

**KPIs / OKRs.** Reference these locked IDs (formulas live in Section 7; never redefined here): [M-01](#7-kpiokr-and-formulas-library) IT spend as % of revenue (lagging; is direction-setting disciplined against cost intensity), [M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate (lagging; do the chosen bets meet target outcomes), [M-07](#7-kpiokr-and-formulas-library) Digital revenue contribution (lagging; the strategy's growth payoff over time), [M-03](#7-kpiokr-and-formulas-library) Benefits realization rate (lagging; did approved strategic cases deliver).

**Anti-patterns.** A roadmap that is a backlog in disguise, with no sequencing logic or kill criteria. Technology bets with no falsifiable success criteria, so none can ever be judged wrong. A strategy refreshed annually as a slide ritual while quarterly capital allocation ignores it.

**Practice drill (30-60 days).** Take your three largest funded initiatives and write a one-page bet thesis for each: the strategic objective served, the falsifiable success criterion, the review date, and the evidence that would make you stop. Walk all three past your CFO and capture the objections.

**Try this next week:** Pull your funded-initiative list and flag every item that cannot name the strategic objective it serves; that traceability gap is where strategy and roadmap have drifted apart.

---

##### C-02 IT Financial Management and Value Realization

**Definition.** Runs technology as an investment portfolio with transparent cost-to-value, using TBM [[7]](#14-references) and FinOps [[8]](#14-references) to connect spend to business outcomes and to prove benefits against approved cases. Weighting: cost-discipline metrics tilt run-the-business; value tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Produces a service-level cost view using a TBM taxonomy [[7]](#14-references); tracks budget to actuals; reports unit cost for at least the top cost-driving services. |
| Advanced | Manages the run, grow, and transform spend mix as a steering lever, not an outcome; applies FinOps practice [[8]](#14-references) to cloud spend with showback to consuming teams; defends unit-cost trends against external benchmarks [[48]](#14-references). |
| Expert | Operates benefits realization as a closed loop: every approved business case has a named owner and a post-implementation review against benefit targets; reallocates from underperforming investments mid-cycle; drives down cloud waste with FinOps [[49]](#14-references). |
| World-Class | The CFO treats the technology portfolio as a board-grade capital portfolio; cost-to-serve falls year over year while transform capacity rises; benefits realization is trusted enough to gate future funding. |

**Evidence signals.** Service cost transparency report with unit-cost trends; run, grow, and transform mix tracked against a stated target; benefits realization register with post-implementation verdicts; FinOps showback or chargeback with a falling waste figure; CFO attestation that technology spend is among the most transparent in the enterprise; clean audit of capital-versus-operating treatment.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-01](#7-kpiokr-and-formulas-library) IT spend as % of revenue (lagging; headline cost intensity), [M-02](#7-kpiokr-and-formulas-library) Run/Grow/Transform spend mix (lagging; the deliberate portfolio balance), [M-03](#7-kpiokr-and-formulas-library) Benefits realization rate (lagging; did approved cases hit benefits), [M-05](#7-kpiokr-and-formulas-library) Unit cost / cost-per-transaction (leading; early signal of efficiency), [M-06](#7-kpiokr-and-formulas-library) Cloud cost efficiency, waste % (leading; FinOps discipline). Cross-reference Section 9 for budget benchmarks.

**Anti-patterns.** Declaring victory at go-live and never measuring whether the business case benefits materialized. Treating the run, grow, and transform mix as a number you report rather than a lever you set. Cloud cost reported as a single opaque line with no showback, so no consuming team owns its consumption.

**Practice drill (30-60 days).** Select five business cases approved 6-18 months ago and run a benefits post-mortem against their stated targets. Publish the hit-and-miss verdict to the steering committee and propose one reallocation away from a misser.

**Try this next week:** Ask for the run, grow, and transform split of this year's spend; if no one can state the deliberate target behind it, you have found your first financial-management gap.

---

##### C-03 Digital Transformation and Innovation

**Definition.** Builds and governs an innovation and digital-business portfolio (new models, experimentation, emerging-tech and AI adoption) that converts pilots into realized revenue or cost outcomes. This is the "build and prove" counterpart to [C-01](#c-01-enterprise-technology-strategy-and-roadmapping)'s direction-setting. Weighting: strongly transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs time-boxed experiments with explicit hypotheses and kill criteria; ships at least one digital product increment per quarter; tracks which pilots met their predefined target outcomes. |
| Advanced | Operates a staged innovation funnel (explore, validate, scale) with funding gates; retires experiments that fail validation without sunk-cost drag; reports pilot-to-production conversion to the steering committee. |
| Expert | Converts a measurable share of funded experiments into scaled production; builds new digital revenue lines, not just internal efficiencies; partners with business units so the P&L owner co-signs each scale decision [[20]](#14-references)[[47]](#14-references). |
| World-Class | Digital products contribute a material and growing share of enterprise revenue; the innovation operating model is repeatable and externally benchmarked [[37]](#14-references); the firm crosses from pilots to mainstream on at least one new digital business. |

**Evidence signals.** Experiment portfolio dashboard with hypotheses, gates, and graduation verdicts; digital product launches with adoption and revenue data; pipeline conversion reporting; P&L owners attesting to digital revenue contribution; case studies of experiments both scaled and deliberately killed.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-07](#7-kpiokr-and-formulas-library) Digital revenue contribution (lagging; the business outcome of transformation), [M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate (lagging; do initiatives meet predefined targets), [M-09](#7-kpiokr-and-formulas-library) Innovation pipeline conversion (leading; share of funded experiments reaching production with measured value), [M-03](#7-kpiokr-and-formulas-library) Benefits realization rate (lagging; realized benefits versus the case made to fund the work).

**Anti-patterns.** An innovation lab that generates demos and prototypes but graduates nothing to production (theatre over throughput). No kill criteria, so failed experiments persist as zombie projects consuming funding. Counting internal efficiency pilots as digital-revenue innovation, inflating the story to the board.

**Practice drill (30-60 days).** Force-rank every active experiment against its own success criterion. Kill the bottom two outright, redirect their funding to the top one, and set an explicit dated graduation gate for the survivors.

**Try this next week:** Pick one stalled prototype and either set it a dated scale-or-kill gate or end it; ambiguity is the enemy of pipeline conversion.

---

##### C-04 Stakeholder Influence and Executive Communication

**Definition.** Earns trust and shapes decisions across the board, CEO, CFO, business-unit leaders, and customers through narrative, demand management, and credible delivery, turning IT from order-taker to partner. Board engagement mechanics are detailed in Section 11 (cross-reference, do not duplicate). Weighting: balanced, foundational to both mandates.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Tailors messages to the audience; runs structured stakeholder updates; translates technical status into business impact without jargon. |
| Advanced | Lands board-grade narratives that drive a decision in the room, not just an FYI; manages a named stakeholder map with a relationship cadence; recovers trust deliberately after a setback. |
| Expert | Is consulted on enterprise decisions beyond technology; reframes contentious trade-offs (risk versus speed, build versus buy) so peers reach consensus; measured business-partner satisfaction rises over successive cycles [[44]](#14-references)[[45]](#14-references). |
| World-Class | Holds informal proposal and veto power at board level on strategic questions; is the executive peers route disputes through; business advocacy for IT is top-quartile and durable across leadership changes. |

**Evidence signals.** Board materials that prompt decisions, with minutes recording the decision; business-partner satisfaction and NPS trends; 360 feedback from CEO, CFO, and business peers; documented instances of the CIO reframing a stalled decision to consensus; invitations to lead non-technology enterprise initiatives.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-31](#7-kpiokr-and-formulas-library) Business-partner satisfaction, IT NPS (lagging; the direct trust signal), [M-03](#7-kpiokr-and-formulas-library) Benefits realization rate (lagging; supporting proxy, delivery credibility earns trust), [M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate (lagging; supporting proxy), [M-21](#7-kpiokr-and-formulas-library) SLA / XLA attainment (lagging; supporting proxy, experience underpins advocacy), [M-24](#7-kpiokr-and-formulas-library) Vendor performance attainment (lagging; supporting proxy, partner delivery reflects on IT). Per the registry, [M-31](#7-kpiokr-and-formulas-library) is the direct signal and the rest are proxies.

**Anti-patterns.** Briefing the board in system and project language so directors disengage and defer. Confusing volume of updates with influence: many reports, few decisions moved. Surfacing bad news late or pre-spun, which is the fastest way to forfeit the trust this competency exists to build.

**Practice drill (30-60 days).** Before your next board or executive session, write the single decision you want made and the one-sentence business case for it, then design the whole pack backward from that ask. Afterward, log whether the decision was actually made.

**Try this next week:** Rewrite your next status update to lead with the business outcome and the decision required, and cut every sentence a non-technical director would skip.

---

#### Domain B: Technology and Architecture

##### C-05 Enterprise and Solution Architecture

**Definition.** Sets architecture standards, interoperability, and platform strategy (TOGAF-informed [[5]](#14-references)) and governs technical debt so the estate stays coherent, secure, and changeable, while enabling rather than blocking delivery. Weighting: balanced; debt management tilts run-the-business, platform strategy tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains reference architectures and standards (TOGAF-aligned [[5]](#14-references)); reviews major solutions for conformance; documents current and target state with a transition plan. |
| Advanced | Runs lightweight, fast architecture governance that raises conformance without becoming a delivery bottleneck; quantifies technical debt and tracks a remediation burn-down; enforces standards through paved-path defaults, not gatekeeping alone. |
| Expert | Architecture choices demonstrably increase delivery speed and reduce integration cost; debt is managed to a deliberate ceiling tied to value at risk [[40]](#14-references); the reference architecture anticipates the strategic shifts set in [C-01](#c-01-enterprise-technology-strategy-and-roadmapping). |
| World-Class | The architecture is a durable competitive asset: new capabilities compose from existing building blocks at low marginal cost; conformance is high without heavy policing because the easy path is the compliant path. |

**Evidence signals.** Current-state and target-state architecture with a transition plan; standards conformance trend; technical debt register with a remediation burn-down; architecture decision records; reuse metrics showing capabilities composed from existing components; delivery teams citing architecture as an accelerant.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-10](#7-kpiokr-and-formulas-library) Application rationalization rate (lagging; estate simplification enabled by target architecture), [M-11](#7-kpiokr-and-formulas-library) Technical debt remediation (leading; progress reducing prioritized debt), [M-12](#7-kpiokr-and-formulas-library) Target-platform migration progress (leading; movement to the target state), [M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate (lagging; architecture's enabling effect on initiative outcomes).

**Anti-patterns.** Ivory-tower architecture: elaborate target-state diagrams no delivery team uses. Governance as a gate that delays releases without measurably improving outcomes. Letting technical debt accrue invisibly with no register and no ceiling, so it surfaces only as outage or cost.

**Practice drill (30-60 days).** Instrument one paved path: pick a common solution pattern, make the compliant choice the default and easiest option, and measure conformance before and after against the prior gate-based approach.

**Try this next week:** Ask whether technical debt is quantified anywhere; if there is no register tied to value at risk, stand up a one-page version for your top three systems.

---

##### C-06 Infrastructure, Cloud and Platform Engineering

**Definition.** Delivers resilient, cost-efficient hybrid and multi-cloud infrastructure with infrastructure-as-code, site-reliability practice, and internal platform engineering, infrastructure as a product for delivery teams. Weighting: tilts run-the-business for reliability and cost; platform engineering enables transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates governed landing zones and infrastructure-as-code; meets availability targets for tier-1 services; tracks cloud spend against budget. |
| Advanced | Runs an internal platform as a product with self-service provisioning; applies FinOps [[8]](#14-references) so cloud spend tracks utilization and workload value; uses site-reliability practice to hold availability under load. |
| Expert | Platform engineering measurably lifts delivery throughput and reliability at once; cloud cost efficiency improves while scale grows; resilience patterns are engineered in, so availability holds through real incidents. |
| World-Class | The platform is a force multiplier: new services reach production on paved paths in days with reliability and cost guardrails inherited by default; infrastructure economics and reliability are both top-quartile and improving. |

**Evidence signals.** Landing-zone and paved-path catalog with adoption rates; availability dashboards against targets; cloud cost efficiency and utilization trends; target-platform migration progress; platform NPS from delivery teams; evidence that new services inherit security and cost guardrails by default.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-05](#7-kpiokr-and-formulas-library) Unit cost / cost-per-transaction (leading; infrastructure efficiency per unit of work), [M-06](#7-kpiokr-and-formulas-library) Cloud cost efficiency, waste % (leading; FinOps discipline on cloud spend), [M-12](#7-kpiokr-and-formulas-library) Target-platform migration progress (leading; share of workloads on the target platform), [M-20](#7-kpiokr-and-formulas-library) Service availability (lagging; reliability headline for tier-1 services). Day-to-day service management, incident, and recovery operations are owned by [C-10](#c-10-it-service-management-and-operational-excellence); this competency owns the engineered foundation beneath them.

**Anti-patterns.** Lift-and-shift to cloud with no operating-model change, importing data-center habits and cost. A platform team that builds tools no one adopts because self-service is harder than raising a ticket. Optimizing cost so aggressively that reliability and security guardrails are stripped, trading outage risk for a lower bill.

**Practice drill (30-60 days).** Pick your most-requested infrastructure change and convert it to a self-service paved path with guardrails baked in. Measure provisioning lead time and cloud waste before and after.

**Try this next week:** Review whether new workloads inherit cost and security guardrails automatically or bolt them on later; the gap is where efficiency and reliability quietly erode.

---

##### C-07 Application Portfolio Management and Modernization

**Definition.** Rationalizes and modernizes the application and core-systems estate (ERP, legacy, SaaS) to cut cost and risk while raising business fit, so the estate gets simpler, safer, and cheaper to run over time. Weighting: balanced; modernization tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains an application inventory with business value, cost, and technical health; identifies redundant and aging applications; tracks legacy and end-of-life exposure. |
| Advanced | Runs a rationalization program with a retirement pipeline (the classic retain, retire, re-platform, re-architect choices); sets a modernization throughput target and reports against it [[47]](#14-references). |
| Expert | Reduces redundant and end-of-life applications year over year while holding or cutting estate cost; sequences modernization by value and risk, not by loudest sponsor; estate technical debt trends down [[40]](#14-references). |
| World-Class | The estate is materially smaller, younger, and cheaper than peers of comparable scale; modernization is steady funded throughput rather than crisis-driven rip-and-replace; end-of-life exposure is held near zero by design. |

**Evidence signals.** Application portfolio register with value, cost, and health; rationalization roadmap with a retirement pipeline; modernization throughput and end-of-life exposure trends; decommissioning log with realized run-cost savings; reduced technical debt attributable to estate work.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-10](#7-kpiokr-and-formulas-library) Application rationalization rate (lagging; share of estate retired, consolidated, or replaced), [M-11](#7-kpiokr-and-formulas-library) Technical debt remediation (leading; debt burned down across the estate), [M-01](#7-kpiokr-and-formulas-library) IT spend as % of revenue (lagging; estate cost intensity the work should reduce), [M-12](#7-kpiokr-and-formulas-library) Target-platform migration progress (leading; modernization movement to target platforms).

**Anti-patterns.** Endless modernization in flight with nothing decommissioned, so the estate grows and cost compounds. Modernizing the easy, low-value applications for quick wins while the risky end-of-life core is untouched. No retirement pipeline, so every legacy system is debated case by case under sponsor pressure.

**Practice drill (30-60 days).** Identify three redundant or end-of-life applications and drive at least one to a committed decommission date with a named owner. Document the run-cost and risk reduction the retirement delivers.

**Try this next week:** Pull the share of your estate on unsupported or end-of-life technology; if that exposure number is not known, that is the first gap to close.

---

##### C-08 Data, Analytics and AI Enablement

**Definition.** Builds the governed data foundation and analytics and AI capability (data management, AI strategy, model and AI risk) in partnership with the CDO and CAIO, so the enterprise can act on data responsibly and turn it into realized value. AI regulatory obligations are cross-referenced to [C-13](#c-13-governance-compliance-and-regulatory-fluency) and Section 10. Weighting: strongly transform-the-business; the governance component is balanced.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates data governance and quality management for key domains (DAMA-aligned [[10]](#14-references)); deploys analytics and AI use cases; measures data quality for critical domains. |
| Advanced | Assesses and lifts data management maturity systematically [[11]](#14-references); shortens the path from validated model to production; brings AI use cases under formal governance aligned to NIST AI RMF [[14]](#14-references) and ISO/IEC 42001 [[16]](#14-references). |
| Expert | Deployed AI and analytics use cases deliver measured business value, not just accuracy; AI governance coverage approaches full across material use cases; data and AI risk is managed without throttling delivery [[15]](#14-references). |
| World-Class | Data is a governed, trusted enterprise asset that compounds in value; AI is deployed at scale with value and risk both managed; full governance coverage is achieved with governance acting as an enabler of speed, not a brake. |

**Evidence signals.** Data governance operating model with domain ownership; data quality and governance maturity trend for critical domains; AI use-case value register with realized benefits; AI governance inventory and coverage by risk tier; clean outcomes on AI-related audits or regulatory reviews.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): [M-13](#7-kpiokr-and-formulas-library) Data quality and governance maturity (leading; trust in the data foundation), [M-14](#7-kpiokr-and-formulas-library) AI governance coverage (leading; share of AI use cases under formal oversight), [M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate (lagging; do AI and analytics initiatives meet target outcomes), [M-07](#7-kpiokr-and-formulas-library) Digital revenue contribution (lagging; data and AI translated into business growth).

**Anti-patterns.** AI pilots reported on model accuracy with no line to business value, so the board cannot tell which use cases pay. Governance bolted on after deployment, leaving material AI systems outside oversight until an incident or audit. Treating data quality as a project that ends, rather than a maturity that must be sustained for critical domains.

**Practice drill (30-60 days).** Take your three most-cited AI or analytics use cases and attach a realized-value figure to each, validated by the business owner. Where value cannot be evidenced, mark the use case for review.

**Try this next week:** Inventory your AI use cases and mark which are under formal governance; the uncovered share is your AI governance coverage baseline and likely your largest near-term risk.


#### Domains C and D: Delivery, Operations, Sourcing, Governance, Risk and People

Domain C (Delivery, Operations and Sourcing) covers how technology actually ships, runs,
and is supplied: the delivery engine and engineering culture ([C-09](#c-09-delivery-operating-model-and-engineering-culture)), the service that
keeps the enterprise running ([C-10](#c-10-it-service-management-and-operational-excellence)), and the partner ecosystem that extends internal
capacity ([C-11](#c-11-sourcing-vendor-and-ecosystem-management)). Domain D (Risk, Governance and People) covers the guardrails and the
human system: protecting and steadying the enterprise ([C-12](#c-12-cybersecurity-technology-risk-and-resilience)), holding decision rights and
regulatory posture ([C-13](#c-13-governance-compliance-and-regulatory-fluency)), and building the workforce that delivers everything else
([C-14](#c-14-talent-culture-and-org-design)). Together these six competencies turn strategy and architecture into dependable,
governed, well-staffed execution.

KPIs are referenced by ID with a leading or lagging note; formulas live in Section 7 and
are never restated here. Operating-model pattern detail, spans, layers, and benchmarks
live in Section 9; the regulation catalogue lives in Section 10; both are cross-referenced
rather than repeated.

---

##### C-09 Delivery Operating Model and Engineering Culture

Definition: shape how IT is organized and delivers (the shift from project and
plan-build-run toward product and platform), agile and DevOps practice, and the
engineering culture that lifts throughput and quality. Two views coexist and a world-class
CIO chooses by context rather than dogma: the project and plan-build-run view (temporary
funding, fixed scope, work handed across plan, build, and run teams) and the product
operating model view (durable, funded teams that plan, build, and run their own slice).
State both, and the practical implication: projects suit bounded, one-time change, while a
product model suits long-lived capabilities where flow and ownership compound. Scaled-delivery
frameworks such as SAFe [[12]](#14-references) and PMI Disciplined Agile [[13]](#14-references) offer portfolio and product
structures to adapt selectively rather than adopt wholesale.

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs team-level agile or Kanban with visible work-in-progress limits; reports the DORA (DevOps, Four Keys) metrics [[9]](#14-references) for owned teams and can state each definition; removes obvious bottlenecks in a single team's flow. |
| Advanced | Stands up durable product teams with stable funding and explicit ownership; introduces trunk-based development and CI/CD; uses DORA (DevOps, Four Keys) trends [[9]](#14-references) to target the next constraint and retires at least one cross-team handoff per quarter. |
| Expert | Migrates the parts of the estate that fit from a project to a product operating model; aligns funding, architecture, and team topology (stream-aligned and platform teams); stands up platform engineering that measurably lowers team cognitive load; sustains elite DORA (DevOps, Four Keys) bands [[9]](#14-references) across portfolios. |
| World-Class | The operating model is a stated competitive advantage and a talent draw; teams self-improve without central push; funding is governed by outcomes rather than output; the project versus product choice is made deliberately per initiative with evidence. Pattern trade-offs and benchmarks: see Section 9. |

Evidence signals: team-topology map, funding-model documentation, CI/CD adoption rate, a
working internal developer platform, value-stream maps, and live DORA (DevOps, Four Keys)
dashboards [[9]](#14-references).

KPIs/OKRs: [M-15](#7-kpiokr-and-formulas-library) deployment frequency (leading), [M-16](#7-kpiokr-and-formulas-library) lead time for changes (leading), [M-19](#7-kpiokr-and-formulas-library)
flow efficiency and throughput (leading), [M-17](#7-kpiokr-and-formulas-library) change failure rate (lagging), [M-18](#7-kpiokr-and-formulas-library)
failed-deployment recovery time (lagging). An OKR pattern: raise [M-15](#7-kpiokr-and-formulas-library) and [M-16](#7-kpiokr-and-formulas-library) while
holding [M-17](#7-kpiokr-and-formulas-library) inside target, so speed does not buy instability.
Load-bearing citations: DORA (DevOps, Four Keys) Accelerate State of DevOps 2024, Google
Cloud, 2024, accessed 2026-05-29 [[9]](#14-references).

Anti-patterns: relabeling projects as "products" while leaving funding and ownership
unchanged; using the DORA (DevOps, Four Keys) metrics [[9]](#14-references) as individual performance
targets, which invites gaming; running a permanent "transformation" with no defined end
state.

Practice drill (30 to 60 days): pick one value stream, instrument the four keys weekly,
hold a fortnightly flow review, and remove one handoff per cycle.

Try this next week: trace one product's funding to a business outcome and pick a single
approval gate you can remove.

---

##### C-10 IT Service Management and Operational Excellence

Definition: run services reliably at a defined experience level (ITIL incident, problem,
and change practices [[1]](#14-references), aligned to ISO/IEC 20000-1 [[4]](#14-references)) with strong availability, fast
recovery, and both service-level and experience-level agreements. This competency weights
heavily toward run-the-business.

| Level | Observable behaviors |
|---|---|
| Practitioner | Operates incident, request, and change practices per ITIL 4 [[1]](#14-references); meets baseline SLAs; maintains a configuration record for critical services. |
| Advanced | Uses problem management to retire recurring incidents; adds experience-level agreements alongside SLAs; raises change success through change enablement; introduces service-level objectives and error-budget thinking (the SRE bridge to [C-09](#c-09-delivery-operating-model-and-engineering-culture)). |
| Expert | Runs a service management system aligned to ISO/IEC 20000-1 [[4]](#14-references); operates proactively with observability and selective automation of detection and remediation; rehearses major-incident command; a continual-improvement register drives measurable availability and recovery gains. |
| World-Class | Services anticipate demand; self-healing and automated remediation are routine; experience-led agreements tie to business outcomes; unit cost of operations falls while availability holds top-quartile, evidenced in a board-visible reliability report. |

Evidence signals: service catalog, SLA and experience-level reports, problem records with
confirmed elimination, configuration accuracy checks, blameless post-incident reviews, and
availability and recovery trend lines.

KPIs/OKRs: [M-20](#7-kpiokr-and-formulas-library) service availability (lagging), [M-21](#7-kpiokr-and-formulas-library) SLA and XLA attainment (lagging), [M-22](#7-kpiokr-and-formulas-library)
major incident rate and MTTR (lagging), [M-23](#7-kpiokr-and-formulas-library) ITSM change success rate (lagging). Because
all four are lagging, pair them with a leading operational counter (for example detection
lead time) inside the team's own OKRs.
Load-bearing citations: ITIL 4, PeopleCert (Axelos), current generation, accessed
2026-05-29 [[1]](#14-references); ISO/IEC 20000-1:2018, ISO/IEC, accessed 2026-05-29 [[4]](#14-references).

Anti-patterns: SLA theater, where dashboards are green while users are unhappy;
blame-driven postmortems that suppress learning; a configuration database that is a stale
system of record rather than a trusted source.

Practice drill (30 to 60 days): hold blameless post-incident reviews for every SEV1 and
SEV2 for 60 days and track action-item closure to completion.

Try this next week: take the top recurring incident and open a problem record with a named
elimination owner.

---

##### C-11 Sourcing, Vendor and Ecosystem Management

Definition: architect and govern the sourcing mix (employees, managed services,
automation) and the partner ecosystem to realize contracted value and to manage
concentration and lock-in risk. Cost discipline weights toward run-the-business; ecosystem
partnering weights toward transform-the-business. Market and benchmark intelligence is
drawn from advisory sources such as the ISG Index [[41]](#14-references).

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs RFx and contracting to policy; tracks spend and baseline vendor SLAs; maintains a current vendor inventory. |
| Advanced | Builds category strategies; runs structured quarterly business reviews; writes contracts with service credits and outcome terms; manages renewals ahead of expiry; gains basic fourth-party visibility. |
| Expert | Forms strategic partnerships with co-innovation; balances the sourcing mix deliberately across employees, managed services, and automation; tracks realized value against the contracted case; actively manages concentration and lock-in (linked to [C-12](#c-12-cybersecurity-technology-risk-and-resilience) resilience); calibrates against benchmarks such as the ISG Index [[41]](#14-references). |
| World-Class | The ecosystem is a source of speed and differentiation; vendors compete to bring innovation; the portfolio is resilient by provider and geographic diversity; exit and step-in rights are tested, not merely contracted. |

Evidence signals: vendor segmentation, a contract and obligations register, QBR records,
benchmark reports, documented realized value, and tested exit plans.

KPIs/OKRs: [M-25](#7-kpiokr-and-formulas-library) sourcing mix ratio (leading), [M-06](#7-kpiokr-and-formulas-library) cloud cost efficiency or waste percent
(leading), [M-24](#7-kpiokr-and-formulas-library) vendor performance attainment (lagging), [M-01](#7-kpiokr-and-formulas-library) IT spend as a percent of
revenue (lagging, shared with [C-02](#c-02-it-financial-management-and-value-realization) as a cost-intensity anchor).
Load-bearing citations: ISG Index, ISG (Information Services Group), quarterly, accessed
2026-05-29 [[41]](#14-references).

Anti-patterns: awarding on lowest price while lifecycle cost rises; single-vendor lock-in
with no exit plan; "set and forget" contracts with no QBR governance.

Practice drill (30 to 60 days): take the top five vendors by spend and complete a one-page
risk and exit-readiness sheet for each.

Try this next week: identify your single largest concentration risk and write down its exit
trigger.

---

##### C-12 Cybersecurity, Technology Risk and Resilience

Definition: govern technology and cyber risk in partnership with the CISO (peer or report),
own business continuity and disaster recovery, and build operational resilience. This is a
governance and partnership competency referenced through NIST CSF 2.0 [[17]](#14-references) and ISO/IEC
27001:2022 [[18]](#14-references), not a security program re-derived here. It weights toward
run-the-business, while resilience is a board-level concern for both mandates. EU DORA
(Digital Operational Resilience Act) [[25]](#14-references) obligations cross-reference [C-13](#c-13-governance-compliance-and-regulatory-fluency) and Section 10.

| Level | Observable behaviors |
|---|---|
| Practitioner | Understands the NIST CSF 2.0 functions including GOVERN [[17]](#14-references); supports the CISO; tracks coverage of key controls; holds a tested recovery runbook for critical services. |
| Advanced | Maintains a risk register tied to business impact; defines the ISO/IEC 27001:2022 ISMS scope with the CISO [[18]](#14-references); runs tabletop exercises; sets and tests RTO and RPO for tier-1 services; co-owns board risk reporting. |
| Expert | Runs an enterprise resilience program spanning continuity, recovery, and cyber, with scenario-based testing that includes third parties; quantifies risk in business terms; maps EU DORA [[25]](#14-references) and other obligations (see Section 10); recovers tier-1 services within target under live test. |
| World-Class | Resilience is designed in, with continuity and failure testing run routinely; the board is risk-fluent; security enables speed through paved-road controls (linked to [C-09](#c-09-delivery-operating-model-and-engineering-culture)); recovery from real disruption is demonstrated with minimal business impact. |

Evidence signals: risk register, CSF and ISMS posture reports, RTO and RPO test results,
tabletop and red-team findings, third-party resilience attestations, and a board risk pack.

KPIs/OKRs: [M-28](#7-kpiokr-and-formulas-library) security posture, cyber maturity plus critical-vulnerability remediation
time (leading), [M-27](#7-kpiokr-and-formulas-library) operational resilience, RTO and RPO attainment (lagging), [M-26](#7-kpiokr-and-formulas-library) audit
and regulatory findings (lagging, shared with [C-13](#c-13-governance-compliance-and-regulatory-fluency)), [M-20](#7-kpiokr-and-formulas-library) service availability (lagging,
shared with [C-10](#c-10-it-service-management-and-operational-excellence) as the reliability anchor).
Load-bearing citations: NIST CSF 2.0, NIST, 2024, accessed 2026-05-29 [[17]](#14-references); ISO/IEC
27001:2022, ISO/IEC, accessed 2026-05-29 [[18]](#14-references); EU DORA (Digital Operational Resilience
Act, Regulation (EU) 2022/2554), European Union, applies since 2025, accessed 2026-05-29
[[25]](#14-references).

Anti-patterns: treating security as a CISO-only silo with no CIO ownership of risk
acceptance; recovery plans that are never tested under load; compliance-as-security, where
controls exist on paper only.

Practice drill (30 to 60 days): run one cross-functional tabletop covering a cyber event
and an outage, then convert findings into a tracked remediation list.

Try this next week: confirm the RTO and RPO for your single most critical service and the
date it was last tested.

---

##### C-13 Governance, Compliance and Regulatory Fluency

Definition: set IT governance, decision rights, and investment and portfolio
prioritization (informed by COBIT 2019 [[2]](#14-references) and ISO/IEC 38500:2024 [[3]](#14-references)), and stay fluent in
the regulations the CIO must operate under. Compliance weights toward run-the-business. The
specific regulations (EU AI Act, GDPR, EU DORA, NIS2, SEC, accessibility, residency) get
full sector and geography treatment in Section 10 and are cross-referenced here, not
catalogued.

| Level | Observable behaviors |
|---|---|
| Practitioner | Works within governance forums and policies; keeps decision logs; understands applicable obligations at a high level (see Section 10). |
| Advanced | Sets clear decision rights and investment governance per COBIT 2019 [[2]](#14-references); applies the ISO/IEC 38500:2024 Evaluate, Direct, Monitor principles to board oversight [[3]](#14-references); keeps the policy framework current; maintains audit-ready evidence. |
| Expert | Runs governance that accelerates rather than blocks, with risk-based tiered approvals; monitors regulatory change and maps it to controls (see Section 10); delivers clean audits; balances conformance and performance in the COBIT 2019 sense [[2]](#14-references). |
| World-Class | Governance is lightweight and trusted; the organization self-governs to principles; auditors and regulators treat the function as a reference; decisions are fast, transparent, and defensible. |

Evidence signals: enterprise-level decision rights and RACI (structural patterns sit in
[C-09](#c-09-delivery-operating-model-and-engineering-culture) and Section 9), investment-governance records, a policy register, audit results, and a
regulatory-change log mapped to controls.

KPIs/OKRs: [M-14](#7-kpiokr-and-formulas-library) AI governance coverage (leading, shared with [C-08](#c-08-data-analytics-and-ai-enablement)), [M-26](#7-kpiokr-and-formulas-library) audit and
regulatory findings (lagging), [M-03](#7-kpiokr-and-formulas-library) benefits realization rate (lagging, the value side of
investment governance), [M-04](#7-kpiokr-and-formulas-library) portfolio ROI or NPV (lagging).
Load-bearing citations: ISACA COBIT 2019, ISACA, current generation, accessed 2026-05-29
[[2]](#14-references); ISO/IEC 38500:2024, ISO/IEC, 3rd edition 2024, accessed 2026-05-29 [[3]](#14-references).

Anti-patterns: governance theater, where forums rubber-stamp; shadow IT created by
approvals that are too slow; treating compliance as a one-time project rather than a
standing capability.

Practice drill (30 to 60 days): risk-tier and time-box your approval gates for 60 days and
measure decision latency before and after.

Try this next week: pick one slow approval path and define a delegated, risk-based fast lane
for it.

---

##### C-14 Talent, Culture and Org Design

Definition: build the workforce, skills, leadership bench, and culture (a SFIA 9 informed
skills strategy [[6]](#14-references), plus succession, hiring, and engagement), and design the organization
to deliver the operating model. This competency is foundational to both mandates.
Structural operating-model patterns sit in [C-09](#c-09-delivery-operating-model-and-engineering-culture) and Section 9 and are cross-referenced
here.

| Level | Observable behaviors |
|---|---|
| Practitioner | Fills roles to job descriptions; tracks attrition and engagement; uses SFIA 9 [[6]](#14-references) to define roles consistently. |
| Advanced | Maintains a skills inventory and gap analysis via SFIA 9 [[6]](#14-references); runs targeted hiring and upskilling; publishes career paths; manages engagement actively; plans succession for key roles. |
| Expert | Ties a workforce plan to strategy across build, buy, and borrow (linked to [C-11](#c-11-sourcing-vendor-and-ecosystem-management) sourcing); shapes and measures culture deliberately; holds a deep leadership bench; aligns org design to the operating model ([C-09](#c-09-delivery-operating-model-and-engineering-culture)) with healthy spans and layers (see Section 9). |
| World-Class | The function is a talent magnet with a strong, adaptive culture; internal mobility and reskilling run at scale; org redesigns are smooth and frequent; the leadership pipeline is self-sustaining. |

Evidence signals: a SFIA 9 based skills matrix [[6]](#14-references), workforce and succession plans,
engagement and attrition trends, internal-mobility rate, representation data, and
leadership-bench depth.

KPIs/OKRs: [M-30](#7-kpiokr-and-formulas-library) critical-skills and succession coverage (leading), [M-19](#7-kpiokr-and-formulas-library) flow efficiency and
throughput (leading, shared with [C-09](#c-09-delivery-operating-model-and-engineering-culture) as the people-to-output link), [M-29](#7-kpiokr-and-formulas-library) engagement and
regretted attrition (lagging), [M-24](#7-kpiokr-and-formulas-library) vendor performance attainment (lagging, the borrow side
of the workforce mix, shared with [C-11](#c-11-sourcing-vendor-and-ecosystem-management)).
Load-bearing citations: SFIA 9, SFIA Foundation, October 2024, accessed 2026-05-29 [[6]](#14-references).

Anti-patterns: hiring for headcount rather than capability; culture as a poster, where
stated values are not the lived behaviors; using reorganizations as a substitute for fixing
the operating model.

Practice drill (30 to 60 days): build a SFIA 9 skills heatmap [[6]](#14-references) for one critical team,
then identify the top two gaps and a closure plan.

Try this next week: name your top single-point-of-failure role and start a succession
conversation.


### 4) Crosswalk Tables

These tables map the 14 competencies (C-01 to C-14) to four external reference families: two gated executive-leadership instruments (Korn Ferry, Spencer Stuart), one gated analyst body of work (Gartner), and a set of open standards. They let a CIO, a CHRO, and a board connect this framework to instruments their organization may already license.

Integrity protocol for the three gated families (Tables A, B, C): we map ONLY to publicly documented structure (named factors, public role themes, public agenda pillars) and reproduce no proprietary competency definitions, full lists, scoring rubrics, or maturity-level descriptors. Each mapped cell carries a one-line note, a Confidence rating (High, Med, Low), and a provenance tag: `[Public-documented]` (the cited source publicly describes that structure) or `[Inferred]` (a reasoned alignment beyond explicit public text, with a one-line rationale). The two tags are independent of confidence. Where a vendor's public structure does not support a mapping, the cell reads "no public basis" rather than an invented label. Table D maps to openly published frameworks, so those cells are `[Public-documented]` and largely High confidence.

#### Table A: Competency to Korn Ferry Leadership Architect (public structure)

Korn Ferry publicly describes the Leadership Architect as four factors (Thought, Results, People, Self), with twelve clusters and a deeper proprietary competency set, plus the stallers and derailers concept [[44]](#14-references). We map at the factor level only: the four factor names are public, but the cluster labels and the proprietary competency definitions are gated, so we do not reproduce them. The vendor publishes no CIO-competency crosswalk, so the per-competency factor assignment is our reading, noted inline. The derailers concept maps to Section 12 (Failure Modes), not to a single competency.

| Competency | Korn Ferry factor (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) Enterprise Technology Strategy and Roadmapping | Thought | Strategy and roadmap setting sit in the Thought factor. | High | [Inferred] vendor names factors only |
| [C-02](#c-02-it-financial-management-and-value-realization) IT Financial Management and Value Realization | Results | Cost-to-value discipline and benefits delivery align to Results. | High | [Inferred] factor fit, no public crosswalk |
| [C-03](#c-03-digital-transformation-and-innovation) Digital Transformation and Innovation | Thought, Results | Vision plus conversion of pilots to outcomes spans both factors. | Med | [Inferred] split across two factors |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | People | Executive influence and trust-building map to the People factor. | High | [Inferred] factor fit, no public crosswalk |
| [C-05](#c-05-enterprise-and-solution-architecture) Enterprise and Solution Architecture | Thought | Technical and systems judgment sits in the Thought factor. | Med | [Inferred] factor fit, no public crosswalk |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) Infrastructure, Cloud and Platform Engineering | Results | Resilient, cost-efficient delivery aligns to Results. | Med | [Inferred] factor fit, no public crosswalk |
| [C-07](#c-07-application-portfolio-management-and-modernization) Application Portfolio Management and Modernization | Results | Rationalization and modernization outcomes align to Results. | Med | [Inferred] factor fit, no public crosswalk |
| [C-08](#c-08-data-analytics-and-ai-enablement) Data, Analytics and AI Enablement | Thought, Results | Foundation-building plus value delivery spans both factors. | Med | [Inferred] split across two factors |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) Delivery Operating Model and Engineering Culture | Results, People | Throughput and engineering culture span both factors. | Med | [Inferred] split across two factors |
| [C-10](#c-10-it-service-management-and-operational-excellence) IT Service Management and Operational Excellence | Results | Reliability and recovery at a defined level align to Results. | High | [Inferred] factor fit, no public crosswalk |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) Sourcing, Vendor and Ecosystem Management | Results, People | Contracted-value realization plus partnering span both factors. | Med | [Inferred] split across two factors |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) Cybersecurity, Technology Risk and Resilience | Results, Self | Risk stewardship plus composure under incident span both factors. | Med | [Inferred] split across two factors |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) Governance, Compliance and Regulatory Fluency | Thought, Results | Decision rights and prioritization span both factors. | Med | [Inferred] split across two factors |
| [C-14](#c-14-talent-culture-and-org-design) Talent, Culture and Org Design | People | Workforce, bench, and culture map to the People factor. | High | [Inferred] factor fit, no public crosswalk |

*Load-bearing citations:* [[44]](#14-references) Korn Ferry, Leadership Architect public structure (four factors, twelve clusters, stallers and derailers), Korn Ferry, current as of 2026, accessed 2026-05-29.

#### Table B: Competency to Spencer Stuart public CIO themes

Spencer Stuart publishes insight articles, not a competency model. Their public CIO commentary centers on a few themes: the CIO's evolution from operator to enterprise strategist and value creator, the CIO-to-board path, and board-readiness behaviors such as executive presence and enterprise framing [[45]](#14-references). We map only to those public themes and use no proprietary archetype names. Where their public commentary does not reach a competency (the deep-engineering and run-the-estate competencies), the cell reads "no public basis".

| Competency | Spencer Stuart public theme | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) Enterprise Technology Strategy and Roadmapping | CIO as enterprise strategist | Central to the operator-to-strategist evolution theme. | Med | [Public-documented] [[45]](#14-references) |
| [C-02](#c-02-it-financial-management-and-value-realization) IT Financial Management and Value Realization | Value-creator framing | Cost-to-value features in the value-creation theme. | Low | [Inferred] implied in role articles, not a discrete theme |
| [C-03](#c-03-digital-transformation-and-innovation) Digital Transformation and Innovation | Digital-growth leadership | The transformation and growth narrative is a core public theme. | Med | [Public-documented] [[45]](#14-references) |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | Board readiness, executive presence | Directly matches the board-readiness and CIO-to-board theme. | High | [Public-documented] [[45]](#14-references) |
| [C-05](#c-05-enterprise-and-solution-architecture) Enterprise and Solution Architecture | no public basis | Architecture is not a distinct Spencer Stuart public CIO theme. | n/a | no public basis |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) Infrastructure, Cloud and Platform Engineering | no public basis | Run-the-estate engineering is below their board-level commentary. | n/a | no public basis |
| [C-07](#c-07-application-portfolio-management-and-modernization) Application Portfolio Management and Modernization | no public basis | Application rationalization is not a named public theme. | n/a | no public basis |
| [C-08](#c-08-data-analytics-and-ai-enablement) Data, Analytics and AI Enablement | Data and AI leadership | Data and AI feature in recent value-creation commentary. | Med | [Inferred] recurs in role commentary, not a stable discrete theme |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) Delivery Operating Model and Engineering Culture | no public basis | Operating-model mechanics are not a public CIO theme. | n/a | no public basis |
| [C-10](#c-10-it-service-management-and-operational-excellence) IT Service Management and Operational Excellence | no public basis | Service operations is not a distinct board-level public theme. | n/a | no public basis |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) Sourcing, Vendor and Ecosystem Management | no public basis | Sourcing strategy is not a named public CIO theme. | n/a | no public basis |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) Cybersecurity, Technology Risk and Resilience | Board-readiness, risk oversight | Cyber and resilience oversight feature in board-readiness commentary. | Med | [Inferred] implied in board-readiness, not CIO-specific |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) Governance, Compliance and Regulatory Fluency | Board-readiness, governance fluency | Governance literacy is part of the board-readiness narrative. | Med | [Inferred] implied in board-readiness, not a discrete theme |
| [C-14](#c-14-talent-culture-and-org-design) Talent, Culture and Org Design | CIO-to-board path, leadership | Building the leadership bench is part of the progression narrative. | Med | [Inferred] implied in progression articles, not a discrete theme |

*Load-bearing citations:* [[45]](#14-references) Spencer Stuart, public CIO-role and board-readiness insights (research and insight hub; specific article URLs rotate), Spencer Stuart, current as of 2026, accessed 2026-05-29.

#### Table C: Competency to Gartner public CIO constructs

Three Gartner constructs are public in framing: the 2026 CIO Agenda "A.R.T." pillars, namely Agile realignment, Risk readiness, and Tenacity [[37]](#14-references); the IT Score function-maturity diagnostic, whose existence and framing are public but whose level descriptors are gated [[38]](#14-references); and Outcome-Driven Metrics (ODM), an approach linking IT metrics to business outcomes whose public framing is documented but whose metric trees are gated [[39]](#14-references). We map to the named public pillars and constructs only. We do not reproduce IT Score level descriptors or ODM metric trees.

| Competency | Gartner construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) Enterprise Technology Strategy and Roadmapping | A.R.T.: Agile realignment | Reprioritizing the plan as conditions shift is the public pillar. | High | [Public-documented] [[37]](#14-references) |
| [C-02](#c-02-it-financial-management-and-value-realization) IT Financial Management and Value Realization | Outcome-Driven Metrics | Spend-to-outcome linkage is the public purpose of ODM. | High | [Public-documented] [[39]](#14-references) |
| [C-03](#c-03-digital-transformation-and-innovation) Digital Transformation and Innovation | A.R.T.: Agile realignment | The public 48% digital-initiative success stat sits in this framing. | High | [Public-documented] [[37]](#14-references) |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | A.R.T.: Tenacity | Persistence with stakeholders through change fits Tenacity. | Med | [Inferred] pillar named, per-competency link inferred |
| [C-05](#c-05-enterprise-and-solution-architecture) Enterprise and Solution Architecture | IT Score (function maturity) | Architecture is a diagnosable function; descriptors gated, not used. | Med | [Inferred] construct public, mapping inferred |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) Infrastructure, Cloud and Platform Engineering | IT Score (function maturity) | Infrastructure is a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| [C-07](#c-07-application-portfolio-management-and-modernization) Application Portfolio Management and Modernization | IT Score (function maturity) | Applications are a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| [C-08](#c-08-data-analytics-and-ai-enablement) Data, Analytics and AI Enablement | A.R.T.: Agile realignment | AI is central to the public 2026 agenda framing. | High | [Public-documented] [[37]](#14-references) |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) Delivery Operating Model and Engineering Culture | A.R.T.: Agile realignment | Reorganizing how IT delivers under change fits the pillar. | Med | [Inferred] pillar named, per-competency link inferred |
| [C-10](#c-10-it-service-management-and-operational-excellence) IT Service Management and Operational Excellence | IT Score (function maturity) | Service management is a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) Sourcing, Vendor and Ecosystem Management | no public basis | No A.R.T. pillar or named public CIO-agenda construct maps cleanly. | n/a | no public basis |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) Cybersecurity, Technology Risk and Resilience | A.R.T.: Risk readiness | Cyber and resilience are the core of the public Risk-readiness pillar. | High | [Public-documented] [[37]](#14-references) |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) Governance, Compliance and Regulatory Fluency | A.R.T.: Risk readiness | Regulatory and governance risk sits inside Risk readiness. | Med | [Inferred] within a named pillar, link inferred |
| [C-14](#c-14-talent-culture-and-org-design) Talent, Culture and Org Design | A.R.T.: Tenacity | Building durable teams aligns to the public Tenacity pillar. | Med | [Inferred] pillar named, per-competency link inferred |

*Load-bearing citations:* [[37]](#14-references) Gartner, 2026 CIO Agenda ("A.R.T."), Gartner, 2026, accessed 2026-05-29; [[38]](#14-references) Gartner, IT Score function-maturity diagnostic (public framing), Gartner, current, accessed 2026-05-29; [[39]](#14-references) Gartner, Outcome-Driven Metrics (public framing), Gartner, current, accessed 2026-05-29.

#### Table D: Competency to open and standards frameworks

These frameworks are openly published, so mappings are `[Public-documented]` and largely High confidence. Cells name the relevant construct: SFIA 9 skills [[6]](#14-references); COBIT 2019 governance (EDM) and management (APO, BAI, DSS, MEA) objectives [[2]](#14-references); ITIL 4 practices [[1]](#14-references); TOGAF 10 ADM phases and architecture domains [[5]](#14-references); ISO/IEC 38500:2024 principles [[3]](#14-references); and MIT CISR operating-model archetypes [[20]](#14-references) where useful. We name the domain or practice family, not every object, to stay within fair use.

| Competency | Open-framework anchor (public) | Confidence | Tag |
|---|---|---|---|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) Enterprise Technology Strategy and Roadmapping | TOGAF 10 ADM Phases A and B [[5]](#14-references); COBIT 2019 APO02 alignment [[2]](#14-references); ISO/IEC 38500 strategy principle [[3]](#14-references) | High | [Public-documented] |
| [C-02](#c-02-it-financial-management-and-value-realization) IT Financial Management and Value Realization | COBIT 2019 EDM02 (benefits) and APO06 (budget and cost) [[2]](#14-references); SFIA 9 financial-management skills [[6]](#14-references) | High | [Public-documented] |
| [C-03](#c-03-digital-transformation-and-innovation) Digital Transformation and Innovation | COBIT 2019 APO04 (managed innovation) [[2]](#14-references); MIT CISR transformation pathways [[20]](#14-references); SFIA 9 innovation skills [[6]](#14-references) | High | [Public-documented] |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) Stakeholder Influence and Executive Communication | COBIT 2019 EDM05 (stakeholder transparency) [[2]](#14-references); SFIA 9 relationship and stakeholder skills [[6]](#14-references) | High | [Public-documented] |
| [C-05](#c-05-enterprise-and-solution-architecture) Enterprise and Solution Architecture | TOGAF 10 ADM phases B, C, D and the four architecture domains [[5]](#14-references); SFIA 9 architecture skills [[6]](#14-references) | High | [Public-documented] |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) Infrastructure, Cloud and Platform Engineering | ITIL 4 deployment and service-availability practices [[1]](#14-references); SFIA 9 systems and infrastructure skills [[6]](#14-references) | High | [Public-documented] |
| [C-07](#c-07-application-portfolio-management-and-modernization) Application Portfolio Management and Modernization | TOGAF 10 ADM Phase C (application architecture) [[5]](#14-references); SFIA 9 portfolio and application skills [[6]](#14-references) | High | [Public-documented] |
| [C-08](#c-08-data-analytics-and-ai-enablement) Data, Analytics and AI Enablement | TOGAF 10 data architecture [[5]](#14-references); SFIA 9 data and AI skills [[6]](#14-references); COBIT 2019 APO14 (managed data) [[2]](#14-references) | High | [Public-documented] |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) Delivery Operating Model and Engineering Culture | MIT CISR operating-model archetypes [[20]](#14-references); SFIA 9 delivery and methods skills [[6]](#14-references) | High | [Public-documented] |
| [C-10](#c-10-it-service-management-and-operational-excellence) IT Service Management and Operational Excellence | ITIL 4 practices (incident, problem, change enablement, service level) [[1]](#14-references); COBIT 2019 DSS domain [[2]](#14-references) | High | [Public-documented] |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) Sourcing, Vendor and Ecosystem Management | ITIL 4 supplier management [[1]](#14-references); COBIT 2019 APO09 and APO10 [[2]](#14-references); SFIA 9 sourcing and supplier skills [[6]](#14-references) | High | [Public-documented] |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) Cybersecurity, Technology Risk and Resilience | COBIT 2019 APO12 (risk), APO13 (security), DSS04 (continuity) [[2]](#14-references); ISO/IEC 38500:2024 (cybersecurity) [[3]](#14-references); SFIA 9 security skills [[6]](#14-references) | High | [Public-documented] |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) Governance, Compliance and Regulatory Fluency | ISO/IEC 38500:2024 six principles [[3]](#14-references); COBIT 2019 EDM and MEA domains [[2]](#14-references); SFIA 9 governance skills [[6]](#14-references) | High | [Public-documented] |
| [C-14](#c-14-talent-culture-and-org-design) Talent, Culture and Org Design | SFIA 9 (the skills framework itself) [[6]](#14-references); COBIT 2019 APO07 (managed human resources) [[2]](#14-references) | High | [Public-documented] |

*Load-bearing citations:* [[2]](#14-references) ISACA, COBIT 2019 (governance EDM and management objective domains), ISACA, 2018/2019, accessed 2026-05-29; [[5]](#14-references) The Open Group, TOGAF Standard 10th Edition (ADM phases and architecture domains), The Open Group, 2022, accessed 2026-05-29; [[6]](#14-references) SFIA Foundation, SFIA 9 (skills framework), SFIA Foundation, 2024, accessed 2026-05-29; [[3]](#14-references) ISO/IEC, ISO/IEC 38500:2024 (governance of IT principles), ISO/IEC, 2024, accessed 2026-05-29; [[1]](#14-references) PeopleCert (Axelos), ITIL 4 (service-management practices), PeopleCert, 2019-2023, accessed 2026-05-29.

How to read these crosswalks: for the gated families, treat a `[Public-documented]` cell as a structural anchor you can defend in public, an `[Inferred]` cell as a reasoned bridge to validate against the licensed instrument before quoting it to the Board, and a "no public basis" cell as an honest gap, not a deficiency in the model. Table D is the load-bearing crosswalk for audit and certification conversations, because every mapping resolves to a published structure.

## Part 2 of 3 — Assessment and Metrics

*Sections 5–7*

### 5) Assessment Rubric and Self-Diagnostics

This section turns the 14 competencies into a scored self-assessment. Score each competency on a single 0 to 4 scale, weight the scores to your mandate and operating model, then convert the gap to a plan. The behavioral anchors below are deliberately generic so they apply across all competencies. When you score a specific competency (C-01 to C-14), read the anchor through that competency's outcomes and the relevant KPI IDs.

#### 5.1 The 0 to 4 scale with behavioral anchors

Each level is defined by what is observably true, not by how skilled someone feels. Score on evidence you could put in front of the Board, not on intent.

| Level | Band | Behavioral anchor (applies across competencies) |
|-------|------|--------------------------------------------------|
| 0 | Absent / ad hoc | No defined approach. Activity is reactive and personality-dependent. No owned metric, no artifact a reviewer could inspect. Outcomes are unpredictable and undefended. |
| 1 | Practitioner (emerging) | A basic approach exists but is inconsistent and locally owned. Some artifacts exist but are stale or siloed. Metrics are tracked occasionally, not targeted. Results vary by team and depend on individual heroics. |
| 2 | Advanced (consistent) | A defined, repeatable approach is in place across most of IT. Artifacts are current and reviewed on a cadence. The competency's primary KPIs are measured against targets and trending the right way. Outcomes are reliable, not yet differentiating. |
| 3 | Expert (integrated) | The approach is integrated with the business, governed, and benchmarked externally. KPIs sit in or near the top quartile of the relevant peer range. The CIO can show cause and effect between actions and business outcomes. Other functions adopt the practice. |
| 4 | World-class (shaping) | Outcomes are top-decile and durable through leadership and market change. The practice is a source of enterprise advantage, is studied or copied by peers, and the CIO shapes the external standard. As an external calibration point, only about one in five delivery organizations reaches the elite tier on the four delivery metrics M-15 to M-18 [[9]](#14-references), so reserve level 4 for evidence at that altitude. |

Scoring rule: a competency cannot score above 2 without a current artifact and a measured KPI, and cannot score 4 on assertion alone. Half-points are allowed (for example 2.5) when a competency is clearly past one anchor but not fully at the next.

#### 5.2 Weighting by mandate and operating model

Equal weighting hides the truth. A run-heavy mandate should reward reliability and cost competencies; a transform-heavy mandate should reward strategy, digital, and data. Assign each competency a weight so the 14 weights sum to 100. Two adjustments drive the weights:

1. Mandate. Use the run-the-business (RtB) versus transform-the-business (TtB) tilt recorded for each competency in the locked competency contract. Run-heavy: lift [C-06](#c-06-infrastructure-cloud-and-platform-engineering), [C-07](#c-07-application-portfolio-management-and-modernization), [C-10](#c-10-it-service-management-and-operational-excellence), [C-12](#c-12-cybersecurity-technology-risk-and-resilience). Transform-heavy: lift [C-01](#c-01-enterprise-technology-strategy-and-roadmapping), [C-03](#c-03-digital-transformation-and-innovation), [C-08](#c-08-data-analytics-and-ai-enablement). Balanced: keep weights close to even with a modest lift on the foundational pair [C-04](#c-04-stakeholder-influence-and-executive-communication) and [C-14](#c-14-talent-culture-and-org-design).
2. Operating model. In a centralized model, weight [C-09](#c-09-delivery-operating-model-and-engineering-culture) and [C-13](#c-13-governance-compliance-and-regulatory-fluency) (decision rights, delivery model) higher. In a federated or business-unit-aligned model, weight [C-04](#c-04-stakeholder-influence-and-executive-communication) (stakeholder influence) and [C-11](#c-11-sourcing-vendor-and-ecosystem-management) (sourcing) higher because coordination and contracts carry more load. In a product-and-platform model, weight [C-09](#c-09-delivery-operating-model-and-engineering-culture), [C-06](#c-06-infrastructure-cloud-and-platform-engineering) (platform engineering), and [C-14](#c-14-talent-culture-and-org-design) higher.

Worked example. Assume a transform-heavy mandate in a federated operating model (the reference default in the style contract). Illustrative weights that sum to 100:

| Competency | Weight | Rationale (one line) |
|------------|-------:|----------------------|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) | 11 | Transform mandate; strategy is the spine |
| [C-02](#c-02-it-financial-management-and-value-realization) | 8 | Value proof funds the transformation |
| [C-03](#c-03-digital-transformation-and-innovation) | 11 | Core of a transform mandate |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) | 10 | Federated model raises influence load |
| [C-05](#c-05-enterprise-and-solution-architecture) | 7 | Architecture enables change |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) | 6 | Run weight, platform enables transform |
| [C-07](#c-07-application-portfolio-management-and-modernization) | 5 | Modernization supports, not lead |
| [C-08](#c-08-data-analytics-and-ai-enablement) | 10 | Data and AI are the transform engine |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) | 7 | Throughput matters; not the headline |
| [C-10](#c-10-it-service-management-and-operational-excellence) | 5 | Run floor, kept stable |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) | 6 | Federated sourcing coordination |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) | 6 | Board-level floor, not the tilt |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) | 4 | Governance present, lighter weight |
| [C-14](#c-14-talent-culture-and-org-design) | 4 | Foundational, modest in this cut |
| Total | 100 | |

Weighted score for a competency is its 0 to 4 score multiplied by its weight. Because the weights sum to 100 and the scale tops out at 4, the maximum weighted total is 400, so the portfolio score is the sum of (score multiplied by weight) across all 14 divided by 400, expressed as a percentage of world-class. Recalibrate weights whenever the mandate or operating model shifts, and record the weighting basis so the Board sees why priorities ranked as they did.

#### 5.3 Competency heatmap template

Fill Current and Target on the 0 to 4 scale, carry Weight from 5.2, compute Gap (Target minus Current), and set Priority from the Priority score, where Priority score = Gap x Weight. Bands are monotonic: High when the Priority score is 12 or above, Med when 6 to 11, Low when below 6. Scores below are illustrative placeholders, replace them.

| ID | Competency | Current | Target | Gap | Weight | Priority |
|----|------------|:------:|:-----:|:---:|:-----:|:-------:|
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) | Enterprise Technology Strategy and Roadmapping | 2 | 4 | 2 | 11 | High |
| [C-02](#c-02-it-financial-management-and-value-realization) | IT Financial Management and Value Realization | 2 | 3 | 1 | 8 | Med |
| [C-03](#c-03-digital-transformation-and-innovation) | Digital Transformation and Innovation | 1 | 3 | 2 | 11 | High |
| [C-04](#c-04-stakeholder-influence-and-executive-communication) | Stakeholder Influence and Executive Communication | 3 | 4 | 1 | 10 | Med |
| [C-05](#c-05-enterprise-and-solution-architecture) | Enterprise and Solution Architecture | 2 | 3 | 1 | 7 | Med |
| [C-06](#c-06-infrastructure-cloud-and-platform-engineering) | Infrastructure, Cloud and Platform Engineering | 3 | 3 | 0 | 6 | Low |
| [C-07](#c-07-application-portfolio-management-and-modernization) | Application Portfolio Management and Modernization | 2 | 3 | 1 | 5 | Low |
| [C-08](#c-08-data-analytics-and-ai-enablement) | Data, Analytics and AI Enablement | 1 | 4 | 3 | 10 | High |
| [C-09](#c-09-delivery-operating-model-and-engineering-culture) | Delivery Operating Model and Engineering Culture | 2 | 3 | 1 | 7 | Med |
| [C-10](#c-10-it-service-management-and-operational-excellence) | IT Service Management and Operational Excellence | 3 | 3 | 0 | 5 | Low |
| [C-11](#c-11-sourcing-vendor-and-ecosystem-management) | Sourcing, Vendor and Ecosystem Management | 2 | 3 | 1 | 6 | Med |
| [C-12](#c-12-cybersecurity-technology-risk-and-resilience) | Cybersecurity, Technology Risk and Resilience | 2 | 4 | 2 | 6 | High |
| [C-13](#c-13-governance-compliance-and-regulatory-fluency) | Governance, Compliance and Regulatory Fluency | 2 | 3 | 1 | 4 | Low |
| [C-14](#c-14-talent-culture-and-org-design) | Talent, Culture and Org Design | 2 | 3 | 1 | 4 | Low |

#### 5.4 Gap-to-goal plan template

For each competency above its priority threshold, complete one row. Keep actions specific and time-boxed, name a single accountable owner, and define evidence as a moved KPI or a delivered artifact, not as effort.

| Competency | Current | Target | Key actions | Owner | Timeframe | Evidence of progress |
|------------|:------:|:-----:|-------------|-------|-----------|----------------------|
| [C-08](#c-08-data-analytics-and-ai-enablement) Data, Analytics and AI Enablement | 1 | 4 | Stand up AI inventory and risk tiering; appoint data product owners; publish data quality baseline | CIO with CDO/CAIO | 2 quarters | [M-14](#7-kpiokr-and-formulas-library) coverage rises; [M-13](#7-kpiokr-and-formulas-library) baseline set and trending |
| [C-03](#c-03-digital-transformation-and-innovation) Digital Transformation and Innovation | 1 | 3 | Fund a ringfenced experiment portfolio; define stage gates; kill or scale at each gate | CIO with BU leaders | 3 quarters | [M-09](#7-kpiokr-and-formulas-library) conversion improves; [M-07](#7-kpiokr-and-formulas-library) contribution defined |
| [C-01](#c-01-enterprise-technology-strategy-and-roadmapping) Enterprise Technology Strategy and Roadmapping | 2 | 4 | Co-author roadmap with business owners; sequence bets; publish a board-facing one-page strategy | CIO | 1 quarter | [M-08](#7-kpiokr-and-formulas-library) success rate trends up; roadmap signed by business |

#### 5.5 Artifacts to review checklist

Use this checklist to gather evidence before scoring. A competency scoring 3 or above must be backed by a current, dated artifact a reviewer could open.

- [ ] IT strategy and the technology roadmap, with explicit links to enterprise strategy
- [ ] Architecture roadmap, standards, and the technical-debt register
- [ ] Portfolio and investment decks, including stage gates and approved business cases
- [ ] Service and reliability reports (availability, incidents, change success)
- [ ] Board and CEO/CFO decks from the last two cycles
- [ ] Value and benefits-realization reports against approved cases
- [ ] Vendor and managed-service scorecards
- [ ] Talent and skills plans, succession map, and engagement results

---

### 6) Interview and Reflection Question Bank

Use these as interview prompts for a CIO candidate or peer, or as reflection prompts for your own self-assessment. Each competency carries targeted questions (behavioral, situational, and case), markers of a strong answer, red flags, and the evidence to request. Reference the named KPI IDs when probing, and ask the respondent to show how they moved the metric, not just that they track it.

#### C-01 Enterprise Technology Strategy and Roadmapping

1. Walk me through your current technology roadmap. How is it sequenced, and who owns each bet with you?
2. Describe a time enterprise strategy shifted and you had to re-cut the roadmap. What did you keep, kill, and add?
3. Case: the CEO wants a three-year plan in two weeks. How do you produce something credible and not just a wish list?
4. How do you decide which bets are funded versus parked? What is your test for a defensible bet?
5. How do you measure whether the strategy is working, and which signal moves first?

What a great answer includes:
- Roadmap co-owned with named business sponsors, not authored for them.
- Explicit sequencing and trade-off logic tied to outcomes (references [M-08](#7-kpiokr-and-formulas-library), [M-01](#7-kpiokr-and-formulas-library)).
- A leading signal watched before lagging results land.

Red-flag answers:
- A technology shopping list with no business owners or outcomes.
- "The strategy never changed" or no example of being wrong.

Evidence to request:
- The current roadmap and a board-facing one-page strategy.
- Minutes or sign-off showing joint business ownership.

#### C-02 IT Financial Management and Value Realization

1. How is your IT spend split across run, grow, and transform, and how has that mix moved ([M-02](#7-kpiokr-and-formulas-library))?
2. Tell me about a business case where you proved benefits after the fact. What did [M-03](#7-kpiokr-and-formulas-library) show?
3. Case: the CFO says IT is too expensive. How do you respond with data in one meeting?
4. How do you use TBM or FinOps to connect spend to business outcomes?
5. Where have you cut unit cost ([M-05](#7-kpiokr-and-formulas-library)) or cloud waste ([M-06](#7-kpiokr-and-formulas-library)), and by how much?
6. What do you do when promised benefits do not materialize?

What a great answer includes:
- Transparent cost-to-value view, spend mapped to outcomes ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library)).
- A real benefits-realization story with numbers, including a miss owned.
- FinOps or TBM used as a discipline, not a label.

Red-flag answers:
- Benefits "assumed realized" at go-live, never re-checked.
- Cost talked about only as budget, never as unit economics.

Evidence to request:
- A benefits-realization report against approved cases.
- The run/grow/transform spend breakdown.

#### C-03 Digital Transformation and Innovation

1. How is your innovation portfolio funded and governed? What are the stage gates?
2. Tell me about a pilot you killed. What signal triggered it?
3. Case: a promising AI pilot stalls at production. Diagnose and act.
4. What share of funded experiments reach production and deliver value ([M-09](#7-kpiokr-and-formulas-library))?
5. How do you measure digital revenue contribution ([M-07](#7-kpiokr-and-formulas-library)) in your context?
6. How do you protect experimental funding from being raided for run work?

What a great answer includes:
- A governed portfolio with gates and a real kill discipline.
- Pilots converted to measured revenue or cost outcomes ([M-09](#7-kpiokr-and-formulas-library), [M-07](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library)).
- Funding ringfenced and defended.

Red-flag answers:
- Innovation theater: many pilots, no production conversions.
- "We never kill anything" or no measured outcome.

Evidence to request:
- The experiment portfolio with stage-gate decisions.
- Conversion and value figures for the last year.

#### C-04 Stakeholder Influence and Executive Communication

1. How do you measure whether the business sees IT as a partner ([M-31](#7-kpiokr-and-formulas-library))?
2. Tell me about a decision you reversed by influence, not authority.
3. Case: a powerful BU leader is going around IT to buy shadow systems. What do you do?
4. How do you manage demand when requests exceed capacity?
5. Describe your last board interaction. What did you ask the directors to decide?
6. When did you lose a room, and what did you change afterward?

What a great answer includes:
- A tracked partner signal ([M-31](#7-kpiokr-and-formulas-library)) with an action taken on it.
- Influence through narrative and credible delivery, not mandate.
- Demand managed transparently, IT positioned as partner not order-taker.

Red-flag answers:
- IT framed as an order-taker or blocker.
- No measure of stakeholder trust; "they like us" with no signal.

Evidence to request:
- A recent board or CEO/CFO deck.
- Business-partner satisfaction results and the follow-up plan.

#### C-05 Enterprise and Solution Architecture

1. How do you set and enforce architecture standards without becoming a bottleneck?
2. Tell me about a major technical-debt decision. How did you prioritize it ([M-11](#7-kpiokr-and-formulas-library))?
3. Case: two divisions want incompatible platforms. How do you resolve it?
4. How do you keep the estate changeable as it grows, and where did an architecture choice of yours age badly?
5. How is architecture governance structured, and where does it sit in delivery?

What a great answer includes:
- Standards that enable speed, with a clear exception path.
- Technical debt governed and burned down deliberately ([M-11](#7-kpiokr-and-formulas-library)).
- Platform strategy that keeps the estate coherent and secure.

Red-flag answers:
- Architecture as an ivory-tower gate that slows everyone.
- Technical debt unmeasured or perpetually deferred.

Evidence to request:
- Architecture standards and the technical-debt register.
- A recent architecture decision record.

#### C-06 Infrastructure, Cloud and Platform Engineering

1. Describe your hybrid or multi-cloud posture and the reasoning behind it.
2. How far has infrastructure-as-code and site-reliability practice penetrated?
3. Case: cloud spend jumped 30% in a quarter. Find the cause and the fix.
4. What is your target-platform migration progress ([M-12](#7-kpiokr-and-formulas-library)), and what is blocking the rest?
5. How does your platform engineering team reduce friction for product teams?
6. Tell me about a reliability or cost trade-off you got wrong.

What a great answer includes:
- Resilient, cost-efficient infrastructure with codified provisioning.
- Migration progress tracked ([M-12](#7-kpiokr-and-formulas-library)) with named blockers.
- Internal platform that demonstrably speeds delivery teams.

Red-flag answers:
- Cloud treated as someone else's data center, no cost discipline.
- "Lift and shift, done" with no optimization or reliability story.

Evidence to request:
- Migration progress and cloud cost-efficiency reporting ([M-06](#7-kpiokr-and-formulas-library), [M-12](#7-kpiokr-and-formulas-library)).
- Platform adoption metrics from product teams.

#### C-07 Application Portfolio Management and Modernization

1. How do you decide what to retire, consolidate, or replace ([M-10](#7-kpiokr-and-formulas-library))?
2. Tell me about a legacy or ERP modernization you led. What was the business outcome?
3. Case: a critical legacy system is end-of-life but business-critical. Plan the path.
4. How do you measure business fit of the application estate, and where did a rationalization decision backfire?
5. How do you fund modernization without a big-bang program?

What a great answer includes:
- A live rationalization rate with real retirements ([M-10](#7-kpiokr-and-formulas-library)).
- Modernization tied to cost, risk, and business-fit outcomes.
- Incremental funding, not a single high-risk program.

Red-flag answers:
- Estate growing unchecked; nothing ever retired.
- Modernization justified by technology alone, no business case.

Evidence to request:
- The application inventory with rationalization status.
- A modernization business case and its realized outcome.

#### C-08 Data, Analytics and AI Enablement

1. How mature is your data foundation, and how do you measure it ([M-13](#7-kpiokr-and-formulas-library))?
2. What share of AI/ML use cases sit under formal governance ([M-14](#7-kpiokr-and-formulas-library))?
3. Case: a business team wants to deploy a high-risk model fast. How do you enable safely?
4. How do you split responsibilities with the CDO or CAIO?
5. Tell me about an analytics or AI use case that delivered measured value.
6. How do you handle model risk and AI risk without freezing the business?

What a great answer includes:
- A governed data foundation with a measured quality baseline ([M-13](#7-kpiokr-and-formulas-library)).
- AI use cases inventoried, risk-tiered, and controlled ([M-14](#7-kpiokr-and-formulas-library)).
- A clear partnership split with the CDO/CAIO, and safe enablement.

Red-flag answers:
- AI experiments with no inventory, risk tiering, or controls.
- Data governance claimed but no quality measurement.

Evidence to request:
- The AI use-case inventory with risk tiers.
- A data quality and governance maturity score.

#### C-09 Delivery Operating Model and Engineering Culture

1. Where are you on the shift from project-and-plan-build-run toward product-and-platform?
2. How do your DORA (DevOps, Four Keys) metrics look: deployment frequency ([M-15](#7-kpiokr-and-formulas-library)), lead time ([M-16](#7-kpiokr-and-formulas-library)), change failure rate ([M-17](#7-kpiokr-and-formulas-library)), recovery time ([M-18](#7-kpiokr-and-formulas-library))?
3. Case: throughput is high but quality is slipping. Diagnose and act.
4. How have you moved [M-16](#7-kpiokr-and-formulas-library) lead time, and what unlocked it?
5. How do you organize teams, and how do spans, layers, and RACI support delivery?
6. Tell me about an engineering-culture change that did not take. Why?

What a great answer includes:
- A deliberate shift toward product and platform, with evidence.
- Balanced delivery metrics, throughput and stability together (M-15 to M-19).
- A specific lever that moved [M-16](#7-kpiokr-and-formulas-library) lead time.

Red-flag answers:
- Speed celebrated while change failure rate ([M-17](#7-kpiokr-and-formulas-library)) climbs unmanaged.
- "Agile" as a label with no flow or stability data.

Evidence to request:
- The current delivery-metric dashboard (M-15 to M-19).
- The operating-model design and team topology.

#### C-10 IT Service Management and Operational Excellence

1. What is your service availability against target ([M-20](#7-kpiokr-and-formulas-library)), and how do you defend it?
2. How do SLAs and experience-level agreements differ in your shop, and how do you attain both ([M-21](#7-kpiokr-and-formulas-library))?
3. Case: a sev-1 outage hits a revenue system at peak. Walk me through the first hour.
4. What is your major-incident rate and MTTR trend ([M-22](#7-kpiokr-and-formulas-library))?
5. How healthy is your change practice, and what is the change success rate ([M-23](#7-kpiokr-and-formulas-library))?
6. Tell me about a recurring problem you eliminated at the root.

What a great answer includes:
- Reliability run to a defined experience level, not just uptime ([M-20](#7-kpiokr-and-formulas-library), [M-21](#7-kpiokr-and-formulas-library)).
- Fast, rehearsed incident response with a falling MTTR ([M-22](#7-kpiokr-and-formulas-library)).
- Problem management that removes root causes, not just symptoms.

Red-flag answers:
- Availability quoted with no experience-level view of the user.
- Repeated major incidents with no problem-management follow-through.

Evidence to request:
- A service and reliability report (M-20 to M-23).
- A recent major-incident post-incident review.

#### C-11 Sourcing, Vendor and Ecosystem Management

1. How is your sourcing mix balanced across FTE, managed services, and automation ([M-25](#7-kpiokr-and-formulas-library))?
2. How do you hold vendors to contracted value ([M-24](#7-kpiokr-and-formulas-library))?
3. Case: a strategic vendor underdelivers but switching is costly. What do you do?
4. How do you manage concentration and lock-in risk in the ecosystem?
5. Tell me about a partnership that created value beyond the contract.
6. Where did a sourcing decision cost you more than expected?

What a great answer includes:
- An intentional sourcing mix tied to capability needs ([M-25](#7-kpiokr-and-formulas-library)).
- Vendors governed to scorecards with real consequences ([M-24](#7-kpiokr-and-formulas-library)).
- Concentration and lock-in risk actively managed.

Red-flag answers:
- Vendors managed by relationship only, no scorecard.
- No view of lock-in or concentration exposure.

Evidence to request:
- Vendor and managed-service scorecards ([M-24](#7-kpiokr-and-formulas-library)).
- The sourcing-mix breakdown and rationale.

#### C-12 Cybersecurity, Technology Risk and Resilience

1. How is your relationship with the CISO structured (peer or report), and how do you divide accountability?
2. What is your security posture and critical-vulnerability remediation time ([M-28](#7-kpiokr-and-formulas-library))?
3. Case: a ransomware attack encrypts a core platform. Lead the response and recovery.
4. How do you test business continuity and disaster recovery against RTO and RPO targets ([M-27](#7-kpiokr-and-formulas-library))?
5. For regulated financial operations, how do you address EU DORA (Digital Operational Resilience Act) obligations? (Cross-reference [C-13](#c-13-governance-compliance-and-regulatory-fluency).)
6. Where did a resilience assumption fail a real test?

What a great answer includes:
- Clear CISO partnership and divided accountability, referencing NIST CSF 2.0.
- Resilience proven by tested RTO/RPO, not paper plans ([M-27](#7-kpiokr-and-formulas-library)).
- Security posture measured and improving ([M-28](#7-kpiokr-and-formulas-library)).

Red-flag answers:
- Security framed as wholly the CISO's problem, not a CIO governance duty.
- Continuity plans never tested under realistic conditions.

Evidence to request:
- The latest continuity/disaster-recovery test results ([M-27](#7-kpiokr-and-formulas-library)).
- Security posture reporting and remediation-time trend ([M-28](#7-kpiokr-and-formulas-library)).

#### C-13 Governance, Compliance and Regulatory Fluency

1. How are IT decision rights and investment prioritization structured (COBIT or ISO/IEC 38500 informed)?
2. How do you stay fluent in the regulations you must operate under? (Catalogue in Section 10.)
3. Case: a new regulation lands with a tight compliance deadline. How do you mobilize?
4. What is your audit and regulatory findings trend, and your closure rate ([M-26](#7-kpiokr-and-formulas-library))?
5. How do you prioritize the investment portfolio when demand exceeds funds ([M-04](#7-kpiokr-and-formulas-library))?
6. Tell me about a governance call that was unpopular but right.

What a great answer includes:
- Clear decision rights and a working prioritization mechanism.
- Findings tracked to closure with a falling trend ([M-26](#7-kpiokr-and-formulas-library)).
- Regulatory fluency that anticipates, not reacts.

Red-flag answers:
- Governance as bureaucracy with no decision-rights clarity.
- Audit findings recurring or closed slowly.

Evidence to request:
- The decision-rights matrix and portfolio prioritization model.
- The audit and regulatory findings register ([M-26](#7-kpiokr-and-formulas-library)).

#### C-14 Talent, Culture and Org Design

1. How do you map and close critical-skills gaps (SFIA-informed)? What is your coverage ([M-30](#7-kpiokr-and-formulas-library))?
2. What is your regretted attrition and engagement trend ([M-29](#7-kpiokr-and-formulas-library))?
3. Case: you must build an AI-capable workforce in a tight market. What is your plan?
4. How deep is your succession bench for critical roles ([M-30](#7-kpiokr-and-formulas-library))?
5. How does your org design support the operating model, and where does it fight it?
6. Tell me about a culture change you led that stuck. What made it durable?

What a great answer includes:
- A skills strategy with measured critical-skills and succession coverage ([M-30](#7-kpiokr-and-formulas-library)).
- Engagement and regretted attrition tracked and acted on ([M-29](#7-kpiokr-and-formulas-library)).
- Org design deliberately aligned to the operating model.

Red-flag answers:
- Talent treated as recruiting only, no skills or succession map.
- Org structure inherited and never questioned against the model.

Evidence to request:
- The skills and succession plan with coverage figures ([M-30](#7-kpiokr-and-formulas-library)).
- Engagement results and the regretted-attrition trend ([M-29](#7-kpiokr-and-formulas-library)).

---


### 7) KPI/OKR and Formulas Library

These 31 metrics (M-01 to M-31) are referenced by ID throughout Section 3 and the competency tables; they are defined once here, in full, so no formula is restated elsewhere.

Citation convention for this section: a bracketed source number ([n], valid range [1] to [49]) appears on a typical range or benchmark only where a credible public figure exists in the master source list. Many operational targets (availability tiers, MTTR, attrition) are organization-specific and have no single authoritative public benchmark; for those the metric is stated qualitatively and tagged [UNVERIFIED - confirm before use], which is the deliberate, honest outcome rather than a stretched citation. The disambiguation rule is observed throughout: M-15 to M-18 are always written as DORA (DevOps, Four Keys) per source [[9]](#14-references), and the unrelated EU regulation is written as EU DORA (Digital Operational Resilience Act) [[25]](#14-references).

Each block carries: name (bold), definition, formula (explicit numerator/denominator or computation), unit, data source, leading or lagging, and a typical range or benchmark with a citation or an [UNVERIFIED] tag.

---

#### Domain A metrics: Business Leadership and Value (C-01 to C-04)

**[M-01](#7-kpiokr-and-formulas-library) IT spend as % of revenue.** Definition: the headline technology cost-intensity ratio for the enterprise.
Formula: total IT spend (run + grow + transform, including labor, vendors, cloud, depreciation) / total enterprise revenue, same period.
Unit: %. Data source: finance system (general ledger) plus a TBM/IT financial-management model [[7]](#14-references) to fully load IT cost; revenue from finance. Lead/lag: lagging.
Typical range: cross-industry IT spend commonly falls in a low-single-digit to high-single-digit percent of revenue, varying sharply by sector (financial services and software run materially higher than asset-heavy industries). The authoritative percent-of-revenue benchmark set (Gartner IT Key Metrics Data) is subscription-gated and was not viewable this session, so a precise universal ratio is [UNVERIFIED - confirm before use]; use your sector cut from that data set or a TBM peer panel [[48]](#14-references) before quoting a number to the Board. McKinsey frames enterprise technology as a large and growing spend line [[40]](#14-references), qualitatively supporting that the ratio rises with digital intensity.

**[M-02](#7-kpiokr-and-formulas-library) Run/Grow/Transform spend mix.** Definition: how the IT budget splits across keeping the lights on (run), incremental growth, and transformation.
Formula: run % = run spend / total IT spend; grow % = grow spend / total IT spend; transform % = transform spend / total IT spend (the three sum to 100%).
Unit: % split. Data source: TBM taxonomy mapping of the IT general ledger [[7]](#14-references); cost pools tagged run/grow/transform. Lead/lag: lagging.
Typical range: many enterprises still spend the majority on run (often well over half), with the strategic intent being to shift share toward grow and transform. The exact split is organization-specific; TBM adopters report this transparency drives reallocation toward innovation [[48]](#14-references). No single public split is authoritative, so a target ratio is [UNVERIFIED - confirm before use]; set it against your own TBM peer cohort.

**[M-03](#7-kpiokr-and-formulas-library) Benefits realization rate.** Definition: the share of promised business-case benefits actually realized.
Formula: realized benefits / benefits committed in approved business cases, measured at a defined post-implementation checkpoint (numerator and denominator in the same currency or benefit unit).
Unit: %. Data source: finance system plus the investment/portfolio management tool that holds approved business cases and post-implementation reviews. Lead/lag: lagging.
Typical range: benefits realization is widely under-tracked, and a substantial share of initiatives fall short of their committed business case. Gartner's public CIO data point that only 48% of digital initiatives meet or exceed their business targets [[37]](#14-references) is a directional proxy for how often promised value is realized. A precise organization-agnostic realization-rate band is [UNVERIFIED - confirm before use].

**[M-04](#7-kpiokr-and-formulas-library) Portfolio ROI / NPV.** Definition: the risk-adjusted return or net present value of the active investment book.
Formula: ROI = (net benefit over the appraisal horizon) / (investment cost); or NPV = sum over t of (cash flow_t / (1 + discount rate)^t) minus initial investment, aggregated across the active portfolio.
Unit: ratio (ROI) or currency (NPV). Data source: finance system and the portfolio management tool; discount rate from the CFO. Lead/lag: lagging.
Typical range: hurdle rates and target returns are set by enterprise finance and vary by risk appetite and cost of capital, so there is no public cross-industry benchmark; [UNVERIFIED - confirm before use]. Govern against your own hurdle rate.

**[M-05](#7-kpiokr-and-formulas-library) Unit cost / cost-per-transaction.** Definition: IT cost per unit of business work delivered.
Formula: IT cost of a service / number of business units processed (for example cost per transaction, per active user, per order, per invoice) over the period.
Unit: currency per unit. Data source: TBM/IT financial-management cost model [[7]](#14-references) for the service cost; business volume from the relevant operational system. Lead/lag: leading.
Typical range: unit cost is meaningful only as an internal trend (downward is the goal as scale and automation improve); absolute values are entirely workload-specific, so a public benchmark is [UNVERIFIED - confirm before use].

**[M-06](#7-kpiokr-and-formulas-library) Cloud cost efficiency (waste %).** Definition: the share of cloud spend that is unused, idle, or unoptimized (a FinOps measure).
Formula: wasted cloud spend (idle, oversized, orphaned, unattached, or committed-but-unused resources) / total cloud spend, same period.
Unit: %. Data source: FinOps tooling and cloud provider cost-and-usage reports, mapped under the FinOps framework [[8]](#14-references). Lead/lag: leading.
Typical range: Flexera's 2025 report finds that estimated wasted cloud spend is falling, even as managing cloud spend remains a top cloud challenge [[42]](#14-references). Self-reported waste has run in roughly the 27% to 32% range across recent industry self-reports (around 27% lately, down from a peak near 32%); the exact percentage is not printed on the cited public page, so treat it as directional (it moves year to year) and confirm against the current report before Board use. Waste reduction is consistently the top FinOps priority [[49]](#14-references).

**[M-07](#7-kpiokr-and-formulas-library) Digital revenue contribution.** Definition: the share of enterprise revenue generated through digital channels, products, or business models.
Formula: revenue from digital channels/products/models / total enterprise revenue, same period.
Unit: %. Data source: finance system with revenue tagged by channel/product; definitions agreed with the CFO and business units. Lead/lag: lagging.
Typical range: highly sector-dependent and definition-sensitive (what counts as digital revenue varies), so a universal benchmark is [UNVERIFIED - confirm before use]. Track the trend and the definition consistently.

**[M-08](#7-kpiokr-and-formulas-library) Digital and AI initiative success rate.** Definition: the share of digital and AI initiatives that meet their predefined target outcomes.
Formula: number of initiatives meeting or exceeding predefined target outcomes / total initiatives assessed in the period.
Unit: %. Data source: portfolio/PMO tooling holding each initiative's predefined success criteria and outcome assessment. Lead/lag: lagging.
Typical range: Gartner's public CIO data point is that 48% of digital initiatives meet or exceed their business targets [[37]](#14-references), a useful directional anchor; define success ex ante to avoid grading on a curve. What counts as a digital-initiative success is itself debated (output delivered versus business outcome realized), so state your definition.

**[M-09](#7-kpiokr-and-formulas-library) Innovation pipeline conversion.** Definition: the share of funded experiments that reach production and deliver measured value.
Formula: experiments reaching production with measured value / total funded experiments entering the pipeline in the period (a funnel conversion).
Unit: %. Data source: innovation/portfolio management tooling tracking the experiment funnel from intake to production. Lead/lag: leading.
Typical range: conversion is expected to be low by design (a portfolio of bets, most of which are killed early); a single public benchmark is not authoritative, so [UNVERIFIED - confirm before use]. Manage the funnel shape, not a single number.

---

#### Domain B metrics: Technology and Architecture (C-05 to C-08)

**[M-10](#7-kpiokr-and-formulas-library) Application rationalization rate.** Definition: the share of the application estate retired, consolidated, or replaced over a period.
Formula: applications retired + consolidated + replaced during the period / total applications in the estate at the start of the period.
Unit: %. Data source: CMDB or application portfolio management (APM) tool holding the authoritative application inventory. Lead/lag: lagging.
Typical range: organization-specific and tied to the maturity of the estate and the modernization mandate; no single public rate is authoritative, so [UNVERIFIED - confirm before use]. Set an annual target against the estate's redundancy profile.

**[M-11](#7-kpiokr-and-formulas-library) Technical debt remediation.** Definition: progress in reducing prioritized technical debt.
Formula: either backlog burndown (remediated debt items / total prioritized debt backlog) or share of engineering effort allocated to debt reduction (debt-remediation effort / total engineering effort) over the period.
Unit: %. Data source: engineering backlog tooling (for example the work-tracking system) and architecture debt register. Lead/lag: leading.
Typical range: McKinsey frames technical debt at roughly 20% to 40% of the value of the technology estate [[40]](#14-references), which sizes the problem rather than the remediation rate; the remediation pace itself is organization-specific, so the target burndown is [UNVERIFIED - confirm before use].

**[M-12](#7-kpiokr-and-formulas-library) Target-platform migration progress.** Definition: the share of workloads or applications moved to the target cloud or platform.
Formula: workloads (or applications) running on the target platform / total workloads (or applications) in scope for migration.
Unit: %. Data source: CMDB/APM and cloud migration tracking; the target-state architecture defines the denominator. Lead/lag: leading.
Typical range: program-specific against a defined migration wave plan; no public benchmark applies, so [UNVERIFIED - confirm before use]. Track against the program's own glide path.

**[M-13](#7-kpiokr-and-formulas-library) Data quality and governance maturity.** Definition: a composite of data quality scores and data-governance maturity.
Formula: composite index combining data quality dimension scores (for example completeness, accuracy, timeliness, consistency, each as conformant records / total records) with a governance maturity rating (DAMA-DMBOK or DCAM informed) [[10]](#14-references)[[11]](#14-references).
Unit: index or score. Data source: data quality tooling and a governance maturity assessment against DAMA-DMBOK [[10]](#14-references) or DCAM [[11]](#14-references). Lead/lag: leading.
Typical range: scored on the chosen model's scale (for example a 1 to 5 maturity rating); there is no single public target value, so [UNVERIFIED - confirm before use]. Use the framework's own level descriptors.

**[M-14](#7-kpiokr-and-formulas-library) AI governance coverage.** Definition: the share of AI and machine-learning use cases under formal governance.
Formula: AI/ML use cases with a completed inventory entry, risk tier, and required controls / total identified AI/ML use cases.
Unit: %. Data source: an AI/model inventory or governance register, structured per NIST AI RMF [[14]](#14-references) and ISO/IEC 42001 [[16]](#14-references). Lead/lag: leading.
Typical range: a maturing discipline; near-complete coverage is the governance aspiration as AI use proliferates, but a public coverage benchmark is [UNVERIFIED - confirm before use]. Drive toward full inventory coverage of identified use cases.

---

#### Domain C metrics: Delivery, Operations and Sourcing (C-09 to C-11)

**[M-15](#7-kpiokr-and-formulas-library) Deployment frequency. DORA (DevOps, Four Keys).** Definition: how often the organization deploys changes to production.
Formula: count of production deployments / unit of time (per day, per week). Often reported as a distribution (median and tail) rather than a single mean.
Unit: count per time. Data source: CI/CD pipeline and deployment tooling. Lead/lag: leading.
Typical range: per the DORA (DevOps, Four Keys) 2024 tiers [[9]](#14-references), elite performers (about 19% of teams in 2024) deploy on demand, multiple times per day; lower tiers deploy weekly to monthly or less often.

**[M-16](#7-kpiokr-and-formulas-library) Lead time for changes. DORA (DevOps, Four Keys).** Definition: the time from code committed to that code running in production.
Formula: timestamp(change live in production) minus timestamp(code committed), aggregated as a median across changes in the period.
Unit: duration. Data source: version control plus CI/CD pipeline (commit and deploy timestamps). Lead/lag: leading.
Typical range: per the DORA (DevOps, Four Keys) tiers [[9]](#14-references), elite teams achieve lead times under one day (often hours), while lower tiers range from weeks to months.

**[M-17](#7-kpiokr-and-formulas-library) Change failure rate. DORA (DevOps, Four Keys).** Definition: the share of deployments that cause a degraded service requiring remediation (hotfix, rollback, patch).
Formula: deployments causing a degraded service needing remediation / total deployments, same period.
Unit: %. Data source: CI/CD pipeline joined to incident/change records (which deployments triggered remediation). Lead/lag: lagging.
Typical range: per the DORA (DevOps, Four Keys) framing [[9]](#14-references), stronger performers keep change failure rate low (a low double-digit percent or better); the report cautions against treating throughput and stability as a trade-off, since elite teams achieve both.

**[M-18](#7-kpiokr-and-formulas-library) Failed-deployment recovery time. DORA (DevOps, Four Keys).** Definition: the time to restore service after a failed deployment.
Formula: timestamp(service restored) minus timestamp(failed deployment detected), aggregated as a median across failures in the period.
Unit: duration. Data source: incident management and CI/CD tooling. Lead/lag: lagging.
Typical range: per the DORA (DevOps, Four Keys) tiers [[9]](#14-references), elite teams restore service in under one hour; lower tiers take a day or longer.

**[M-19](#7-kpiokr-and-formulas-library) Flow efficiency / throughput.** Definition: active work time as a share of total lead time, or delivered units per period.
Formula: flow efficiency = active (value-adding) work time / total lead time (active plus wait time); or throughput = delivered work items (or story points) / period.
Unit: % (flow efficiency) or count (throughput). Data source: value-stream or work-tracking tooling with state timestamps. Lead/lag: leading.
Typical range: flow efficiency is frequently low (a large share of lead time is wait time), so improvement targets are set against your own baseline; a public benchmark is [UNVERIFIED - confirm before use].

**[M-20](#7-kpiokr-and-formulas-library) Service availability.** Definition: uptime of critical services against target (the reliability headline).
Formula: (total scheduled service time minus unplanned downtime) / total scheduled service time, per critical service, over the period.
Unit: %. Data source: monitoring/observability platform and the incident record for downtime. Lead/lag: lagging.
Typical range: targets are commonly expressed in "nines" (for example 99.9% allows about 8.76 hours of downtime per year; 99.99% allows about 52.6 minutes per year). The right target is service-specific and tied to business criticality, so a single universal benchmark is [UNVERIFIED - confirm before use]; set per service in the service catalogue.

**[M-21](#7-kpiokr-and-formulas-library) SLA / XLA attainment.** Definition: the share of service-level and experience-level targets met.
Formula: SLA/XLA targets met / total SLA/XLA targets in scope, over the period (experience-level agreements add user-perceived measures to the technical SLAs).
Unit: %. Data source: ITSM platform (SLA tracking) and experience measurement (surveys, digital experience monitoring) for XLAs. Lead/lag: lagging.
Typical range: most organizations target high attainment (commonly 95% or higher of committed targets met), but the contracted level is organization-specific, so a precise benchmark is [UNVERIFIED - confirm before use].

**[M-22](#7-kpiokr-and-formulas-library) Major incident rate and MTTR.** Definition: the frequency of major incidents and the mean time to restore service.
Formula: major incident rate = count of major (high-severity) incidents / period; MTTR = sum of restore durations / number of incidents.
Unit: count plus duration. Data source: ITSM incident management platform. Lead/lag: lagging.
Typical range: both are driven down over time against an internal baseline; absolute targets depend on service criticality and severity definitions, so a public benchmark is [UNVERIFIED - confirm before use].

**[M-23](#7-kpiokr-and-formulas-library) ITSM change success rate.** Definition: the share of changes implemented without failure or rollback (the ITIL change practice) [[1]](#14-references).
Formula: successful changes (no failure, no rollback, no emergency remediation) / total changes implemented, over the period.
Unit: %. Data source: ITSM change management module [[1]](#14-references). Lead/lag: lagging.
Typical range: mature change practices target a high success rate (commonly the high-90s percent); the exact target is organization-specific, so [UNVERIFIED - confirm before use]. Note this is the ITSM/ITIL view of change quality, complementary to [M-17](#7-kpiokr-and-formulas-library) (the DORA (DevOps, Four Keys) change failure rate for deployments).

**[M-24](#7-kpiokr-and-formulas-library) Vendor performance attainment.** Definition: the share of vendor and managed-service scorecard and SLA targets met.
Formula: vendor scorecard and SLA targets met / total contracted targets, per vendor and aggregated, over the period.
Unit: %. Data source: vendor management / contract management system and the governance scorecard. Lead/lag: lagging.
Typical range: contracted thresholds are negotiated per agreement, so there is no public cross-vendor benchmark; [UNVERIFIED - confirm before use]. Govern against each contract's service credits and targets. The sourcing market context (deal volumes and managed-services demand) is tracked by the ISG Index [[41]](#14-references).

**[M-25](#7-kpiokr-and-formulas-library) Sourcing mix ratio.** Definition: the balance of delivery capacity across internal FTE, managed services, and automation.
Formula: capacity (or cost) attributable to each channel / total delivery capacity (or cost), expressed as an FTE : managed-services : automation ratio.
Unit: ratio. Data source: workforce/resource management plus vendor and automation-platform data. Lead/lag: leading.
Typical range: the target mix is a strategic choice (cost, control, lock-in, and resilience trade-offs) and varies widely, so a benchmark mix is [UNVERIFIED - confirm before use]. Market direction on sourced versus as-a-service capacity is visible in the ISG Index [[41]](#14-references).

---

#### Domain D metrics: Governance, Risk and People (C-12 to C-14)

**[M-26](#7-kpiokr-and-formulas-library) Audit and regulatory findings.** Definition: the count, severity, and closure rate of audit and regulator findings.
Formula: findings logged by severity (count); closure rate = findings closed within target / total findings due, over the period.
Unit: count plus %. Data source: GRC (governance, risk, compliance) tooling and internal audit tracking. Lead/lag: lagging.
Typical range: the target is zero open high-severity findings and timely closure of the rest; absolute counts are organization-specific, so a public benchmark is [UNVERIFIED - confirm before use]. Regulatory scope is set by applicable regimes (see Section 10).

**[M-27](#7-kpiokr-and-formulas-library) Operational resilience (RTO/RPO).** Definition: the share of critical services meeting recovery-time and recovery-point objectives.
Formula: critical services meeting both their recovery-time objective (RTO) and recovery-point objective (RPO) in a test or actual event / total critical services with defined objectives.
Unit: %. Data source: business-continuity and disaster-recovery test records, mapped to the service catalogue. Lead/lag: lagging.
Typical range: RTO and RPO targets are set per service by business impact analysis, so there is no universal value; the aspiration is 100% of critical services meeting their objectives. A public benchmark is [UNVERIFIED - confirm before use]. For EU financial entities, resilience testing and objectives are shaped by EU DORA (Digital Operational Resilience Act) [[25]](#14-references).

**[M-28](#7-kpiokr-and-formulas-library) Security posture.** Definition: cyber maturity and critical-vulnerability remediation time.
Formula: maturity score against NIST CSF 2.0 functions [[17]](#14-references) (a rated assessment) plus mean time to remediate critical vulnerabilities = sum of remediation durations / number of critical vulnerabilities.
Unit: score plus duration. Data source: a NIST CSF 2.0 maturity assessment [[17]](#14-references) and vulnerability management tooling; governed in partnership with the CISO. Lead/lag: leading.
Typical range: maturity is scored on the assessment's scale and remediation time is driven down against an internal baseline and risk appetite; specific public targets are [UNVERIFIED - confirm before use]. Referenced via NIST CSF 2.0 [[17]](#14-references) and ISO/IEC 27001 [[18]](#14-references) rather than re-derived (cybersecurity is a CIO governance and partnership competency).

**[M-29](#7-kpiokr-and-formulas-library) Engagement and regretted attrition.** Definition: the workforce engagement score and the rate of regretted (unwanted) attrition.
Formula: engagement score from the survey instrument; regretted attrition rate = regretted leavers / average headcount, annualized.
Unit: score plus %. Data source: engagement survey platform and HRIS (human resources information system). Lead/lag: lagging.
Typical range: engagement is read against the survey vendor's normative benchmark and regretted attrition against your own trend and labor market; a single public IT-specific figure is [UNVERIFIED - confirm before use]. Broader workforce-skills disruption context is in the WEF Future of Jobs Report 2025 [[22]](#14-references).

**[M-30](#7-kpiokr-and-formulas-library) Critical-skills and succession coverage.** Definition: the share of critical roles with ready successors and required skills covered.
Formula: succession coverage = critical roles with at least one ready-now successor / total critical roles; skills coverage = required critical skills met / required critical skills identified (SFIA informed) [[6]](#14-references).
Unit: %. Data source: talent management / succession planning system and a SFIA-based skills inventory [[6]](#14-references). Lead/lag: leading.
Typical range: the aspiration is full coverage of critical roles and skills; specific public targets are [UNVERIFIED - confirm before use]. Use SFIA 9 [[6]](#14-references) to define the skills denominator consistently.

**[M-31](#7-kpiokr-and-formulas-library) Business-partner satisfaction (IT NPS).** Definition: the satisfaction or net promoter score of business stakeholders toward IT as a partner.
Formula: net promoter score = % promoters minus % detractors (from an 0 to 10 likelihood-to-recommend question), or a mean satisfaction score from a stakeholder survey.
Unit: score or NPS. Data source: a business-stakeholder survey (periodic relationship survey or transactional pulse). Lead/lag: lagging.
Typical range: NPS scales run from -100 to +100; positive and improving is the goal, and the right target is set against your own baseline and any internal-IT survey norms, so a universal benchmark is [UNVERIFIED - confirm before use]. [M-31](#7-kpiokr-and-formulas-library) is the direct signal for [C-04](#c-04-stakeholder-influence-and-executive-communication) (stakeholder influence), with [M-03](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library), [M-21](#7-kpiokr-and-formulas-library), and [M-24](#7-kpiokr-and-formulas-library) as supporting proxies.

Most load-bearing citations for the metric blocks: Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud [[9]](#14-references) (accessed 2026-05-29); Flexera State of the Cloud 2025 [[42]](#14-references) (accessed 2026-05-29); FinOps Foundation State of FinOps 2025 [[49]](#14-references) (accessed 2026-05-29); Gartner 2026 CIO Agenda [[37]](#14-references) (accessed 2026-05-29); McKinsey tech debt [[40]](#14-references) (2020, accessed 2026-05-29).

---

#### Worked example calculations

All input numbers below are illustrative and labeled as such; they are not benchmarks. Only the comparison ranges carry citations.

**Worked example 1: [M-16](#7-kpiokr-and-formulas-library) lead time for changes. DORA (DevOps, Four Keys).**
Illustrative assumptions: for a product team in one month, four representative changes have commit-to-production durations of 3 hours, 9 hours, 30 hours, and 6 hours.
Formula: median of the per-change (production-live time minus commit time).
Ordered durations: 3, 6, 9, 30 hours. Median = (6 + 9) / 2 = 7.5 hours.
Result: median lead time for changes = 7.5 hours. Interpretation: under one day, which aligns with the elite tier in the DORA (DevOps, Four Keys) 2024 results [[9]](#14-references) (about 19% of teams reached elite in 2024).

**Worked example 2: [M-01](#7-kpiokr-and-formulas-library) and [M-02](#7-kpiokr-and-formulas-library), IT spend as a percent of revenue and the run/grow/transform split.**
Illustrative assumptions: enterprise revenue = $2,000,000,000; total IT spend = $120,000,000, split as run = $78,000,000, grow = $30,000,000, transform = $12,000,000.
[M-01](#7-kpiokr-and-formulas-library) formula: total IT spend / revenue = 120,000,000 / 2,000,000,000 = 0.06 = 6.0%.
[M-02](#7-kpiokr-and-formulas-library) formula: run % = 78 / 120 = 65.0%; grow % = 30 / 120 = 25.0%; transform % = 12 / 120 = 10.0% (sums to 100%).
Result: IT spend = 6.0% of revenue; mix = 65% run / 25% grow / 10% transform. Interpretation: the percent-of-revenue figure should be read against your sector cut from the gated Gartner IT Key Metrics data or a TBM peer panel [[48]](#14-references) before Board use, since the cross-industry ratio is [UNVERIFIED - confirm before use]; the run-heavy split signals headroom to reallocate toward transform.

**Worked example 3: [M-06](#7-kpiokr-and-formulas-library) cloud cost efficiency (waste %). FinOps.**
Illustrative assumptions: monthly cloud spend = $4,000,000; identified waste = $640,000 idle/oversized instances + $200,000 orphaned storage and unattached resources + $360,000 committed-but-unused capacity = $1,200,000 total waste.
Formula: wasted cloud spend / total cloud spend = 1,200,000 / 4,000,000 = 0.30 = 30%.
Result: cloud waste = 30%, toward the upper end of the roughly 27% to 32% self-reported range noted above for [M-06](#7-kpiokr-and-formulas-library) (a directional figure). Interpretation: a FinOps optimization backlog targeting rightsizing and commitment coverage is warranted; waste reduction is the leading FinOps priority [[49]](#14-references).

**Worked example 4: [M-03](#7-kpiokr-and-formulas-library) benefits realization rate.**
Illustrative assumptions: a portfolio of completed initiatives committed $50,000,000 in annual benefits in their approved business cases; the post-implementation review measured $36,000,000 realized.
Formula: realized benefits / committed benefits = 36,000,000 / 50,000,000 = 0.72 = 72%.
Result: benefits realization rate = 72%. Interpretation: nearly a third of committed value did not land, consistent with the broad pattern that a meaningful share of initiatives miss their business targets (Gartner reports 48% of digital initiatives meet or exceed targets [[37]](#14-references)). A precise realization-rate benchmark is [UNVERIFIED - confirm before use]; track the trend and tighten business-case discipline.

**Worked example 5: [M-10](#7-kpiokr-and-formulas-library) application rationalization rate.**
Illustrative assumptions: the estate held 800 applications at the start of the year; during the year 40 were retired, 25 were consolidated into other systems, and 15 were replaced by a strategic platform.
Formula: (retired + consolidated + replaced) / starting estate = (40 + 25 + 15) / 800 = 80 / 800 = 0.10 = 10%.
Result: application rationalization rate = 10% for the year. Interpretation: read against the estate's redundancy profile; no universal target exists, so the goal is set internally [UNVERIFIED - confirm before use].

**Worked example 6: [M-20](#7-kpiokr-and-formulas-library) service availability and [M-21](#7-kpiokr-and-formulas-library) SLA attainment.**
Illustrative assumptions ([M-20](#7-kpiokr-and-formulas-library)): a critical service had 43,200 scheduled minutes in a 30-day month and 26 minutes of unplanned downtime.
[M-20](#7-kpiokr-and-formulas-library) formula: (scheduled minutes minus downtime) / scheduled minutes = (43,200 - 26) / 43,200 = 43,174 / 43,200 = 0.99940 = 99.94%.
Result ([M-20](#7-kpiokr-and-formulas-library)): availability = 99.94%, between the 99.9% and 99.99% "nines" targets. The appropriate target is service-specific [UNVERIFIED - confirm before use].
Illustrative assumptions ([M-21](#7-kpiokr-and-formulas-library)): across the service portfolio, 47 of 50 committed SLA and XLA targets were met in the period.
[M-21](#7-kpiokr-and-formulas-library) formula: targets met / total targets = 47 / 50 = 0.94 = 94%.
Result ([M-21](#7-kpiokr-and-formulas-library)): SLA/XLA attainment = 94%, just under a common 95%-plus aspiration; the contracted level is organization-specific [UNVERIFIED - confirm before use].

**Worked example 7: [M-08](#7-kpiokr-and-formulas-library) digital and AI initiative success rate.**
Illustrative assumptions: 30 digital and AI initiatives were assessed against predefined target outcomes; 16 met or exceeded their targets, 14 did not.
Formula: initiatives meeting or exceeding targets / total assessed = 16 / 30 = 0.533 = 53.3%.
Result: digital and AI initiative success rate = 53.3%. Interpretation: modestly above Gartner's public figure that 48% of digital initiatives meet or exceed their business targets [[37]](#14-references), a reasonable directional anchor. Defining success criteria before launch is what makes this metric honest, since what counts as a digital-initiative success is itself contested.

Most load-bearing citations for the worked examples: Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud [[9]](#14-references) (accessed 2026-05-29); Flexera State of the Cloud 2025 [[42]](#14-references) (accessed 2026-05-29); FinOps Foundation State of FinOps 2025 [[49]](#14-references) (accessed 2026-05-29); Gartner 2026 CIO Agenda [[37]](#14-references) (accessed 2026-05-29).

## Part 3 of 3 — Plans, Toolkits and References

*Sections 8–14*

### 8) 90/180-Day Capability Plan

This plan turns the competency model into a sequenced agenda for a CIO entering or resetting a mandate. It assumes the federated/hybrid reference operating model and a balanced run-the-business and transform-the-business posture. Calibrate the pace to your context: a turnaround compresses it, a stable estate lets you invest earlier in transformation.

#### Quick wins (first 30 days)
Spend the first month listening and instrumenting, not restructuring. Concrete moves:
- Run a structured listening tour: CEO, CFO, every business-unit leader, the CISO, the CDO/CAIO, and your direct reports. Capture each stakeholder's definition of success and their single biggest frustration with IT.
- Stand up a baseline scorecard from data you already have: IT spend as a share of revenue ([M-01](#7-kpiokr-and-formulas-library)), the run/grow/transform split ([M-02](#7-kpiokr-and-formulas-library)), service availability and major-incident trend ([M-20](#7-kpiokr-and-formulas-library), [M-22](#7-kpiokr-and-formulas-library)), and current business-partner sentiment ([M-31](#7-kpiokr-and-formulas-library)). A rough baseline beats a perfect one delayed.
- Triage the live risk and delivery picture: open audit and regulator findings ([M-26](#7-kpiokr-and-formulas-library)), at-risk major programs, and any operational-resilience gaps ([M-27](#7-kpiokr-and-formulas-library)).
- Deliver one visible reliability or experience improvement that the business already feels, to buy credibility for the harder work ahead.

#### Foundational enablers (by day 60)
- Publish a value-and-cost transparency view framed in TBM [[7]](#14-references) and FinOps [[8]](#14-references) terms, connecting spend to services and outcomes ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library)). This is the spine of every later board conversation (see Section 11).
- Establish decision rights and an investment/portfolio intake so demand is prioritized, not absorbed ([C-13](#c-13-governance-compliance-and-regulatory-fluency)). Calibrate the portfolio against the run/grow/transform target you will defend with the CFO ([M-02](#7-kpiokr-and-formulas-library)).
- Confirm the architecture and technical-debt baseline ([C-05](#c-05-enterprise-and-solution-architecture)), the application-estate map ([C-07](#c-07-application-portfolio-management-and-modernization)), and the data/AI inventory with its governance coverage ([M-13](#7-kpiokr-and-formulas-library), [M-14](#7-kpiokr-and-formulas-library)).
- Set the operating rhythm and reporting cadence below. Name accountable owners for each competency domain.

#### Systemic changes (90 and 180 days), as a numbered action plan
1. **Reset the operating model toward product and platform** where value density is highest, keeping plan-build-run where it still fits ([C-09](#c-09-delivery-operating-model-and-engineering-culture); pattern trade-offs in Section 9). Stand up the first two or three durable product teams with named business owners.
2. **Rebalance the portfolio** to the agreed run/grow/transform mix ([M-02](#7-kpiokr-and-formulas-library)) and kill or descope low-value work, redirecting funding to the bets on the roadmap ([C-01](#c-01-enterprise-technology-strategy-and-roadmapping), [M-08](#7-kpiokr-and-formulas-library)).
3. **Launch a modernization and rationalization wave**: a prioritized application-retirement and technical-debt program ([M-10](#7-kpiokr-and-formulas-library), [M-11](#7-kpiokr-and-formulas-library)) with funding ring-fenced so it survives the next budget cycle.
4. **Industrialize delivery and reliability**: instrument the DORA (DevOps, Four Keys) metrics (M-15 to M-18), set experience-level alongside service-level targets ([M-21](#7-kpiokr-and-formulas-library)), and close the highest-severity resilience gaps to RTO/RPO ([M-27](#7-kpiokr-and-formulas-library)).
5. **Move AI from pilots to governed value**: a tiered AI use-case inventory under formal governance ([M-14](#7-kpiokr-and-formulas-library), [C-08](#c-08-data-analytics-and-ai-enablement)) with two or three use cases instrumented for realized ROI ([M-09](#7-kpiokr-and-formulas-library)), aligned to the regulatory obligations in Section 10.
6. **Re-architect the sourcing mix** (FTE, managed services, automation) to the target balance ([M-25](#7-kpiokr-and-formulas-library)) and renegotiate the vendor scorecard against contracted value ([M-24](#7-kpiokr-and-formulas-library), [C-11](#c-11-sourcing-vendor-and-ecosystem-management)).
7. **Execute the talent plan** below: close the most acute critical-skills and succession gaps ([M-30](#7-kpiokr-and-formulas-library)) and act on the engagement and regretted-attrition signal ([M-29](#7-kpiokr-and-formulas-library)).

#### Stakeholder map
| Stakeholder | What they need from you | Primary signal |
|-------------|-------------------------|----------------|
| Board / technology committee | Risk assurance, value story, digital-ambition trajectory | [M-26](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library), [M-27](#7-kpiokr-and-formulas-library) |
| CEO | Strategy enablement, growth bets, credible delivery | [M-08](#7-kpiokr-and-formulas-library), [M-07](#7-kpiokr-and-formulas-library) |
| CFO | Cost transparency, benefits proof, portfolio discipline | [M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library) |
| Business-unit leaders | Responsiveness, partnership, outcomes | [M-31](#7-kpiokr-and-formulas-library), [M-21](#7-kpiokr-and-formulas-library) |
| CISO (peer or report) | Aligned risk posture, resilience investment | [M-28](#7-kpiokr-and-formulas-library), [M-27](#7-kpiokr-and-formulas-library) |
| CDO / CAIO | Governed data and AI foundation | [M-13](#7-kpiokr-and-formulas-library), [M-14](#7-kpiokr-and-formulas-library) |
| CHRO | Workforce, skills, org design | [M-29](#7-kpiokr-and-formulas-library), [M-30](#7-kpiokr-and-formulas-library) |

#### Operating rhythm and reporting cadence
- **Weekly:** leadership team on delivery flow, incidents, and at-risk programs.
- **Monthly:** business-relationship reviews with each unit (demand, satisfaction, value); a financial and portfolio review with finance.
- **Quarterly:** board or technology-committee update (Section 11), a portfolio re-prioritization, and a resilience/risk review.
- **CEO/CFO:** a standing monthly CEO touchpoint and a monthly CFO review of spend, benefits realization ([M-03](#7-kpiokr-and-formulas-library)), and the run/grow/transform trajectory ([M-02](#7-kpiokr-and-formulas-library)), feeding the quarterly board deck.

#### Investment and portfolio calibration
Anchor the portfolio to a defensible spend envelope ([M-01](#7-kpiokr-and-formulas-library)) and a target run/grow/transform split ([M-02](#7-kpiokr-and-formulas-library)), then prove benefits against approved cases ([M-03](#7-kpiokr-and-formulas-library)) and report risk-adjusted portfolio return ([M-04](#7-kpiokr-and-formulas-library)). Shift the mix toward grow and transform only as reliability and cost discipline earn the headroom.

#### Talent actions
Map critical roles and successor readiness ([M-30](#7-kpiokr-and-formulas-library)) against the target operating model, act fast on regretted attrition ([M-29](#7-kpiokr-and-formulas-library)), and open the highest-leverage hires (product leadership, platform engineering, data and AI) early, since they gate everything in the numbered plan above ([C-14](#c-14-talent-culture-and-org-design)).

---

### 9) Operating Model Patterns and Benchmarks

This section owns the operating-model benchmark detail that [C-09](#c-09-delivery-operating-model-and-engineering-culture) cross-references. It covers the structural patterns, the delivery-model shift, decision rights, and the budget and team benchmarks a CIO is expected to defend.

#### Structural patterns and trade-offs
| Pattern | Strength | Weakness | Best fit |
|---------|----------|----------|----------|
| Centralized | Scale economies, standards, control, easier compliance | Slow to local needs, can become an order-taker bottleneck | Cost-led mandates, heavy regulation, shared-service core |
| Federated (hybrid) | Balances enterprise standards with local autonomy | Ambiguous decision rights if RACI is weak | The reference default for most multi-unit enterprises |
| Business-unit-aligned | Maximum responsiveness and business ownership | Duplication, fragmented estate, weak leverage | Diversified groups with very different unit economics |
| Product-and-platform | Durable teams, fast flow, clear ownership of outcomes | Demands platform investment and culture change | Digital-intensive businesses; the modern target state |

The federated/hybrid model is the working default (see Section 8). Most enterprises run a blend: a centralized platform and standards core with federated or product-aligned delivery at the edge. MIT CISR's operating-model and "Future Ready" research frames this archetype choice and the pathways between them [[20]](#14-references).

#### Plan-build-run vs the product operating model (both views)
- **Plan-build-run (project-centric):** funds and staffs temporary projects, hands work to a separate run organization. Strong for discrete, bounded change and traditional capital governance; weak on continuity, ownership, and flow.
- **Product operating model:** funds durable, business-owned products end to end, with platform teams providing self-service capability. Strong on flow, ownership, and outcomes; demands platform investment, a funding model that survives annual cycles, and a culture shift ([C-09](#c-09-delivery-operating-model-and-engineering-culture)).
- **Practical implication:** few enterprises flip wholesale. The defensible move is selective: product-and-platform where value density and change rate are high, plan-build-run where work is bounded and stable. State which model governs which estate, and instrument the shift with the DORA (DevOps, Four Keys) metrics (M-15 to M-19).

#### RACI, spans and layers
Make decision rights explicit (architecture standards, investment approval, vendor selection, data and AI governance) using a RACI that names a single accountable owner per decision; ambiguity here is the most common failure of the federated model. On structure, the working heuristic is to widen managerial spans of control and reduce layers between the CIO and the engineer (commonly toward the mid-single-digits in layer count for mid-to-large IT organizations), favoring durable teams over deep hierarchies. Treat specific span and layer targets as design choices, not universal benchmarks. [UNVERIFIED - confirm before use]

#### Budget and team benchmarks
Present all of these as ranges and confirm exact figures against the current source before board use.
- **IT spend as a share of revenue ([M-01](#7-kpiokr-and-formulas-library)):** varies widely by sector, commonly low single digits in asset-heavy industries and higher in information-intensive sectors such as financial services, software, and technology. Use peer-set and sector benchmarks rather than a single cross-industry number, and treat any precise public figure as directional. [[40]](#14-references)[[48]](#14-references) [UNVERIFIED - confirm exact public range before board use]
- **Run/grow/transform split ([M-02](#7-kpiokr-and-formulas-library)):** the persistent pattern is that the majority of spend remains run (keep-the-lights-on), with the strategic objective to shift share toward grow and transform over time. Set your own target and trend it; do not anchor to a fixed cross-industry ratio. [[48]](#14-references) [UNVERIFIED - confirm exact split before board use]
- **FTE-to-contractor ratio:** a deliberate balance of permanent staff for core capability and contingent labor for flex and specialist scarcity; the right ratio is mandate-specific. Trend it as a sourcing-mix signal ([M-25](#7-kpiokr-and-formulas-library)). [UNVERIFIED]
- **Sourcing mix (FTE / managed services / automation):** the structural shift is from staff augmentation toward managed services and as-a-service, with automation absorbing repeatable work. The ISG Index tracks this market trend toward managed and as-a-service sourcing; use it directionally rather than for a specific dollar figure [[41]](#14-references). Govern the mix as [M-25](#7-kpiokr-and-formulas-library) and vendor value as [M-24](#7-kpiokr-and-formulas-library).
- **Cloud cost efficiency:** self-reported cloud waste sits in roughly the 27-32% range in recent industry surveys, which is why FinOps optimization is a standing priority ([M-06](#7-kpiokr-and-formulas-library)) [[42]](#14-references)[[49]](#14-references). Confirm the exact figure before board use.

Load-bearing citations: MIT Sloan CISR, operating-model archetypes and Future Ready research, accessed 2026-05-29 [[20]](#14-references); ISG, ISG Index sourcing benchmark, accessed 2026-05-29 [[41]](#14-references); Flexera, State of the Cloud 2025, accessed 2026-05-29 [[42]](#14-references); TBM Council, State of TBM, accessed 2026-05-29 [[48]](#14-references).

---

### 10) Sector and Geography Modifiers

This section owns the regulation catalogue that [C-13](#c-13-governance-compliance-and-regulatory-fluency) cross-references. The 14 competencies are stable across contexts; what changes is the weighting and the regulatory load. Below, what tightens or loosens by sector, then the regulatory modifiers with status and dates.

#### What tightens or loosens by sector
- **Financial services:** resilience, third-party risk, and governance tighten hardest. EU DORA (Digital Operational Resilience Act) [[25]](#14-references) sets ICT resilience and concentration-risk obligations; cyber and audit scrutiny is intense ([C-12](#c-12-cybersecurity-technology-risk-and-resilience), [C-13](#c-13-governance-compliance-and-regulatory-fluency)). Innovation continues but inside heavy control.
- **Healthcare and life sciences:** privacy, security, and data interoperability dominate. HIPAA [[28]](#14-references) governs health-data privacy and security; US interoperability and info-blocking rules [[29]](#14-references) push data sharing. Validation and patient safety raise the change-control bar ([C-10](#c-10-it-service-management-and-operational-excellence), [C-12](#c-12-cybersecurity-technology-risk-and-resilience)).
- **Critical infrastructure and OT:** availability, safety, and network-and-information-system security tighten. NIS2 [[26]](#14-references) expands in-scope sectors and management accountability in the EU; IT/OT convergence raises resilience stakes ([C-12](#c-12-cybersecurity-technology-risk-and-resilience), [M-27](#7-kpiokr-and-formulas-library)). Change is conservative by design.
- **Retail and consumer:** payment-data security and digital experience lead. PCI DSS v4.0.1 [[30]](#14-references) governs cardholder data; accessibility and customer experience are competitive and legal pressures ([C-10](#c-10-it-service-management-and-operational-excellence), [C-08](#c-08-data-analytics-and-ai-enablement)).
- **Manufacturing:** OT security, supply-chain data, and platform standardization matter most; modernization of legacy and ERP estates is the recurring program ([C-07](#c-07-application-portfolio-management-and-modernization)). Resilience of connected operations rises with digitization.
- **Public sector:** procurement rules, accessibility, and sovereignty tighten. Accessibility obligations (Section 508 [[33]](#14-references), ADA Title II [[34]](#14-references) in the US) and cloud-authorization regimes (such as FedRAMP [[35]](#14-references) in the US) apply; transformation pace is governance-bound ([C-13](#c-13-governance-compliance-and-regulatory-fluency)).

#### Regulatory modifiers (status and dates)
- **EU AI Act (Regulation (EU) 2024/1689) [[23]](#14-references):** phased application. In force 1 August 2024; prohibited-practice bans apply since 2 February 2025; general-purpose AI (GPAI) obligations since 2 August 2025. The high-risk timeline has been deferred by the "Digital Omnibus" [[50]](#14-references) (European Commission proposal 19 November 2025; provisional Council and Parliament agreement 7 May 2026): standalone Annex III high-risk obligations move from 2 August 2026 to 2 December 2027, and high-risk AI embedded in regulated products (Annex I) to 2 August 2028. As of 2026-05-29 this deferral is provisional, pending formal adoption and publication in the Official Journal, so confirm the final text before relying on the 2 December 2027 date. [UNVERIFIED - confirm final adoption before use]
- **GDPR (Regulation (EU) 2016/679) [[24]](#14-references):** the EU data-protection baseline, applicable since 25 May 2018. Governs personal-data processing across all sectors operating in the EU.
- **EU DORA (Digital Operational Resilience Act, Regulation (EU) 2022/2554) [[25]](#14-references):** applies since 17 January 2025 to EU financial entities and their ICT third-party providers. ICT risk management, incident reporting, resilience testing, and third-party oversight.
- **NIS2 Directive (Directive (EU) 2022/2555) [[26]](#14-references):** transposition deadline was 17 October 2024, but uptake is uneven across member states (some still transposing through 2025, with infringement procedures opened). Expands cybersecurity obligations and management accountability across more sectors.
- **US SEC cybersecurity disclosure rules [[27]](#14-references):** effective 5 September 2023. Form 8-K Item 1.05 requires disclosure of a material cyber incident within four business days; Regulation S-K Item 106 requires annual disclosure of risk management, strategy, and governance.
- **Digital accessibility:** the EU Accessibility Act (Directive (EU) 2019/882) [[31]](#14-references) applies from 28 June 2025; WCAG 2.2 is the current W3C Recommendation [[32]](#14-references); US Section 508 [[33]](#14-references) governs federal ICT; ADA Title II's 2024 web rule [[34]](#14-references) phases in for state and local government (large entities by about 24 April 2026).
- **PCI DSS v4.0.1 [[30]](#14-references):** current (June 2024); the future-dated v4.0 requirements became mandatory on 31 March 2025. Applies wherever cardholder data is handled.
- **HIPAA [[28]](#14-references) and US health interoperability [[29]](#14-references):** HIPAA Privacy and Security Rules govern health data (a Security Rule strengthening was proposed but not final as of 2026-05-29); HTI-1, info-blocking enforcement, and TEFCA drive interoperability.
- **Data residency and sovereignty [[36]](#14-references):** a multi-jurisdiction concern shaping cloud and data-platform choices; treat the EU data-strategy framing as orientation and localize the analysis per jurisdiction.

#### UK and APAC highlights
The UK operates UK GDPR alongside domestic data-protection reform that has moved through successive bills aimed at simplification; confirm the specific instrument and its status before reliance [UNVERIFIED - confirm before use]. Across APAC, the broad trend is toward stronger data-protection regimes and data-localization requirements in several major economies; treat this as a directional planning signal and localize per country rather than assuming a single standard [UNVERIFIED - confirm before use].

Load-bearing citations: EU AI Act implementation timeline, accessed 2026-05-29 [[23]](#14-references); EU DORA (Digital Operational Resilience Act), EIOPA, accessed 2026-05-29 [[25]](#14-references); NIS2 Directive, EUR-Lex, accessed 2026-05-29 [[26]](#14-references); US SEC cybersecurity disclosure press release, accessed 2026-05-29 [[27]](#14-references).

---

### 11) Board and Executive Engagement Toolkit

Use these as reusable templates. They connect the competency model and KPI registry to the language the board, CEO, and CFO use. Board engagement mechanics referenced by [C-04](#c-04-stakeholder-influence-and-executive-communication) are detailed here.

#### Quarterly board / technology-committee deck outline
1. **Headline and asks:** the two or three decisions you need, stated first.
2. **Value and cost:** spend trajectory and benefits realized ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library)).
3. **Risk and resilience:** posture, open findings, resilience readiness ([M-28](#7-kpiokr-and-formulas-library), [M-26](#7-kpiokr-and-formulas-library), [M-27](#7-kpiokr-and-formulas-library)).
4. **Delivery and reliability:** flow and stability trend (M-15 to M-19) and availability and experience ([M-20](#7-kpiokr-and-formulas-library), [M-21](#7-kpiokr-and-formulas-library)).
5. **Digital ambition and bets:** initiative success and digital contribution ([M-08](#7-kpiokr-and-formulas-library), [M-07](#7-kpiokr-and-formulas-library)).
6. **People:** critical-skills and engagement signal ([M-30](#7-kpiokr-and-formulas-library), [M-29](#7-kpiokr-and-formulas-library)).
7. **Appendix:** the transparency pack and scenario material below.

#### Value-and-cost transparency pack (TBM / FinOps framed)
A standing pack, framed in TBM [[7]](#14-references) and FinOps [[8]](#14-references) terms, that shows: spend as a share of revenue ([M-01](#7-kpiokr-and-formulas-library)); the run/grow/transform split and its trend ([M-02](#7-kpiokr-and-formulas-library)); benefits realized against approved cases ([M-03](#7-kpiokr-and-formulas-library)); and cloud cost efficiency ([M-06](#7-kpiokr-and-formulas-library)). The message: every dollar maps to a service and an outcome, and value is proven, not asserted.

#### Technology-risk narrative template
Structure the risk story on NIST CSF 2.0 [[17]](#14-references) (Govern, Identify, Protect, Detect, Respond, Recover) and align the board-facing framing to the NACD director cyber-risk oversight principles [[19]](#14-references): here is our posture and maturity ([M-28](#7-kpiokr-and-formulas-library)), here are the top residual risks and their owners, here is our operational-resilience readiness ([M-27](#7-kpiokr-and-formulas-library)) framed against EU DORA (Digital Operational Resilience Act) [[25]](#14-references) expectations where in scope, and here is the trend in audit and regulator findings ([M-26](#7-kpiokr-and-formulas-library)). Tie each material risk to a decision or investment ask.

#### Investment and portfolio narrative
Present the active book as a portfolio: risk-adjusted return or NPV ([M-04](#7-kpiokr-and-formulas-library)), the run/grow/transform allocation ([M-02](#7-kpiokr-and-formulas-library)), and benefits realization ([M-03](#7-kpiokr-and-formulas-library)). Show what you funded, what you stopped, and why, so the board sees active management rather than a wish list.

#### Digital-ambition and maturity story
Tell a trajectory story: current function maturity and target, framed qualitatively with Gartner IT Score [[38]](#14-references) and MIT CISR [[20]](#14-references) (operating-model archetype and transformation pathway), and the digital ambition the bets are meant to deliver ([M-08](#7-kpiokr-and-formulas-library), [M-07](#7-kpiokr-and-formulas-library)). Where the board itself is the audience, reinforce the case that board digital savvy correlates with company performance [[21]](#14-references). Keep maturity descriptors qualitative; the detailed level descriptors are gated.

#### Scenario and tabletop outline
- **Operational-resilience event:** a major outage or cyber incident in a critical service. Walk decision rights, incident command, RTO/RPO performance ([M-27](#7-kpiokr-and-formulas-library)), regulator and disclosure obligations (US SEC [[27]](#14-references), EU DORA [[25]](#14-references) where in scope), and communications. Capture lessons against the resilience plan ([C-12](#c-12-cybersecurity-technology-risk-and-resilience)).
- **Major-program go/no-go:** a stage gate on a large transformation or ERP program. Test the business case and benefits assumptions ([M-03](#7-kpiokr-and-formulas-library)), delivery health (M-15 to M-19), risk and dependency exposure, and a pre-agreed set of stop, continue, or descope criteria so the decision is evidence-based, not sunk-cost driven.

A one-page executive dashboard (an ASCII or simple table summarizing [M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library), [M-20](#7-kpiokr-and-formulas-library), [M-27](#7-kpiokr-and-formulas-library), [M-28](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library), [M-29](#7-kpiokr-and-formulas-library) against target and trend) works well as the standing cover page.

Load-bearing citations: NIST CSF 2.0, NIST, accessed 2026-05-29 [[17]](#14-references); TBM Taxonomy v5.0.1, TBM Council, accessed 2026-05-29 [[7]](#14-references); FinOps Framework 2025, FinOps Foundation, accessed 2026-05-29 [[8]](#14-references); MIT Sloan CISR, accessed 2026-05-29 [[20]](#14-references).

---

### 12) Failure Modes and Anti-Patterns

This section owns the full treatment of the failure modes that Section 2 only previews. Each follows symptom, consequence, corrective move.

- **Keep-the-lights-on with no business value.** Symptom: nearly all spend and attention on run, little on grow or transform ([M-02](#7-kpiokr-and-formulas-library) skewed). Consequence: IT is a cost center the business routes around. Corrective move: rebalance the portfolio and publish a value story tied to outcomes ([M-03](#7-kpiokr-and-formulas-library), [C-02](#c-02-it-financial-management-and-value-realization)).
- **Order-taker IT.** Symptom: IT executes requests without shaping demand or challenging value. Consequence: low partner trust and a fragmented estate. Corrective move: install demand management and decision rights, and measure partner satisfaction ([M-31](#7-kpiokr-and-formulas-library), [C-04](#c-04-stakeholder-influence-and-executive-communication)).
- **Big-bang transformation or ERP failure.** Symptom: a multi-year monolith program with deferred value and rising scope. Consequence: budget overrun, business disruption, abandonment. Corrective move: stage-gate with go/no-go criteria, deliver incrementally, and test benefits assumptions early ([M-03](#7-kpiokr-and-formulas-library), Section 11).
- **Shadow IT and ungoverned SaaS sprawl.** Symptom: business units buy and run technology outside governance, and asset visibility erodes (a pattern Flexera's IT asset-management research tracks [[43]](#14-references)). Consequence: security, compliance, and cost exposure. Corrective move: a sanctioned, fast intake plus a SaaS inventory and governance ([C-13](#c-13-governance-compliance-and-regulatory-fluency), [M-26](#7-kpiokr-and-formulas-library)), making the governed path the easy path.
- **Project-centric instead of product-centric delivery.** Symptom: temporary teams, hand-offs to run, no durable ownership. Consequence: weak flow and continuity. Corrective move: shift high-value estates to product and platform and instrument flow (M-15 to M-19, [C-09](#c-09-delivery-operating-model-and-engineering-culture), Section 9).
- **Unmanaged technical debt.** Symptom: debt accrues invisibly; change slows and risk rises. Consequence: brittle estate, rising cost of change (McKinsey frames tech debt as roughly 20-40% of estate value [[40]](#14-references), confirm before board use). Corrective move: make debt visible, prioritize it, and ring-fence remediation funding ([M-11](#7-kpiokr-and-formulas-library), [C-05](#c-05-enterprise-and-solution-architecture)).
- **Tool and vendor sprawl with lock-in.** Symptom: overlapping tools and concentrated dependence on few vendors. Consequence: wasted spend and weak negotiating leverage. Corrective move: rationalize the portfolio, score vendors against value, and manage concentration risk ([M-24](#7-kpiokr-and-formulas-library), [M-25](#7-kpiokr-and-formulas-library), [C-11](#c-11-sourcing-vendor-and-ecosystem-management)).
- **Activity metrics and dashboard theater.** Symptom: reporting busyness (tickets closed, story points) rather than outcomes. Consequence: misallocated effort and eroded board trust. Corrective move: adopt outcome-driven metrics and report value, not activity ([M-03](#7-kpiokr-and-formulas-library), [M-08](#7-kpiokr-and-formulas-library), [C-02](#c-02-it-financial-management-and-value-realization)).
- **Under-investing in reliability and experience.** Symptom: deferred reliability work; SLAs met on paper while users suffer. Consequence: outages, attrition of goodwill, lost revenue. Corrective move: fund reliability and add experience-level alongside service-level targets ([M-20](#7-kpiokr-and-formulas-library), [M-21](#7-kpiokr-and-formulas-library), [C-10](#c-10-it-service-management-and-operational-excellence)).
- **AI pilot purgatory with no realized ROI.** Symptom: many pilots, little production value, no governance. Consequence: spend without return and rising AI risk. Corrective move: a governed, tiered use-case inventory and a path from pilot to measured value ([M-14](#7-kpiokr-and-formulas-library), [M-09](#7-kpiokr-and-formulas-library), [C-08](#c-08-data-analytics-and-ai-enablement), Section 10).
- **Misaligned operating model.** Symptom: structure, funding, and decision rights contradict the strategy (for example, product ambition on a project funding model). Consequence: friction, slow delivery, accountability gaps. Corrective move: redesign the operating model and RACI to match the mandate ([C-09](#c-09-delivery-operating-model-and-engineering-culture), [C-14](#c-14-talent-culture-and-org-design), Section 9).

---

### 13) Glossary and Abbreviations

- **ADM**: Architecture Development Method; the iterative process at the core of TOGAF [[5]](#14-references).
- **CAIO**: Chief AI Officer; executive accountable for AI strategy, governance, and adoption.
- **CDO**: Chief Data Officer; executive accountable for the data strategy and governance foundation.
- **CISO**: Chief Information Security Officer; leads information security, peer or report to the CIO.
- **COBIT**: Control Objectives for Information and Related Technologies; ISACA's governance and management framework for enterprise IT [[2]](#14-references).
- **DCAM**: Data Management Capability Assessment Model; the EDM Council's data-management maturity model [[11]](#14-references).
- **DAMA-DMBOK**: DAMA International's Data Management Body of Knowledge, the reference for data-management practice [[10]](#14-references).
- **DORA (DevOps, Four Keys)**: DevOps Research and Assessment delivery-performance metrics: deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability [[9]](#14-references).
- **EU DORA (Digital Operational Resilience Act)**: EU regulation on ICT operational resilience for financial entities and their ICT providers [[25]](#14-references).
- **EU AI Act**: Regulation (EU) 2024/1689; the EU's risk-based regulation of artificial intelligence [[23]](#14-references).
- **FinOps**: the operational practice and framework for managing and optimizing cloud and technology spend [[8]](#14-references).
- **ITIL**: the service-management framework of best-practice ITSM processes and practices [[1]](#14-references).
- **ITSM**: IT Service Management; the discipline of designing, delivering, and operating IT services.
- **NIST CSF**: NIST Cybersecurity Framework (version 2.0 adds the Govern function) [[17]](#14-references).
- **NIST AI RMF**: NIST AI Risk Management Framework; functions Govern, Map, Measure, Manage [[14]](#14-references).
- **ODM**: Outcome-Driven Metrics; Gartner's approach linking IT metrics to business outcomes [[39]](#14-references).
- **OKR**: Objectives and Key Results; a goal-setting method pairing an objective with measurable results.
- **RACI**: Responsible, Accountable, Consulted, Informed; a model for assigning decision and task roles.
- **RTO/RPO**: Recovery Time Objective and Recovery Point Objective; the maximum tolerable downtime and data loss for a service.
- **SFIA**: Skills Framework for the Information Age; a global skills and competency framework [[6]](#14-references).
- **SLA**: Service-Level Agreement; a committed level of service (for example, availability) between provider and consumer.
- **SRE**: Site Reliability Engineering; an engineering discipline applying software practice to operations and reliability.
- **TBM**: Technology Business Management; the taxonomy and discipline connecting technology cost to business value [[7]](#14-references).
- **TOGAF**: The Open Group Architecture Framework; an enterprise-architecture framework and method [[5]](#14-references).
- **XLA**: Experience-Level Agreement; a target for the experienced quality of a service, complementing the SLA.
- **Run/grow/transform**: a categorization of IT spend across keeping the business running, growing it, and transforming it ([M-02](#7-kpiokr-and-formulas-library)).


### 14) References

Numbered endnotes, grouped by type. Every citation used in this report resolves to an entry here. All URLs were fetched or resolved live on the access date shown. Where a primary catalogue page (notably iso.org) intermittently blocked automated retrieval, the edition was cross-confirmed against the standards committee listing or another authoritative source. Access date for all entries: 2026-05-29.

#### Standards and frameworks (IT leadership and delivery)

1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4 (accessed 2026-05-29). Current generation; see the Limitations note on the emerging next generation.
2. COBIT 2019, ISACA. https://www.isaca.org/resources/cobit (accessed 2026-05-29). Governance and management of enterprise IT, including the Evaluate, Direct, Monitor (EDM) domain.
3. ISO/IEC 38500:2024, ISO/IEC. https://www.iso.org/standard/81684.html (accessed 2026-05-29). Edition 3, February 2024; corporate governance of IT.
4. ISO/IEC 20000-1:2018, ISO/IEC. https://www.iso.org/standard/70636.html (accessed 2026-05-29). IT service management system requirements.
5. TOGAF Standard, 10th Edition, The Open Group. https://www.opengroup.org/togaf/10thedition (accessed 2026-05-29). Released April 2022; enterprise architecture and the ADM.
6. SFIA 9, SFIA Foundation. https://sfia-online.org/en/sfia-9/sfia-9 (accessed 2026-05-29). October 2024; skills and competency framework.
7. TBM Taxonomy v5.0.1, TBM Council. https://www.tbmcouncil.org/learn-tbm/tbm-taxonomy/ (accessed 2026-05-29). Technology Business Management cost-and-value taxonomy.
8. FinOps Framework 2025 (Scopes / Cloud+), FinOps Foundation. https://www.finops.org/insights/2025-finops-framework/ (accessed 2026-05-29). Extends FinOps to broader technology spend.
9. Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud. https://dora.dev/research/2024/dora-report/ (accessed 2026-05-29). The four delivery metrics plus reliability.
10. DAMA-DMBOK2, DAMA International. https://www.dama.org/cpages/body-of-knowledge (accessed 2026-05-29). Data Management Body of Knowledge, 2nd edition.
11. EDM Council DCAM, EDM Council. https://edmcouncil.org/frameworks/dcam/ (accessed 2026-05-29). Data Management Capability Assessment Model; v3 (2025), v3.1 current point release.
12. SAFe 6.0, Scaled Agile, Inc. https://framework.scaledagile.com/ (accessed 2026-05-29). Scaled agile delivery framework.
13. PMI Disciplined Agile, Project Management Institute. https://www.pmi.org/disciplined-agile (accessed 2026-05-29). Scaled and portfolio agile toolkit.
14. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), January 2023, NIST. https://www.nist.gov/itl/ai-risk-management-framework (accessed 2026-05-29). Voluntary framework structured around Govern, Map, Measure, Manage; the de facto US AI governance baseline cited by reference.
15. NIST AI 600-1, Generative AI Profile, NIST. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (accessed 2026-05-29). July 2024 companion profile.
16. ISO/IEC 42001:2023, ISO/IEC. https://www.iso.org/standard/42001 (accessed 2026-05-29). AI management system, December 2023.
17. NIST CSF 2.0, NIST. https://www.nist.gov/cyberframework (accessed 2026-05-29). Cybersecurity Framework 2.0, February 2024; adds the GOVERN function.
18. ISO/IEC 27001:2022, ISO/IEC. https://www.iso.org/standard/27001 (accessed 2026-05-29). Information security management systems, October 2022.

#### Governance and board

19. NACD Director's Handbook on Cyber-Risk Oversight, National Association of Corporate Directors. https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/2026-cyber-risk-oversight/ (accessed 2026-05-29). Fifth edition (2026), with the Internet Security Alliance.
20. MIT CISR, operating-model archetypes and Future Ready research, MIT Sloan Center for Information Systems Research. https://cisr.mit.edu/ (accessed 2026-05-29). The four operating-model archetypes and four transformation pathways.
21. MIT CISR, digitally savvy boards and executives, MIT Sloan CISR. https://cisr.mit.edu/publication (accessed 2026-05-29). Research linking board digital savvy to performance.
22. WEF Future of Jobs Report 2025, World Economic Forum. https://www.weforum.org/publications/the-future-of-jobs-report-2025/ (accessed 2026-05-29). Skills and technology outlook.

#### Regulators and authorities

23. EU AI Act (Regulation (EU) 2024/1689), European Union. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (accessed 2026-05-29). In force August 2024; phased application, with Annex III high-risk obligations from 2 August 2026 under the base Regulation. High-risk dates would be deferred by the pending Digital Omnibus; see separate entry.
24. GDPR (Regulation (EU) 2016/679), European Union. https://eur-lex.europa.eu/eli/reg/2016/679/oj (accessed 2026-05-29). Applies since 25 May 2018.
25. EU DORA (Digital Operational Resilience Act, Regulation (EU) 2022/2554), European Union. https://www.eiopa.europa.eu/digital-operational-resilience-act-dora_en (accessed 2026-05-29). Applies since 17 January 2025.
26. EU NIS2 Directive (Directive (EU) 2022/2555), European Union. https://eur-lex.europa.eu/eli/dir/2022/2555/oj (accessed 2026-05-29). Transposition deadline 17 October 2024; uneven national transposition.
27. US SEC cybersecurity disclosure rules (2023), US Securities and Exchange Commission. https://www.sec.gov/newsroom/press-releases/2023-139 (accessed 2026-05-29). Form 8-K Item 1.05 and Regulation S-K Item 106.
28. HIPAA, US HHS Office for Civil Rights. https://www.hhs.gov/hipaa/index.html (accessed 2026-05-29). Privacy and Security Rules; a Security Rule update is proposed, not final.
29. US health-data interoperability (ONC/ASTP HTI-1, CMS info-blocking, TEFCA), US HHS. https://www.healthit.gov/topic/information-blocking (accessed 2026-05-29).
30. PCI DSS v4.0.1, PCI Security Standards Council. https://www.pcisecuritystandards.org/document_library/ (accessed 2026-05-29). Future-dated v4.0 requirements mandatory since 31 March 2025.
31. EU Accessibility Act (Directive (EU) 2019/882), European Union. https://eur-lex.europa.eu/eli/dir/2019/882/oj (accessed 2026-05-29). Applies from 28 June 2025.
32. WCAG 2.2 (and 2.1), W3C. https://www.w3.org/TR/WCAG22/ (accessed 2026-05-29). Current web content accessibility guidelines.
33. US Section 508, US GSA. https://www.section508.gov/ (accessed 2026-05-29). Federal ICT accessibility, aligned to WCAG.
34. ADA Title II web rule (2024), US Department of Justice. https://www.ada.gov/resources/2024-03-08-web-rule/ (accessed 2026-05-29). State and local government web and app accessibility.
35. FedRAMP, US GSA. https://www.fedramp.gov/ (accessed 2026-05-29). Federal cloud authorization; FedRAMP 20x modernization underway.
36. Data residency and sovereignty (EU data strategy), European Commission. https://digital-strategy.ec.europa.eu/en/policies/data-act (accessed 2026-05-29). Orientation source on a multi-jurisdiction topic.

#### Research and analyst

37. Gartner 2026 CIO Agenda ("A.R.T."), Gartner. https://www.gartner.com/en/articles/cio-agenda (accessed 2026-05-29). Publicly described pillars: Agile realignment, Risk readiness, Tenacity.
38. Gartner IT Score, Gartner. https://www.gartner.com/en/information-technology/products/it-score (accessed 2026-05-29). Function maturity diagnostic; detailed descriptors gated.
39. Gartner Outcome-Driven Metrics (ODM), Gartner. https://www.gartner.com/en/information-technology/glossary/outcome-driven-metrics (accessed 2026-05-29). Links IT metrics to business outcomes; metric trees gated.
40. McKinsey, tech debt and technology value, McKinsey and Company. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/tech-debt-reclaiming-tech-equity (accessed 2026-05-29). Tech debt framed as a share of the technology estate.
41. ISG Index, Information Services Group. https://isg-one.com/research/isg-index (accessed 2026-05-29). Quarterly sourcing and managed-services benchmark.
42. Flexera 2025 State of the Cloud, Flexera. https://www.flexera.com/about-us/press-center/new-flexera-report-finds-84-percent-of-organizations-struggle-to-manage-cloud-spend (accessed 2026-05-29). Press release announces the Flexera 2025 State of the Cloud report and states that estimated wasted cloud spend is falling; the specific self-reported waste percentage (a directional figure in the roughly 27 to 32 percent range) is not printed on the public page, so confirm the exact number against the current report.
43. Flexera 2025 State of ITAM, Flexera. https://www.flexera.com/ (accessed 2026-05-29). IT asset management trends.

#### Executive-search insights (public only)

44. Korn Ferry Leadership Architect (public structure), Korn Ferry. https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect (accessed 2026-05-29). Public structure described as four factors, twelve clusters, plus stallers and derailers.
45. Spencer Stuart, CIO role and board readiness, Spencer Stuart. https://www.spencerstuart.com/research-and-insight (accessed 2026-05-29). Public insight articles on the CIO role and the route to the boardroom.

#### Industry surveys

46. Foundry State of the CIO 2026, Foundry (an IDG company). https://www.foundryco.com/tools-for-marketers/state-of-the-cio/ (accessed 2026-05-29). CIO role and priorities survey.
47. Deloitte Global Technology Leadership Study, Deloitte. https://www.deloitte.com/us/en/insights/topics/leadership/global-technology-leadership-study.html (accessed 2026-05-29). Formerly the Global CIO Survey.
48. TBM Council State of TBM, TBM Council. https://www.tbmcouncil.org/ (accessed 2026-05-29). Annual TBM adoption benchmark.
49. FinOps Foundation State of FinOps 2025, FinOps Foundation. https://data.finops.org/2025-report/ (accessed 2026-05-29). FinOps priorities and waste-reduction focus.

#### EU AI Act Digital Omnibus (proposed amendment)

50. Digital Omnibus AI Regulation proposal (COM/2025/836), European Commission. https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal (accessed 2026-05-29). Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.


### Limitations and Confidence Note

This framework is a synthesis of public sources, not an audited benchmark study. Read it as a defensible starting point, and verify the items below before you use specific figures or mappings with your Board, CEO, or CFO.

**Most defensible.** The competency architecture (Section 3), the metric definitions and formulas (Section 7), and the open-standards crosswalk (Section 4, Table D) rest on published, primary frameworks (TOGAF, COBIT 2019, ITIL 4, SFIA 9, ISO/IEC 38500:2024, DORA (DevOps, Four Keys)) and are high confidence. The regulation catalogue (Section 10) was verified live against primary sources on 2026-05-29.

**Least defensible.** The proprietary crosswalks (Section 4, Tables A, B, C) map to publicly documented structure only. Most Korn Ferry and Spencer Stuart cells are reasoned alignments tagged `[Inferred]`, because neither firm publishes a CIO-competency crosswalk; validate these against the licensed instrument before quoting them. Benchmark figures (cloud waste, IT spend as a percent of revenue, tech-debt share, the run/grow/transform split) are directional and self-reported; treat them as ranges, not targets, and confirm exact numbers against the cited report.

**Verify before reliance.** First, the EU AI Act high-risk timeline: the deferral to 2 December 2027 (Annex III) and 2 August 2028 (Annex I) comes from the Digital Omnibus, a provisional Council and Parliament agreement dated 7 May 2026 that was not yet adopted in the Official Journal on the access date. Confirm the final text before planning to it. Second, ITIL 4 remains current, but a next generation is emerging; confirm before certification decisions. Worked-example calculations in Section 7 use illustrative assumptions, which are labeled. Where a figure could not be verified, it is tagged `[UNVERIFIED - confirm before use]` rather than estimated.
