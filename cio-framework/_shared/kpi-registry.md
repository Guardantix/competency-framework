# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)

The single source of truth for metric identity. **31 metrics, IDs M-01 to M-31, contiguous, no gaps.** Section 3 competency tables reference these by ID only and never redefine a formula. **Section 7 (Agent E) expands each row** into full formula (numerator/denominator), data source, typical range with citation, and (for at least 5) a worked example. Leading/lagging tags below are the locked default; Agent E may add nuance in Section 7 but must not change an ID or rename a metric.

If a genuinely new metric is unavoidable, append it as M-32 upward and note it in the manifest. Do not reuse or renumber existing IDs.

DORA disambiguation: metrics M-15 to M-18 are **DORA (DevOps, Four Keys)** metrics. Never write the bare term "DORA".

| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |
|----|--------|---------------------|------|----------|--------------------|
| M-01 | IT spend as % of revenue | Total IT spend divided by enterprise revenue, the headline cost-intensity ratio | % | Lagging | C-02 |
| M-02 | Run/Grow/Transform spend mix | Share of IT spend across keeping the lights on, growing, and transforming the business | % split | Lagging | C-02 |
| M-03 | Benefits realization rate | Realized benefits as a share of benefits promised in approved business cases | % | Lagging | C-02 |
| M-04 | Portfolio ROI / NPV | Risk-adjusted return or net present value of the active investment book | ratio or currency | Lagging | C-13 |
| M-05 | Unit cost / cost-per-transaction | IT cost per unit of business work (per transaction, per user, per order) | currency/unit | Leading | C-02 |
| M-06 | Cloud cost efficiency (waste %) | Share of cloud spend that is unused, idle, or unoptimized (FinOps) | % | Leading | C-02 |
| M-07 | Digital revenue contribution | Share of enterprise revenue generated through digital channels, products, or models | % | Lagging | C-03 |
| M-08 | Digital & AI initiative success rate | Share of digital/AI initiatives that meet their predefined target outcomes | % | Lagging | C-01 |
| M-09 | Innovation pipeline conversion | Share of funded experiments that reach production and deliver measured value | % | Leading | C-03 |
| M-10 | Application rationalization rate | Share of the application estate retired, consolidated, or replaced over a period | % | Lagging | C-07 |
| M-11 | Technical debt remediation | Progress reducing prioritized technical debt (backlog burndown or % effort allocated) | % | Leading | C-05 |
| M-12 | Target-platform migration progress | Share of workloads or applications moved to the target cloud/platform | % | Leading | C-06 |
| M-13 | Data quality & governance maturity | Composite of data quality scores and data-governance maturity (DAMA/DCAM-informed) | index/score | Leading | C-08 |
| M-14 | AI governance coverage | Share of AI/ML use cases under formal governance (inventory, risk tier, controls) | % | Leading | C-08 |
| M-15 | Deployment frequency | How often the organization deploys changes to production. DORA (DevOps, Four Keys) | count/time | Leading | C-09 |
| M-16 | Lead time for changes | Time from code committed to running in production. DORA (DevOps, Four Keys) | duration | Leading | C-09 |
| M-17 | Change failure rate | Share of deployments causing a degraded service needing remediation. DORA (DevOps, Four Keys) | % | Lagging | C-09 |
| M-18 | Failed-deployment recovery time | Time to restore service after a failed deployment. DORA (DevOps, Four Keys) | duration | Lagging | C-09 |
| M-19 | Flow efficiency / throughput | Active work time as a share of total lead time, or delivered units per period | % or count | Leading | C-09 |
| M-20 | Service availability | Uptime of critical services against target (the reliability headline) | % | Lagging | C-10 |
| M-21 | SLA / XLA attainment | Share of service-level and experience-level targets met | % | Lagging | C-10 |
| M-22 | Major incident rate & MTTR | Frequency of major incidents and mean time to restore service | count + duration | Lagging | C-10 |
| M-23 | ITSM change success rate | Share of changes implemented without failure or rollback (ITIL change practice) | % | Lagging | C-10 |
| M-24 | Vendor performance attainment | Share of vendor/managed-service scorecard and SLA targets met | % | Lagging | C-11 |
| M-25 | Sourcing mix ratio | Balance of delivery capacity across FTE, managed services, and automation | ratio | Leading | C-11 |
| M-26 | Audit & regulatory findings | Count, severity, and closure rate of audit and regulator findings | count + % | Lagging | C-13 |
| M-27 | Operational resilience (RTO/RPO) | Share of critical services meeting recovery-time and recovery-point objectives | % | Lagging | C-12 |
| M-28 | Security posture | Cyber maturity (NIST CSF 2.0) and critical-vulnerability remediation time | score + duration | Leading | C-12 |
| M-29 | Engagement & regretted attrition | Workforce engagement score and the rate of regretted (unwanted) attrition | score + % | Lagging | C-14 |
| M-30 | Critical-skills & succession coverage | Share of critical roles with ready successors and required skills covered (SFIA-informed) | % | Leading | C-14 |
| M-31 | Business-partner satisfaction (IT NPS) | Satisfaction or net promoter score of business stakeholders toward IT as a partner | score/NPS | Lagging | C-04 |

Note: M-31 was added after the registry was first drafted, so the library now holds 31 metrics (M-01 to M-31, contiguous). C-04 (Stakeholder Influence) should reference M-31 alongside its proxies.

## Suggested worked examples for Section 7 (Agent E picks at least 5)
M-16 lead time for changes; M-01 + M-02 IT spend % of revenue and the run/grow/transform split; M-05 or M-06 cloud unit cost / cloud waste (FinOps); M-03 benefits realization; M-10 application rationalization; M-20 service availability and SLA attainment; M-08 digital/AI initiative success rate.
