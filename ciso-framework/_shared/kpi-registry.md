# kpi-registry.md — Locked KPI/OKR Registry Skeleton (READ-ONLY to sub-agents)

29 metrics. IDs are FINAL. Section 7 (Agent E) is the SINGLE source of truth: it expands each row
below into a full entry (definition, formula with numerator/denominator, unit, data source,
leading/lagging, typical range with citation, and worked examples for at least 5). Every other
section references metrics by ID only (e.g., `M-12`) and must NOT redefine them.

"Primary competencies" tells Section 3 authors which IDs are valid to cite for each competency.
Every competency C-01..C-14 has at least 3 metrics available. Do not invent new M-IDs; if a
genuinely missing metric is needed, propose it in your `_scratch` manifest for the orchestrator.

| ID | Name | One-line definition | Unit | Lead/Lag | Primary competencies |
|----|------|---------------------|------|----------|----------------------|
| M-01 | Mean Time to Detect (MTTD) | Avg time from compromise/initial activity to detection | hours | Lagging | C-10, C-11 |
| M-02 | Mean Time to Contain (MTTC) | Avg time from detection to containment | hours | Lagging | C-11, C-10 |
| M-03 | Mean Time to Recover (MTTRec) | Avg time from containment to restored normal operations | hours | Lagging | C-11 |
| M-04 | Critical/High Vulnerability SLA Compliance | Share of critical/high vulns remediated within policy SLA | % | Leading | C-05, C-07, C-13, C-09 |
| M-05 | Mean Time to Remediate Critical Vulns (MTTR-vuln) | Avg days to remediate a critical vulnerability | days | Lagging | C-05, C-07 |
| M-06 | Patch/Update Coverage within SLA | Share of in-scope assets patched within SLA window | % | Leading | C-05, C-06 |
| M-07 | Control Coverage vs Target Framework | Implemented controls / target controls (e.g., CSF/CIS) | % | Leading | C-01, C-05, C-13 |
| M-08 | MFA / Phishing-Resistant Auth Coverage | Share of accounts (esp. privileged) on MFA/PR auth | % | Leading | C-05, C-08 |
| M-09 | Privileged Access Review Completion | Share of privileged accounts reviewed/recertified on cycle | % | Leading | C-05, C-09, C-13 |
| M-10 | Phishing Simulation Failure (Click) Rate | Share of users who click/submit in phishing simulations | % | Leading | C-04, C-10 |
| M-11 | Security Training Completion | Share of workforce completing required training on time | % | Leading | C-04 |
| M-12 | Critical Third-Party Assessment Coverage | Share of critical vendors with current risk assessment | % | Leading | C-12 |
| M-13 | Third-Party Finding Closure | Closure rate / mean time to close third-party findings | % or days | Lagging | C-12 |
| M-14 | SBOM Coverage for Critical Apps | Share of critical apps with a current, ingested SBOM | % | Leading | C-12, C-07 |
| M-15 | Cloud Critical Misconfiguration Rate (CSPM) | Critical cloud misconfigurations per 100 resources | count/100 | Leading | C-06 |
| M-16 | IaC Policy-as-Code Pass Rate | Share of IaC builds passing security policy gates | % | Leading | C-06, C-07 |
| M-17 | Detection Coverage vs MITRE ATT&CK | Share of prioritized ATT&CK techniques with validated detections | % | Leading | C-10 |
| M-18 | Exercise Cadence and Action Closure | Tabletop/exercise frequency and % of action items closed | count/% | Leading | C-11 |
| M-19 | Recovery Test Success (RTO/RPO met) | Share of recovery tests meeting RTO/RPO targets | % | Leading | C-11 |
| M-20 | Data Classification Coverage | Share of in-scope data assets classified per policy | % | Leading | C-08 |
| M-21 | DLP / Sensitive-Data Egress Events | Count of confirmed sensitive-data egress/DLP events | count/period | Lagging | C-08 |
| M-22 | Sanctioned AI/Model Inventory Coverage | Share of deployed AI/models in the governed inventory | % | Leading | C-09 |
| M-23 | AI Risk/Impact Assessment Completion | Share of deployed AI use-cases with completed risk assessment | % | Leading | C-09, C-13 |
| M-24 | Security Program Maturity Score | Composite maturity (e.g., CSF tier, normalized) | index 0-4 | Lagging | C-01, C-02, C-03, C-13, C-14 |
| M-25 | KRIs Within Risk Appetite/Tolerance | Share of KRIs operating within stated appetite/tolerance | % | Lagging | C-01, C-03, C-13, C-14 |
| M-26 | Audit/Regulatory Findings and Overdue Remediation | Open findings count and % past remediation due date | count/% | Lagging | C-03, C-13, C-14 |
| M-27 | Security Spend Efficiency | Security spend as % of IT budget; cost per unit risk reduced | % / ratio | Lagging | C-02 |
| M-28 | Quantified Loss Exposure (ALE/FAIR) | Annualized loss expectancy / quantified risk exposure | currency | Lagging | C-01, C-02, C-13 |
| M-29 | Security Role Vacancy / Time-to-Hire | Vacancy rate and mean time to fill security roles | % / days | Lagging | C-04 |

## Worked examples Section 7 must include (at least 5, with units and stated assumptions)
MTTD (M-01), MTTR-style (M-02 or M-05), vulnerability SLA compliance % (M-04), third-party
finding closure rate (M-13), and control-coverage % (M-07). Add others as space allows (e.g.,
M-28 ALE via FAIR-style loss-event-frequency x loss-magnitude).
