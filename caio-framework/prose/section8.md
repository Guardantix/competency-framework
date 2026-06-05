## 8) KPI/OKR and Formulas Library

This section is the single source of truth for the framework's 24 metrics (M-01 to M-24). Every competency table in Section 4 references these metrics by ID; they are defined once, here, and nowhere else.

Read this library with three cautions in mind. First, **AI value metrics are immature.** Most of the metrics below carry an Emerging or Proxy maturity tag, not Established; the discipline of measuring AI value is years behind the discipline of measuring, say, financial performance or service reliability. Second, **many are vendor-defined and easy to game.** A tool vendor's "adoption" can mean a single login; a "productivity" claim can rest on a benchmark the vendor also designed. Treat any externally supplied figure as a starting point to be re-derived against your own definition, not a result to report. Third, and most important, **adoption alone distorts the picture.** A high active-usage rate (M-05) with no realized value (M-02, M-03) is activity theater; realized value with an unmonitored incident rate (M-11) or thin impact-assessment coverage (M-14) is value bought on credit. Always pair an adoption metric with at least one value metric and one risk or assurance metric, and report the three together so the Board sees usage, return, and exposure in one frame.

A note on ranges. Where a credible public benchmark exists, it is cited with its sample and date and, where the underlying figure can move within 6 to 12 months, flagged `[Volatile - verified June 2026, reverify before use]`. Where no credible public benchmark exists yet, that is stated plainly. No range is invented to fill a gap; "no public benchmark" is the honest and more useful answer.

#### M-01 AI use-case-to-production conversion rate

- **Definition:** Share of initiated AI use cases that reach sustained production. This is the anti-pilot-purgatory metric: the single clearest signal of whether the AI program escapes the demo-and-die loop.
- **Formula:** (AI use cases in sustained production at period end) / (AI use cases initiated, cumulative or in the cohort) x 100. Define "sustained production" precisely (for example, live and serving real users for at least 90 consecutive days) and count a use case once.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** AI use-case portfolio or intake register, cross-referenced with the AI inventory (M-13) to confirm a use case is genuinely in production, not parked in pilot.
- **Typical range:** No single clean conversion-rate benchmark is published, because organizations count "production" differently. The nearest credible anchor is Deloitte's finding that only about 25% of organizations had moved 40% or more of their AI pilots into production (n=3,235, 24 countries, January 2026) [deloitte-state-of-genai] [Volatile - verified June 2026, reverify before use] - a proxy for how rare strong conversion is, not a conversion rate itself. Set your own target against your own baseline and trend it.

#### M-02 AI value realized vs approved business cases

- **Definition:** Realized AI benefits as a share of the benefits promised in approved business cases. The benefits-realization discipline applied to the AI book.
- **Formula:** (Realized AI benefits in period, measured against baseline) / (Benefits committed in the approved business cases for the same scope) x 100. Use the same units (currency, time saved, volume) on both sides and the same baseline the business case assumed.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** Approved business cases and the finance or value-realization function's tracking of actuals; reconcile to M-03 where benefits are monetary.
- **Typical range:** No credible cross-industry benchmark for AI benefits-realization ratio exists yet. Directionally, Foundry's State of the CIO 2026 found only about 19% of IT leaders said their AI initiatives had met or exceeded business goals (n=662 IT leaders plus 249 line-of-business, 2026) [foundry-state-of-cio] [Volatile - verified June 2026, reverify before use], which underscores how far realized value tends to fall short of promised value. Treat that as context, not a target.

#### M-03 AI-attributable revenue or cost impact

- **Definition:** Revenue uplift or cost reduction attributable to AI, net of run cost, against a stated baseline.
- **Formula:** (Incremental revenue attributable to AI) + (Cost reduction attributable to AI) - (Fully loaded AI run cost) , all against an explicit counterfactual baseline. Attribution is the hard part: prefer controlled comparisons (A/B, holdout, or pre/post with a control group) over self-reported uplift.
- **Unit:** currency.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. Attribution to AI is rarely clean; treat the figure as a defensible estimate with its method stated, not a precise number.
- **Data source:** Finance systems, the value-realization function, and the experiment or holdout design that supports the attribution claim.
- **Typical range:** No credible public benchmark; AI-attributable financial impact is too dependent on scope, baseline, and attribution method to benchmark across organizations. McKinsey's "AI high performers" - the roughly 6% of respondents attributing 5% or more of EBIT to AI with significant value (n=1,993, 105 nations, November 2025) [mckinsey-state-of-ai] [Volatile - verified June 2026, reverify before use] - is the nearest top-decile proxy, but it is an EBIT-attribution prevalence, not a currency range you can lift.

#### M-04 AI portfolio return / payback

- **Definition:** Risk-adjusted return or payback period of the active AI investment book.
- **Formula:** Portfolio return = (Net AI benefits realized, M-03 summed across the book) / (Total AI investment for the same scope); or payback (months) = (Cumulative AI investment) / (Average monthly net benefit). Risk-adjust by weighting or discounting use cases by delivery and model-risk confidence.
- **Unit:** ratio (return) or months (payback).
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** The AI portfolio or investment register plus M-03 actuals; the finance function for cost of capital and discounting.
- **Typical range:** No credible public benchmark for an AI-portfolio return or payback range exists; it inherits all the attribution difficulty of M-03 and adds portfolio construction on top. IBM's 2025 CAIO study reported that organizations running a centralized AI operating model saw up to 36% higher ROI (n=600+ CAIOs, July 2025) [ibm-ibv-caio] [Volatile - verified June 2026, reverify before use] - a relative operating-model signal, not an absolute return range. Report your own with the method shown.

#### M-05 AI adoption / active-usage rate

- **Definition:** Share of target users actively using a deployed AI capability over a defined period.
- **Formula:** (Distinct target users with a qualifying active use in the period) / (Total target users in scope) x 100. Define "active use" against value, not vanity: a meaningful task completed, not a login or a single prompt. State the period (for example, monthly active among the target population).
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** Application telemetry and identity/entitlement data for the deployed capability; the workforce or business-unit roster for the denominator.
- **Typical range:** No clean public active-usage benchmark exists, because "active" is defined inconsistently and is the most-gamed AI metric. For workforce access (a precursor, not adoption), Deloitte found sanctioned-AI access rose from under about 40% to roughly 60% of the workforce in a year (n=3,235, January 2026) [deloitte-state-of-genai] [Volatile - verified June 2026, reverify before use]. Pair this metric with M-02 or M-03 so high usage with no value is visible.

#### M-06 Workflow integration depth

- **Definition:** Share of targeted business workflows with AI embedded in production, not pilot.
- **Formula:** (Targeted workflows with AI embedded in production) / (Total targeted workflows in the integration roadmap) x 100. "Embedded" means AI is a load-bearing step in the live workflow, not an optional side tool.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Proxy.
- **Data source:** The workflow or process inventory and the AI integration roadmap, cross-referenced with the AI inventory (M-13).
- **Typical range:** No credible public benchmark; workflow taxonomies are organization-specific, so a cross-industry integration-depth figure would be meaningless. Define the target workflow set, then trend the depth against it.

#### M-07 Eval pass rate against acceptance thresholds

- **Definition:** Share of model or agent evaluations meeting the pre-set quality, safety, and grounding thresholds.
- **Formula:** (Evaluations meeting all acceptance thresholds) / (Total evaluations run in the period) x 100. The thresholds (accuracy, grounding/faithfulness, safety, toxicity, refusal behavior) must be set before the eval, version-controlled, and tied to the use case's risk tier.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The evaluation harness and eval result store (offline eval suites, red-team results, and online guardrail telemetry).
- **Typical range:** No credible public benchmark; pass rate is defined entirely by your own thresholds and eval set, so an external number is not comparable. A falling pass rate against fixed thresholds is the signal that matters, not the absolute level.

#### M-08 Time-to-production for AI use cases

- **Definition:** Elapsed time from approved AI use case to sustained production deployment.
- **Formula:** Median (or mean) of (date reaching sustained production) - (date of use-case approval) across the cohort. Report the median to resist outlier distortion, and state the "sustained production" definition used (align it to M-01).
- **Unit:** days.
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The use-case intake register (approval dates) and the deployment or release record (production dates).
- **Typical range:** No credible public benchmark; cycle time depends heavily on use-case complexity, risk tier, and data readiness, so a cross-industry days figure would mislead. Baseline your own cohort and drive the median down over successive cohorts.

#### M-09 Inference unit cost / cost-per-task

- **Definition:** Fully loaded cost of AI per unit of business work (per task, per query, per resolved case). FinOps for AI.
- **Formula:** (Fully loaded AI cost in period: model/API/inference compute + serving infrastructure + retrieval and data + human-in-the-loop review allocated to the workload) / (Units of business work completed in the period). State the unit (per resolved ticket, per generated document, per 1,000 queries) explicitly.
- **Unit:** currency per task.
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** Cloud and model-provider billing, an AI cost-allocation or FinOps tagging scheme, and the workload's throughput counter.
- **Typical range:** No credible public benchmark; unit cost varies by model, token volume, retrieval pattern, and human-review load across orders of magnitude, so a portable range does not exist. Track the trend per workload (cost-per-task should fall as you optimize), not a target absolute.

#### M-10 AI service availability and latency SLO attainment

- **Definition:** Share of the period in which AI services met their availability and latency service-level objectives.
- **Formula:** For each SLO, (time the service met the objective) / (total measured time) x 100; report attainment per SLO and as a roll-up. Define the availability SLO (for example, successful-response rate) and the latency SLO (for example, p95 response time under a target) before measuring.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Established. This is a mature SRE practice applied to AI services; the measurement method is well understood even where the AI workload is new.
- **Data source:** Service observability and SLO tooling (availability monitors, latency histograms, error budgets).
- **Typical range:** Availability and latency SLO targets are set per service against business need rather than a universal benchmark; common availability targets sit in the high-nines, but the right target is a design decision, not an external figure. Set the SLO, then measure attainment against it.

#### M-11 AI incident rate

- **Definition:** Count of AI incidents (harmful or non-compliant outputs, model failures, safety events) per unit of usage or period.
- **Formula:** (Count of qualifying AI incidents in period) / (exposure denominator: per 1,000 sessions, per million inferences, or per month). Maintain a documented incident taxonomy and severity scale so the count is consistent over time.
- **Unit:** count per period (or per usage unit).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The AI incident register, guardrail and content-safety logs, user-reported harms, and the model-monitoring stack.
- **Typical range:** No credible public benchmark; incident definitions and detection maturity differ so widely that cross-organization counts are not comparable, and a low reported rate often means weak detection rather than a safe system. Trend your own rate against a stable taxonomy, and read a sudden drop as a detection question first.

#### M-12 Data readiness score for AI

- **Definition:** Composite readiness of data for targeted AI use cases (quality, lineage, access, labeling, unstructured-data readiness).
- **Formula:** Weighted composite index: score each dimension (completeness/quality, lineage, access and entitlement, labeling, unstructured-data readiness) on a 0 to 100 scale for the in-scope data domains, then take the weighted average. Document the weights and the per-dimension rubric so the score is repeatable.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Leading.
- **Maturity:** Proxy. It is a constructed composite, not a measured outcome; its value is in trending and in exposing the weakest dimension, not in the headline number.
- **Data source:** Data-quality and catalog/lineage tooling, access-governance records, and the data-readiness assessment for each targeted use case (a CDO/CDAO partnership input).
- **Typical range:** No credible public benchmark; the index is bespoke to your rubric and weights, so an external comparison is not meaningful. Use it to drive the weakest dimension up, not to compare against peers.

#### M-13 AI inventory coverage

- **Definition:** Share of AI systems in use that are registered in the enterprise AI inventory or registry.
- **Formula:** (AI systems registered in the inventory) / (AI systems actually in use, including discovered shadow AI) x 100. The denominator must include systems found through discovery, not only those self-declared, or coverage is overstated.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI inventory/registry plus discovery signals (procurement and SaaS records, network and DLP telemetry, model-gateway logs) that surface unregistered AI.
- **Typical range:** No credible public benchmark for inventory coverage as a percentage. The public-sector mandate to maintain AI use-case inventories under OMB M-25-21 [omb-m-25-21] (3 April 2025) makes 100% the regulatory aspiration for covered US federal agencies, and a complete inventory is the practical precondition for M-14, M-17, and M-18. Target full coverage of in-scope systems and trend the gap.

#### M-14 High-risk AI impact-assessment coverage

- **Definition:** Share of high-risk AI systems with a completed and current impact assessment.
- **Formula:** (High-risk AI systems with a completed, in-date impact assessment) / (Total high-risk AI systems in the inventory) x 100. "Current" requires a freshness rule (for example, reassessed within 12 months or on material change); count an expired assessment as not covered.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI inventory (M-13) for the high-risk population (risk-tiered per your scheme and EU AI Act criteria) and the governance function's impact-assessment records.
- **Typical range:** No credible public benchmark as a coverage percentage. The target is effectively 100% for the high-risk population: the EU AI Act [eu-ai-act] [Volatile - verified June 2026, reverify before use] requires fundamental-rights and conformity assessment for high-risk systems, so partial coverage is a compliance gap, not a tuning choice. Drive coverage to complete and keep assessments in date.

#### M-15 Model risk coverage

- **Definition:** Share of in-scope models that are validated and under active monitoring.
- **Formula:** (In-scope models that are both independently validated and under active monitoring) / (Total in-scope models) x 100. Require both conditions: a validated model with no live monitoring, or a monitored model never validated, does not count.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The model inventory, the model-validation register, and the monitoring platform; in regulated contexts, the model-risk-management function (SR 11-7 by analogy).
- **Typical range:** No credible public benchmark as a percentage. In regulated financial-services model-risk practice the expectation is effectively full coverage of in-scope models; outside regulated contexts, set the in-scope definition deliberately and drive coverage up. No public AI-specific coverage range exists.

#### M-16 Drift detection and remediation rate

- **Definition:** Share of monitored models where performance drift is detected and remediated within target time.
- **Formula:** (Drift events detected and remediated within the target window) / (Total drift events detected) x 100. Define the drift signal (data drift, prediction drift, or quality regression against eval), the detection threshold, and the remediation target time in advance.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The model-monitoring and drift-detection platform and the remediation or incident-tracking workflow.
- **Typical range:** No credible public benchmark; drift thresholds and remediation targets are model- and use-case-specific, so an external rate is not comparable. Set the target window, then measure how reliably you meet it.

#### M-17 Control conformance to AI framework

- **Definition:** Share of applicable NIST AI RMF or ISO/IEC 42001 controls implemented and evidenced.
- **Formula:** (Applicable controls implemented with evidence) / (Total applicable controls in the chosen framework baseline) x 100. "Evidenced" is the bar: a control asserted but not evidenced does not count. Fix the applicable-control baseline before measuring.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The control-mapping workbook and GRC tooling against NIST AI RMF [nist-ai-rmf] (Govern, Map, Measure, Manage) or ISO/IEC 42001 [iso-42001] Annex A controls, with linked evidence.
- **Typical range:** No credible public conformance-percentage benchmark; conformance is measured against the baseline you scope, and organizations scope differently. Trend conformance toward complete coverage of the applicable baseline and keep the evidence current.

#### M-18 Regulatory readiness coverage

- **Definition:** Share of in-scope AI systems meeting their mapped regulatory obligations (for example, EU AI Act provider/deployer duties).
- **Formula:** (In-scope AI systems meeting all mapped regulatory obligations) / (Total in-scope AI systems with mapped obligations) x 100. Each system must first be mapped to its obligations (by jurisdiction, by provider-or-deployer role, by risk tier) for the denominator to be meaningful.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The regulatory-obligation mapping (Section 11 catalogue) against the AI inventory (M-13), maintained by the governance and legal functions.
- **Typical range:** No credible public benchmark. The obligation set itself is in flux: under the EU AI Act [eu-ai-act], standalone Annex III high-risk obligations apply from 2 August 2026 under the base Regulation, while the Digital Omnibus proposal [eu-ai-act-digital-omnibus] would defer them to {{fact:eu-ai-act-annex3-date}} but, as of 1 June 2026, is not yet adopted or published in the Official Journal, so the 2 August 2026 date remains legally binding until then [Volatile - verified June 2026, reverify before use]. Target full coverage and reverify the dates before relying on them.

#### M-19 AI security test coverage

- **Definition:** Share of AI systems with current red-team or adversarial testing against the AI threat model.
- **Formula:** (AI systems with an in-date red-team / adversarial test against the AI threat model) / (Total AI systems in scope for security testing) x 100. "Current" needs a freshness rule and a defined threat model (prompt injection, data poisoning, model and tool supply-chain abuse, excessive agency).
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI security testing and red-team records, scoped against OWASP for LLM and agentic applications [owasp-llm-top10] [owasp-agentic-top10] and MITRE ATLAS [mitre-atlas] as the threat-technique reference (a CISO partnership input).
- **Typical range:** No credible public coverage benchmark. The threat reference is itself a moving target - OWASP revises its Top 10 lists and MITRE ATLAS adds techniques every release [mitre-atlas] [Volatile - verified June 2026, reverify before use], so do not anchor coverage to a fixed technique count. Target current testing of all in-scope systems and re-scope as the threat model evolves.

#### M-20 AI security incident response time

- **Definition:** Mean time to detect and respond to AI-specific security incidents (prompt injection, data poisoning, model exfiltration).
- **Formula:** Mean of (time to detect) and mean of (time to respond/contain) across qualifying AI-security incidents in the period; report MTTD and MTTR separately. Use the AI-security incident taxonomy to decide what qualifies.
- **Unit:** hours.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. AI-specific security-incident telemetry is early; many organizations cannot yet cleanly separate AI-security incidents from general security incidents, so treat the figure as directional.
- **Data source:** The security operations and incident-response platform, filtered to AI-specific incident classes, in partnership with the CISO function.
- **Typical range:** No credible public benchmark for AI-specific security incident response time; general security MTTD/MTTR benchmarks exist but do not transfer to AI-specific classes, and inventing an AI figure from them would be false precision. Baseline your own and drive it down.

#### M-21 AI literacy coverage

- **Definition:** Share of the in-scope workforce that has completed role-appropriate AI literacy training (supports EU AI Act Article 4).
- **Formula:** (In-scope staff who completed role-appropriate AI literacy training) / (Total in-scope staff) x 100. "Role-appropriate" matters: a single generic module does not satisfy the obligation for staff operating high-risk AI. Define the in-scope population by AI exposure.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The learning-management system and HR roster, segmented by role and AI exposure.
- **Typical range:** No credible public benchmark as a coverage percentage. EU AI Act Article 4 [eu-ai-act] [Volatile - verified June 2026, reverify before use] has obliged providers and deployers to ensure a sufficient level of AI literacy among relevant staff since 2 February 2025, which makes full coverage of the in-scope population the compliance target rather than an optimization. Trend coverage to complete.

#### M-22 AI talent fill and retention rate

- **Definition:** Combined fill rate of priority AI roles and retention of critical AI talent over the period.
- **Formula:** Report two components: fill rate = (priority AI roles filled) / (priority AI roles open or planned) x 100; retention = 1 - [(regretted departures of critical AI talent) / (average critical AI headcount)] x 100. Keep them as a pair; a high fill rate with poor retention is a leaky bucket.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** The applicant-tracking and HRIS systems, with the critical-AI-role list maintained by the AI function and HR.
- **Typical range:** No credible public AI-specific fill-and-retention benchmark. Foundry's State of the CIO 2026 found about 40% of leaders cite a lack of in-house expertise as a top barrier to scaling AI (n=662 IT leaders plus 249 line-of-business, 2026) [foundry-state-of-cio] [Volatile - verified June 2026, reverify before use] - evidence the talent gap is acute, not a fill-rate range. Set targets against your own workforce plan.

#### M-23 AI tool user satisfaction

- **Definition:** User-reported satisfaction or trust with deployed AI tools (survey index).
- **Formula:** A survey index, for example mean satisfaction on a normalized 0 to 100 scale, or a net-satisfaction score = (% satisfied) - (% dissatisfied). State the instrument, the scale, and the response rate; a low response rate makes the index unreliable.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** Periodic user-experience or trust surveys of the deployed-tool population, ideally tied to the same population as M-05.
- **Typical range:** No credible cross-industry benchmark; the index depends on the instrument and scale chosen, so external numbers are not comparable. Pair satisfaction with active usage (M-05) and value (M-02) - high satisfaction with low usage, or high usage with low trust, are both signals worth surfacing.

#### M-24 Board and CEO confidence in the AI program

- **Definition:** Board or CEO-reported confidence in AI governance and value delivery (a maturity signal, surveyed periodically).
- **Formula:** A periodic structured survey of the Board and CEO scored on a normalized 0 to 100 scale across a fixed set of dimensions (value delivery, governance and risk posture, talent and operating model, regulatory readiness). Keep the dimensions and respondents stable so the trend is meaningful.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. It is a perception measure, not an outcome; it is valuable precisely because the mandate is granted and renewed on perceived confidence, but it can be inflated by good storytelling, so read it alongside the value and risk metrics.
- **Data source:** A short periodic survey of the Board and CEO, run by the corporate secretary or the CAIO's office.
- **Typical range:** No credible public benchmark for a board-confidence index. As context for why this is worth tracking, NACD's 2025 board-practices data reported more than 62% of directors scheduling full-board AI agenda time and about 40% of companies charging a committee with AI oversight, up from roughly 11% a year earlier (October 2024 commission; 2025 survey) [nacd-ai-oversight] [Volatile - verified June 2026, reverify before use] - boards are engaging, which is what makes their confidence a measurable and consequential signal. Trend your own index.

### Worked examples

The following five worked calculations show the formulas applied with explicit numbers, units, and stated assumptions. The figures are illustrative inputs chosen to demonstrate the calculation, not benchmarks.

**Worked example 1 - M-01 AI use-case-to-production conversion rate (anti-pilot-purgatory).**
Assumptions: over the trailing 18 months, the AI intake register recorded 40 initiated use cases. "Sustained production" is defined as live and serving real users for at least 90 consecutive days. At period end, 9 use cases met that bar; 6 more were live but under 90 days (not yet counted), and the rest had stalled in pilot or been stopped.
Calculation: 9 / 40 x 100 = 22.5%.
Reading: a 22.5% conversion rate means roughly three in four initiated use cases never reach sustained production - the pilot-purgatory signal. Reported alone it is incomplete; pair it with M-02 (did the 9 deliver their promised value?) and M-11 (are they generating incidents in production?).

**Worked example 2 - M-02 AI value realized vs approved business cases (benefits realization).**
Assumptions: three AI use cases reached production with approved business cases promising, in total, 12,000 hours of annual time saved. Measured against a pre-deployment baseline over the first full year, they delivered 8,400 hours saved (use case A delivered 5,000 of a promised 6,000; B delivered 3,400 of 4,000; C delivered 0 of 2,000, having been quietly abandoned after launch).
Calculation: 8,400 / 12,000 x 100 = 70%.
Reading: 70% benefits realization is a credible, honest figure - and the abandoned use case C (0 of 2,000) is the story behind it. Reporting the portfolio ratio with the per-case breakdown prevents the average from hiding a failure.

**Worked example 3 - M-05 AI adoption / active-usage rate.**
Assumptions: an AI assistant is deployed to a target population of 2,500 knowledge workers. "Active use" is defined deliberately against value as completing at least four meaningful assisted tasks in the month, not merely logging in. In the measured month, 1,500 distinct target users met that bar. (A naive login-based count would have shown 2,100 users "active.")
Calculation: 1,500 / 2,500 x 100 = 60% active-usage rate (against 84% on the gameable login definition).
Reading: the definition is the metric. The 24-point gap between the value-based (60%) and login-based (84%) figures is exactly the distortion the preamble warns about; report the value-based rate and state the definition.

**Worked example 4 - M-09 inference unit cost / cost-per-task (FinOps for AI).**
Assumptions: an AI workflow resolves customer support tickets. In one month it resolved 50,000 tickets end to end. Fully loaded monthly cost: model/API inference $30,000 + serving infrastructure $6,000 + retrieval and data $3,000 + allocated human-in-the-loop review $11,000 = $50,000.
Calculation: $50,000 / 50,000 tickets = $1.00 per resolved ticket.
Reading: $1.00 per resolved ticket is only meaningful against the cost of the alternative (for example, a fully loaded human-handled ticket) and as a trend. Note that human-in-the-loop review is 22% of the loaded cost here ($11,000 of $50,000); inference cost alone ($0.60/ticket) would understate the true unit economics. Track the fully loaded figure.

**Worked example 5 - M-14 high-risk AI impact-assessment coverage.**
Assumptions: the AI inventory (M-13) lists 18 systems classified high-risk under the organization's risk-tiering scheme. "Current" requires an impact assessment completed or refreshed within the last 12 months or since the last material change. At period end, 12 high-risk systems had an in-date assessment, 3 had assessments that had expired past 12 months, and 3 had never been assessed.
Calculation: 12 / 18 x 100 = 66.7% coverage (expired and never-assessed both count as not covered).
Reading: 66.7% is a compliance gap, not a tuning target - the EU AI Act expects assessment of high-risk systems [eu-ai-act], so the 6 uncovered systems (3 expired plus 3 never assessed) are the remediation backlog. Counting expired assessments as covered would have shown a misleading 83.3%.
