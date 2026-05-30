## 7) KPI/OKR and Formulas Library

This section is the single source of truth for the 29 metrics (M-01 through M-29). Every other section (notably Section 3 competency KPIs, Section 5 rubric, and Section 11 board metrics pack) references these metrics by ID and name only and must not redefine them. Each entry below carries nine attributes: ID, name, definition, formula, unit, data source, leading/lagging tag, and a typical range or target with a citation where one is defensible.

A note on benchmarks before the catalog: most of these are operational program targets that an organization sets against its own risk appetite, not externally published constants. Where a credible external benchmark exists, it is cited. Where it does not, the entry reads `[UNVERIFIED - confirm before use]`, which means a CISO should set the target locally and confirm any number before publishing it to a board. Inventing a plausible range would be worse than admitting the gap.

### 7.1 Metric catalog (M-01 to M-29)

Each block follows the same order: Definition | Formula | Unit | Data source | Lead/Lag | Typical range or target.

**M-01 Mean Time to Detect (MTTD)**
- Definition: Average elapsed time from initial compromise or first malicious activity to the moment detection occurs.
- Formula: MTTD = (sum of (detection timestamp minus compromise/initial-activity timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: SIEM/XDR alerting, incident-management/ticketing system, post-incident timeline reconstruction.
- Tag: Lagging.
- Typical range/target: The IBM Cost of a Data Breach Report 2025 reports a global mean breach lifecycle (identify plus contain) of 241 days, the identify portion being the larger share [S35]. Mature programs target detection in hours to a few days for high-priority telemetry; set MTTD targets per detection surface. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**M-02 Mean Time to Contain (MTTC)**
- Definition: Average elapsed time from detection to containment (threat actor activity stopped and lateral movement halted).
- Formula: MTTC = (sum of (containment timestamp minus detection timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: Incident-management system, SOAR/response runbooks, IR case records.
- Tag: Lagging.
- Typical range/target: Within the 241-day breach lifecycle reported for 2025, the contain portion is the smaller share and is the component most improved by automation [S35]. Mature programs target containment for critical incidents in hours. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**M-03 Mean Time to Recover (MTTRec)**
- Definition: Average elapsed time from containment to restoration of normal operations for affected services.
- Formula: MTTRec = (sum of (normal-operations-restored timestamp minus containment timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: Incident-management system, change/restore records, service-management (ITSM) tooling.
- Tag: Lagging.
- Typical range/target: Bound to declared recovery-time objectives (RTOs) per service tier; see M-19 for RTO/RPO test success. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**M-04 Critical/High Vulnerability SLA Compliance**
- Definition: Share of critical and high-severity vulnerabilities remediated within the policy service-level agreement (SLA) window.
- Formula: Compliance % = (critical/high vulns remediated within SLA / total critical/high vulns due in period) x 100.
- Unit: %.
- Data source: Vulnerability-management platform, asset inventory, remediation/patch tickets.
- Tag: Leading.
- Typical range/target: Programs target high on-SLA closure; policy SLA windows for critical/high are short (shortest for critical) but are set per organization. Specific target and SLA window: `[UNVERIFIED - confirm before use]`.

**M-05 Mean Time to Remediate Critical Vulns (MTTR-vuln)**
- Definition: Average elapsed days to remediate a critical vulnerability from detection/disclosure to verified fix.
- Formula: MTTR-vuln = (sum of (remediation-verified date minus detection date) for critical vulns) / (number of critical vulns remediated in period).
- Unit: days.
- Data source: Vulnerability-management platform, remediation tickets, configuration/patch records.
- Tag: Lagging.
- Typical range/target: Driven by the policy SLA window (see M-04). The Verizon 2025 DBIR underscores urgency: exploitation of known vulnerabilities remains a major initial-access vector [S30]. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-06 Patch/Update Coverage within SLA**
- Definition: Share of in-scope assets patched within the SLA window for the relevant update.
- Formula: Coverage % = (in-scope assets patched within SLA / total in-scope assets due for the update) x 100.
- Unit: %.
- Data source: Patch-management/endpoint-management tooling, asset inventory.
- Tag: Leading.
- Typical range/target: Mature programs target high coverage within the SLA window. Specific target: `[UNVERIFIED - confirm before use]`.

**M-07 Control Coverage vs Target Framework**
- Definition: Proportion of target framework controls implemented (e.g., NIST CSF 2.0 or CIS Controls v8.1).
- Formula: Coverage % = (number of target controls implemented / total target controls in scope) x 100.
- Unit: %.
- Data source: GRC platform, control self-assessments, framework mapping (e.g., to [S1] CSF 2.0 or [S14] CIS v8.1).
- Tag: Leading.
- Typical range/target: Target is set by the program against the chosen framework baseline (e.g., CSF 2.0 [S1], CIS v8.1 [S14]); a maturing program sets a phased coverage roadmap. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-08 MFA / Phishing-Resistant Auth Coverage**
- Definition: Share of accounts (especially privileged) protected by multi-factor authentication (MFA) or phishing-resistant authentication.
- Formula: Coverage % = (accounts on MFA/phishing-resistant auth / total in-scope accounts) x 100 (report privileged subset separately).
- Unit: %.
- Data source: Identity provider (IdP), privileged access management (PAM), directory services.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports stolen credentials as a leading initial-access vector (around 22% of breaches), which makes near-total privileged coverage the goal [S30]; target 100% for privileged accounts. Workforce-wide target: `[UNVERIFIED - confirm before use]`.

**M-09 Privileged Access Review Completion**
- Definition: Share of privileged accounts reviewed/recertified on the defined cycle.
- Formula: Completion % = (privileged accounts reviewed/recertified on cycle / total privileged accounts due for review) x 100.
- Unit: %.
- Data source: PAM, identity governance and administration (IGA), access-review records.
- Tag: Leading.
- Typical range/target: Programs target 100% on-cycle completion. Org-specific cycle and target: `[UNVERIFIED - confirm before use]`.

**M-10 Phishing Simulation Failure (Click) Rate**
- Definition: Share of users who click or submit credentials in phishing simulations.
- Formula: Click rate % = (users who clicked or submitted in simulation / users who received the simulation) x 100.
- Unit: %.
- Data source: Security awareness/phishing-simulation platform.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports a median phishing-simulation click-through rate of approximately 1.5%, described as having plateaued, while trained users report at roughly 21% [S30]. Lower is better; track report rate alongside click rate.

**M-11 Security Training Completion**
- Definition: Share of the workforce completing required security training on time.
- Formula: Completion % = (workforce completing required training on time / total workforce required to complete) x 100.
- Unit: %.
- Data source: Learning management system (LMS), HR roster for denominator.
- Tag: Leading.
- Typical range/target: Programs target high completion by the due date. Specific target: `[UNVERIFIED - confirm before use]`.

**M-12 Critical Third-Party Assessment Coverage**
- Definition: Share of critical vendors with a current risk assessment on file.
- Formula: Coverage % = (critical vendors with current assessment / total critical vendors) x 100.
- Unit: %.
- Data source: Third-party risk management (TPRM) platform, vendor/contract inventory.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports third-party involvement in roughly 30% of breaches (about double the prior year), which makes near-total coverage of critical vendors the goal [S30]; target 100% of critical vendors. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-13 Third-Party Finding Closure**
- Definition: Closure rate (or mean time to close) for findings raised against third parties.
- Formula: Closure rate % = (third-party findings closed within target / total third-party findings due in period) x 100. (Alternatively, mean time to close = sum of close durations / number of findings closed.)
- Unit: % or days.
- Data source: TPRM platform, vendor remediation tracking, contract/SLA records.
- Tag: Lagging.
- Typical range/target: Set against vendor remediation SLAs. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-14 SBOM Coverage for Critical Apps**
- Definition: Share of critical applications with a current, ingested software bill of materials (SBOM).
- Formula: Coverage % = (critical apps with current ingested SBOM / total critical apps) x 100.
- Unit: %.
- Data source: SBOM/SCA tooling, application inventory, CI/CD pipeline.
- Tag: Leading.
- Typical range/target: Programs target full coverage of critical apps over a phased rollout. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-15 Cloud Critical Misconfiguration Rate (CSPM)**
- Definition: Critical cloud misconfigurations normalized per 100 cloud resources.
- Formula: Rate = (critical misconfigurations detected / total cloud resources in scope) x 100.
- Unit: count per 100 resources.
- Data source: Cloud security posture management (CSPM) / cloud-native application protection platform (CNAPP).
- Tag: Leading.
- Typical range/target: Lower is better; trend toward zero critical misconfigurations. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-16 IaC Policy-as-Code Pass Rate**
- Definition: Share of infrastructure-as-code (IaC) builds passing security policy gates.
- Formula: Pass rate % = (IaC builds passing policy gates / total IaC builds evaluated) x 100.
- Unit: %.
- Data source: CI/CD pipeline, policy-as-code engine (e.g., OPA), IaC scanning tools.
- Tag: Leading.
- Typical range/target: Mature pipelines target high pass rates with failing builds blocked at the gate. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-17 Detection Coverage vs MITRE ATT&CK**
- Definition: Share of prioritized MITRE ATT&CK techniques with validated detections.
- Formula: Coverage % = (prioritized ATT&CK techniques with validated detection / total prioritized ATT&CK techniques) x 100.
- Unit: %.
- Data source: Detection-engineering backlog, SIEM/XDR rule inventory, purple-team/validation results.
- Tag: Leading.
- Typical range/target: Coverage is measured against a prioritized technique set, not the full matrix; set a phased target. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-18 Exercise Cadence and Action Closure**
- Definition: Frequency of tabletop/exercises and the share of resulting action items closed.
- Formula: Action closure % = (exercise action items closed within target / total exercise action items raised) x 100; cadence = number of exercises per period.
- Unit: count and %.
- Data source: Exercise/tabletop records, IR program tracker, action-item register.
- Tag: Leading.
- Typical range/target: Programs run exercises on a recurring cadence for key scenarios and target high action-item closure. Specific cadence and target: `[UNVERIFIED - confirm before use]`.

**M-19 Recovery Test Success (RTO/RPO met)**
- Definition: Share of recovery tests that meet recovery-time and recovery-point objectives (RTO/RPO).
- Formula: Success % = (recovery tests meeting RTO and RPO / total recovery tests run) x 100.
- Unit: %.
- Data source: BCM/DR test records, backup/restore logs, service-tier RTO/RPO definitions.
- Tag: Leading.
- Typical range/target: Programs target high success against declared RTO/RPO. Org-specific RTO/RPO and target: `[UNVERIFIED - confirm before use]`.

**M-20 Data Classification Coverage**
- Definition: Share of in-scope data assets classified per policy.
- Formula: Coverage % = (in-scope data assets classified / total in-scope data assets) x 100.
- Unit: %.
- Data source: Data discovery/classification tooling, data catalog, asset inventory.
- Tag: Leading.
- Typical range/target: Programs target high coverage over a phased rollout. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-21 DLP / Sensitive-Data Egress Events**
- Definition: Count of confirmed sensitive-data egress / data loss prevention (DLP) events.
- Formula: Count = number of confirmed (true-positive) sensitive-data egress/DLP events in period.
- Unit: count per period.
- Data source: DLP platform, CASB, email/endpoint/network egress monitoring.
- Tag: Lagging.
- Typical range/target: Lower is better; track confirmed events and trend. Org-specific threshold: `[UNVERIFIED - confirm before use]`.

**M-22 Sanctioned AI/Model Inventory Coverage**
- Definition: Share of deployed AI systems/models recorded in the governed inventory.
- Formula: Coverage % = (deployed AI/models in governed inventory / total deployed AI/models) x 100.
- Unit: %.
- Data source: AI/model inventory, governance register, discovery scans (shadow-AI detection).
- Tag: Leading.
- Typical range/target: Target full inventory coverage of deployed AI; align governance to [S8] NIST AI RMF and [S12] ISO/IEC 42001. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-23 AI Risk/Impact Assessment Completion**
- Definition: Share of deployed AI use-cases with a completed risk/impact assessment.
- Formula: Completion % = (deployed AI use-cases with completed assessment / total deployed AI use-cases) x 100.
- Unit: %.
- Data source: AI governance register, risk-assessment records, model inventory.
- Tag: Leading.
- Typical range/target: Target completion for all deployed AI use-cases, especially high-risk per [S18] EU AI Act and [S8] NIST AI RMF. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-24 Security Program Maturity Score**
- Definition: Composite maturity index (e.g., normalized CSF tier or equivalent).
- Formula: Index = weighted average of domain/function maturity scores, normalized to a 0-4 scale.
- Unit: index 0-4.
- Data source: Maturity assessment (self or third-party), GRC platform, framework mapping (e.g., [S1] CSF 2.0).
- Tag: Lagging.
- Typical range/target: Set a target tier on the roadmap; report trajectory rather than a single point. Org-specific target tier: `[UNVERIFIED - confirm before use]`.

**M-25 KRIs Within Risk Appetite/Tolerance**
- Definition: Share of key risk indicators (KRIs) operating within stated appetite/tolerance.
- Formula: % within appetite = (KRIs within appetite/tolerance / total KRIs tracked) x 100.
- Unit: %.
- Data source: GRC platform, risk register, KRI dashboard.
- Tag: Lagging.
- Typical range/target: Target the large majority of KRIs within appetite, with breaches escalated; align to [S15] FAIR-informed appetite statements. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-26 Audit/Regulatory Findings and Overdue Remediation**
- Definition: Count of open audit/regulatory findings and the share past their remediation due date.
- Formula: Overdue % = (open findings past due date / total open findings) x 100; report open-finding count alongside.
- Unit: count and %.
- Data source: GRC/audit-management platform, remediation tracker, regulator correspondence.
- Tag: Lagging.
- Typical range/target: Target zero overdue findings; trend open-finding count down. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-27 Security Spend Efficiency**
- Definition: Security spend as a share of IT budget; and cost per unit of risk reduced.
- Formula: Spend ratio % = (security spend / total IT budget) x 100; efficiency ratio = security spend / quantified risk reduced (link to M-28).
- Unit: % and ratio.
- Data source: Finance/budget systems, security cost center, risk-quantification model.
- Tag: Lagging.
- Typical range/target: Benchmarks vary widely by sector and size; do not publish a single ratio without a sector-matched source. Org-specific benchmark: `[UNVERIFIED - confirm before use]`.

**M-28 Quantified Loss Exposure (ALE/FAIR)**
- Definition: Annualized loss expectancy (ALE) / quantified risk exposure using a FAIR-style method.
- Formula: ALE = Loss Event Frequency (LEF) x Loss Magnitude (LM); equivalently ALE = Single Loss Expectancy (SLE) x Annualized Rate of Occurrence (ARO), where SLE = asset value x exposure factor [S15].
- Unit: currency.
- Data source: FAIR risk-quantification model/tooling, loss-event data, control and threat inputs, finance for asset/impact valuation.
- Tag: Lagging.
- Typical range/target: Output is organization- and scenario-specific; there is no universal range. Report exposure by scenario and track reduction. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-29 Security Role Vacancy / Time-to-Hire**
- Definition: Vacancy rate for security roles and mean time to fill.
- Formula: Vacancy rate % = (open security roles / total budgeted security roles) x 100; time-to-hire = mean (offer-accept date minus requisition-open date).
- Unit: % and days.
- Data source: HRIS/applicant tracking system (ATS), security org headcount plan.
- Tag: Lagging.
- Typical range/target: The ISC2 2025 Workforce Study reports roughly 59% of organizations citing critical or significant skills needs, which pressures both vacancy and time-to-fill [S31]. Org-specific target: `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the catalog (access date 2026-05-29 for all): [S35] IBM Cost of a Data Breach Report 2025 (breach lifecycle), 2025; [S30] Verizon DBIR, 2025 (phishing click rate, third-party involvement, stolen credentials); [S31] ISC2 Workforce Study, 2025 (skills needs); [S15] FAIR/Open FAIR (ALE method); [S1] NIST CSF 2.0 and [S14] CIS Controls v8.1 (control coverage baselines).

### 7.2 Worked example calculations

Each example states its assumptions, shows the arithmetic with units, and ties back to a metric ID. Numbers are illustrative inputs chosen to demonstrate the formula, not benchmarks.

**Example 1: MTTD (M-01)**
- Assumptions: In the quarter there were 4 incidents. Reconstructed timelines (compromise to detection): Incident A 12 hours, Incident B 30 hours, Incident C 6 hours, Incident D 96 hours.
- Calculation: MTTD = (12 + 30 + 6 + 96) hours / 4 incidents = 144 / 4 = 36 hours.
- Result: MTTD = 36 hours for the quarter. Interpretation: detection averages 1.5 days; the 96-hour outlier (Incident D) should be reviewed for a detection-coverage gap (see M-17). Context: IBM 2025 reports a 241-day mean breach lifecycle, so a 36-hour MTTD on monitored surfaces is strong, but only for telemetry actually in scope [S35].

**Example 2: MTTR-style, Mean Time to Contain (M-02)**
- Assumptions: Same 4 incidents. Detection-to-containment durations: A 4 hours, B 10 hours, C 2 hours, D 20 hours.
- Calculation: MTTC = (4 + 10 + 2 + 20) hours / 4 incidents = 36 / 4 = 9 hours.
- Result: MTTC = 9 hours. Interpretation: once detected, containment is fast; the gap is detection (MTTD 36 hours) not response. Within the 2025 breach lifecycle, containment is the component most reduced by automation, consistent with this profile [S35].

**Example 3: Critical/High Vulnerability SLA Compliance % (M-04)**
- Assumptions: SLA window for critical/high is the organization's policy (assumed for this example only). In the period, 250 critical/high vulnerabilities were due. Of those, 230 were remediated within the SLA window and 20 were not.
- Calculation: Compliance % = (230 / 250) x 100 = 92%.
- Result: SLA compliance = 92%. Interpretation: compare this computed value against the program's own target (set locally, not an externally fixed constant); the 20 late items should be triaged by exploitability, given that known-vulnerability exploitation remains a major initial-access vector [S30]. The program target to compare against: `[UNVERIFIED - confirm before use]`.

**Example 4: Third-Party Finding Closure rate (M-13)**
- Assumptions: In the period, 60 third-party findings were due for closure per vendor remediation SLAs. Of those, 48 were closed within target and 12 remained open past target.
- Calculation: Closure rate % = (48 / 60) x 100 = 80%.
- Result: Closure rate = 80%. Interpretation: with third-party involvement in roughly 30% of breaches per the 2025 DBIR, an 80% closure rate leaves material residual exposure; the 12 overdue findings need vendor escalation [S30]. Closure-rate target is set against vendor SLAs `[UNVERIFIED - confirm before use]`.

**Example 5: Control Coverage vs Target Framework % (M-07)**
- Assumptions: Target framework is NIST CSF 2.0 [S1] mapped to an internal control set of 110 target controls in scope. Of those, 88 are fully implemented, 22 are partial or not yet implemented (partials counted as not implemented for this binary calculation).
- Calculation: Coverage % = (88 / 110) x 100 = 80%.
- Result: Control coverage = 80% against the CSF 2.0 baseline. Interpretation: report the 22 gaps by CSF function (Govern, Identify, Protect, Detect, Respond, Recover) to prioritize the roadmap [S1]. The roadmap target tier is set locally `[UNVERIFIED - confirm before use]`.

**Example 6 (optional): Quantified Loss Exposure / ALE via FAIR-style method (M-28)**
- Assumptions (illustrative FAIR-style inputs, not a benchmark): For a single ransomware scenario, Loss Event Frequency (LEF) = 0.5 events per year (one event every two years). Loss Magnitude (LM) per event = $3,000,000 (combining response, downtime, and recovery costs).
- Calculation: ALE = LEF x LM = 0.5 x $3,000,000 = $1,500,000 per year [S15].
- Result: Annualized loss expectancy for this scenario = $1,500,000. Interpretation: if a proposed control investment of $400,000 per year is expected to cut LEF to 0.2, the revised ALE = 0.2 x $3,000,000 = $600,000, a $900,000 reduction in expected annual loss, supporting the investment on a risk-reduction basis (link to M-27 spend efficiency). All input values are illustrative `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the worked examples (access date 2026-05-29 for all): [S35] IBM Cost of a Data Breach Report 2025; [S30] Verizon DBIR 2025; [S1] NIST CSF 2.0; [S15] FAIR / Open FAIR Body of Knowledge.
