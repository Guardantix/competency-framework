## 5) Assessment Rubric and Self-Diagnostics

This rubric turns the 14 competencies into a repeatable self-assessment. Score each competency 0 to 4 using the generic anchors below, then roll the scores up by domain to a weighted overall index. The anchors align to the Section 3 ladder: level 1 is Practitioner, level 2 Advanced (defined), level 3 Expert (managed and quantified), level 4 World-Class (optimizing). This is consistent with the 0 to 4 maturity index behind the Security Program Maturity Score (M-24) and the staged logic in published models such as the CISA Zero Trust Maturity Model and NIST CSF 2.0 tiers [S23][S1].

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
- Assurance: internal audit and external audit reports, regulator letters and correspondence, attestations (for example ISO 27001 or SOC 2) [S10].
- Resilience: incident response after-action reports, tabletop exercise records and action-closure logs, BCM/DR and recovery-test results.
- Architecture and data: current-state architecture diagrams, identity and segmentation design, data classification inventory, AI/model inventory.
- Third party: critical-vendor register, assessment evidence, and SBOM coverage records.

Load-bearing citations: NIST CSF 2.0 (2024) [S1]; CISA Zero Trust Maturity Model v2.0 (2023) [S23]; ISO/IEC 27001:2022 [S10].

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
**Evidence to request:** Board and risk-committee decks, talking points, examples of decisions influenced. Reference [S26][S27].

### C-04 Culture, Talent and Operating Model

1. How is your security function structured (centralized, federated, product-aligned) and why?
2. Tell me about a key hire you lost or a vacancy that hurt, and how you responded.
3. How do you build security culture beyond mandatory training?
4. Case: a critical detection-engineering role has been open for five months. What do you do?
5. What is your succession plan for your top two leaders?

**Great answer includes:** a deliberate operating model, succession depth, and culture measured by behavior change (M-10, M-11) and staffing health (M-29).
**Red-flag answers:** training-completion as the only culture metric, or no succession bench.
**Evidence to request:** org chart, operating-model rationale, vacancy and time-to-hire data, succession plan, engagement results. Reference [S31].

### C-05 Security Architecture and Zero Trust

1. Describe your zero-trust trajectory across identity, network, data, and endpoint.
2. Tell me about an architecture decision you reversed and what you learned.
3. How do you handle legacy systems that cannot meet your target architecture?
4. Case: a business unit wants a flat network for speed. How do you respond?
5. How do you measure architectural risk reduction over time?

**Great answer includes:** identity-centric, segmented design on a staged zero-trust path, evidenced by multi-factor authentication (MFA) and phishing-resistant coverage (M-08), privileged-access reviews (M-09), and control coverage (M-07).
**Red-flag answers:** zero trust described as a single product purchase.
**Evidence to request:** target and current architecture diagrams, segmentation map, identity design, exception register. Reference [S23][S1].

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
**Evidence to request:** secure software development lifecycle (SDLC) standard, application-security tooling coverage, threat-model samples, remediation SLA data. Reference [S7].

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
**Evidence to request:** AI and model inventory, AI policy, assessment records, red-team results. Reference [S8][S12][S18].

### C-10 Threat Management and Detection Engineering

1. How do you decide which threats and ATT&CK techniques to prioritize for detection?
2. Tell me about a detection gap you found through hunting or purple teaming.
3. How do you measure detection quality, not just alert volume?
4. Case: threat intelligence flags a campaign targeting your sector. First 48 hours?
5. How do you tune out false positives without missing real activity?

**Great answer includes:** intelligence-led detections mapped to MITRE ATT&CK (Adversarial Tactics, Techniques and Common Knowledge), measured by coverage (M-17) and detection speed (M-01, M-02), with phishing-click trends informing controls (M-10).
**Red-flag answers:** reliance on default vendor rules and alert counts as a success metric.
**Evidence to request:** detection coverage map, hunt and purple-team reports, Mean Time to Detect (MTTD) trend, intel feeds in use. Reference [S25][S30].

### C-11 Incident Response, Crisis and Cyber Resilience

1. Walk me through your IR lifecycle and how it maps to a recognized framework.
2. Tell me about your most significant incident: what went well and what failed.
3. How do you run crisis management and decide on Board and regulator notification?
4. Case: ransomware encrypts a core system on a Friday night. First three decisions?
5. How do you prove you can actually recover, not just plan to?

**Great answer includes:** tested incident response (IR) with strong detection-to-containment-to-recovery times (M-01, M-02, M-03), exercise cadence with action closure (M-18), and recovery tests meeting Recovery Time and Recovery Point Objectives (RTO/RPO) (M-19).
**Red-flag answers:** a plan that has never been exercised, or recovery assumed but never tested.
**Evidence to request:** IR plan, after-action reports, tabletop records, recovery-test results, cyber-insurance readiness. Reference [S4][S20].

### C-12 Third-Party and Supply Chain Security

1. How do you identify and tier your critical and concentration-risk suppliers?
2. Tell me about a third-party incident and how it changed your program.
3. How do you assess and monitor vendors beyond a one-time questionnaire?
4. Case: a critical SaaS provider discloses a breach. What is your response sequence?
5. How do you use SBOM and software provenance in vendor decisions?

**Great answer includes:** risk-tiered coverage (M-12), finding-closure discipline (M-13), and SBOM coverage for critical apps (M-14), with concentration risk explicitly managed.
**Red-flag answers:** a questionnaire-only program with no continuous monitoring or criticality tiering.
**Evidence to request:** critical-vendor register, assessment evidence, finding-closure data, SBOM records, concentration analysis. Reference [S30][S17].

### C-13 Governance, Risk, Compliance and Regulatory Fluency

1. How do you set and operationalize risk appetite and tolerance?
2. Tell me about a time you quantified a risk to drive a decision.
3. How do you stay current and compliant across the regimes that apply to you (for example NIS2, DORA, GDPR, SEC, HIPAA, PCI)?
4. Case: a new regulation takes effect in nine months. How do you build readiness?
5. How do you run assurance and close audit and regulator findings?

**Great answer includes:** risk appetite tied to KRIs in bounds (M-25), FAIR-style quantification (M-28), control coverage (M-07), and findings under control (M-26), with accurate, current regulatory fluency.
**Red-flag answers:** compliance equated with security, or overdue findings normalized.
**Evidence to request:** risk appetite statement, risk register, audit and regulator letters, remediation tracker, compliance mapping. Reference [S16][S17][S19][S20][S22][S2][S15].

### C-14 Metrics, KRIs and Performance Management

1. How do you choose outcome metrics over activity metrics?
2. Tell me about a metric you retired because it drove the wrong behavior.
3. How do you connect security KPIs to business outcomes and protection levels?
4. Case: the Board asks for a single number to track security health. What do you give them and how do you defend it?
5. What is your performance-management cadence, and how does it change decisions?

**Great answer includes:** outcome-driven metrics and protection-level thinking, anchored by maturity (M-24), KRIs within appetite (M-25), and findings management (M-26), reviewed on a disciplined cadence.
**Red-flag answers:** vanity dashboards full of activity counts with no link to risk or decisions.
**Evidence to request:** key-performance-indicator (KPI) and KRI catalog, scorecards, trend history, cadence calendar, examples of metric-driven decisions. Reference [S34][S1].
