# The World-Class CIO Competency Framework
## Part 2 of 3: Assessment and Metrics (Sections 5 to 7)

Version v1.0. Date 2026-05-29. Section 7 is the single source of truth for every metric (M-01 to M-31) referenced by ID elsewhere in the report.

---

## 5) Assessment Rubric and Self-Diagnostics

This section turns the 14 competencies into a scored self-assessment. Score each competency on a single 0 to 4 scale, weight the scores to your mandate and operating model, then convert the gap to a plan. The behavioral anchors below are deliberately generic so they apply across all competencies. When you score a specific competency (C-01 to C-14), read the anchor through that competency's outcomes and the relevant KPI IDs.

### 5.1 The 0 to 4 scale with behavioral anchors

Each level is defined by what is observably true, not by how skilled someone feels. Score on evidence you could put in front of the Board, not on intent.

| Level | Band | Behavioral anchor (applies across competencies) |
|-------|------|--------------------------------------------------|
| 0 | Absent / ad hoc | No defined approach. Activity is reactive and personality-dependent. No owned metric, no artifact a reviewer could inspect. Outcomes are unpredictable and undefended. |
| 1 | Practitioner (emerging) | A basic approach exists but is inconsistent and locally owned. Some artifacts exist but are stale or siloed. Metrics are tracked occasionally, not targeted. Results vary by team and depend on individual heroics. |
| 2 | Advanced (consistent) | A defined, repeatable approach is in place across most of IT. Artifacts are current and reviewed on a cadence. The competency's primary KPIs are measured against targets and trending the right way. Outcomes are reliable, not yet differentiating. |
| 3 | Expert (integrated) | The approach is integrated with the business, governed, and benchmarked externally. KPIs sit in or near the top quartile of the relevant peer range. The CIO can show cause and effect between actions and business outcomes. Other functions adopt the practice. |
| 4 | World-class (shaping) | Outcomes are top-decile and durable through leadership and market change. The practice is a source of enterprise advantage, is studied or copied by peers, and the CIO shapes the external standard. As an external calibration point, only about one in five delivery organizations reaches the elite tier on the four delivery metrics M-15 to M-18 [9], so reserve level 4 for evidence at that altitude. |

Scoring rule: a competency cannot score above 2 without a current artifact and a measured KPI, and cannot score 4 on assertion alone. Half-points are allowed (for example 2.5) when a competency is clearly past one anchor but not fully at the next.

### 5.2 Weighting by mandate and operating model

Equal weighting hides the truth. A run-heavy mandate should reward reliability and cost competencies; a transform-heavy mandate should reward strategy, digital, and data. Assign each competency a weight so the 14 weights sum to 100. Two adjustments drive the weights:

1. Mandate. Use the run-the-business (RtB) versus transform-the-business (TtB) tilt recorded for each competency in the locked competency contract. Run-heavy: lift C-06, C-07, C-10, C-12. Transform-heavy: lift C-01, C-03, C-08. Balanced: keep weights close to even with a modest lift on the foundational pair C-04 and C-14.
2. Operating model. In a centralized model, weight C-09 and C-13 (decision rights, delivery model) higher. In a federated or business-unit-aligned model, weight C-04 (stakeholder influence) and C-11 (sourcing) higher because coordination and contracts carry more load. In a product-and-platform model, weight C-09, C-06 (platform engineering), and C-14 higher.

Worked example. Assume a transform-heavy mandate in a federated operating model (the reference default in the style contract). Illustrative weights that sum to 100:

| Competency | Weight | Rationale (one line) |
|------------|-------:|----------------------|
| C-01 | 11 | Transform mandate; strategy is the spine |
| C-02 | 8 | Value proof funds the transformation |
| C-03 | 11 | Core of a transform mandate |
| C-04 | 10 | Federated model raises influence load |
| C-05 | 7 | Architecture enables change |
| C-06 | 6 | Run weight, platform enables transform |
| C-07 | 5 | Modernization supports, not lead |
| C-08 | 10 | Data and AI are the transform engine |
| C-09 | 7 | Throughput matters; not the headline |
| C-10 | 5 | Run floor, kept stable |
| C-11 | 6 | Federated sourcing coordination |
| C-12 | 6 | Board-level floor, not the tilt |
| C-13 | 4 | Governance present, lighter weight |
| C-14 | 4 | Foundational, modest in this cut |
| Total | 100 | |

Weighted score for a competency is its 0 to 4 score multiplied by its weight. Because the weights sum to 100 and the scale tops out at 4, the maximum weighted total is 400, so the portfolio score is the sum of (score multiplied by weight) across all 14 divided by 400, expressed as a percentage of world-class. Recalibrate weights whenever the mandate or operating model shifts, and record the weighting basis so the Board sees why priorities ranked as they did.

### 5.3 Competency heatmap template

Fill Current and Target on the 0 to 4 scale, carry Weight from 5.2, compute Gap (Target minus Current), and set Priority from the Priority score, where Priority score = Gap x Weight. Bands are monotonic: High when the Priority score is 12 or above, Med when 6 to 11, Low when below 6. Scores below are illustrative placeholders, replace them.

| ID | Competency | Current | Target | Gap | Weight | Priority |
|----|------------|:------:|:-----:|:---:|:-----:|:-------:|
| C-01 | Enterprise Technology Strategy and Roadmapping | 2 | 4 | 2 | 11 | High |
| C-02 | IT Financial Management and Value Realization | 2 | 3 | 1 | 8 | Med |
| C-03 | Digital Transformation and Innovation | 1 | 3 | 2 | 11 | High |
| C-04 | Stakeholder Influence and Executive Communication | 3 | 4 | 1 | 10 | Med |
| C-05 | Enterprise and Solution Architecture | 2 | 3 | 1 | 7 | Med |
| C-06 | Infrastructure, Cloud and Platform Engineering | 3 | 3 | 0 | 6 | Low |
| C-07 | Application Portfolio Management and Modernization | 2 | 3 | 1 | 5 | Low |
| C-08 | Data, Analytics and AI Enablement | 1 | 4 | 3 | 10 | High |
| C-09 | Delivery Operating Model and Engineering Culture | 2 | 3 | 1 | 7 | Med |
| C-10 | IT Service Management and Operational Excellence | 3 | 3 | 0 | 5 | Low |
| C-11 | Sourcing, Vendor and Ecosystem Management | 2 | 3 | 1 | 6 | Med |
| C-12 | Cybersecurity, Technology Risk and Resilience | 2 | 4 | 2 | 6 | High |
| C-13 | Governance, Compliance and Regulatory Fluency | 2 | 3 | 1 | 4 | Low |
| C-14 | Talent, Culture and Org Design | 2 | 3 | 1 | 4 | Low |

### 5.4 Gap-to-goal plan template

For each competency above its priority threshold, complete one row. Keep actions specific and time-boxed, name a single accountable owner, and define evidence as a moved KPI or a delivered artifact, not as effort.

| Competency | Current | Target | Key actions | Owner | Timeframe | Evidence of progress |
|------------|:------:|:-----:|-------------|-------|-----------|----------------------|
| C-08 Data, Analytics and AI Enablement | 1 | 4 | Stand up AI inventory and risk tiering; appoint data product owners; publish data quality baseline | CIO with CDO/CAIO | 2 quarters | M-14 coverage rises; M-13 baseline set and trending |
| C-03 Digital Transformation and Innovation | 1 | 3 | Fund a ringfenced experiment portfolio; define stage gates; kill or scale at each gate | CIO with BU leaders | 3 quarters | M-09 conversion improves; M-07 contribution defined |
| C-01 Enterprise Technology Strategy and Roadmapping | 2 | 4 | Co-author roadmap with business owners; sequence bets; publish a board-facing one-page strategy | CIO | 1 quarter | M-08 success rate trends up; roadmap signed by business |

### 5.5 Artifacts to review checklist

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

## 6) Interview and Reflection Question Bank

Use these as interview prompts for a CIO candidate or peer, or as reflection prompts for your own self-assessment. Each competency carries targeted questions (behavioral, situational, and case), markers of a strong answer, red flags, and the evidence to request. Reference the named KPI IDs when probing, and ask the respondent to show how they moved the metric, not just that they track it.

### C-01 Enterprise Technology Strategy and Roadmapping

1. Walk me through your current technology roadmap. How is it sequenced, and who owns each bet with you?
2. Describe a time enterprise strategy shifted and you had to re-cut the roadmap. What did you keep, kill, and add?
3. Case: the CEO wants a three-year plan in two weeks. How do you produce something credible and not just a wish list?
4. How do you decide which bets are funded versus parked? What is your test for a defensible bet?
5. How do you measure whether the strategy is working, and which signal moves first?

What a great answer includes:
- Roadmap co-owned with named business sponsors, not authored for them.
- Explicit sequencing and trade-off logic tied to outcomes (references M-08, M-01).
- A leading signal watched before lagging results land.

Red-flag answers:
- A technology shopping list with no business owners or outcomes.
- "The strategy never changed" or no example of being wrong.

Evidence to request:
- The current roadmap and a board-facing one-page strategy.
- Minutes or sign-off showing joint business ownership.

### C-02 IT Financial Management and Value Realization

1. How is your IT spend split across run, grow, and transform, and how has that mix moved (M-02)?
2. Tell me about a business case where you proved benefits after the fact. What did M-03 show?
3. Case: the CFO says IT is too expensive. How do you respond with data in one meeting?
4. How do you use TBM or FinOps to connect spend to business outcomes?
5. Where have you cut unit cost (M-05) or cloud waste (M-06), and by how much?
6. What do you do when promised benefits do not materialize?

What a great answer includes:
- Transparent cost-to-value view, spend mapped to outcomes (M-01, M-02).
- A real benefits-realization story with numbers, including a miss owned.
- FinOps or TBM used as a discipline, not a label.

Red-flag answers:
- Benefits "assumed realized" at go-live, never re-checked.
- Cost talked about only as budget, never as unit economics.

Evidence to request:
- A benefits-realization report against approved cases.
- The run/grow/transform spend breakdown.

### C-03 Digital Transformation and Innovation

1. How is your innovation portfolio funded and governed? What are the stage gates?
2. Tell me about a pilot you killed. What signal triggered it?
3. Case: a promising AI pilot stalls at production. Diagnose and act.
4. What share of funded experiments reach production and deliver value (M-09)?
5. How do you measure digital revenue contribution (M-07) in your context?
6. How do you protect experimental funding from being raided for run work?

What a great answer includes:
- A governed portfolio with gates and a real kill discipline.
- Pilots converted to measured revenue or cost outcomes (M-09, M-07, M-03).
- Funding ringfenced and defended.

Red-flag answers:
- Innovation theater: many pilots, no production conversions.
- "We never kill anything" or no measured outcome.

Evidence to request:
- The experiment portfolio with stage-gate decisions.
- Conversion and value figures for the last year.

### C-04 Stakeholder Influence and Executive Communication

1. How do you measure whether the business sees IT as a partner (M-31)?
2. Tell me about a decision you reversed by influence, not authority.
3. Case: a powerful BU leader is going around IT to buy shadow systems. What do you do?
4. How do you manage demand when requests exceed capacity?
5. Describe your last board interaction. What did you ask the directors to decide?
6. When did you lose a room, and what did you change afterward?

What a great answer includes:
- A tracked partner signal (M-31) with an action taken on it.
- Influence through narrative and credible delivery, not mandate.
- Demand managed transparently, IT positioned as partner not order-taker.

Red-flag answers:
- IT framed as an order-taker or blocker.
- No measure of stakeholder trust; "they like us" with no signal.

Evidence to request:
- A recent board or CEO/CFO deck.
- Business-partner satisfaction results and the follow-up plan.

### C-05 Enterprise and Solution Architecture

1. How do you set and enforce architecture standards without becoming a bottleneck?
2. Tell me about a major technical-debt decision. How did you prioritize it (M-11)?
3. Case: two divisions want incompatible platforms. How do you resolve it?
4. How do you keep the estate changeable as it grows, and where did an architecture choice of yours age badly?
5. How is architecture governance structured, and where does it sit in delivery?

What a great answer includes:
- Standards that enable speed, with a clear exception path.
- Technical debt governed and burned down deliberately (M-11).
- Platform strategy that keeps the estate coherent and secure.

Red-flag answers:
- Architecture as an ivory-tower gate that slows everyone.
- Technical debt unmeasured or perpetually deferred.

Evidence to request:
- Architecture standards and the technical-debt register.
- A recent architecture decision record.

### C-06 Infrastructure, Cloud and Platform Engineering

1. Describe your hybrid or multi-cloud posture and the reasoning behind it.
2. How far has infrastructure-as-code and site-reliability practice penetrated?
3. Case: cloud spend jumped 30% in a quarter. Find the cause and the fix.
4. What is your target-platform migration progress (M-12), and what is blocking the rest?
5. How does your platform engineering team reduce friction for product teams?
6. Tell me about a reliability or cost trade-off you got wrong.

What a great answer includes:
- Resilient, cost-efficient infrastructure with codified provisioning.
- Migration progress tracked (M-12) with named blockers.
- Internal platform that demonstrably speeds delivery teams.

Red-flag answers:
- Cloud treated as someone else's data center, no cost discipline.
- "Lift and shift, done" with no optimization or reliability story.

Evidence to request:
- Migration progress and cloud cost-efficiency reporting (M-06, M-12).
- Platform adoption metrics from product teams.

### C-07 Application Portfolio Management and Modernization

1. How do you decide what to retire, consolidate, or replace (M-10)?
2. Tell me about a legacy or ERP modernization you led. What was the business outcome?
3. Case: a critical legacy system is end-of-life but business-critical. Plan the path.
4. How do you measure business fit of the application estate, and where did a rationalization decision backfire?
5. How do you fund modernization without a big-bang program?

What a great answer includes:
- A live rationalization rate with real retirements (M-10).
- Modernization tied to cost, risk, and business-fit outcomes.
- Incremental funding, not a single high-risk program.

Red-flag answers:
- Estate growing unchecked; nothing ever retired.
- Modernization justified by technology alone, no business case.

Evidence to request:
- The application inventory with rationalization status.
- A modernization business case and its realized outcome.

### C-08 Data, Analytics and AI Enablement

1. How mature is your data foundation, and how do you measure it (M-13)?
2. What share of AI/ML use cases sit under formal governance (M-14)?
3. Case: a business team wants to deploy a high-risk model fast. How do you enable safely?
4. How do you split responsibilities with the CDO or CAIO?
5. Tell me about an analytics or AI use case that delivered measured value.
6. How do you handle model risk and AI risk without freezing the business?

What a great answer includes:
- A governed data foundation with a measured quality baseline (M-13).
- AI use cases inventoried, risk-tiered, and controlled (M-14).
- A clear partnership split with the CDO/CAIO, and safe enablement.

Red-flag answers:
- AI experiments with no inventory, risk tiering, or controls.
- Data governance claimed but no quality measurement.

Evidence to request:
- The AI use-case inventory with risk tiers.
- A data quality and governance maturity score.

### C-09 Delivery Operating Model and Engineering Culture

1. Where are you on the shift from project-and-plan-build-run toward product-and-platform?
2. How do your DORA (DevOps, Four Keys) metrics look: deployment frequency (M-15), lead time (M-16), change failure rate (M-17), recovery time (M-18)?
3. Case: throughput is high but quality is slipping. Diagnose and act.
4. How have you moved M-16 lead time, and what unlocked it?
5. How do you organize teams, and how do spans, layers, and RACI support delivery?
6. Tell me about an engineering-culture change that did not take. Why?

What a great answer includes:
- A deliberate shift toward product and platform, with evidence.
- Balanced delivery metrics, throughput and stability together (M-15 to M-19).
- A specific lever that moved M-16 lead time.

Red-flag answers:
- Speed celebrated while change failure rate (M-17) climbs unmanaged.
- "Agile" as a label with no flow or stability data.

Evidence to request:
- The current delivery-metric dashboard (M-15 to M-19).
- The operating-model design and team topology.

### C-10 IT Service Management and Operational Excellence

1. What is your service availability against target (M-20), and how do you defend it?
2. How do SLAs and experience-level agreements differ in your shop, and how do you attain both (M-21)?
3. Case: a sev-1 outage hits a revenue system at peak. Walk me through the first hour.
4. What is your major-incident rate and MTTR trend (M-22)?
5. How healthy is your change practice, and what is the change success rate (M-23)?
6. Tell me about a recurring problem you eliminated at the root.

What a great answer includes:
- Reliability run to a defined experience level, not just uptime (M-20, M-21).
- Fast, rehearsed incident response with a falling MTTR (M-22).
- Problem management that removes root causes, not just symptoms.

Red-flag answers:
- Availability quoted with no experience-level view of the user.
- Repeated major incidents with no problem-management follow-through.

Evidence to request:
- A service and reliability report (M-20 to M-23).
- A recent major-incident post-incident review.

### C-11 Sourcing, Vendor and Ecosystem Management

1. How is your sourcing mix balanced across FTE, managed services, and automation (M-25)?
2. How do you hold vendors to contracted value (M-24)?
3. Case: a strategic vendor underdelivers but switching is costly. What do you do?
4. How do you manage concentration and lock-in risk in the ecosystem?
5. Tell me about a partnership that created value beyond the contract.
6. Where did a sourcing decision cost you more than expected?

What a great answer includes:
- An intentional sourcing mix tied to capability needs (M-25).
- Vendors governed to scorecards with real consequences (M-24).
- Concentration and lock-in risk actively managed.

Red-flag answers:
- Vendors managed by relationship only, no scorecard.
- No view of lock-in or concentration exposure.

Evidence to request:
- Vendor and managed-service scorecards (M-24).
- The sourcing-mix breakdown and rationale.

### C-12 Cybersecurity, Technology Risk and Resilience

1. How is your relationship with the CISO structured (peer or report), and how do you divide accountability?
2. What is your security posture and critical-vulnerability remediation time (M-28)?
3. Case: a ransomware attack encrypts a core platform. Lead the response and recovery.
4. How do you test business continuity and disaster recovery against RTO and RPO targets (M-27)?
5. For regulated financial operations, how do you address EU DORA (Digital Operational Resilience Act) obligations? (Cross-reference C-13.)
6. Where did a resilience assumption fail a real test?

What a great answer includes:
- Clear CISO partnership and divided accountability, referencing NIST CSF 2.0.
- Resilience proven by tested RTO/RPO, not paper plans (M-27).
- Security posture measured and improving (M-28).

Red-flag answers:
- Security framed as wholly the CISO's problem, not a CIO governance duty.
- Continuity plans never tested under realistic conditions.

Evidence to request:
- The latest continuity/disaster-recovery test results (M-27).
- Security posture reporting and remediation-time trend (M-28).

### C-13 Governance, Compliance and Regulatory Fluency

1. How are IT decision rights and investment prioritization structured (COBIT or ISO/IEC 38500 informed)?
2. How do you stay fluent in the regulations you must operate under? (Catalogue in Section 10.)
3. Case: a new regulation lands with a tight compliance deadline. How do you mobilize?
4. What is your audit and regulatory findings trend, and your closure rate (M-26)?
5. How do you prioritize the investment portfolio when demand exceeds funds (M-04)?
6. Tell me about a governance call that was unpopular but right.

What a great answer includes:
- Clear decision rights and a working prioritization mechanism.
- Findings tracked to closure with a falling trend (M-26).
- Regulatory fluency that anticipates, not reacts.

Red-flag answers:
- Governance as bureaucracy with no decision-rights clarity.
- Audit findings recurring or closed slowly.

Evidence to request:
- The decision-rights matrix and portfolio prioritization model.
- The audit and regulatory findings register (M-26).

### C-14 Talent, Culture and Org Design

1. How do you map and close critical-skills gaps (SFIA-informed)? What is your coverage (M-30)?
2. What is your regretted attrition and engagement trend (M-29)?
3. Case: you must build an AI-capable workforce in a tight market. What is your plan?
4. How deep is your succession bench for critical roles (M-30)?
5. How does your org design support the operating model, and where does it fight it?
6. Tell me about a culture change you led that stuck. What made it durable?

What a great answer includes:
- A skills strategy with measured critical-skills and succession coverage (M-30).
- Engagement and regretted attrition tracked and acted on (M-29).
- Org design deliberately aligned to the operating model.

Red-flag answers:
- Talent treated as recruiting only, no skills or succession map.
- Org structure inherited and never questioned against the model.

Evidence to request:
- The skills and succession plan with coverage figures (M-30).
- Engagement results and the regretted-attrition trend (M-29).

---


## 7) KPI/OKR and Formulas Library

These 31 metrics (M-01 to M-31) are referenced by ID throughout Section 3 and the competency tables; they are defined once here, in full, so no formula is restated elsewhere.

Citation convention for this section: a bracketed source number ([n], valid range [1] to [49]) appears on a typical range or benchmark only where a credible public figure exists in the master source list. Many operational targets (availability tiers, MTTR, attrition) are organization-specific and have no single authoritative public benchmark; for those the metric is stated qualitatively and tagged [UNVERIFIED - confirm before use], which is the deliberate, honest outcome rather than a stretched citation. The disambiguation rule is observed throughout: M-15 to M-18 are always written as DORA (DevOps, Four Keys) per source [9], and the unrelated EU regulation is written as EU DORA (Digital Operational Resilience Act) [25].

Each block carries: name (bold), definition, formula (explicit numerator/denominator or computation), unit, data source, leading or lagging, and a typical range or benchmark with a citation or an [UNVERIFIED] tag.

---

### Domain A metrics: Business Leadership and Value (C-01 to C-04)

**M-01 IT spend as % of revenue.** Definition: the headline technology cost-intensity ratio for the enterprise.
Formula: total IT spend (run + grow + transform, including labor, vendors, cloud, depreciation) / total enterprise revenue, same period.
Unit: %. Data source: finance system (general ledger) plus a TBM/IT financial-management model [7] to fully load IT cost; revenue from finance. Lead/lag: lagging.
Typical range: cross-industry IT spend commonly falls in a low-single-digit to high-single-digit percent of revenue, varying sharply by sector (financial services and software run materially higher than asset-heavy industries). The authoritative percent-of-revenue benchmark set (Gartner IT Key Metrics Data) is subscription-gated and was not viewable this session, so a precise universal ratio is [UNVERIFIED - confirm before use]; use your sector cut from that data set or a TBM peer panel [48] before quoting a number to the Board. McKinsey frames enterprise technology as a large and growing spend line [40], qualitatively supporting that the ratio rises with digital intensity.

**M-02 Run/Grow/Transform spend mix.** Definition: how the IT budget splits across keeping the lights on (run), incremental growth, and transformation.
Formula: run % = run spend / total IT spend; grow % = grow spend / total IT spend; transform % = transform spend / total IT spend (the three sum to 100%).
Unit: % split. Data source: TBM taxonomy mapping of the IT general ledger [7]; cost pools tagged run/grow/transform. Lead/lag: lagging.
Typical range: many enterprises still spend the majority on run (often well over half), with the strategic intent being to shift share toward grow and transform. The exact split is organization-specific; TBM adopters report this transparency drives reallocation toward innovation [48]. No single public split is authoritative, so a target ratio is [UNVERIFIED - confirm before use]; set it against your own TBM peer cohort.

**M-03 Benefits realization rate.** Definition: the share of promised business-case benefits actually realized.
Formula: realized benefits / benefits committed in approved business cases, measured at a defined post-implementation checkpoint (numerator and denominator in the same currency or benefit unit).
Unit: %. Data source: finance system plus the investment/portfolio management tool that holds approved business cases and post-implementation reviews. Lead/lag: lagging.
Typical range: benefits realization is widely under-tracked, and a substantial share of initiatives fall short of their committed business case. Gartner's public CIO data point that only 48% of digital initiatives meet or exceed their business targets [37] is a directional proxy for how often promised value is realized. A precise organization-agnostic realization-rate band is [UNVERIFIED - confirm before use].

**M-04 Portfolio ROI / NPV.** Definition: the risk-adjusted return or net present value of the active investment book.
Formula: ROI = (net benefit over the appraisal horizon) / (investment cost); or NPV = sum over t of (cash flow_t / (1 + discount rate)^t) minus initial investment, aggregated across the active portfolio.
Unit: ratio (ROI) or currency (NPV). Data source: finance system and the portfolio management tool; discount rate from the CFO. Lead/lag: lagging.
Typical range: hurdle rates and target returns are set by enterprise finance and vary by risk appetite and cost of capital, so there is no public cross-industry benchmark; [UNVERIFIED - confirm before use]. Govern against your own hurdle rate.

**M-05 Unit cost / cost-per-transaction.** Definition: IT cost per unit of business work delivered.
Formula: IT cost of a service / number of business units processed (for example cost per transaction, per active user, per order, per invoice) over the period.
Unit: currency per unit. Data source: TBM/IT financial-management cost model [7] for the service cost; business volume from the relevant operational system. Lead/lag: leading.
Typical range: unit cost is meaningful only as an internal trend (downward is the goal as scale and automation improve); absolute values are entirely workload-specific, so a public benchmark is [UNVERIFIED - confirm before use].

**M-06 Cloud cost efficiency (waste %).** Definition: the share of cloud spend that is unused, idle, or unoptimized (a FinOps measure).
Formula: wasted cloud spend (idle, oversized, orphaned, unattached, or committed-but-unused resources) / total cloud spend, same period.
Unit: %. Data source: FinOps tooling and cloud provider cost-and-usage reports, mapped under the FinOps framework [8]. Lead/lag: leading.
Typical range: Flexera's 2025 report finds that estimated wasted cloud spend is falling, even as managing cloud spend remains a top cloud challenge [42]. Self-reported waste has run in roughly the 27% to 32% range across recent industry self-reports (around 27% lately, down from a peak near 32%); the exact percentage is not printed on the cited public page, so treat it as directional (it moves year to year) and confirm against the current report before Board use. Waste reduction is consistently the top FinOps priority [49].

**M-07 Digital revenue contribution.** Definition: the share of enterprise revenue generated through digital channels, products, or business models.
Formula: revenue from digital channels/products/models / total enterprise revenue, same period.
Unit: %. Data source: finance system with revenue tagged by channel/product; definitions agreed with the CFO and business units. Lead/lag: lagging.
Typical range: highly sector-dependent and definition-sensitive (what counts as digital revenue varies), so a universal benchmark is [UNVERIFIED - confirm before use]. Track the trend and the definition consistently.

**M-08 Digital and AI initiative success rate.** Definition: the share of digital and AI initiatives that meet their predefined target outcomes.
Formula: number of initiatives meeting or exceeding predefined target outcomes / total initiatives assessed in the period.
Unit: %. Data source: portfolio/PMO tooling holding each initiative's predefined success criteria and outcome assessment. Lead/lag: lagging.
Typical range: Gartner's public CIO data point is that 48% of digital initiatives meet or exceed their business targets [37], a useful directional anchor; define success ex ante to avoid grading on a curve. What counts as a digital-initiative success is itself debated (output delivered versus business outcome realized), so state your definition.

**M-09 Innovation pipeline conversion.** Definition: the share of funded experiments that reach production and deliver measured value.
Formula: experiments reaching production with measured value / total funded experiments entering the pipeline in the period (a funnel conversion).
Unit: %. Data source: innovation/portfolio management tooling tracking the experiment funnel from intake to production. Lead/lag: leading.
Typical range: conversion is expected to be low by design (a portfolio of bets, most of which are killed early); a single public benchmark is not authoritative, so [UNVERIFIED - confirm before use]. Manage the funnel shape, not a single number.

---

### Domain B metrics: Technology and Architecture (C-05 to C-08)

**M-10 Application rationalization rate.** Definition: the share of the application estate retired, consolidated, or replaced over a period.
Formula: applications retired + consolidated + replaced during the period / total applications in the estate at the start of the period.
Unit: %. Data source: CMDB or application portfolio management (APM) tool holding the authoritative application inventory. Lead/lag: lagging.
Typical range: organization-specific and tied to the maturity of the estate and the modernization mandate; no single public rate is authoritative, so [UNVERIFIED - confirm before use]. Set an annual target against the estate's redundancy profile.

**M-11 Technical debt remediation.** Definition: progress in reducing prioritized technical debt.
Formula: either backlog burndown (remediated debt items / total prioritized debt backlog) or share of engineering effort allocated to debt reduction (debt-remediation effort / total engineering effort) over the period.
Unit: %. Data source: engineering backlog tooling (for example the work-tracking system) and architecture debt register. Lead/lag: leading.
Typical range: McKinsey frames technical debt at roughly 20% to 40% of the value of the technology estate [40], which sizes the problem rather than the remediation rate; the remediation pace itself is organization-specific, so the target burndown is [UNVERIFIED - confirm before use].

**M-12 Target-platform migration progress.** Definition: the share of workloads or applications moved to the target cloud or platform.
Formula: workloads (or applications) running on the target platform / total workloads (or applications) in scope for migration.
Unit: %. Data source: CMDB/APM and cloud migration tracking; the target-state architecture defines the denominator. Lead/lag: leading.
Typical range: program-specific against a defined migration wave plan; no public benchmark applies, so [UNVERIFIED - confirm before use]. Track against the program's own glide path.

**M-13 Data quality and governance maturity.** Definition: a composite of data quality scores and data-governance maturity.
Formula: composite index combining data quality dimension scores (for example completeness, accuracy, timeliness, consistency, each as conformant records / total records) with a governance maturity rating (DAMA-DMBOK or DCAM informed) [10][11].
Unit: index or score. Data source: data quality tooling and a governance maturity assessment against DAMA-DMBOK [10] or DCAM [11]. Lead/lag: leading.
Typical range: scored on the chosen model's scale (for example a 1 to 5 maturity rating); there is no single public target value, so [UNVERIFIED - confirm before use]. Use the framework's own level descriptors.

**M-14 AI governance coverage.** Definition: the share of AI and machine-learning use cases under formal governance.
Formula: AI/ML use cases with a completed inventory entry, risk tier, and required controls / total identified AI/ML use cases.
Unit: %. Data source: an AI/model inventory or governance register, structured per NIST AI RMF [14] and ISO/IEC 42001 [16]. Lead/lag: leading.
Typical range: a maturing discipline; near-complete coverage is the governance aspiration as AI use proliferates, but a public coverage benchmark is [UNVERIFIED - confirm before use]. Drive toward full inventory coverage of identified use cases.

---

### Domain C metrics: Delivery, Operations and Sourcing (C-09 to C-11)

**M-15 Deployment frequency. DORA (DevOps, Four Keys).** Definition: how often the organization deploys changes to production.
Formula: count of production deployments / unit of time (per day, per week). Often reported as a distribution (median and tail) rather than a single mean.
Unit: count per time. Data source: CI/CD pipeline and deployment tooling. Lead/lag: leading.
Typical range: per the DORA (DevOps, Four Keys) 2024 tiers [9], elite performers (about 19% of teams in 2024) deploy on demand, multiple times per day; lower tiers deploy weekly to monthly or less often.

**M-16 Lead time for changes. DORA (DevOps, Four Keys).** Definition: the time from code committed to that code running in production.
Formula: timestamp(change live in production) minus timestamp(code committed), aggregated as a median across changes in the period.
Unit: duration. Data source: version control plus CI/CD pipeline (commit and deploy timestamps). Lead/lag: leading.
Typical range: per the DORA (DevOps, Four Keys) tiers [9], elite teams achieve lead times under one day (often hours), while lower tiers range from weeks to months.

**M-17 Change failure rate. DORA (DevOps, Four Keys).** Definition: the share of deployments that cause a degraded service requiring remediation (hotfix, rollback, patch).
Formula: deployments causing a degraded service needing remediation / total deployments, same period.
Unit: %. Data source: CI/CD pipeline joined to incident/change records (which deployments triggered remediation). Lead/lag: lagging.
Typical range: per the DORA (DevOps, Four Keys) framing [9], stronger performers keep change failure rate low (a low double-digit percent or better); the report cautions against treating throughput and stability as a trade-off, since elite teams achieve both.

**M-18 Failed-deployment recovery time. DORA (DevOps, Four Keys).** Definition: the time to restore service after a failed deployment.
Formula: timestamp(service restored) minus timestamp(failed deployment detected), aggregated as a median across failures in the period.
Unit: duration. Data source: incident management and CI/CD tooling. Lead/lag: lagging.
Typical range: per the DORA (DevOps, Four Keys) tiers [9], elite teams restore service in under one hour; lower tiers take a day or longer.

**M-19 Flow efficiency / throughput.** Definition: active work time as a share of total lead time, or delivered units per period.
Formula: flow efficiency = active (value-adding) work time / total lead time (active plus wait time); or throughput = delivered work items (or story points) / period.
Unit: % (flow efficiency) or count (throughput). Data source: value-stream or work-tracking tooling with state timestamps. Lead/lag: leading.
Typical range: flow efficiency is frequently low (a large share of lead time is wait time), so improvement targets are set against your own baseline; a public benchmark is [UNVERIFIED - confirm before use].

**M-20 Service availability.** Definition: uptime of critical services against target (the reliability headline).
Formula: (total scheduled service time minus unplanned downtime) / total scheduled service time, per critical service, over the period.
Unit: %. Data source: monitoring/observability platform and the incident record for downtime. Lead/lag: lagging.
Typical range: targets are commonly expressed in "nines" (for example 99.9% allows about 8.76 hours of downtime per year; 99.99% allows about 52.6 minutes per year). The right target is service-specific and tied to business criticality, so a single universal benchmark is [UNVERIFIED - confirm before use]; set per service in the service catalogue.

**M-21 SLA / XLA attainment.** Definition: the share of service-level and experience-level targets met.
Formula: SLA/XLA targets met / total SLA/XLA targets in scope, over the period (experience-level agreements add user-perceived measures to the technical SLAs).
Unit: %. Data source: ITSM platform (SLA tracking) and experience measurement (surveys, digital experience monitoring) for XLAs. Lead/lag: lagging.
Typical range: most organizations target high attainment (commonly 95% or higher of committed targets met), but the contracted level is organization-specific, so a precise benchmark is [UNVERIFIED - confirm before use].

**M-22 Major incident rate and MTTR.** Definition: the frequency of major incidents and the mean time to restore service.
Formula: major incident rate = count of major (high-severity) incidents / period; MTTR = sum of restore durations / number of incidents.
Unit: count plus duration. Data source: ITSM incident management platform. Lead/lag: lagging.
Typical range: both are driven down over time against an internal baseline; absolute targets depend on service criticality and severity definitions, so a public benchmark is [UNVERIFIED - confirm before use].

**M-23 ITSM change success rate.** Definition: the share of changes implemented without failure or rollback (the ITIL change practice) [1].
Formula: successful changes (no failure, no rollback, no emergency remediation) / total changes implemented, over the period.
Unit: %. Data source: ITSM change management module [1]. Lead/lag: lagging.
Typical range: mature change practices target a high success rate (commonly the high-90s percent); the exact target is organization-specific, so [UNVERIFIED - confirm before use]. Note this is the ITSM/ITIL view of change quality, complementary to M-17 (the DORA (DevOps, Four Keys) change failure rate for deployments).

**M-24 Vendor performance attainment.** Definition: the share of vendor and managed-service scorecard and SLA targets met.
Formula: vendor scorecard and SLA targets met / total contracted targets, per vendor and aggregated, over the period.
Unit: %. Data source: vendor management / contract management system and the governance scorecard. Lead/lag: lagging.
Typical range: contracted thresholds are negotiated per agreement, so there is no public cross-vendor benchmark; [UNVERIFIED - confirm before use]. Govern against each contract's service credits and targets. The sourcing market context (deal volumes and managed-services demand) is tracked by the ISG Index [41].

**M-25 Sourcing mix ratio.** Definition: the balance of delivery capacity across internal FTE, managed services, and automation.
Formula: capacity (or cost) attributable to each channel / total delivery capacity (or cost), expressed as an FTE : managed-services : automation ratio.
Unit: ratio. Data source: workforce/resource management plus vendor and automation-platform data. Lead/lag: leading.
Typical range: the target mix is a strategic choice (cost, control, lock-in, and resilience trade-offs) and varies widely, so a benchmark mix is [UNVERIFIED - confirm before use]. Market direction on sourced versus as-a-service capacity is visible in the ISG Index [41].

---

### Domain D metrics: Governance, Risk and People (C-12 to C-14)

**M-26 Audit and regulatory findings.** Definition: the count, severity, and closure rate of audit and regulator findings.
Formula: findings logged by severity (count); closure rate = findings closed within target / total findings due, over the period.
Unit: count plus %. Data source: GRC (governance, risk, compliance) tooling and internal audit tracking. Lead/lag: lagging.
Typical range: the target is zero open high-severity findings and timely closure of the rest; absolute counts are organization-specific, so a public benchmark is [UNVERIFIED - confirm before use]. Regulatory scope is set by applicable regimes (see Section 10).

**M-27 Operational resilience (RTO/RPO).** Definition: the share of critical services meeting recovery-time and recovery-point objectives.
Formula: critical services meeting both their recovery-time objective (RTO) and recovery-point objective (RPO) in a test or actual event / total critical services with defined objectives.
Unit: %. Data source: business-continuity and disaster-recovery test records, mapped to the service catalogue. Lead/lag: lagging.
Typical range: RTO and RPO targets are set per service by business impact analysis, so there is no universal value; the aspiration is 100% of critical services meeting their objectives. A public benchmark is [UNVERIFIED - confirm before use]. For EU financial entities, resilience testing and objectives are shaped by EU DORA (Digital Operational Resilience Act) [25].

**M-28 Security posture.** Definition: cyber maturity and critical-vulnerability remediation time.
Formula: maturity score against NIST CSF 2.0 functions [17] (a rated assessment) plus mean time to remediate critical vulnerabilities = sum of remediation durations / number of critical vulnerabilities.
Unit: score plus duration. Data source: a NIST CSF 2.0 maturity assessment [17] and vulnerability management tooling; governed in partnership with the CISO. Lead/lag: leading.
Typical range: maturity is scored on the assessment's scale and remediation time is driven down against an internal baseline and risk appetite; specific public targets are [UNVERIFIED - confirm before use]. Referenced via NIST CSF 2.0 [17] and ISO/IEC 27001 [18] rather than re-derived (cybersecurity is a CIO governance and partnership competency).

**M-29 Engagement and regretted attrition.** Definition: the workforce engagement score and the rate of regretted (unwanted) attrition.
Formula: engagement score from the survey instrument; regretted attrition rate = regretted leavers / average headcount, annualized.
Unit: score plus %. Data source: engagement survey platform and HRIS (human resources information system). Lead/lag: lagging.
Typical range: engagement is read against the survey vendor's normative benchmark and regretted attrition against your own trend and labor market; a single public IT-specific figure is [UNVERIFIED - confirm before use]. Broader workforce-skills disruption context is in the WEF Future of Jobs Report 2025 [22].

**M-30 Critical-skills and succession coverage.** Definition: the share of critical roles with ready successors and required skills covered.
Formula: succession coverage = critical roles with at least one ready-now successor / total critical roles; skills coverage = required critical skills met / required critical skills identified (SFIA informed) [6].
Unit: %. Data source: talent management / succession planning system and a SFIA-based skills inventory [6]. Lead/lag: leading.
Typical range: the aspiration is full coverage of critical roles and skills; specific public targets are [UNVERIFIED - confirm before use]. Use SFIA 9 [6] to define the skills denominator consistently.

**M-31 Business-partner satisfaction (IT NPS).** Definition: the satisfaction or net promoter score of business stakeholders toward IT as a partner.
Formula: net promoter score = % promoters minus % detractors (from an 0 to 10 likelihood-to-recommend question), or a mean satisfaction score from a stakeholder survey.
Unit: score or NPS. Data source: a business-stakeholder survey (periodic relationship survey or transactional pulse). Lead/lag: lagging.
Typical range: NPS scales run from -100 to +100; positive and improving is the goal, and the right target is set against your own baseline and any internal-IT survey norms, so a universal benchmark is [UNVERIFIED - confirm before use]. M-31 is the direct signal for C-04 (stakeholder influence), with M-03, M-08, M-21, and M-24 as supporting proxies.

Most load-bearing citations for the metric blocks: Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud [9] (accessed 2026-05-29); Flexera State of the Cloud 2025 [42] (accessed 2026-05-29); FinOps Foundation State of FinOps 2025 [49] (accessed 2026-05-29); Gartner 2026 CIO Agenda [37] (accessed 2026-05-29); McKinsey tech debt [40] (2020, accessed 2026-05-29).

---

### Worked example calculations

All input numbers below are illustrative and labeled as such; they are not benchmarks. Only the comparison ranges carry citations.

**Worked example 1: M-16 lead time for changes. DORA (DevOps, Four Keys).**
Illustrative assumptions: for a product team in one month, four representative changes have commit-to-production durations of 3 hours, 9 hours, 30 hours, and 6 hours.
Formula: median of the per-change (production-live time minus commit time).
Ordered durations: 3, 6, 9, 30 hours. Median = (6 + 9) / 2 = 7.5 hours.
Result: median lead time for changes = 7.5 hours. Interpretation: under one day, which aligns with the elite tier in the DORA (DevOps, Four Keys) 2024 results [9] (about 19% of teams reached elite in 2024).

**Worked example 2: M-01 and M-02, IT spend as a percent of revenue and the run/grow/transform split.**
Illustrative assumptions: enterprise revenue = $2,000,000,000; total IT spend = $120,000,000, split as run = $78,000,000, grow = $30,000,000, transform = $12,000,000.
M-01 formula: total IT spend / revenue = 120,000,000 / 2,000,000,000 = 0.06 = 6.0%.
M-02 formula: run % = 78 / 120 = 65.0%; grow % = 30 / 120 = 25.0%; transform % = 12 / 120 = 10.0% (sums to 100%).
Result: IT spend = 6.0% of revenue; mix = 65% run / 25% grow / 10% transform. Interpretation: the percent-of-revenue figure should be read against your sector cut from the gated Gartner IT Key Metrics data or a TBM peer panel [48] before Board use, since the cross-industry ratio is [UNVERIFIED - confirm before use]; the run-heavy split signals headroom to reallocate toward transform.

**Worked example 3: M-06 cloud cost efficiency (waste %). FinOps.**
Illustrative assumptions: monthly cloud spend = $4,000,000; identified waste = $640,000 idle/oversized instances + $200,000 orphaned storage and unattached resources + $360,000 committed-but-unused capacity = $1,200,000 total waste.
Formula: wasted cloud spend / total cloud spend = 1,200,000 / 4,000,000 = 0.30 = 30%.
Result: cloud waste = 30%, toward the upper end of the roughly 27% to 32% self-reported range noted above for M-06 (a directional figure). Interpretation: a FinOps optimization backlog targeting rightsizing and commitment coverage is warranted; waste reduction is the leading FinOps priority [49].

**Worked example 4: M-03 benefits realization rate.**
Illustrative assumptions: a portfolio of completed initiatives committed $50,000,000 in annual benefits in their approved business cases; the post-implementation review measured $36,000,000 realized.
Formula: realized benefits / committed benefits = 36,000,000 / 50,000,000 = 0.72 = 72%.
Result: benefits realization rate = 72%. Interpretation: nearly a third of committed value did not land, consistent with the broad pattern that a meaningful share of initiatives miss their business targets (Gartner reports 48% of digital initiatives meet or exceed targets [37]). A precise realization-rate benchmark is [UNVERIFIED - confirm before use]; track the trend and tighten business-case discipline.

**Worked example 5: M-10 application rationalization rate.**
Illustrative assumptions: the estate held 800 applications at the start of the year; during the year 40 were retired, 25 were consolidated into other systems, and 15 were replaced by a strategic platform.
Formula: (retired + consolidated + replaced) / starting estate = (40 + 25 + 15) / 800 = 80 / 800 = 0.10 = 10%.
Result: application rationalization rate = 10% for the year. Interpretation: read against the estate's redundancy profile; no universal target exists, so the goal is set internally [UNVERIFIED - confirm before use].

**Worked example 6: M-20 service availability and M-21 SLA attainment.**
Illustrative assumptions (M-20): a critical service had 43,200 scheduled minutes in a 30-day month and 26 minutes of unplanned downtime.
M-20 formula: (scheduled minutes minus downtime) / scheduled minutes = (43,200 - 26) / 43,200 = 43,174 / 43,200 = 0.99940 = 99.94%.
Result (M-20): availability = 99.94%, between the 99.9% and 99.99% "nines" targets. The appropriate target is service-specific [UNVERIFIED - confirm before use].
Illustrative assumptions (M-21): across the service portfolio, 47 of 50 committed SLA and XLA targets were met in the period.
M-21 formula: targets met / total targets = 47 / 50 = 0.94 = 94%.
Result (M-21): SLA/XLA attainment = 94%, just under a common 95%-plus aspiration; the contracted level is organization-specific [UNVERIFIED - confirm before use].

**Worked example 7: M-08 digital and AI initiative success rate.**
Illustrative assumptions: 30 digital and AI initiatives were assessed against predefined target outcomes; 16 met or exceeded their targets, 14 did not.
Formula: initiatives meeting or exceeding targets / total assessed = 16 / 30 = 0.533 = 53.3%.
Result: digital and AI initiative success rate = 53.3%. Interpretation: modestly above Gartner's public figure that 48% of digital initiatives meet or exceed their business targets [37], a reasonable directional anchor. Defining success criteria before launch is what makes this metric honest, since what counts as a digital-initiative success is itself contested.

Most load-bearing citations for the worked examples: Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud [9] (accessed 2026-05-29); Flexera State of the Cloud 2025 [42] (accessed 2026-05-29); FinOps Foundation State of FinOps 2025 [49] (accessed 2026-05-29); Gartner 2026 CIO Agenda [37] (accessed 2026-05-29).
