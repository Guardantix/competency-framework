# 7) KPI/OKR and Formulas Library

This section is the single source of truth for every metric ID (M-ID) referenced anywhere in this report. Section 3 references metrics by M-ID only and never redefines them. Each M-ID below carries a stable identifier, name, definition, formula, unit, operational data source, a leading-versus-lagging tag, and a typical range with citation where one exists. The leading/lagging tags are carried verbatim from the locked kpi-registry; some metrics legitimately serve as both (for example M-09 and M-26).

A note on the "Typical range" column. The master source registry documents the structure of recognized frameworks (DORA, SPACE, DevEx, DX Core 4, SRE, FinOps, NIST, and others); it does not contain numeric benchmark thresholds. The widely quoted DORA Elite/High/Medium/Low performance tiers (for example "lead time under one hour") were dropped in the 2025 DORA edition, which reframed around AI-assisted software development and seven team archetypes ([S-01]). For that reason most ranges below are tagged [UNVERIFIED - confirm before use]: state your own current, locally relevant target at cite-time rather than importing a remembered industry number. The exceptions are the few metrics backed by the DX Core 4 2024 benchmark release (M-03, M-06, M-08), which carry verified 2024 figures ([S-54]). Definitions and formulas, by contrast, trace cleanly to the framework S-IDs.

## Goodhart's Law caution (read before using any single metric)

When a measure becomes a target, it ceases to be a good measure. This applies most sharply to the developer-productivity and delivery metrics (M-01 through M-08). A single number such as deploys per week, diffs per engineer, or change failure rate invites gaming: engineers optimize the metric rather than the outcome the metric was meant to approximate. The discipline is to read these as a counterbalanced set, never as isolated targets. Pair throughput (M-01, M-06) with quality (M-03, M-10) and experience (M-07); pair speed (M-02, M-25) with stability (M-04, M-09). The DX Core 4 model is explicitly constructed this way, unifying DORA, SPACE, and DevEx so that speed, quality, effectiveness, and impact are read together ([S-06][S-04]). Treat any single-number developer-productivity claim, especially one used for individual performance management, as a misuse.

## Delivery (DORA (DevOps, Four Keys) plus DX Core 4 throughput)

These are DORA (DevOps, Four Keys) delivery metrics and DX Core 4 throughput proxies. Read as a counterbalanced set per the Goodhart caution above.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-01 | Deployment Frequency | How often the org successfully releases to production ([S-02]). | Count of successful production deployments / time window | deploys / time | CI/CD pipeline plus deployment/release tooling | L | [UNVERIFIED - confirm before use]; 2025 DORA dropped the Elite/High tiers ([S-01]) |
| M-02 | Lead Time for Changes | Time from code committed to that change running in production ([S-02]). | Median or P50 of (production-release timestamp - commit timestamp) across changes in window | hours / days | VCS commit data joined to CI/CD deploy events | L | [UNVERIFIED - confirm before use] ([S-01]) |
| M-03 | Change Failure Rate | Share of deployments that cause a production failure requiring remediation (hotfix, rollback, patch) ([S-02][S-06]). | Failed deployments / total deployments x 100 | % | CI/CD deploy log joined to incident/rollback tracker | Lag | Mean 2.8% to 4.6% across demographic groups, 2024 ([S-54]); 2025 DORA dropped the Elite/High tiers ([S-01]) |
| M-04 | Failed-Deployment Recovery Time | Time to restore service after a failed deployment (formerly MTTR) ([S-02]). | Median of (service-restored timestamp - failure-detected timestamp) across failed deployments | hours | Incident tracker plus deploy log | Lag | [UNVERIFIED - confirm before use] ([S-01]) |
| M-05 | Reliability / Operational Performance | Degree to which the service meets its reliability targets; the DORA fifth metric ([S-02]). | Composite of SLO attainment (see M-09) and availability against target | % / composite | SLO/monitoring platform | Lag | [UNVERIFIED - confirm before use] |
| M-06 | Diffs (PRs) per Engineer | Throughput proxy: merged changes per engineer per period; DX Core 4 speed dimension ([S-06]). | Merged pull requests in window / active engineers / weeks | diffs / eng / wk | VCS / code-review platform plus HRIS headcount | L | Top quartile 4.3 (small/medium tech) and 3.3 (large non-tech) per eng per week, 2024; use P75 as target ([S-54]) |
| M-25 | Time-to-Market | Idea-to-production cycle time for a meaningful capability ([S-06]). | Production-launch date - idea/commit-to-build date, for a defined capability | days / weeks | Product/portfolio tracker joined to release tooling | Lag | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-02], [S-06], [S-01], [S-04].

## Reliability and Quality

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-07 | Developer Experience Index (DXI) | 14-item survey score of friction and experience; DX Core 4 effectiveness, SPACE satisfaction, DevEx ([S-06][S-04][S-05]). | Normalized aggregate of 14 survey items rescaled to 0-100 | index 0-100 | Developer survey instrument (DXI) | L | [UNVERIFIED - confirm before use] |
| M-08 | Percent Time on New Capabilities | Share of engineering time on new value versus maintenance; DX Core 4 impact ([S-06]). | Hours (or capacity) on new-capability work / total engineering hours x 100 | % | Work-tracking / time-allocation system | Lag | No single benchmark; DX Core 4 2024 reports company-type spreads of roughly 2.5 hours per developer per week ([S-54]) |
| M-09 | SLO Attainment / Error-Budget Burn | Attainment of service-level objectives and the rate at which the error budget is consumed ([S-19]). | Attainment = good events / valid events x 100. Error budget = (1 - SLO target). Burn rate = observed error rate / (1 - SLO target) | % / burn rate | SLO/observability platform (SLI time series) | L & Lag | [UNVERIFIED - confirm before use] |
| M-10 | Escaped Defect and Rework Rate | Defects found after release; share of effort that is rework ([S-03]). | Escaped defects / KLOC (or per release); rework = rework hours / total hours x 100 | defects/KLOC; % | Defect/issue tracker plus VCS churn analysis | Lag | [UNVERIFIED - confirm before use] |
| M-11 | Incident Frequency / MTBF | Rate of production incidents; mean time between failures ([S-19]). | Incident count / period; MTBF = total operating time / number of failures | count/period; hrs | Incident-management / on-call platform | Lag | [UNVERIFIED - confirm before use] |
| M-19 | Architecture Fitness-Function Pass Rate | Share of automated architecture fitness functions passing ([S-13]). | Passing fitness functions / total fitness functions x 100 | % | CI pipeline fitness-function test results | L | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-19], [S-06], [S-03], [S-13], [S-05].

## Security and Supply Chain

CTO ownership here is security-by-design in the product and SDLC, partnering with the CISO on the broader program. EU DORA (Digital Operational Resilience Act) regulatory readiness is tracked separately under M-29 in Governance.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-12 | Critical Vulnerability Remediation Time | Time to remediate critical/high vulnerabilities in the product and SDLC ([S-18]). | Median of (remediation/patch timestamp - vulnerability-disclosure timestamp) for critical/high findings | hours / days | Vulnerability scanner / SCA plus ticketing | L | [UNVERIFIED - confirm before use] |
| M-13 | Software Supply-Chain Integrity | Composite of SBOM coverage, SLSA build level, and OpenSSF Scorecard ([S-21][S-22][S-24]). | Composite: SBOM coverage = artifacts with SBOM / total artifacts x 100; SLSA build level (L1-L3); Scorecard score 0-10 | % / level / 0-10 | Build/CI provenance, SBOM tooling, Scorecard | L | [UNVERIFIED - confirm before use]; Scorecard checks scored 0-10 ([S-22]) |

Load-bearing S-IDs: [S-18], [S-21], [S-22], [S-24].

## Economics

CTO owns technology economics in partnership with the CFO and the FinOps practice ([S-20]). Cross-reference Section 9 for benchmark detail.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-14 | Cloud Unit Cost / Cost-per-Transaction | Cloud cost normalized to a business unit such as a transaction, customer, or request ([S-20]). | Total attributed cloud cost in window / count of business units (transactions, customers, requests) | $ / unit | Cloud billing/cost-management API plus business-volume metric | Lag | [UNVERIFIED - confirm before use] |
| M-15 | R&D Spend as % of Revenue | Engineering/R&D spend over revenue ([S-39]). | Total R&D (engineering) spend in period / total revenue in period x 100 | % | Finance/ERP (cost ledger) joined to revenue | Lag | [UNVERIFIED - confirm before use] ([S-39]) |
| M-16 | Software Capitalization Ratio | Share of engineering cost capitalized versus expensed (capex/opex split). | Capitalized software development cost / total software development cost x 100 | % | Finance/ERP capitalization ledger plus timesheet allocation | Lag | [UNVERIFIED - confirm before use] [confirm authority at cite-time] |
| M-17 | Technical-Debt Ratio | Remediation cost over development cost, or debt as a share of the estate ([S-13]). | Estimated remediation cost / estimated development (rebuild) cost x 100 | % / ratio | Static-analysis / code-quality platform estimates | Lag | [UNVERIFIED - confirm before use] |
| M-18 | Technology-Bet ROI / Engineering Cost-to-Value | Value delivered per unit of engineering investment; bet payoff ([S-41]). | Value attributed to the bet (revenue, cost saved, risk reduced) / engineering investment in the bet | ratio / $ | Finance plus product-analytics value attribution | Lag | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-20], [S-39], [S-13], [S-41].

## Platform and Talent

"Platform" here means an internal developer platform (platform engineering sense), not a platform business model or a cloud platform.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-20 | Platform Adoption Rate | Share of eligible teams or services using the internal developer platform ([S-43]). | Eligible teams/services using the platform / total eligible teams/services x 100 | % | Platform telemetry / service catalog | L | [UNVERIFIED - confirm before use] |
| M-21 | Developer Onboarding Time-to-First-Commit | Time for a new engineer to ship their first production change ([S-06]). | Median of (first merged-to-production commit date - start date) across new hires | days | HRIS start dates joined to VCS/deploy events | L | [UNVERIFIED - confirm before use] |
| M-22 | Regretted Engineering Attrition | Annualized voluntary loss of engineers the org wanted to keep ([S-37]). | Regretted voluntary leavers in period / average headcount, annualized x 100 | % / yr | HRIS plus manager-flagged regret coding | Lag | [UNVERIFIED - confirm before use] |
| M-23 | Talent Density and Critical-Skills Coverage | Coverage of critical skills versus demand, SFIA-informed ([S-36]). | Critical-skill positions adequately covered / critical-skill positions required x 100 | % / index | Skills inventory mapped to SFIA 9 (147 skills, 7 levels) ([S-36]) | Lag | [UNVERIFIED - confirm before use] |
| M-24 | Succession / Bench Coverage | Share of critical roles with a ready successor ([S-36]). | Critical roles with a ready-now/ready-later successor / total critical roles x 100 | % | Succession plan / talent-review records | L | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-43], [S-06], [S-37], [S-36].

## Strategy, Innovation and AI

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-26 | Innovation Portfolio Yield | Revenue from new bets; horizon mix; TRL progression for deep tech ([S-10][S-48]). | New-bet revenue / total revenue x 100; plus horizon-mix split and count of TRL-stage advances | % / mix | Product-analytics, finance, portfolio/TRL tracker | Lag & L | [UNVERIFIED - confirm before use]; TRL is a 1-9 scale ([S-10]) |
| M-27 | AI/ML Model Lifecycle Velocity | Model evaluation pass rate; deploy-to-production rate for ML/AI ([S-26]). | Models passing eval gate / models evaluated x 100; deploy rate = models promoted to prod / models trained x 100 | % / rate | MLOps/model registry plus evaluation harness | L | [UNVERIFIED - confirm before use] |
| M-28 | AI Governance Coverage | Share of AI systems with documented risk assessment, model cards, and evals ([S-27][S-28]). | AI systems with risk assessment + model card + evals / total AI systems x 100 | % | AI system inventory / governance register | L | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-26], [S-27], [S-28], [S-10], [S-48].

## Governance and Influence

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-29 | Regulatory and Compliance Readiness | Control coverage against applicable regimes including EU AI Act, EU DORA (Digital Operational Resilience Act), the EU Cyber Resilience Act, and sector regimes ([S-29][S-30][S-31]). | Controls implemented and evidenced / controls required by applicable regimes x 100 | % | GRC / control-management platform | L | [UNVERIFIED - confirm before use] |
| M-30 | Executive Technology Confidence Index | Structured board/CEO/CPO/CFO pulse on technology trust and delivery confidence ([S-46]). | Normalized aggregate of structured pulse-survey responses rescaled to 0-100 | index 0-100 | Executive/board pulse-survey instrument | L | [UNVERIFIED - confirm before use] |
| M-31 | Roadmap Commitment Reliability | Say-do ratio: committed roadmap outcomes delivered on time ([S-16]). | Committed outcomes delivered on time / committed outcomes x 100 | % | Roadmap/portfolio tracker | L | [UNVERIFIED - confirm before use] |
| M-32 | External Technology Influence / DevRel Reach | Technical brand reach: community contribution, standards participation, field and customer engagement ([S-38]). | Composite of contribution counts, standards-body roles, talks, and reference engagements | composite | DevRel analytics, contribution and event records | Lag | [UNVERIFIED - confirm before use] |

Load-bearing S-IDs: [S-29], [S-30], [S-31], [S-46], [S-16], [S-38].

## Worked Examples

All inputs below are stated assumptions, not benchmark claims. All outputs are illustrative computations to show method and units, not target values.

### Example 1: M-02 Lead Time for Changes

Assume a two-week window with five changes reaching production. The elapsed time from commit to production for each: 3.0, 5.5, 9.0, 14.0, and 40.0 hours. Lead time is reported as the median (P50) to resist skew from the one long tail.

Sorted: 3.0, 5.5, 9.0, 14.0, 40.0 hours. The median is the middle value: 9.0 hours.

Result: median lead time for changes = 9.0 hours (illustrative). Note that the arithmetic mean would be (3.0 + 5.5 + 9.0 + 14.0 + 40.0) / 5 = 14.3 hours, inflated by the 40-hour outlier. This is why the median is the preferred reporting statistic.

### Example 2: M-03 Change Failure Rate

Assume 50 production deployments in a month. Of these, 4 required remediation (a rollback, hotfix, or patch) to recover from a production failure.

Change failure rate = failed deployments / total deployments x 100 = 4 / 50 x 100 = 8.0%.

Result: change failure rate = 8.0% (illustrative). Read alongside M-01 deployment frequency: a low failure rate achieved by deploying rarely is not an improvement, which is why this metric must travel with throughput per the Goodhart caution.

### Example 3: M-09 SLO Error-Budget Burn

Assume an availability SLO of 99.9% over a 30-day window. The error budget is the allowed unavailability: 1 - 0.999 = 0.001, or 0.1% of the window.

Total minutes in 30 days = 30 x 24 x 60 = 43,200 minutes. Error budget in minutes = 0.001 x 43,200 = 43.2 minutes of allowed downtime for the month.

Now assume that 8 days (a little over one quarter) into the window, the service has already accumulated 30 minutes of downtime. Budget consumed = 30 / 43.2 = 69.4% of the monthly budget used in roughly 27% of the window.

Burn rate (normalized) = (fraction of budget consumed) / (fraction of window elapsed) = 0.694 / 0.267 = 2.6x. A sustained burn rate above 1.0x means the budget will be exhausted before the window closes; at 2.6x it will exhaust at roughly day 11.5 of 30.

Result: 69.4% of the error budget consumed, burn rate 2.6x (illustrative). Action: a burn rate well above 1.0x triggers a freeze on risky changes and a shift of effort to reliability, per error-budget policy ([S-19]).

### Example 4: M-04 Failed-Deployment Recovery Time

Assume 3 failed deployments in a quarter, with recovery durations (failure detected to service restored) of 0.5, 2.0, and 6.0 hours.

Reported as the median: sorted values 0.5, 2.0, 6.0 hours; median = 2.0 hours.

Result: failed-deployment recovery time (median) = 2.0 hours (illustrative). Read with M-03: a higher change failure rate is more tolerable when recovery is fast and automated, so these two lagging metrics are interpreted together.

### Example 5: M-14 Cloud Unit Cost / Cost-per-Transaction

Assume a monthly cloud bill, attributed to one service, of $48,000. That service processed 12,000,000 billable transactions in the month.

Cost per transaction = total attributed cloud cost / transactions = $48,000 / 12,000,000 = $0.004 per transaction (0.4 cents).

Result: cloud unit cost = $0.004 per transaction (illustrative). The value of this metric is the trend: if transaction volume grows 25% next month to 15,000,000 while the bill rises only to $52,000, unit cost falls to $52,000 / 15,000,000 = $0.00347, evidence of improving cloud efficiency at scale ([S-20]). Absolute spend rising while unit cost falls is a healthy pattern that a raw bill alone would hide.

### Example 6: M-17 Technical-Debt Ratio

Assume a static-analysis platform estimates the cost to remediate all outstanding maintainability issues in a codebase at 90 engineer-days, and estimates the cost to develop (rebuild) the affected codebase at 1,500 engineer-days.

Technical-debt ratio = remediation cost / development cost x 100 = 90 / 1,500 x 100 = 6.0%.

Result: technical-debt ratio = 6.0% (illustrative). Interpreted as a trend rather than an absolute: a ratio that climbs release over release signals that debt is accruing faster than it is being paid down, which is the leading-versus-lagging insight that pairs M-17 with M-19 architecture fitness-function pass rate.

### Bonus check: M-15 R&D Spend as % of Revenue

Assume annual R&D (fully loaded engineering) spend of $9.0M and annual revenue of $30.0M.

R&D as % of revenue = R&D spend / revenue x 100 = 9.0 / 30.0 x 100 = 30.0%.

Result: R&D intensity = 30.0% of revenue (illustrative). This figure is meaningful only against a peer cohort at comparable stage and model; do not import a remembered cross-industry benchmark. State the locally relevant comparator at cite-time ([S-39]).
