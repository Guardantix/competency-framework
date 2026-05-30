## Section 7. KPI/OKR and Formulas Library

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
Typical range: self-reported cloud waste sits in roughly the 27% to 30%-plus band, and Flexera reports it ticking upward recently as AI workloads grow [42]; treat the exact figure as directional and confirm against the current report before Board use. Waste reduction is consistently the top FinOps priority [49].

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
Result: cloud waste = 30%, at the upper end of the roughly 27% to 30%-plus self-reported band Flexera reports, with waste rising as AI workloads grow [42]. Interpretation: a FinOps optimization backlog targeting rightsizing and commitment coverage is warranted; waste reduction is the leading FinOps priority [49].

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

=== MANIFEST ===
File: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section7.md
Sections covered: Section 7 (KPI/OKR Library, M-01..M-31)
Competency IDs used: C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-11, C-12, C-13, C-14 (all 14, as domain groupings and per-metric primary-competency references)
KPI IDs referenced: M-01..M-31 (all, each expanded once)
Worked examples included: M-16; M-01 + M-02; M-06; M-03; M-10; M-20 + M-21; M-08 (7 worked examples)
New sources (cited [NEW-n]; full entry, or "none"): none
[UNVERIFIED] items: M-01 (precise IT-spend % of revenue; Gartner IT Key Metrics gated), M-02 (target run/grow/transform split), M-03 (precise benefits-realization band), M-04 (portfolio ROI/NPV hurdle), M-05 (unit-cost benchmark), M-07 (digital revenue % benchmark), M-09 (innovation conversion benchmark), M-10 (rationalization-rate target), M-11 (remediation-pace target; note 20-40% estate-size figure cited [40]), M-12 (migration-progress benchmark), M-13 (data quality/governance target value), M-14 (AI governance coverage benchmark), M-19 (flow-efficiency benchmark), M-20 (universal availability target), M-21 (SLA/XLA attainment target), M-22 (incident-rate/MTTR target), M-23 (change-success target), M-24 (vendor-attainment threshold), M-25 (benchmark sourcing mix), M-26 (findings-count benchmark), M-27 (RTO/RPO target value), M-28 (security-posture/remediation target), M-29 (engagement/regretted-attrition figure), M-30 (skills/succession coverage target), M-31 (universal IT NPS benchmark). All tagged [UNVERIFIED - confirm before use] in the metric blocks. Cited public benchmarks exist for M-06 [42][49], M-08 and M-03 proxy [37], M-11 sizing [40], and M-15..M-18 [9].
Approx word count: ~2550
