## 5) Assessment Rubric and Self-Diagnostics

This rubric turns the 14 competencies into a repeatable self-assessment. Score each competency 0 to 4 using the generic anchors below, then roll the scores up by domain to a weighted overall index. The anchors align to the Section 3 ladder: level 1 is Practitioner, level 2 Advanced (defined), level 3 Expert (managed and quantified), level 4 World-Class (optimizing). This is consistent with the 0 to 4 maturity index behind the Security Program Maturity Score (M-24) and the staged logic in published models such as the CISA Zero Trust Maturity Model and NIST CSF 2.0 tiers [cisa-ztmm][nist-csf].

### 5.1 The 0 to 4 scale (generic behavioral anchors)

| Level | Label | Behavioral anchor (applies to any competency) |
|-------|-------|------------------------------------------------|
| 0 | Absent | No capability, owner, or evidence. The activity does not happen, or happens only by accident. Risk is unmanaged and invisible to leadership. |
| 1 | Ad hoc (Practitioner) | The capability exists but is reactive and person-dependent. Outcomes vary by who is on shift. Documentation is thin; no consistent metric. |
| 2 | Defined (Advanced) | Documented policy, standard, and process exist and are followed across the relevant scope. Roles and SLAs are assigned. Basic activity metrics are tracked. |
| 3 | Managed and quantified (Expert) | The capability is measured against targets, reported on a cadence, and tied to risk appetite. Leading and lagging KPIs trend in the right direction; gaps trigger action. |
| 4 | World-class and optimizing (World-Class) | The capability is benchmarked externally, continuously improved, integrated with business decisions, and resilient to staff turnover. Metrics drive investment and Board-level trade-offs. |

When in doubt between two levels, score the lower one unless you can produce the evidence listed in Section 5.6. Maturity is what you can demonstrate, not what you intend.

### 5.2 Default domain weights (tune to your context)

Weight domains to your risk profile, then keep the weights stable for at least a year so trend lines stay comparable. Defaults below are a balanced starting point; a heavily regulated firm may raise Domain D, while a fast-scaling product company may raise Domain B.

| Domain | Competencies | Default weight |
|--------|--------------|----------------|
| A. Business and Leadership | C-01 to C-04 | 30% |
| B. Architecture and Technical | C-05 to C-09 | 25% |
| C. Operations and Resilience | C-10 to C-12 | 25% |
| D. Governance, Risk and Regulatory | C-13 to C-14 | 20% |

### 5.3 Computing the weighted overall score

1. Average the competency scores within each domain to get a domain score (0 to 4).
2. Multiply each domain score by its weight.
3. Sum the four weighted domain scores for the overall index (0 to 4).

Worked example: domain averages A 2.5, B 2.0, C 3.0, D 2.5. Overall = (2.5 x 0.30) + (2.0 x 0.25) + (3.0 x 0.25) + (2.5 x 0.20) = 2.50. As a percentage of world-class, divide by 4: 63%. Report both so the Board sees absolute maturity and headroom.

### 5.4 Heatmap template

Populate Current and Target on the 0 to 4 scale. Gap = Target minus Current. Priority is a function of gap size and business criticality (set High where a large gap meets a high-impact risk).

| ID | Competency | Current (0-4) | Target (0-4) | Gap | Priority |
|----|------------|---------------|--------------|-----|----------|
| C-01 | Enterprise Security Strategy and Roadmapping | | | | |
| C-02 | Business and Financial Acumen | | | | |
| C-03 | Stakeholder Influence and Board Communication | | | | |
| C-04 | Culture, Talent and Operating Model | | | | |
| C-05 | Security Architecture and Zero Trust | | | | |
| C-06 | Cloud and Platform Security | | | | |
| C-07 | Product, Application Security and Secure SDLC | | | | |
| C-08 | Data Security and Privacy Engineering | | | | |
| C-09 | Emerging Technology and AI Security | | | | |
| C-10 | Threat Management and Detection Engineering | | | | |
| C-11 | Incident Response, Crisis and Cyber Resilience | | | | |
| C-12 | Third-Party and Supply Chain Security | | | | |
| C-13 | Governance, Risk, Compliance and Regulatory Fluency | | | | |
| C-14 | Metrics, KRIs and Performance Management | | | | |

### 5.5 Gap-to-goal plan template

For each competency where the gap is 1 or more (start with High priority), complete one row. Keep actions specific and time-boxed, and name a single accountable owner.

| Competency | Current | Target | Key actions | Owner | KPI to watch | Review date |
|------------|---------|--------|-------------|-------|--------------|-------------|
| C-0X | | | | | M-XX | |

### 5.6 Artifacts to review (self-assessment evidence checklist)

Pull these before scoring; a level 3 or 4 claim should be backed by current, dated artifacts.

- Strategy and policy: security strategy and multi-year roadmap, policy set, standards, exception register.
- Operations: runbooks and playbooks, on-call and escalation procedures, detection-engineering backlog.
- Governance: Board and risk-committee decks, charter, risk appetite/tolerance statement, risk register.
- Metrics: KRI/KPI dashboards, scorecards, and the trend history behind M-24 and M-25.
- Assurance: internal audit and external audit reports, regulator letters and correspondence, attestations (for example ISO 27001 or SOC 2) [iso-27001].
- Resilience: incident response after-action reports, tabletop exercise records and action-closure logs, BCM/DR and recovery-test results.
- Architecture and data: current-state architecture diagrams, identity and segmentation design, data classification inventory, AI/model inventory.
- Third party: critical-vendor register, assessment evidence, and SBOM coverage records.

Load-bearing citations: NIST CSF 2.0 (2024) [nist-csf]; CISA Zero Trust Maturity Model v2.0 (2023) [cisa-ztmm]; ISO/IEC 27001:2022 [iso-27001].

## 6) Interview / Reflection Question Bank

Use these prompts for self-reflection, for coaching a successor, or for hiring a CISO. Each set mixes behavioral ("tell me about a time"), situational ("what would you do if"), and case prompts. Answer with specifics, evidence, and metrics; vague or purely technical answers are the warning sign. Reference KPI IDs are noted where a strong answer should cite a number.

### C-01 Enterprise Security Strategy and Roadmapping

1. Walk me through how your current security strategy maps to the enterprise business strategy and stated risk appetite.
2. How did you sequence the roadmap into fundable phases, and what did you deliberately defer?
3. Tell me about a time the business strategy shifted (a merger, a new market) and you re-cut the roadmap.
4. Case: the Board cuts your proposed budget by 20%. Which roadmap items survive and why?
5. How do you measure whether the strategy is working, beyond spend?

**Great answer includes:** an explicit line from business objectives and risk appetite to a phased, costed roadmap, with control-coverage and maturity targets (M-07, M-24).
**Red-flag answers:** a tool-driven or compliance-checklist roadmap with no business linkage or sequencing logic.
**Evidence to request:** current strategy document, multi-year roadmap, prioritization model, Board approval record.

### C-02 Business and Financial Acumen

1. How do you frame a security investment to a CFO who treats it as pure cost?
2. Tell me about a time you justified or defended spend using risk reduction, not fear.
3. How do you benchmark your security spend, and what ratio do you target?
4. Case: present the business case for a $2M control investment. What is the expected loss reduction?
5. How do you decide between buying insurance, accepting risk, and funding a control?

**Great answer includes:** spend efficiency and unit-economics thinking (M-27) and quantified loss exposure such as Annualized Loss Expectancy (ALE) or Factor Analysis of Information Risk (FAIR) (M-28) used to rank investments.
**Red-flag answers:** budget framed only as headcount and tools, or risk described only qualitatively.
**Evidence to request:** budget and variance reports, business cases, FAIR or ALE analyses, spend benchmark.

### C-03 Stakeholder Influence and Board Communication

1. How do you structure a 20-minute Board update so directors can make a decision?
2. Tell me about a time you changed an executive's or director's mind on a risk.
3. How do you communicate a live incident to the Board without causing panic or false comfort?
4. Case: a director asks "are we secure?" How do you answer honestly and usefully?
5. How do you tailor the same risk message for the CFO, the General Counsel, and an auditor?

**Great answer includes:** a risk narrative tied to appetite/tolerance with Key Risk Indicators (KRIs) in or out of bounds (M-25), and decisions requested, not just status.
**Red-flag answers:** dense technical slides, red/green theater, or "we are fully secure."
**Evidence to request:** Board and risk-committee decks, talking points, examples of decisions influenced. Reference [ncsc-board-toolkit][nacd-cyber-handbook].

### C-04 Culture, Talent and Operating Model

1. How is your security function structured (centralized, federated, product-aligned) and why?
2. Tell me about a key hire you lost or a vacancy that hurt, and how you responded.
3. How do you build security culture beyond mandatory training?
4. Case: a critical detection-engineering role has been open for five months. What do you do?
5. What is your succession plan for your top two leaders?

**Great answer includes:** a deliberate operating model, succession depth, and culture measured by behavior change (M-10, M-11) and staffing health (M-29).
**Red-flag answers:** training-completion as the only culture metric, or no succession bench.
**Evidence to request:** org chart, operating-model rationale, vacancy and time-to-hire data, succession plan, engagement results. Reference [isc2-workforce].

### C-05 Security Architecture and Zero Trust

1. Describe your zero-trust trajectory across identity, network, data, and endpoint.
2. Tell me about an architecture decision you reversed and what you learned.
3. How do you handle legacy systems that cannot meet your target architecture?
4. Case: a business unit wants a flat network for speed. How do you respond?
5. How do you measure architectural risk reduction over time?

**Great answer includes:** identity-centric, segmented design on a staged zero-trust path, evidenced by multi-factor authentication (MFA) and phishing-resistant coverage (M-08), privileged-access reviews (M-09), and control coverage (M-07).
**Red-flag answers:** zero trust described as a single product purchase.
**Evidence to request:** target and current architecture diagrams, segmentation map, identity design, exception register. Reference [cisa-ztmm][nist-csf].

### C-06 Cloud and Platform Security

1. How do you operationalize shared responsibility across IaaS, PaaS, and SaaS?
2. Tell me about a cloud misconfiguration incident and what changed afterward.
3. How do you secure infrastructure-as-code and Kubernetes at scale?
4. Case: developers want to bypass the IaC security gate to ship faster. Your move?
5. How do you keep secrets out of code and pipelines?

**Great answer includes:** guardrails over gates, with Cloud Security Posture Management (CSPM) misconfiguration rate (M-15), Infrastructure-as-Code (IaC) policy pass rate (M-16), and patch coverage (M-06) trended.
**Red-flag answers:** cloud treated as the provider's problem, or manual point-in-time reviews only.
**Evidence to request:** CSPM and Cloud-Native Application Protection Platform (CNAPP) dashboards, IaC policy-as-code config, secrets-management approach, shared-responsibility matrix.

### C-07 Product, Application Security and Secure SDLC

1. How is security embedded in the SDLC rather than bolted on at the end?
2. Tell me about a time you reduced developer friction while improving security outcomes.
3. How do you prioritize SAST/DAST/SCA findings so teams act on them?
4. Case: a flagship release is days away and a critical app vuln appears. What do you do?
5. How do you scale threat modeling without becoming a bottleneck?

**Great answer includes:** shift-left with guardrails and enablement, evidenced by vulnerability service-level-agreement (SLA) compliance (M-04), remediation time (M-05), Software Bill of Materials (SBOM) coverage (M-14), and IaC pass rate (M-16).
**Red-flag answers:** security as a release-gate veto with no developer partnership.
**Evidence to request:** secure software development lifecycle (SDLC) standard, application-security tooling coverage, threat-model samples, remediation SLA data. Reference [nist-ssdf].

### C-08 Data Security and Privacy Engineering

1. How do you know where your sensitive data is and who can access it?
2. Tell me about a data-loss event or near miss and the control changes that followed.
3. How do you approach encryption and key management across environments?
4. Case: marketing wants to load customer PII into a new SaaS analytics tool. Your process?
5. How do privacy-enhancing technologies fit your data strategy?

**Great answer includes:** classification coverage (M-20), data-loss-prevention (DLP) and egress monitoring (M-21), and access controls (M-08), with privacy-by-design and a cross-reference to legal obligations.
**Red-flag answers:** encryption claimed everywhere with no classification or key-management detail.
**Evidence to request:** data classification inventory, DLP reports, key-management policy, data-flow diagrams.

### C-09 Emerging Technology and AI Security

1. How do you maintain an inventory of AI and models in use, including shadow AI?
2. Tell me about an AI use case you assessed and how you decided to allow or block it.
3. How do you red-team or assure an LLM-enabled application?
4. Case: a business unit deploys a customer-facing chatbot without telling you. What now?
5. How does your AI governance connect to enterprise risk and policy?

**Great answer includes:** AI inventory coverage (M-22) and risk/impact assessment completion (M-23), plus model and data-pipeline risk controls and vulnerability SLA discipline (M-04).
**Red-flag answers:** AI treated as ungoverned innovation or banned outright with no path to yes.
**Evidence to request:** AI and model inventory, AI policy, assessment records, red-team results. Reference [nist-ai-rmf][iso-42001][eu-ai-act].

### C-10 Threat Management and Detection Engineering

1. How do you decide which threats and ATT&CK techniques to prioritize for detection?
2. Tell me about a detection gap you found through hunting or purple teaming.
3. How do you measure detection quality, not just alert volume?
4. Case: threat intelligence flags a campaign targeting your sector. First 48 hours?
5. How do you tune out false positives without missing real activity?

**Great answer includes:** intelligence-led detections mapped to MITRE ATT&CK (Adversarial Tactics, Techniques and Common Knowledge), measured by coverage (M-17) and detection speed (M-01, M-02), with phishing-click trends informing controls (M-10).
**Red-flag answers:** reliance on default vendor rules and alert counts as a success metric.
**Evidence to request:** detection coverage map, hunt and purple-team reports, Mean Time to Detect (MTTD) trend, intel feeds in use. Reference [enisa-threat-landscape][verizon-dbir].

### C-11 Incident Response, Crisis and Cyber Resilience

1. Walk me through your IR lifecycle and how it maps to a recognized framework.
2. Tell me about your most significant incident: what went well and what failed.
3. How do you run crisis management and decide on Board and regulator notification?
4. Case: ransomware encrypts a core system on a Friday night. First three decisions?
5. How do you prove you can actually recover, not just plan to?

**Great answer includes:** tested incident response (IR) with strong detection-to-containment-to-recovery times (M-01, M-02, M-03), exercise cadence with action closure (M-18), and recovery tests meeting Recovery Time and Recovery Point Objectives (RTO/RPO) (M-19).
**Red-flag answers:** a plan that has never been exercised, or recovery assumed but never tested.
**Evidence to request:** IR plan, after-action reports, tabletop records, recovery-test results, cyber-insurance readiness. Reference [nist-800-61][sec-cyber-disclosure].

### C-12 Third-Party and Supply Chain Security

1. How do you identify and tier your critical and concentration-risk suppliers?
2. Tell me about a third-party incident and how it changed your program.
3. How do you assess and monitor vendors beyond a one-time questionnaire?
4. Case: a critical SaaS provider discloses a breach. What is your response sequence?
5. How do you use SBOM and software provenance in vendor decisions?

**Great answer includes:** risk-tiered coverage (M-12), finding-closure discipline (M-13), and SBOM coverage for critical apps (M-14), with concentration risk explicitly managed.
**Red-flag answers:** a questionnaire-only program with no continuous monitoring or criticality tiering.
**Evidence to request:** critical-vendor register, assessment evidence, finding-closure data, SBOM records, concentration analysis. Reference [verizon-dbir][eu-dora].

### C-13 Governance, Risk, Compliance and Regulatory Fluency

1. How do you set and operationalize risk appetite and tolerance?
2. Tell me about a time you quantified a risk to drive a decision.
3. How do you stay current and compliant across the regimes that apply to you (for example NIS2, DORA, GDPR, SEC, HIPAA, PCI)?
4. Case: a new regulation takes effect in nine months. How do you build readiness?
5. How do you run assurance and close audit and regulator findings?

**Great answer includes:** risk appetite tied to KRIs in bounds (M-25), FAIR-style quantification (M-28), control coverage (M-07), and findings under control (M-26), with accurate, current regulatory fluency.
**Red-flag answers:** compliance equated with security, or overdue findings normalized.
**Evidence to request:** risk appetite statement, risk register, audit and regulator letters, remediation tracker, compliance mapping. Reference [eu-nis2][eu-dora][gdpr][sec-cyber-disclosure][pci-dss][nist-800-37][fair].

### C-14 Metrics, KRIs and Performance Management

1. How do you choose outcome metrics over activity metrics?
2. Tell me about a metric you retired because it drove the wrong behavior.
3. How do you connect security KPIs to business outcomes and protection levels?
4. Case: the Board asks for a single number to track security health. What do you give them and how do you defend it?
5. What is your performance-management cadence, and how does it change decisions?

**Great answer includes:** outcome-driven metrics and protection-level thinking, anchored by maturity (M-24), KRIs within appetite (M-25), and findings management (M-26), reviewed on a disciplined cadence.
**Red-flag answers:** vanity dashboards full of activity counts with no link to risk or decisions.
**Evidence to request:** key-performance-indicator (KPI) and KRI catalog, scorecards, trend history, cadence calendar, examples of metric-driven decisions. Reference [gartner-odm][nist-csf].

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
- Typical range/target: The IBM Cost of a Data Breach Report 2025 reports a global mean breach lifecycle (identify plus contain) of 241 days, the identify portion being the larger share [ibm-breach-cost]. Mature programs target detection in hours to a few days for high-priority telemetry; set MTTD targets per detection surface. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**M-02 Mean Time to Contain (MTTC)**
- Definition: Average elapsed time from detection to containment (threat actor activity stopped and lateral movement halted).
- Formula: MTTC = (sum of (containment timestamp minus detection timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: Incident-management system, SOAR/response runbooks, IR case records.
- Tag: Lagging.
- Typical range/target: Within the 241-day breach lifecycle reported for 2025, the contain portion is the smaller share and is the component most improved by automation [ibm-breach-cost]. Mature programs target containment for critical incidents in hours. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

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
- Typical range/target: Driven by the policy SLA window (see M-04). The Verizon 2025 DBIR underscores urgency: exploitation of known vulnerabilities remains a major initial-access vector [verizon-dbir]. Org-specific target: `[UNVERIFIED - confirm before use]`.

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
- Data source: GRC platform, control self-assessments, framework mapping (e.g., to [nist-csf] CSF 2.0 or [cis-controls] CIS v8.1).
- Tag: Leading.
- Typical range/target: Target is set by the program against the chosen framework baseline (e.g., CSF 2.0 [nist-csf], CIS v8.1 [cis-controls]); a maturing program sets a phased coverage roadmap. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-08 MFA / Phishing-Resistant Auth Coverage**
- Definition: Share of accounts (especially privileged) protected by multi-factor authentication (MFA) or phishing-resistant authentication.
- Formula: Coverage % = (accounts on MFA/phishing-resistant auth / total in-scope accounts) x 100 (report privileged subset separately).
- Unit: %.
- Data source: Identity provider (IdP), privileged access management (PAM), directory services.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports stolen credentials as a leading initial-access vector (around 22% of breaches), which makes near-total privileged coverage the goal [verizon-dbir]; target 100% for privileged accounts. Workforce-wide target: `[UNVERIFIED - confirm before use]`.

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
- Typical range/target: The Verizon 2025 DBIR reports a median phishing-simulation click-through rate of approximately 1.5%, described as having plateaued, while trained users report at roughly 21% [verizon-dbir]. Lower is better; track report rate alongside click rate.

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
- Typical range/target: The Verizon 2025 DBIR reports third-party involvement in roughly 30% of breaches (about double the prior year), which makes near-total coverage of critical vendors the goal [verizon-dbir]; target 100% of critical vendors. Org-specific target: `[UNVERIFIED - confirm before use]`.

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
- Typical range/target: Target full inventory coverage of deployed AI; align governance to [nist-ai-rmf] NIST AI RMF and [iso-42001] ISO/IEC 42001. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-23 AI Risk/Impact Assessment Completion**
- Definition: Share of deployed AI use-cases with a completed risk/impact assessment.
- Formula: Completion % = (deployed AI use-cases with completed assessment / total deployed AI use-cases) x 100.
- Unit: %.
- Data source: AI governance register, risk-assessment records, model inventory.
- Tag: Leading.
- Typical range/target: Target completion for all deployed AI use-cases, especially high-risk per [eu-ai-act] EU AI Act and [nist-ai-rmf] NIST AI RMF. Org-specific target: `[UNVERIFIED - confirm before use]`.

**M-24 Security Program Maturity Score**
- Definition: Composite maturity index (e.g., normalized CSF tier or equivalent).
- Formula: Index = weighted average of domain/function maturity scores, normalized to a 0-4 scale.
- Unit: index 0-4.
- Data source: Maturity assessment (self or third-party), GRC platform, framework mapping (e.g., [nist-csf] CSF 2.0).
- Tag: Lagging.
- Typical range/target: Set a target tier on the roadmap; report trajectory rather than a single point. Org-specific target tier: `[UNVERIFIED - confirm before use]`.

**M-25 KRIs Within Risk Appetite/Tolerance**
- Definition: Share of key risk indicators (KRIs) operating within stated appetite/tolerance.
- Formula: % within appetite = (KRIs within appetite/tolerance / total KRIs tracked) x 100.
- Unit: %.
- Data source: GRC platform, risk register, KRI dashboard.
- Tag: Lagging.
- Typical range/target: Target the large majority of KRIs within appetite, with breaches escalated; align to [fair] FAIR-informed appetite statements. Org-specific target: `[UNVERIFIED - confirm before use]`.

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
- Formula: ALE = Loss Event Frequency (LEF) x Loss Magnitude (LM); equivalently ALE = Single Loss Expectancy (SLE) x Annualized Rate of Occurrence (ARO), where SLE = asset value x exposure factor [fair].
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
- Typical range/target: The ISC2 2025 Workforce Study reports roughly 59% of organizations citing critical or significant skills needs, which pressures both vacancy and time-to-fill [isc2-workforce]. Org-specific target: `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the catalog (access date 2026-05-29 for all): [ibm-breach-cost] IBM Cost of a Data Breach Report 2025 (breach lifecycle), 2025; [verizon-dbir] Verizon DBIR, 2025 (phishing click rate, third-party involvement, stolen credentials); [isc2-workforce] ISC2 Workforce Study, 2025 (skills needs); [fair] FAIR/Open FAIR (ALE method); [nist-csf] NIST CSF 2.0 and [cis-controls] CIS Controls v8.1 (control coverage baselines).

### 7.2 Worked example calculations

Each example states its assumptions, shows the arithmetic with units, and ties back to a metric ID. Numbers are illustrative inputs chosen to demonstrate the formula, not benchmarks.

**Example 1: MTTD (M-01)**
- Assumptions: In the quarter there were 4 incidents. Reconstructed timelines (compromise to detection): Incident A 12 hours, Incident B 30 hours, Incident C 6 hours, Incident D 96 hours.
- Calculation: MTTD = (12 + 30 + 6 + 96) hours / 4 incidents = 144 / 4 = 36 hours.
- Result: MTTD = 36 hours for the quarter. Interpretation: detection averages 1.5 days; the 96-hour outlier (Incident D) should be reviewed for a detection-coverage gap (see M-17). Context: IBM 2025 reports a 241-day mean breach lifecycle, so a 36-hour MTTD on monitored surfaces is strong, but only for telemetry actually in scope [ibm-breach-cost].

**Example 2: MTTR-style, Mean Time to Contain (M-02)**
- Assumptions: Same 4 incidents. Detection-to-containment durations: A 4 hours, B 10 hours, C 2 hours, D 20 hours.
- Calculation: MTTC = (4 + 10 + 2 + 20) hours / 4 incidents = 36 / 4 = 9 hours.
- Result: MTTC = 9 hours. Interpretation: once detected, containment is fast; the gap is detection (MTTD 36 hours) not response. Within the 2025 breach lifecycle, containment is the component most reduced by automation, consistent with this profile [ibm-breach-cost].

**Example 3: Critical/High Vulnerability SLA Compliance % (M-04)**
- Assumptions: SLA window for critical/high is the organization's policy (assumed for this example only). In the period, 250 critical/high vulnerabilities were due. Of those, 230 were remediated within the SLA window and 20 were not.
- Calculation: Compliance % = (230 / 250) x 100 = 92%.
- Result: SLA compliance = 92%. Interpretation: compare this computed value against the program's own target (set locally, not an externally fixed constant); the 20 late items should be triaged by exploitability, given that known-vulnerability exploitation remains a major initial-access vector [verizon-dbir]. The program target to compare against: `[UNVERIFIED - confirm before use]`.

**Example 4: Third-Party Finding Closure rate (M-13)**
- Assumptions: In the period, 60 third-party findings were due for closure per vendor remediation SLAs. Of those, 48 were closed within target and 12 remained open past target.
- Calculation: Closure rate % = (48 / 60) x 100 = 80%.
- Result: Closure rate = 80%. Interpretation: with third-party involvement in roughly 30% of breaches per the 2025 DBIR, an 80% closure rate leaves material residual exposure; the 12 overdue findings need vendor escalation [verizon-dbir]. Closure-rate target is set against vendor SLAs `[UNVERIFIED - confirm before use]`.

**Example 5: Control Coverage vs Target Framework % (M-07)**
- Assumptions: Target framework is NIST CSF 2.0 [nist-csf] mapped to an internal control set of 110 target controls in scope. Of those, 88 are fully implemented, 22 are partial or not yet implemented (partials counted as not implemented for this binary calculation).
- Calculation: Coverage % = (88 / 110) x 100 = 80%.
- Result: Control coverage = 80% against the CSF 2.0 baseline. Interpretation: report the 22 gaps by CSF function (Govern, Identify, Protect, Detect, Respond, Recover) to prioritize the roadmap [nist-csf]. The roadmap target tier is set locally `[UNVERIFIED - confirm before use]`.

**Example 6 (optional): Quantified Loss Exposure / ALE via FAIR-style method (M-28)**
- Assumptions (illustrative FAIR-style inputs, not a benchmark): For a single ransomware scenario, Loss Event Frequency (LEF) = 0.5 events per year (one event every two years). Loss Magnitude (LM) per event = $3,000,000 (combining response, downtime, and recovery costs).
- Calculation: ALE = LEF x LM = 0.5 x $3,000,000 = $1,500,000 per year [fair].
- Result: Annualized loss expectancy for this scenario = $1,500,000. Interpretation: if a proposed control investment of $400,000 per year is expected to cut LEF to 0.2, the revised ALE = 0.2 x $3,000,000 = $600,000, a $900,000 reduction in expected annual loss, supporting the investment on a risk-reduction basis (link to M-27 spend efficiency). All input values are illustrative `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the worked examples (access date 2026-05-29 for all): [ibm-breach-cost] IBM Cost of a Data Breach Report 2025; [verizon-dbir] Verizon DBIR 2025; [nist-csf] NIST CSF 2.0; [fair] FAIR / Open FAIR Body of Knowledge.
