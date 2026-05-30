# The World-Class CIO Competency Framework
## Part 1 of 3: Framework and Crosswalks (Sections 1 to 4)

Version v1.0. Date 2026-05-29. This report is delivered in three parts that form one document. KPI identifiers (M-01 to M-31) cited in this part are defined in Part 2, Section 7. Competency identifiers C-01 to C-14 are consistent across all three parts.

---

## Section 1. Cover and Snapshot

**The World-Class CIO Competency Framework**
Version v1.0. Date 2026-05-29.

A structured self-assessment and development instrument for a sitting CIO, built for alignment with the CEO, Board, CFO, and CHRO. It defines fourteen competencies across four domains (C-01 to C-14), references a locked metric registry (M-01 to M-31), and grades proficiency by observable outcomes rather than adjectives.

### What "world-class CIO" means

- Runs technology as a business: every major commitment carries a value case, and benefits are proven against it (C-02; M-03 benefits realization, lagging).
- Co-owns enterprise strategy rather than taking orders: the technology roadmap is set with business leaders and the Board and shapes where the company competes (C-01, C-04).
- Converts digital and AI ambition into realized revenue or cost outcomes, moving initiatives out of pilot purgatory into production value (C-03; M-07, M-08, M-09).
- Delivers as a continuous product-and-platform engine with measured throughput and reliability, not a queue of projects (C-09; DORA (DevOps, Four Keys) metrics M-15 to M-18).
- Governs risk, resilience, and compliance as a peer of the CISO and the regulators, so audits, incidents, and recovery are managed, not feared (C-12, C-13).
- Builds the workforce, leadership bench, and culture the operating model needs, with successors ready and critical skills covered (C-14; M-30 succession coverage, leading).
- Holds executive trust earned through credible delivery and a clear value narrative, measured rather than assumed (C-04; M-31 business-partner satisfaction, lagging).

### Differentiators: what great looks like versus the median

Each line is an observable signal, top-decile versus typical, not a trait.

1. **Value proven, not promised.** Reports realized benefits against approved business cases each cycle (M-03); the median reports activity and spend with no trace back to the case.
2. **Digital and AI initiatives that land.** A majority of initiatives meet or exceed predefined business targets (M-08); the cross-industry benchmark sits near 48 percent, so clearing that bar consistently is the differentiator [37].
3. **Digital revenue visible in the P&L.** Digital channels, products, or models contribute a rising, board-reported share of revenue (M-07); the median cannot separate digital revenue from the rest.
4. **Elite delivery throughput and stability.** Lead time (M-16) and deployment frequency (M-15) sit in the upper tier while change failure rate (M-17) and recovery time (M-18) stay low; roughly 19 percent of teams reached the elite tier in 2024, so sustained elite performance is rare and visible [9].
5. **Reliability the Board can read.** Critical-service availability holds to a top-quartile target with a standing reliability report (M-20, lagging); the median surfaces reliability only after a major incident.
6. **Cost-to-value transparency.** Spend is mapped to outcomes via TBM and FinOps, with unit cost and cloud waste actively driven down (M-01, M-05, M-06); self-reported cloud waste runs in the high-twenties-percent range industry-wide, so a measurably lower figure is the signal [42][49].
7. **An estate that gets simpler.** Applications are retired and consolidated on a published cadence and technical debt is burned down on plan (M-10, M-11); the median estate grows and ages.
8. **Stakeholder trust, measured.** Business-partner satisfaction or IT NPS is tracked and rising (M-31); the median relies on anecdote and the last escalation.
9. **Strategic mandate, recognized.** Peers and the Board treat the CIO as a business leader shaping outcomes; in current survey data a minority of CIOs are seen this way, so the recognition itself is the signal [46].
10. **Talent depth that holds.** Critical roles have ready successors and engagement is high with low regretted attrition (M-29, M-30); the median runs on key-person risk.
11. **Resilience that is exercised.** Recovery-time and recovery-point objectives are met and tested (M-27) and audit and regulatory findings close on time (M-26); the median discovers gaps during the event or the audit.
12. **Above-peer enterprise performance.** Firms that complete genuine digital-business transformation show revenue growth and net margins materially above their industry average, on the order of 17 and 14 percentage points in MIT CISR research [20]; the world-class CIO is a primary engine of that gap.

## Section 2. Executive Summary

### Key findings

- The role has split into run-the-business and transform-the-business mandates, and competency weightings shift with it; the framework flags those shifts per competency rather than assuming one posture.
- Execution, not ambition, is the binding constraint. With roughly 48 percent of digital initiatives meeting or exceeding targets across the market [37], the differentiator is a disciplined value chain from business case to realized benefit (C-01, C-02, C-03; M-03, M-08).
- Delivery performance is now a leadership metric, not an engineering one. The DORA (DevOps, Four Keys) measures (M-15 to M-18) and reliability (M-20) belong on the Board page, and only about 19 percent of teams reach the elite tier [9].
- Cost-to-value transparency is table stakes for credibility. TBM plus FinOps connect spend to outcomes and expose waste (M-01, M-02, M-05, M-06); cloud waste in the high-twenties-percent range is common, so disciplined optimization shows [42][49].
- The CIO increasingly owns AI enablement with the CDO or CAIO, including AI governance coverage (M-14), making C-08 and C-13 fast-rising competencies.
- Trust is an outcome you can measure. Business-partner satisfaction (M-31) and the share of CIOs recognized as strategic business leaders [46] track whether IT has moved from order-taker to partner (C-04).
- Talent and operating-model maturity gate everything else. Without ready successors, covered critical skills (M-30), and an operating model matched to the mandate, the other competencies cannot compound (C-09, C-14).
- Security and resilience are governance and partnership competencies, referenced through NIST CSF 2.0 and ISO/IEC 27001:2022 with the CISO as peer or report, not re-derived as the spine of the role (C-12).

### What changes across scale, operating model, and mandate

Across **scale**, mid-market CIOs run leaner portfolios, broader personal spans, and benchmarks toward the higher end of IT-spend-as-percent-of-revenue ranges, while Fortune 500 CIOs manage federation, decision rights, and concentration risk at far greater complexity; benchmarks are therefore given as ranges, not points. Across **operating model**, the centralized pattern optimizes control and standards, the business-unit-aligned pattern optimizes local responsiveness, the federated pattern balances the two, and the product-and-platform pattern optimizes flow and ownership; each shifts the RACI, spans and layers, and the weighting of C-09. Across **mandate**, a run-the-business tilt raises reliability, cost, and service competencies (C-06, C-10, C-12), while a transform-the-business tilt raises strategy, digital, data and AI, and delivery-operating-model competencies (C-01, C-03, C-08, C-09); most CIOs sit on a spread, and the rubric is meant to be re-weighted to match.

### Scope assumptions (adjustable defaults)

The commissioning CIO did not specify industry, scale, operating model, or mandate, so this framework runs on documented defaults that the reader should adjust to their context:

- **Industry: agnostic.** General and cross-industry; sector-specific tightening lives only in Section 10.
- **Scale: agnostic.** Benchmarks are presented as ranges spanning mid-market to Fortune 500, not single figures.
- **Operating model: all four covered.** Centralized, federated, business-unit-aligned, and product-and-platform, with federated/hybrid as the reference default where one is needed.
- **Mandate: balanced.** A balanced run-the-business and transform-the-business posture, with per-competency notes where the weighting shifts.

Treat each as a dial: set your industry, scale, operating model, and mandate, then re-weight the rubric in Section 5 accordingly.

Failure modes, previewed here and detailed in Section 12, are: keep-the-lights-on with no business value, order-taker IT, big-bang transformation or ERP failure, shadow IT and ungoverned SaaS sprawl, project-centric delivery, AI pilot purgatory, and a misaligned operating model.


## Section 3. CIO Competency Framework

Domain A (Business Leadership and Value) covers how the CIO sets technology direction, runs IT as an investment portfolio, drives digital growth, and commands the executive room. Domain B (Technology and Architecture) covers the engineering substance behind that direction: the reference architecture, the cloud and platform foundation, the application estate, and the data and AI capability. Together they separate CIOs who can articulate intent from those who can also build the machine that delivers it.

A boundary worth stating up front: C-01 owns the "where and why" (the technology vision, the sequenced roadmap, the named bets), while C-03 owns the "build and prove" (executing new digital business models and running the experimentation portfolio that converts pilots into realized outcomes). Setting the roadmap is C-01; graduating a funded experiment into scaled revenue or cost benefit is C-03.

---

### Domain A: Business Leadership and Value

#### C-01 Enterprise Technology Strategy and Roadmapping

**Definition.** Translates enterprise strategy into a coherent, sequenced technology vision, roadmap, and set of bets owned with the business, not for it. This competency governs the "where and why," not the build (see C-03). Weighting: balanced, tilting transform-the-business for bets and digital strategy.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a 12-month roadmap mapped to stated business objectives; can name the sponsoring strategy behind each initiative; refreshes the roadmap on a fixed cadence rather than ad hoc. |
| Advanced | Runs a multi-horizon roadmap (now, next, later) with explicit sequencing logic and dependency mapping; defers or kills initiatives that lose strategic fit and states the diagnosis behind the call [37]. |
| Expert | Frames 3-5 named technology bets with predefined success criteria and review gates; uses MIT CISR operating-model and pathway logic [20] to align the roadmap to enterprise strategy; the roadmap survives a CFO challenge on opportunity cost. |
| World-Class | Sets a technology strategy the board adopts as enterprise strategy, not an IT annex; reallocates capital across horizons as bets pay off or fail; analysts and peers cite the firm's technology stance as a market signal [37][45]. |

**Evidence signals.** Board-endorsed strategy with an explicit point of view; roadmap traceability matrix linking every funded initiative to a business objective; documented bet theses with success criteria and post-review verdicts; CEO and chair referencing the strategy in off-sites; analyst commentary on the firm's technology posture; the rising share of CIOs reporting a primarily strategic remit as context [46].

**KPIs / OKRs.** Reference these locked IDs (formulas live in Section 7; never redefined here): M-01 IT spend as % of revenue (lagging; is direction-setting disciplined against cost intensity), M-08 Digital and AI initiative success rate (lagging; do the chosen bets meet target outcomes), M-07 Digital revenue contribution (lagging; the strategy's growth payoff over time), M-03 Benefits realization rate (lagging; did approved strategic cases deliver).

**Anti-patterns.** A roadmap that is a backlog in disguise, with no sequencing logic or kill criteria. Technology bets with no falsifiable success criteria, so none can ever be judged wrong. A strategy refreshed annually as a slide ritual while quarterly capital allocation ignores it.

**Practice drill (30-60 days).** Take your three largest funded initiatives and write a one-page bet thesis for each: the strategic objective served, the falsifiable success criterion, the review date, and the evidence that would make you stop. Walk all three past your CFO and capture the objections.

**Try this next week:** Pull your funded-initiative list and flag every item that cannot name the strategic objective it serves; that traceability gap is where strategy and roadmap have drifted apart.

---

#### C-02 IT Financial Management and Value Realization

**Definition.** Runs technology as an investment portfolio with transparent cost-to-value, using TBM [7] and FinOps [8] to connect spend to business outcomes and to prove benefits against approved cases. Weighting: cost-discipline metrics tilt run-the-business; value tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Produces a service-level cost view using a TBM taxonomy [7]; tracks budget to actuals; reports unit cost for at least the top cost-driving services. |
| Advanced | Manages the run, grow, and transform spend mix as a steering lever, not an outcome; applies FinOps practice [8] to cloud spend with showback to consuming teams; defends unit-cost trends against external benchmarks [48]. |
| Expert | Operates benefits realization as a closed loop: every approved business case has a named owner and a post-implementation review against benefit targets; reallocates from underperforming investments mid-cycle; drives down cloud waste with FinOps [49]. |
| World-Class | The CFO treats the technology portfolio as a board-grade capital portfolio; cost-to-serve falls year over year while transform capacity rises; benefits realization is trusted enough to gate future funding. |

**Evidence signals.** Service cost transparency report with unit-cost trends; run, grow, and transform mix tracked against a stated target; benefits realization register with post-implementation verdicts; FinOps showback or chargeback with a falling waste figure; CFO attestation that technology spend is among the most transparent in the enterprise; clean audit of capital-versus-operating treatment.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-01 IT spend as % of revenue (lagging; headline cost intensity), M-02 Run/Grow/Transform spend mix (lagging; the deliberate portfolio balance), M-03 Benefits realization rate (lagging; did approved cases hit benefits), M-05 Unit cost / cost-per-transaction (leading; early signal of efficiency), M-06 Cloud cost efficiency, waste % (leading; FinOps discipline). Cross-reference Section 9 for budget benchmarks.

**Anti-patterns.** Declaring victory at go-live and never measuring whether the business case benefits materialized. Treating the run, grow, and transform mix as a number you report rather than a lever you set. Cloud cost reported as a single opaque line with no showback, so no consuming team owns its consumption.

**Practice drill (30-60 days).** Select five business cases approved 6-18 months ago and run a benefits post-mortem against their stated targets. Publish the hit-and-miss verdict to the steering committee and propose one reallocation away from a misser.

**Try this next week:** Ask for the run, grow, and transform split of this year's spend; if no one can state the deliberate target behind it, you have found your first financial-management gap.

---

#### C-03 Digital Transformation and Innovation

**Definition.** Builds and governs an innovation and digital-business portfolio (new models, experimentation, emerging-tech and AI adoption) that converts pilots into realized revenue or cost outcomes. This is the "build and prove" counterpart to C-01's direction-setting. Weighting: strongly transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs time-boxed experiments with explicit hypotheses and kill criteria; ships at least one digital product increment per quarter; tracks which pilots met their predefined target outcomes. |
| Advanced | Operates a staged innovation funnel (explore, validate, scale) with funding gates; retires experiments that fail validation without sunk-cost drag; reports pilot-to-production conversion to the steering committee. |
| Expert | Converts a measurable share of funded experiments into scaled production; builds new digital revenue lines, not just internal efficiencies; partners with business units so the P&L owner co-signs each scale decision [20][47]. |
| World-Class | Digital products contribute a material and growing share of enterprise revenue; the innovation operating model is repeatable and externally benchmarked [37]; the firm crosses from pilots to mainstream on at least one new digital business. |

**Evidence signals.** Experiment portfolio dashboard with hypotheses, gates, and graduation verdicts; digital product launches with adoption and revenue data; pipeline conversion reporting; P&L owners attesting to digital revenue contribution; case studies of experiments both scaled and deliberately killed.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-07 Digital revenue contribution (lagging; the business outcome of transformation), M-08 Digital and AI initiative success rate (lagging; do initiatives meet predefined targets), M-09 Innovation pipeline conversion (leading; share of funded experiments reaching production with measured value), M-03 Benefits realization rate (lagging; realized benefits versus the case made to fund the work).

**Anti-patterns.** An innovation lab that generates demos and prototypes but graduates nothing to production (theatre over throughput). No kill criteria, so failed experiments persist as zombie projects consuming funding. Counting internal efficiency pilots as digital-revenue innovation, inflating the story to the board.

**Practice drill (30-60 days).** Force-rank every active experiment against its own success criterion. Kill the bottom two outright, redirect their funding to the top one, and set an explicit dated graduation gate for the survivors.

**Try this next week:** Pick one stalled prototype and either set it a dated scale-or-kill gate or end it; ambiguity is the enemy of pipeline conversion.

---

#### C-04 Stakeholder Influence and Executive Communication

**Definition.** Earns trust and shapes decisions across the board, CEO, CFO, business-unit leaders, and customers through narrative, demand management, and credible delivery, turning IT from order-taker to partner. Board engagement mechanics are detailed in Section 11 (cross-reference, do not duplicate). Weighting: balanced, foundational to both mandates.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Tailors messages to the audience; runs structured stakeholder updates; translates technical status into business impact without jargon. |
| Advanced | Lands board-grade narratives that drive a decision in the room, not just an FYI; manages a named stakeholder map with a relationship cadence; recovers trust deliberately after a setback. |
| Expert | Is consulted on enterprise decisions beyond technology; reframes contentious trade-offs (risk versus speed, build versus buy) so peers reach consensus; measured business-partner satisfaction rises over successive cycles [44][45]. |
| World-Class | Holds informal proposal and veto power at board level on strategic questions; is the executive peers route disputes through; business advocacy for IT is top-quartile and durable across leadership changes. |

**Evidence signals.** Board materials that prompt decisions, with minutes recording the decision; business-partner satisfaction and NPS trends; 360 feedback from CEO, CFO, and business peers; documented instances of the CIO reframing a stalled decision to consensus; invitations to lead non-technology enterprise initiatives.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-31 Business-partner satisfaction, IT NPS (lagging; the direct trust signal), M-03 Benefits realization rate (lagging; supporting proxy, delivery credibility earns trust), M-08 Digital and AI initiative success rate (lagging; supporting proxy), M-21 SLA / XLA attainment (lagging; supporting proxy, experience underpins advocacy), M-24 Vendor performance attainment (lagging; supporting proxy, partner delivery reflects on IT). Per the registry, M-31 is the direct signal and the rest are proxies.

**Anti-patterns.** Briefing the board in system and project language so directors disengage and defer. Confusing volume of updates with influence: many reports, few decisions moved. Surfacing bad news late or pre-spun, which is the fastest way to forfeit the trust this competency exists to build.

**Practice drill (30-60 days).** Before your next board or executive session, write the single decision you want made and the one-sentence business case for it, then design the whole pack backward from that ask. Afterward, log whether the decision was actually made.

**Try this next week:** Rewrite your next status update to lead with the business outcome and the decision required, and cut every sentence a non-technical director would skip.

---

### Domain B: Technology and Architecture

#### C-05 Enterprise and Solution Architecture

**Definition.** Sets architecture standards, interoperability, and platform strategy (TOGAF-informed [5]) and governs technical debt so the estate stays coherent, secure, and changeable, while enabling rather than blocking delivery. Weighting: balanced; debt management tilts run-the-business, platform strategy tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains reference architectures and standards (TOGAF-aligned [5]); reviews major solutions for conformance; documents current and target state with a transition plan. |
| Advanced | Runs lightweight, fast architecture governance that raises conformance without becoming a delivery bottleneck; quantifies technical debt and tracks a remediation burn-down; enforces standards through paved-path defaults, not gatekeeping alone. |
| Expert | Architecture choices demonstrably increase delivery speed and reduce integration cost; debt is managed to a deliberate ceiling tied to value at risk [40]; the reference architecture anticipates the strategic shifts set in C-01. |
| World-Class | The architecture is a durable competitive asset: new capabilities compose from existing building blocks at low marginal cost; conformance is high without heavy policing because the easy path is the compliant path. |

**Evidence signals.** Current-state and target-state architecture with a transition plan; standards conformance trend; technical debt register with a remediation burn-down; architecture decision records; reuse metrics showing capabilities composed from existing components; delivery teams citing architecture as an accelerant.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-10 Application rationalization rate (lagging; estate simplification enabled by target architecture), M-11 Technical debt remediation (leading; progress reducing prioritized debt), M-12 Target-platform migration progress (leading; movement to the target state), M-08 Digital and AI initiative success rate (lagging; architecture's enabling effect on initiative outcomes).

**Anti-patterns.** Ivory-tower architecture: elaborate target-state diagrams no delivery team uses. Governance as a gate that delays releases without measurably improving outcomes. Letting technical debt accrue invisibly with no register and no ceiling, so it surfaces only as outage or cost.

**Practice drill (30-60 days).** Instrument one paved path: pick a common solution pattern, make the compliant choice the default and easiest option, and measure conformance before and after against the prior gate-based approach.

**Try this next week:** Ask whether technical debt is quantified anywhere; if there is no register tied to value at risk, stand up a one-page version for your top three systems.

---

#### C-06 Infrastructure, Cloud and Platform Engineering

**Definition.** Delivers resilient, cost-efficient hybrid and multi-cloud infrastructure with infrastructure-as-code, site-reliability practice, and internal platform engineering, infrastructure as a product for delivery teams. Weighting: tilts run-the-business for reliability and cost; platform engineering enables transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates governed landing zones and infrastructure-as-code; meets availability targets for tier-1 services; tracks cloud spend against budget. |
| Advanced | Runs an internal platform as a product with self-service provisioning; applies FinOps [8] so cloud spend tracks utilization and workload value; uses site-reliability practice to hold availability under load. |
| Expert | Platform engineering measurably lifts delivery throughput and reliability at once; cloud cost efficiency improves while scale grows; resilience patterns are engineered in, so availability holds through real incidents. |
| World-Class | The platform is a force multiplier: new services reach production on paved paths in days with reliability and cost guardrails inherited by default; infrastructure economics and reliability are both top-quartile and improving. |

**Evidence signals.** Landing-zone and paved-path catalog with adoption rates; availability dashboards against targets; cloud cost efficiency and utilization trends; target-platform migration progress; platform NPS from delivery teams; evidence that new services inherit security and cost guardrails by default.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-05 Unit cost / cost-per-transaction (leading; infrastructure efficiency per unit of work), M-06 Cloud cost efficiency, waste % (leading; FinOps discipline on cloud spend), M-12 Target-platform migration progress (leading; share of workloads on the target platform), M-20 Service availability (lagging; reliability headline for tier-1 services). Day-to-day service management, incident, and recovery operations are owned by C-10; this competency owns the engineered foundation beneath them.

**Anti-patterns.** Lift-and-shift to cloud with no operating-model change, importing data-center habits and cost. A platform team that builds tools no one adopts because self-service is harder than raising a ticket. Optimizing cost so aggressively that reliability and security guardrails are stripped, trading outage risk for a lower bill.

**Practice drill (30-60 days).** Pick your most-requested infrastructure change and convert it to a self-service paved path with guardrails baked in. Measure provisioning lead time and cloud waste before and after.

**Try this next week:** Review whether new workloads inherit cost and security guardrails automatically or bolt them on later; the gap is where efficiency and reliability quietly erode.

---

#### C-07 Application Portfolio Management and Modernization

**Definition.** Rationalizes and modernizes the application and core-systems estate (ERP, legacy, SaaS) to cut cost and risk while raising business fit, so the estate gets simpler, safer, and cheaper to run over time. Weighting: balanced; modernization tilts transform-the-business.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains an application inventory with business value, cost, and technical health; identifies redundant and aging applications; tracks legacy and end-of-life exposure. |
| Advanced | Runs a rationalization program with a retirement pipeline (the classic retain, retire, re-platform, re-architect choices); sets a modernization throughput target and reports against it [47]. |
| Expert | Reduces redundant and end-of-life applications year over year while holding or cutting estate cost; sequences modernization by value and risk, not by loudest sponsor; estate technical debt trends down [40]. |
| World-Class | The estate is materially smaller, younger, and cheaper than peers of comparable scale; modernization is steady funded throughput rather than crisis-driven rip-and-replace; end-of-life exposure is held near zero by design. |

**Evidence signals.** Application portfolio register with value, cost, and health; rationalization roadmap with a retirement pipeline; modernization throughput and end-of-life exposure trends; decommissioning log with realized run-cost savings; reduced technical debt attributable to estate work.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-10 Application rationalization rate (lagging; share of estate retired, consolidated, or replaced), M-11 Technical debt remediation (leading; debt burned down across the estate), M-01 IT spend as % of revenue (lagging; estate cost intensity the work should reduce), M-12 Target-platform migration progress (leading; modernization movement to target platforms).

**Anti-patterns.** Endless modernization in flight with nothing decommissioned, so the estate grows and cost compounds. Modernizing the easy, low-value applications for quick wins while the risky end-of-life core is untouched. No retirement pipeline, so every legacy system is debated case by case under sponsor pressure.

**Practice drill (30-60 days).** Identify three redundant or end-of-life applications and drive at least one to a committed decommission date with a named owner. Document the run-cost and risk reduction the retirement delivers.

**Try this next week:** Pull the share of your estate on unsupported or end-of-life technology; if that exposure number is not known, that is the first gap to close.

---

#### C-08 Data, Analytics and AI Enablement

**Definition.** Builds the governed data foundation and analytics and AI capability (data management, AI strategy, model and AI risk) in partnership with the CDO and CAIO, so the enterprise can act on data responsibly and turn it into realized value. AI regulatory obligations are cross-referenced to C-13 and Section 10. Weighting: strongly transform-the-business; the governance component is balanced.

**Proficiency levels**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates data governance and quality management for key domains (DAMA-aligned [10]); deploys analytics and AI use cases; measures data quality for critical domains. |
| Advanced | Assesses and lifts data management maturity systematically [11]; shortens the path from validated model to production; brings AI use cases under formal governance aligned to NIST AI RMF [14] and ISO/IEC 42001 [16]. |
| Expert | Deployed AI and analytics use cases deliver measured business value, not just accuracy; AI governance coverage approaches full across material use cases; data and AI risk is managed without throttling delivery [15]. |
| World-Class | Data is a governed, trusted enterprise asset that compounds in value; AI is deployed at scale with value and risk both managed; full governance coverage is achieved with governance acting as an enabler of speed, not a brake. |

**Evidence signals.** Data governance operating model with domain ownership; data quality and governance maturity trend for critical domains; AI use-case value register with realized benefits; AI governance inventory and coverage by risk tier; clean outcomes on AI-related audits or regulatory reviews.

**KPIs / OKRs.** Reference these locked IDs (see Section 7): M-13 Data quality and governance maturity (leading; trust in the data foundation), M-14 AI governance coverage (leading; share of AI use cases under formal oversight), M-08 Digital and AI initiative success rate (lagging; do AI and analytics initiatives meet target outcomes), M-07 Digital revenue contribution (lagging; data and AI translated into business growth).

**Anti-patterns.** AI pilots reported on model accuracy with no line to business value, so the board cannot tell which use cases pay. Governance bolted on after deployment, leaving material AI systems outside oversight until an incident or audit. Treating data quality as a project that ends, rather than a maturity that must be sustained for critical domains.

**Practice drill (30-60 days).** Take your three most-cited AI or analytics use cases and attach a realized-value figure to each, validated by the business owner. Where value cannot be evidenced, mark the use case for review.

**Try this next week:** Inventory your AI use cases and mark which are under formal governance; the uncovered share is your AI governance coverage baseline and likely your largest near-term risk.


### Domains C and D: Delivery, Operations, Sourcing, Governance, Risk and People

Domain C (Delivery, Operations and Sourcing) covers how technology actually ships, runs,
and is supplied: the delivery engine and engineering culture (C-09), the service that
keeps the enterprise running (C-10), and the partner ecosystem that extends internal
capacity (C-11). Domain D (Risk, Governance and People) covers the guardrails and the
human system: protecting and steadying the enterprise (C-12), holding decision rights and
regulatory posture (C-13), and building the workforce that delivers everything else
(C-14). Together these six competencies turn strategy and architecture into dependable,
governed, well-staffed execution.

KPIs are referenced by ID with a leading or lagging note; formulas live in Section 7 and
are never restated here. Operating-model pattern detail, spans, layers, and benchmarks
live in Section 9; the regulation catalogue lives in Section 10; both are cross-referenced
rather than repeated.

---

#### C-09 Delivery Operating Model and Engineering Culture

Definition: shape how IT is organized and delivers (the shift from project and
plan-build-run toward product and platform), agile and DevOps practice, and the
engineering culture that lifts throughput and quality. Two views coexist and a world-class
CIO chooses by context rather than dogma: the project and plan-build-run view (temporary
funding, fixed scope, work handed across plan, build, and run teams) and the product
operating model view (durable, funded teams that plan, build, and run their own slice).
State both, and the practical implication: projects suit bounded, one-time change, while a
product model suits long-lived capabilities where flow and ownership compound. Scaled-delivery
frameworks such as SAFe [12] and PMI Disciplined Agile [13] offer portfolio and product
structures to adapt selectively rather than adopt wholesale.

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs team-level agile or Kanban with visible work-in-progress limits; reports the DORA (DevOps, Four Keys) metrics [9] for owned teams and can state each definition; removes obvious bottlenecks in a single team's flow. |
| Advanced | Stands up durable product teams with stable funding and explicit ownership; introduces trunk-based development and CI/CD; uses DORA (DevOps, Four Keys) trends [9] to target the next constraint and retires at least one cross-team handoff per quarter. |
| Expert | Migrates the parts of the estate that fit from a project to a product operating model; aligns funding, architecture, and team topology (stream-aligned and platform teams); stands up platform engineering that measurably lowers team cognitive load; sustains elite DORA (DevOps, Four Keys) bands [9] across portfolios. |
| World-Class | The operating model is a stated competitive advantage and a talent draw; teams self-improve without central push; funding is governed by outcomes rather than output; the project versus product choice is made deliberately per initiative with evidence. Pattern trade-offs and benchmarks: see Section 9. |

Evidence signals: team-topology map, funding-model documentation, CI/CD adoption rate, a
working internal developer platform, value-stream maps, and live DORA (DevOps, Four Keys)
dashboards [9].

KPIs/OKRs: M-15 deployment frequency (leading), M-16 lead time for changes (leading), M-19
flow efficiency and throughput (leading), M-17 change failure rate (lagging), M-18
failed-deployment recovery time (lagging). An OKR pattern: raise M-15 and M-16 while
holding M-17 inside target, so speed does not buy instability.
Load-bearing citations: DORA (DevOps, Four Keys) Accelerate State of DevOps 2024, Google
Cloud, 2024, accessed 2026-05-29 [9].

Anti-patterns: relabeling projects as "products" while leaving funding and ownership
unchanged; using the DORA (DevOps, Four Keys) metrics [9] as individual performance
targets, which invites gaming; running a permanent "transformation" with no defined end
state.

Practice drill (30 to 60 days): pick one value stream, instrument the four keys weekly,
hold a fortnightly flow review, and remove one handoff per cycle.

Try this next week: trace one product's funding to a business outcome and pick a single
approval gate you can remove.

---

#### C-10 IT Service Management and Operational Excellence

Definition: run services reliably at a defined experience level (ITIL incident, problem,
and change practices [1], aligned to ISO/IEC 20000-1 [4]) with strong availability, fast
recovery, and both service-level and experience-level agreements. This competency weights
heavily toward run-the-business.

| Level | Observable behaviors |
|---|---|
| Practitioner | Operates incident, request, and change practices per ITIL 4 [1]; meets baseline SLAs; maintains a configuration record for critical services. |
| Advanced | Uses problem management to retire recurring incidents; adds experience-level agreements alongside SLAs; raises change success through change enablement; introduces service-level objectives and error-budget thinking (the SRE bridge to C-09). |
| Expert | Runs a service management system aligned to ISO/IEC 20000-1 [4]; operates proactively with observability and selective automation of detection and remediation; rehearses major-incident command; a continual-improvement register drives measurable availability and recovery gains. |
| World-Class | Services anticipate demand; self-healing and automated remediation are routine; experience-led agreements tie to business outcomes; unit cost of operations falls while availability holds top-quartile, evidenced in a board-visible reliability report. |

Evidence signals: service catalog, SLA and experience-level reports, problem records with
confirmed elimination, configuration accuracy checks, blameless post-incident reviews, and
availability and recovery trend lines.

KPIs/OKRs: M-20 service availability (lagging), M-21 SLA and XLA attainment (lagging), M-22
major incident rate and MTTR (lagging), M-23 ITSM change success rate (lagging). Because
all four are lagging, pair them with a leading operational counter (for example detection
lead time) inside the team's own OKRs.
Load-bearing citations: ITIL 4, PeopleCert (Axelos), current generation, accessed
2026-05-29 [1]; ISO/IEC 20000-1:2018, ISO/IEC, accessed 2026-05-29 [4].

Anti-patterns: SLA theater, where dashboards are green while users are unhappy;
blame-driven postmortems that suppress learning; a configuration database that is a stale
system of record rather than a trusted source.

Practice drill (30 to 60 days): hold blameless post-incident reviews for every SEV1 and
SEV2 for 60 days and track action-item closure to completion.

Try this next week: take the top recurring incident and open a problem record with a named
elimination owner.

---

#### C-11 Sourcing, Vendor and Ecosystem Management

Definition: architect and govern the sourcing mix (employees, managed services,
automation) and the partner ecosystem to realize contracted value and to manage
concentration and lock-in risk. Cost discipline weights toward run-the-business; ecosystem
partnering weights toward transform-the-business. Market and benchmark intelligence is
drawn from advisory sources such as the ISG Index [41].

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs RFx and contracting to policy; tracks spend and baseline vendor SLAs; maintains a current vendor inventory. |
| Advanced | Builds category strategies; runs structured quarterly business reviews; writes contracts with service credits and outcome terms; manages renewals ahead of expiry; gains basic fourth-party visibility. |
| Expert | Forms strategic partnerships with co-innovation; balances the sourcing mix deliberately across employees, managed services, and automation; tracks realized value against the contracted case; actively manages concentration and lock-in (linked to C-12 resilience); calibrates against benchmarks such as the ISG Index [41]. |
| World-Class | The ecosystem is a source of speed and differentiation; vendors compete to bring innovation; the portfolio is resilient by provider and geographic diversity; exit and step-in rights are tested, not merely contracted. |

Evidence signals: vendor segmentation, a contract and obligations register, QBR records,
benchmark reports, documented realized value, and tested exit plans.

KPIs/OKRs: M-25 sourcing mix ratio (leading), M-06 cloud cost efficiency or waste percent
(leading), M-24 vendor performance attainment (lagging), M-01 IT spend as a percent of
revenue (lagging, shared with C-02 as a cost-intensity anchor).
Load-bearing citations: ISG Index, ISG (Information Services Group), quarterly, accessed
2026-05-29 [41].

Anti-patterns: awarding on lowest price while lifecycle cost rises; single-vendor lock-in
with no exit plan; "set and forget" contracts with no QBR governance.

Practice drill (30 to 60 days): take the top five vendors by spend and complete a one-page
risk and exit-readiness sheet for each.

Try this next week: identify your single largest concentration risk and write down its exit
trigger.

---

#### C-12 Cybersecurity, Technology Risk and Resilience

Definition: govern technology and cyber risk in partnership with the CISO (peer or report),
own business continuity and disaster recovery, and build operational resilience. This is a
governance and partnership competency referenced through NIST CSF 2.0 [17] and ISO/IEC
27001:2022 [18], not a security program re-derived here. It weights toward
run-the-business, while resilience is a board-level concern for both mandates. EU DORA
(Digital Operational Resilience Act) [25] obligations cross-reference C-13 and Section 10.

| Level | Observable behaviors |
|---|---|
| Practitioner | Understands the NIST CSF 2.0 functions including GOVERN [17]; supports the CISO; tracks coverage of key controls; holds a tested recovery runbook for critical services. |
| Advanced | Maintains a risk register tied to business impact; defines the ISO/IEC 27001:2022 ISMS scope with the CISO [18]; runs tabletop exercises; sets and tests RTO and RPO for tier-1 services; co-owns board risk reporting. |
| Expert | Runs an enterprise resilience program spanning continuity, recovery, and cyber, with scenario-based testing that includes third parties; quantifies risk in business terms; maps EU DORA [25] and other obligations (see Section 10); recovers tier-1 services within target under live test. |
| World-Class | Resilience is designed in, with continuity and failure testing run routinely; the board is risk-fluent; security enables speed through paved-road controls (linked to C-09); recovery from real disruption is demonstrated with minimal business impact. |

Evidence signals: risk register, CSF and ISMS posture reports, RTO and RPO test results,
tabletop and red-team findings, third-party resilience attestations, and a board risk pack.

KPIs/OKRs: M-28 security posture, cyber maturity plus critical-vulnerability remediation
time (leading), M-27 operational resilience, RTO and RPO attainment (lagging), M-26 audit
and regulatory findings (lagging, shared with C-13), M-20 service availability (lagging,
shared with C-10 as the reliability anchor).
Load-bearing citations: NIST CSF 2.0, NIST, 2024, accessed 2026-05-29 [17]; ISO/IEC
27001:2022, ISO/IEC, accessed 2026-05-29 [18]; EU DORA (Digital Operational Resilience
Act, Regulation (EU) 2022/2554), European Union, applies since 2025, accessed 2026-05-29
[25].

Anti-patterns: treating security as a CISO-only silo with no CIO ownership of risk
acceptance; recovery plans that are never tested under load; compliance-as-security, where
controls exist on paper only.

Practice drill (30 to 60 days): run one cross-functional tabletop covering a cyber event
and an outage, then convert findings into a tracked remediation list.

Try this next week: confirm the RTO and RPO for your single most critical service and the
date it was last tested.

---

#### C-13 Governance, Compliance and Regulatory Fluency

Definition: set IT governance, decision rights, and investment and portfolio
prioritization (informed by COBIT 2019 [2] and ISO/IEC 38500:2024 [3]), and stay fluent in
the regulations the CIO must operate under. Compliance weights toward run-the-business. The
specific regulations (EU AI Act, GDPR, EU DORA, NIS2, SEC, accessibility, residency) get
full sector and geography treatment in Section 10 and are cross-referenced here, not
catalogued.

| Level | Observable behaviors |
|---|---|
| Practitioner | Works within governance forums and policies; keeps decision logs; understands applicable obligations at a high level (see Section 10). |
| Advanced | Sets clear decision rights and investment governance per COBIT 2019 [2]; applies the ISO/IEC 38500:2024 Evaluate, Direct, Monitor principles to board oversight [3]; keeps the policy framework current; maintains audit-ready evidence. |
| Expert | Runs governance that accelerates rather than blocks, with risk-based tiered approvals; monitors regulatory change and maps it to controls (see Section 10); delivers clean audits; balances conformance and performance in the COBIT 2019 sense [2]. |
| World-Class | Governance is lightweight and trusted; the organization self-governs to principles; auditors and regulators treat the function as a reference; decisions are fast, transparent, and defensible. |

Evidence signals: enterprise-level decision rights and RACI (structural patterns sit in
C-09 and Section 9), investment-governance records, a policy register, audit results, and a
regulatory-change log mapped to controls.

KPIs/OKRs: M-14 AI governance coverage (leading, shared with C-08), M-26 audit and
regulatory findings (lagging), M-03 benefits realization rate (lagging, the value side of
investment governance), M-04 portfolio ROI or NPV (lagging).
Load-bearing citations: ISACA COBIT 2019, ISACA, current generation, accessed 2026-05-29
[2]; ISO/IEC 38500:2024, ISO/IEC, 3rd edition 2024, accessed 2026-05-29 [3].

Anti-patterns: governance theater, where forums rubber-stamp; shadow IT created by
approvals that are too slow; treating compliance as a one-time project rather than a
standing capability.

Practice drill (30 to 60 days): risk-tier and time-box your approval gates for 60 days and
measure decision latency before and after.

Try this next week: pick one slow approval path and define a delegated, risk-based fast lane
for it.

---

#### C-14 Talent, Culture and Org Design

Definition: build the workforce, skills, leadership bench, and culture (a SFIA 9 informed
skills strategy [6], plus succession, hiring, and engagement), and design the organization
to deliver the operating model. This competency is foundational to both mandates.
Structural operating-model patterns sit in C-09 and Section 9 and are cross-referenced
here.

| Level | Observable behaviors |
|---|---|
| Practitioner | Fills roles to job descriptions; tracks attrition and engagement; uses SFIA 9 [6] to define roles consistently. |
| Advanced | Maintains a skills inventory and gap analysis via SFIA 9 [6]; runs targeted hiring and upskilling; publishes career paths; manages engagement actively; plans succession for key roles. |
| Expert | Ties a workforce plan to strategy across build, buy, and borrow (linked to C-11 sourcing); shapes and measures culture deliberately; holds a deep leadership bench; aligns org design to the operating model (C-09) with healthy spans and layers (see Section 9). |
| World-Class | The function is a talent magnet with a strong, adaptive culture; internal mobility and reskilling run at scale; org redesigns are smooth and frequent; the leadership pipeline is self-sustaining. |

Evidence signals: a SFIA 9 based skills matrix [6], workforce and succession plans,
engagement and attrition trends, internal-mobility rate, representation data, and
leadership-bench depth.

KPIs/OKRs: M-30 critical-skills and succession coverage (leading), M-19 flow efficiency and
throughput (leading, shared with C-09 as the people-to-output link), M-29 engagement and
regretted attrition (lagging), M-24 vendor performance attainment (lagging, the borrow side
of the workforce mix, shared with C-11).
Load-bearing citations: SFIA 9, SFIA Foundation, October 2024, accessed 2026-05-29 [6].

Anti-patterns: hiring for headcount rather than capability; culture as a poster, where
stated values are not the lived behaviors; using reorganizations as a substitute for fixing
the operating model.

Practice drill (30 to 60 days): build a SFIA 9 skills heatmap [6] for one critical team,
then identify the top two gaps and a closure plan.

Try this next week: name your top single-point-of-failure role and start a succession
conversation.


## Section 4. Crosswalk Tables

These tables map the 14 competencies (C-01 to C-14) to four external reference families: two gated executive-leadership instruments (Korn Ferry, Spencer Stuart), one gated analyst body of work (Gartner), and a set of open standards. They let a CIO, a CHRO, and a board connect this framework to instruments their organization may already license.

Integrity protocol for the three gated families (Tables A, B, C): we map ONLY to publicly documented structure (named factors, public role themes, public agenda pillars) and reproduce no proprietary competency definitions, full lists, scoring rubrics, or maturity-level descriptors. Each mapped cell carries a one-line note, a Confidence rating (High, Med, Low), and a provenance tag: `[Public-documented]` (the cited source publicly describes that structure) or `[Inferred]` (a reasoned alignment beyond explicit public text, with a one-line rationale). The two tags are independent of confidence. Where a vendor's public structure does not support a mapping, the cell reads "no public basis" rather than an invented label. Table D maps to openly published frameworks, so those cells are `[Public-documented]` and largely High confidence.

### Table A: Competency to Korn Ferry Leadership Architect (public structure)

Korn Ferry publicly describes the Leadership Architect as four factors (Thought, Results, People, Self), with twelve clusters and a deeper proprietary competency set, plus the stallers and derailers concept [44]. We map at the factor level only: the four factor names are public, but the cluster labels and the proprietary competency definitions are gated, so we do not reproduce them. The vendor publishes no CIO-competency crosswalk, so the per-competency factor assignment is our reading, noted inline. The derailers concept maps to Section 12 (Failure Modes), not to a single competency.

| Competency | Korn Ferry factor (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 Enterprise Technology Strategy and Roadmapping | Thought | Strategy and roadmap setting sit in the Thought factor. | High | [Inferred] vendor names factors only |
| C-02 IT Financial Management and Value Realization | Results | Cost-to-value discipline and benefits delivery align to Results. | High | [Inferred] factor fit, no public crosswalk |
| C-03 Digital Transformation and Innovation | Thought, Results | Vision plus conversion of pilots to outcomes spans both factors. | Med | [Inferred] split across two factors |
| C-04 Stakeholder Influence and Executive Communication | People | Executive influence and trust-building map to the People factor. | High | [Inferred] factor fit, no public crosswalk |
| C-05 Enterprise and Solution Architecture | Thought | Technical and systems judgment sits in the Thought factor. | Med | [Inferred] factor fit, no public crosswalk |
| C-06 Infrastructure, Cloud and Platform Engineering | Results | Resilient, cost-efficient delivery aligns to Results. | Med | [Inferred] factor fit, no public crosswalk |
| C-07 Application Portfolio Management and Modernization | Results | Rationalization and modernization outcomes align to Results. | Med | [Inferred] factor fit, no public crosswalk |
| C-08 Data, Analytics and AI Enablement | Thought, Results | Foundation-building plus value delivery spans both factors. | Med | [Inferred] split across two factors |
| C-09 Delivery Operating Model and Engineering Culture | Results, People | Throughput and engineering culture span both factors. | Med | [Inferred] split across two factors |
| C-10 IT Service Management and Operational Excellence | Results | Reliability and recovery at a defined level align to Results. | High | [Inferred] factor fit, no public crosswalk |
| C-11 Sourcing, Vendor and Ecosystem Management | Results, People | Contracted-value realization plus partnering span both factors. | Med | [Inferred] split across two factors |
| C-12 Cybersecurity, Technology Risk and Resilience | Results, Self | Risk stewardship plus composure under incident span both factors. | Med | [Inferred] split across two factors |
| C-13 Governance, Compliance and Regulatory Fluency | Thought, Results | Decision rights and prioritization span both factors. | Med | [Inferred] split across two factors |
| C-14 Talent, Culture and Org Design | People | Workforce, bench, and culture map to the People factor. | High | [Inferred] factor fit, no public crosswalk |

*Load-bearing citations:* [44] Korn Ferry, Leadership Architect public structure (four factors, twelve clusters, stallers and derailers), Korn Ferry, current as of 2026, accessed 2026-05-29.

### Table B: Competency to Spencer Stuart public CIO themes

Spencer Stuart publishes insight articles, not a competency model. Their public CIO commentary centers on a few themes: the CIO's evolution from operator to enterprise strategist and value creator, the CIO-to-board path, and board-readiness behaviors such as executive presence and enterprise framing [45]. We map only to those public themes and use no proprietary archetype names. Where their public commentary does not reach a competency (the deep-engineering and run-the-estate competencies), the cell reads "no public basis".

| Competency | Spencer Stuart public theme | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 Enterprise Technology Strategy and Roadmapping | CIO as enterprise strategist | Central to the operator-to-strategist evolution theme. | Med | [Public-documented] [45] |
| C-02 IT Financial Management and Value Realization | Value-creator framing | Cost-to-value features in the value-creation theme. | Low | [Inferred] implied in role articles, not a discrete theme |
| C-03 Digital Transformation and Innovation | Digital-growth leadership | The transformation and growth narrative is a core public theme. | Med | [Public-documented] [45] |
| C-04 Stakeholder Influence and Executive Communication | Board readiness, executive presence | Directly matches the board-readiness and CIO-to-board theme. | High | [Public-documented] [45] |
| C-05 Enterprise and Solution Architecture | no public basis | Architecture is not a distinct Spencer Stuart public CIO theme. | n/a | no public basis |
| C-06 Infrastructure, Cloud and Platform Engineering | no public basis | Run-the-estate engineering is below their board-level commentary. | n/a | no public basis |
| C-07 Application Portfolio Management and Modernization | no public basis | Application rationalization is not a named public theme. | n/a | no public basis |
| C-08 Data, Analytics and AI Enablement | Data and AI leadership | Data and AI feature in recent value-creation commentary. | Med | [Inferred] recurs in role commentary, not a stable discrete theme |
| C-09 Delivery Operating Model and Engineering Culture | no public basis | Operating-model mechanics are not a public CIO theme. | n/a | no public basis |
| C-10 IT Service Management and Operational Excellence | no public basis | Service operations is not a distinct board-level public theme. | n/a | no public basis |
| C-11 Sourcing, Vendor and Ecosystem Management | no public basis | Sourcing strategy is not a named public CIO theme. | n/a | no public basis |
| C-12 Cybersecurity, Technology Risk and Resilience | Board-readiness, risk oversight | Cyber and resilience oversight feature in board-readiness commentary. | Med | [Inferred] implied in board-readiness, not CIO-specific |
| C-13 Governance, Compliance and Regulatory Fluency | Board-readiness, governance fluency | Governance literacy is part of the board-readiness narrative. | Med | [Inferred] implied in board-readiness, not a discrete theme |
| C-14 Talent, Culture and Org Design | CIO-to-board path, leadership | Building the leadership bench is part of the progression narrative. | Med | [Inferred] implied in progression articles, not a discrete theme |

*Load-bearing citations:* [45] Spencer Stuart, public CIO-role and board-readiness insights (research and insight hub; specific article URLs rotate), Spencer Stuart, current as of 2026, accessed 2026-05-29.

### Table C: Competency to Gartner public CIO constructs

Three Gartner constructs are public in framing: the 2026 CIO Agenda "A.R.T." pillars, namely Agile realignment, Risk readiness, and Tenacity [37]; the IT Score function-maturity diagnostic, whose existence and framing are public but whose level descriptors are gated [38]; and Outcome-Driven Metrics (ODM), an approach linking IT metrics to business outcomes whose public framing is documented but whose metric trees are gated [39]. We map to the named public pillars and constructs only. We do not reproduce IT Score level descriptors or ODM metric trees.

| Competency | Gartner construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 Enterprise Technology Strategy and Roadmapping | A.R.T.: Agile realignment | Reprioritizing the plan as conditions shift is the public pillar. | High | [Public-documented] [37] |
| C-02 IT Financial Management and Value Realization | Outcome-Driven Metrics | Spend-to-outcome linkage is the public purpose of ODM. | High | [Public-documented] [39] |
| C-03 Digital Transformation and Innovation | A.R.T.: Agile realignment | The public 48% digital-initiative success stat sits in this framing. | High | [Public-documented] [37] |
| C-04 Stakeholder Influence and Executive Communication | A.R.T.: Tenacity | Persistence with stakeholders through change fits Tenacity. | Med | [Inferred] pillar named, per-competency link inferred |
| C-05 Enterprise and Solution Architecture | IT Score (function maturity) | Architecture is a diagnosable function; descriptors gated, not used. | Med | [Inferred] construct public, mapping inferred |
| C-06 Infrastructure, Cloud and Platform Engineering | IT Score (function maturity) | Infrastructure is a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| C-07 Application Portfolio Management and Modernization | IT Score (function maturity) | Applications are a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| C-08 Data, Analytics and AI Enablement | A.R.T.: Agile realignment | AI is central to the public 2026 agenda framing. | High | [Public-documented] [37] |
| C-09 Delivery Operating Model and Engineering Culture | A.R.T.: Agile realignment | Reorganizing how IT delivers under change fits the pillar. | Med | [Inferred] pillar named, per-competency link inferred |
| C-10 IT Service Management and Operational Excellence | IT Score (function maturity) | Service management is a diagnosable function; descriptors gated. | Med | [Inferred] construct public, mapping inferred |
| C-11 Sourcing, Vendor and Ecosystem Management | no public basis | No A.R.T. pillar or named public CIO-agenda construct maps cleanly. | n/a | no public basis |
| C-12 Cybersecurity, Technology Risk and Resilience | A.R.T.: Risk readiness | Cyber and resilience are the core of the public Risk-readiness pillar. | High | [Public-documented] [37] |
| C-13 Governance, Compliance and Regulatory Fluency | A.R.T.: Risk readiness | Regulatory and governance risk sits inside Risk readiness. | Med | [Inferred] within a named pillar, link inferred |
| C-14 Talent, Culture and Org Design | A.R.T.: Tenacity | Building durable teams aligns to the public Tenacity pillar. | Med | [Inferred] pillar named, per-competency link inferred |

*Load-bearing citations:* [37] Gartner, 2026 CIO Agenda ("A.R.T."), Gartner, 2026, accessed 2026-05-29; [38] Gartner, IT Score function-maturity diagnostic (public framing), Gartner, current, accessed 2026-05-29; [39] Gartner, Outcome-Driven Metrics (public framing), Gartner, current, accessed 2026-05-29.

### Table D: Competency to open and standards frameworks

These frameworks are openly published, so mappings are `[Public-documented]` and largely High confidence. Cells name the relevant construct: SFIA 9 skills [6]; COBIT 2019 governance (EDM) and management (APO, BAI, DSS, MEA) objectives [2]; ITIL 4 practices [1]; TOGAF 10 ADM phases and architecture domains [5]; ISO/IEC 38500:2024 principles [3]; and MIT CISR operating-model archetypes [20] where useful. We name the domain or practice family, not every object, to stay within fair use.

| Competency | Open-framework anchor (public) | Confidence | Tag |
|---|---|---|---|
| C-01 Enterprise Technology Strategy and Roadmapping | TOGAF 10 ADM Phases A and B [5]; COBIT 2019 APO02 alignment [2]; ISO/IEC 38500 strategy principle [3] | High | [Public-documented] |
| C-02 IT Financial Management and Value Realization | COBIT 2019 EDM02 (benefits) and APO06 (budget and cost) [2]; SFIA 9 financial-management skills [6] | High | [Public-documented] |
| C-03 Digital Transformation and Innovation | COBIT 2019 APO04 (managed innovation) [2]; MIT CISR transformation pathways [20]; SFIA 9 innovation skills [6] | High | [Public-documented] |
| C-04 Stakeholder Influence and Executive Communication | COBIT 2019 EDM05 (stakeholder transparency) [2]; SFIA 9 relationship and stakeholder skills [6] | High | [Public-documented] |
| C-05 Enterprise and Solution Architecture | TOGAF 10 ADM phases B, C, D and the four architecture domains [5]; SFIA 9 architecture skills [6] | High | [Public-documented] |
| C-06 Infrastructure, Cloud and Platform Engineering | ITIL 4 deployment and service-availability practices [1]; SFIA 9 systems and infrastructure skills [6] | High | [Public-documented] |
| C-07 Application Portfolio Management and Modernization | TOGAF 10 ADM Phase C (application architecture) [5]; SFIA 9 portfolio and application skills [6] | High | [Public-documented] |
| C-08 Data, Analytics and AI Enablement | TOGAF 10 data architecture [5]; SFIA 9 data and AI skills [6]; COBIT 2019 APO14 (managed data) [2] | High | [Public-documented] |
| C-09 Delivery Operating Model and Engineering Culture | MIT CISR operating-model archetypes [20]; SFIA 9 delivery and methods skills [6] | High | [Public-documented] |
| C-10 IT Service Management and Operational Excellence | ITIL 4 practices (incident, problem, change enablement, service level) [1]; COBIT 2019 DSS domain [2] | High | [Public-documented] |
| C-11 Sourcing, Vendor and Ecosystem Management | ITIL 4 supplier management [1]; COBIT 2019 APO09 and APO10 [2]; SFIA 9 sourcing and supplier skills [6] | High | [Public-documented] |
| C-12 Cybersecurity, Technology Risk and Resilience | COBIT 2019 APO12 (risk), APO13 (security), DSS04 (continuity) [2]; ISO/IEC 38500:2024 (cybersecurity) [3]; SFIA 9 security skills [6] | High | [Public-documented] |
| C-13 Governance, Compliance and Regulatory Fluency | ISO/IEC 38500:2024 six principles [3]; COBIT 2019 EDM and MEA domains [2]; SFIA 9 governance skills [6] | High | [Public-documented] |
| C-14 Talent, Culture and Org Design | SFIA 9 (the skills framework itself) [6]; COBIT 2019 APO07 (managed human resources) [2] | High | [Public-documented] |

*Load-bearing citations:* [2] ISACA, COBIT 2019 (governance EDM and management objective domains), ISACA, 2018/2019, accessed 2026-05-29; [5] The Open Group, TOGAF Standard 10th Edition (ADM phases and architecture domains), The Open Group, 2022, accessed 2026-05-29; [6] SFIA Foundation, SFIA 9 (skills framework), SFIA Foundation, 2024, accessed 2026-05-29; [3] ISO/IEC, ISO/IEC 38500:2024 (governance of IT principles), ISO/IEC, 2024, accessed 2026-05-29; [1] PeopleCert (Axelos), ITIL 4 (service-management practices), PeopleCert, 2019-2023, accessed 2026-05-29.

How to read these crosswalks: for the gated families, treat a `[Public-documented]` cell as a structural anchor you can defend in public, an `[Inferred]` cell as a reasoned bridge to validate against the licensed instrument before quoting it to the Board, and a "no public basis" cell as an honest gap, not a deficiency in the model. Table D is the load-bearing crosswalk for audit and certification conversations, because every mapping resolves to a published structure.
