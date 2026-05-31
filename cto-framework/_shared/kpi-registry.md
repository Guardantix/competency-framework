# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)

The single source of truth for metric identity. **32 metrics, IDs M-01 to M-32, contiguous, no gaps.** Section 3 competency tables reference these by ID only and never redefine a formula. **Section 7 (Agent H) expands each row** into full formula (numerator/denominator), data source, typical range with citation, and worked examples (5+). L = leading, Lag = lagging; some metrics legitimately serve as both (for example M-09 and M-26). Do NOT invent new M-IDs; if a needed metric is missing, flag it in the manifest.

DORA disambiguation: metrics M-01 to M-06 are **DORA (DevOps, Four Keys)** delivery metrics and DX Core 4 throughput proxies. Apply the Goodhart caution to all delivery/productivity metrics (M-01 to M-08): read as a counterbalanced set, never single numbers. M-29 tracks **EU DORA (Digital Operational Resilience Act)** regulatory readiness. Never write the bare term "DORA".

| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |
|----|--------|---------------------|------|----------|--------------------|
| M-01 | Deployment Frequency | How often the org successfully releases to production. | deploys / time | L | C-06 |
| M-02 | Lead Time for Changes | Time from code committed to running in production. | hours/days | L | C-06 |
| M-03 | Change Failure Rate | Share of deployments causing a production failure requiring remediation. | % | Lag | C-06 |
| M-04 | Failed-Deployment Recovery Time | Time to restore service after a failed deployment (formerly MTTR). | hours | Lag | C-09 |
| M-05 | Reliability / Operational Performance | Degree to which the service meets reliability targets (DORA fifth metric). | % / composite | Lag | C-06 |
| M-06 | Diffs (PRs) per Engineer | Throughput proxy: merged changes per engineer per period (DX Core 4 speed). | diffs / eng / wk | L | C-06 |
| M-07 | Developer Experience Index (DXI) | 14-item survey score of friction/experience (DX Core 4 effectiveness; SPACE satisfaction; DevEx). | index 0-100 | L | C-05 |
| M-08 | Percent Time on New Capabilities | Share of engineering time on new value vs maintenance (DX Core 4 impact). | % | Lag | C-05 |
| M-09 | SLO Attainment / Error-Budget Burn | Attainment of service-level objectives and rate of error-budget consumption. | % / burn rate | L & Lag | C-09 |
| M-10 | Escaped Defect and Rework Rate | Defects found post-release; share of work that is rework. | defects / KLOC; % | Lag | C-09 |
| M-11 | Incident Frequency / MTBF | Rate of production incidents; mean time between failures. | count / period; hrs | Lag | C-09 |
| M-12 | Critical Vulnerability Remediation Time | Time to remediate critical/high vulnerabilities in product/SDLC. | hours/days | L | C-09 |
| M-13 | Software Supply-Chain Integrity | Composite: SBOM coverage, SLSA build level, OpenSSF Scorecard. | % / level / 0-10 | L | C-09 |
| M-14 | Cloud Unit Cost / Cost-per-Transaction | Cloud cost normalized to a business unit (per transaction/customer/request). | $ / unit | Lag | C-03 |
| M-15 | R&D Spend as % of Revenue | Engineering/R&D spend over revenue. | % | Lag | C-03 |
| M-16 | Software Capitalization Ratio | Share of engineering cost capitalized vs expensed (capex/opex split). | % | Lag | C-03 |
| M-17 | Technical-Debt Ratio | Remediation cost over development cost (or debt as % of estate). | % / ratio | Lag | C-03 |
| M-18 | Technology-Bet ROI / Engineering Cost-to-Value | Value delivered per unit of engineering investment; bet payoff. | ratio / $ | Lag | C-03 |
| M-19 | Architecture Fitness-Function Pass Rate | Share of automated architecture fitness functions passing. | % | L | C-04 |
| M-20 | Platform Adoption Rate | Share of eligible teams/services using the internal developer platform. | % | L | C-08 |
| M-21 | Developer Onboarding Time-to-First-Commit | Time for a new engineer to ship first production change. | days | L | C-12 |
| M-22 | Regretted Engineering Attrition | Annualized voluntary loss of engineers the org wanted to keep. | % / yr | Lag | C-12 |
| M-23 | Talent Density and Critical-Skills Coverage | Coverage of critical skills vs demand (SFIA-informed). | % / index | Lag | C-12 |
| M-24 | Succession / Bench Coverage | Share of critical roles with a ready successor. | % | L | C-12 |
| M-25 | Time-to-Market | Idea-to-production cycle time for a meaningful capability. | days/weeks | Lag | C-05 |
| M-26 | Innovation Portfolio Yield | % revenue from new bets; horizon mix; TRL progression for deep tech. | % / mix | Lag & L | C-01 |
| M-27 | AI/ML Model Lifecycle Velocity | Model eval pass rate; deploy-to-production rate for ML/AI. | % / rate | L | C-07 |
| M-28 | AI Governance Coverage | % of AI systems with documented risk assessment, model cards, evals. | % | L | C-13 |
| M-29 | Regulatory and Compliance Readiness | Control coverage against applicable regimes (EU AI Act, EU DORA, CRA, sector). | % | L | C-13 |
| M-30 | Executive Technology Confidence Index | Structured board/CEO/CPO/CFO pulse on technology trust and delivery confidence. | index 0-100 | L | C-14 |
| M-31 | Roadmap Commitment Reliability | Say-do ratio: committed roadmap outcomes delivered on time. | % | L | C-14 |
| M-32 | External Technology Influence / DevRel Reach | Technical brand reach: community/contribution, standards participation, field/customer engagement. | composite | Lag | C-14 |

## Coverage check (every competency references >= 3)
C-01: M-25,26,18,15 | C-02: M-26,27,15,18 | C-03: M-14,15,16,17,18 | C-04: M-17,19,10,09 | C-05: M-01,02,25,08,07 | C-06: M-01,02,03,04,06 | C-07: M-27,28,25,14 | C-08: M-20,21,09,14 | C-09: M-09,04,10,11,12,13 | C-10: M-13,18,14 | C-11: M-22,20,07,25 | C-12: M-22,23,24,21,07 | C-13: M-28,29,12,13 | C-14: M-30,31,32,26.

## Suggested worked examples for Section 7 (Agent H picks at least 5)
M-02 lead time for changes; M-03 change failure rate; M-09 SLO error-budget burn; M-04 failed-deployment recovery time; M-14 cloud unit cost / cost-per-transaction; M-17 technical-debt ratio; plus a bonus M-15 R&D spend as % of revenue.
