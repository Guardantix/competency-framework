# kpi-registry.md — KPI/OKR Registry Skeleton (LOCKED CONTRACT)

The single source of truth for metric IDs. Section 3 references by M-ID only. **Section 7 (Agent H) expands every row** into full formula (numerator/denominator), data source, typical range with citation, and worked examples (5+). Do NOT invent new M-IDs; if a needed metric is missing, flag it in your manifest.

L = leading, Lag = lagging. Apply the Goodhart caution to all delivery/productivity metrics (M-01..M-08): read as a counterbalanced set, never single numbers.

| M-ID | Name | One-line definition | Unit | L/Lag | Primary source |
|---|---|---|---|---|---|
| M-01 | Deployment Frequency | How often the org successfully releases to production. | deploys / time | L | [S-02] |
| M-02 | Lead Time for Changes | Time from code committed to running in production. | hours/days | L | [S-02] |
| M-03 | Change Failure Rate | Share of deployments causing a production failure requiring remediation. | % | Lag | [S-02][S-06] |
| M-04 | Failed-Deployment Recovery Time | Time to restore service after a failed deployment (formerly MTTR). | hours | Lag | [S-02] |
| M-05 | Reliability / Operational Performance | Degree to which the service meets reliability targets (DORA 5th metric). | % / composite | Lag | [S-02] |
| M-06 | Diffs (PRs) per Engineer | Throughput proxy: merged changes per engineer per period (DX Core 4 speed). | diffs / eng / wk | L | [S-06] |
| M-07 | Developer Experience Index (DXI) | 14-item survey score of friction/experience (DX Core 4 effectiveness; SPACE satisfaction; DevEx). | index 0-100 | L | [S-06][S-04][S-05] |
| M-08 | Percent Time on New Capabilities | Share of engineering time on new value vs maintenance (DX Core 4 impact). | % | Lag | [S-06] |
| M-09 | SLO Attainment / Error-Budget Burn | Attainment of service-level objectives and rate of error-budget consumption. | % / burn rate | L & Lag | [S-19] |
| M-10 | Escaped Defect & Rework Rate | Defects found post-release; share of work that is rework. | defects / KLOC; % | Lag | [S-03] |
| M-11 | Incident Frequency / MTBF | Rate of production incidents; mean time between failures. | count / period; hrs | Lag | [S-19] |
| M-12 | Critical Vulnerability Remediation Time | Time to remediate critical/high vulnerabilities in product/SDLC. | hours/days | L | [S-18] |
| M-13 | Software Supply-Chain Integrity | Composite: SBOM coverage, SLSA build level, OpenSSF Scorecard. | % / level / 0-10 | L | [S-21][S-22][S-24] |
| M-14 | Cloud Unit Cost / Cost-per-Transaction | Cloud cost normalized to a business unit (per transaction/customer/request). | $ / unit | Lag | [S-20] |
| M-15 | R&D Spend as % of Revenue | Engineering/R&D spend over revenue. | % | Lag | [S-39] |
| M-16 | Software Capitalization Ratio | Share of engineering cost capitalized vs expensed (capex/opex split). | % | Lag | [confirm at cite-time] |
| M-17 | Technical-Debt Ratio | Remediation cost over development cost (or debt as % of estate). | % / ratio | Lag | [S-13] |
| M-18 | Technology-Bet ROI / Engineering Cost-to-Value | Value delivered per unit of engineering investment; bet payoff. | ratio / $ | Lag | [S-41] |
| M-19 | Architecture Fitness-Function Pass Rate | Share of automated architecture fitness functions passing. | % | L | [S-13] |
| M-20 | Platform Adoption Rate | Share of eligible teams/services using the internal developer platform. | % | L | [S-43] |
| M-21 | Developer Onboarding Time-to-First-Commit | Time for a new engineer to ship first production change. | days | L | [S-06] |
| M-22 | Regretted Engineering Attrition | Annualized voluntary loss of engineers the org wanted to keep. | % / yr | Lag | [S-37] |
| M-23 | Talent Density & Critical-Skills Coverage | Coverage of critical skills vs demand (SFIA-informed). | % / index | Lag | [S-36] |
| M-24 | Succession / Bench Coverage | Share of critical roles with a ready successor. | % | L | [S-36] |
| M-25 | Time-to-Market | Idea-to-production cycle time for a meaningful capability. | days/weeks | Lag | [S-06] |
| M-26 | Innovation Portfolio Yield | % revenue from new bets; horizon mix; TRL progression for deep tech. | % / mix | Lag & L | [S-10][S-48] |
| M-27 | AI/ML Model Lifecycle Velocity | Model eval pass rate; deploy-to-production rate for ML/AI. | % / rate | L | [S-26] |
| M-28 | AI Governance Coverage | % of AI systems with documented risk assessment, model cards, evals. | % | L | [S-27][S-28] |
| M-29 | Regulatory & Compliance Readiness | Control coverage against applicable regimes (EU AI Act, EU DORA, CRA, sector). | % | L | [S-29][S-30][S-31] |
| M-30 | Executive Technology Confidence Index | Structured board/CEO/CPO/CFO pulse on technology trust and delivery confidence. | index 0-100 | L | [S-46] |
| M-31 | Roadmap Commitment Reliability | Say-do ratio: committed roadmap outcomes delivered on time. | % | L | [S-16] |
| M-32 | External Technology Influence / DevRel Reach | Technical brand reach: community/contribution, standards participation, field/customer engagement. | composite | Lag | [S-38] |

**Coverage check (every competency references >= 3):** C-01: M-25,26,18,15 | C-02: M-26,27,15,18 | C-03: M-14,15,16,17,18 | C-04: M-17,19,10,09 | C-05: M-01,02,25,08,07 | C-06: M-01,02,03,04,06 | C-07: M-27,28,25,14 | C-08: M-20,21,09,14 | C-09: M-09,04,10,11,12,13 | C-10: M-13,18,14 | C-11: M-22,20,07,25 | C-12: M-22,23,24,21,07 | C-13: M-28,29,12,13 | C-14: M-30,31,32,26.
