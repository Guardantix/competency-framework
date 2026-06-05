# World-Class CISO Competency Framework

**Version:** v1.0  |  **Date:** 2026-05-29

**Part 3 of 3: Plans, Toolkits and References (Sections 8 to 14, plus the Limitations note)**

Part 3 of three. Section 14 lists every source cited across all three parts; the closing Limitations and Confidence note states what to verify before board use.

---

## 8) 90/180-Day Capability Plan

This plan sequences a sitting Chief Information Security Officer (CISO) from quick wins to systemic change. Treat it as a working backlog, not a checklist: re-baseline against the competency self-assessment (Section 3) and the metric baselines (Section 7) before committing dates.

**Days 0-30: Quick wins and baselining.**

1. Establish a single-page risk-on-a-page view and a current-state read of the most board-relevant metrics: Security Program Maturity Score (M-24), KRIs Within Risk Appetite/Tolerance (M-25), Mean Time to Detect (M-01), and Mean Time to Contain (M-02). Do not wait for perfect data; publish what exists and label gaps. (C-14, C-03)
2. Confirm crown-jewel assets, top enterprise risk scenarios, and the current Quantified Loss Exposure (M-28) for the top three scenarios using a Factor Analysis of Information Risk (FAIR) style estimate. (C-13, C-02)
3. Validate that phishing-resistant or multi-factor authentication coverage (M-08) on privileged accounts is at or near 100 percent; close the most exposed gaps first. This is the highest-leverage quick win against credential-driven intrusion, the dominant initial-access vector in recent breach data [30]. (C-05)
4. Stand up or confirm an incident-response retainer, contact tree, and breach-notification decision path, including SEC Form 8-K Item 1.05 materiality triggers (see Section 11). (C-11, C-13)

**Days 31-60: Foundational enablers.**

5. Ratify a written risk-appetite and risk-tolerance statement with the Executive Leadership Team (ELT), expressed as KRI thresholds per scenario (calibration guidance below). This converts M-25 from a number into a governance instrument. (C-13, C-03)
6. Define the operating rhythm and accountability model: a weekly operations review, a monthly risk-and-program review with business owners, and a quarterly Board or risk-committee report. Align the model to the operating-model pattern chosen in Section 9. (C-04, C-14)
7. Establish baseline KPI dashboards for detection, vulnerability, and third-party domains, drawing definitions from Section 7. Prioritize Control Coverage vs Target Framework (M-07) against the chosen framework so investment debates have a denominator. (C-01, C-14)
8. Assess talent posture: measure Security Role Vacancy and Time-to-Hire (M-29), identify single points of failure, and draft a succession map for the top three roles. (C-04)

**Days 61-90: Systemic changes begin.**

9. Publish the multi-year strategy and the funded, sequenced roadmap tied to business strategy and risk appetite, with M-07 and M-24 as the headline trajectory measures. (C-01, C-02)
10. Run the first cross-functional tabletop exercise (ransomware and a third-party outage are high-value scenarios) and capture action items under Exercise Cadence and Action Closure (M-18). (C-11)
11. Launch or refresh the third-party program: set Critical Third-Party Assessment Coverage (M-12) targets and a finding-closure SLA (M-13), prioritizing concentration and critical-supplier risk. (C-12)
12. Calibrate the AI governance baseline: inventory deployed models (M-22) and require risk assessments for high-impact use cases (M-23), since AI is the most-cited driver of change for security leaders [29]. (C-09, C-13)

**Days 91-180: Embed and prove value.**

13. Mature detection engineering toward measurable ATT&CK coverage (M-17) and demonstrate a downward trend in M-01 and M-02 from the 30-day baseline. (C-10, C-11)
14. Demonstrate value realization: report Security Spend Efficiency (M-27) and at least one quantified risk-reduction outcome against M-28, linking spend to risk reduced rather than activity. (C-02, C-14)
15. Close the talent loop: convert the succession map into development plans, reduce M-29 toward target, and address the skills gaps that most constrain the roadmap, since a majority of organizations report critical or significant skills needs (IANS and ISC2 context, see Section 9) [31]. (C-04)
16. Institutionalize recovery assurance: run a recovery test against Recovery Test Success (M-19) and confirm Recovery Time Objective and Recovery Point Objective (RTO/RPO) targets are achievable, not aspirational. (C-11)

**Stakeholder map.** CEO and Board or risk committee: risk appetite, material decisions, and capital. Chief Financial Officer: budget, unit economics, and loss-exposure framing. Chief Information Officer and engineering leaders: roadmap delivery and shared accountability for M-04, M-06, and M-16. Chief Human Resources Officer: talent, culture, and M-11/M-29. General Counsel and Privacy Officer: regulatory and disclosure obligations (Section 10). Business-unit leaders: risk ownership and KRI accountability. Audit and external regulators: assurance and findings (M-26).

**Board-reporting cadence.** Quarterly to the Board or risk committee using the metrics pack and risk narrative in Section 11; monthly to the ELT; immediate, out-of-cycle escalation for material incidents per the thresholding guidance in Section 11.

**Risk-appetite calibration.** For each top scenario, set a green/amber/red KRI threshold tied to a tolerable loss band (M-28) and an explicit owner. Review thresholds quarterly and after any material incident or strategy change, so appetite stays a living control rather than a one-time statement (M-25). (C-13)

**Talent actions.** Track M-29; build a succession bench for critical roles; reserve recurring development time for yourself and your leaders, a behavior associated with top-performing CISOs [36]; and decide build-versus-buy for scarce skills using the sourcing mix in Section 9. (C-04)

## 9) Operating Model Patterns and Benchmarks

This section is the authoritative treatment that C-04 cross-references. It covers structural patterns, a Responsible-Accountable-Consulted-Informed (RACI) sketch, spans and layers, budget and team benchmarks, and the sourcing mix.

**Centralized versus federated versus product-aligned.** Three patterns dominate, and most large enterprises run a hybrid.

- *Centralized.* A single security function owns strategy, policy, and most execution. Strengths: consistency, clear accountability, and efficient tooling spend. Weaknesses: a bottleneck on delivery, distance from business context, and a tendency toward controls-first behavior (see Section 12). Best fit: smaller or single-line-of-business organizations, or turnaround situations needing tight control.
- *Federated.* A central team sets standards, risk appetite, and assurance while embedded security leads execute within business units or regions. Strengths: business proximity, scalability, and faster local decisions. Weaknesses: inconsistency, duplicated tooling, and harder aggregate reporting. Best fit: large, multi-business or multi-geography enterprises. This pattern depends on a strong central metrics spine (C-14) to prevent fragmentation.
- *Product-aligned.* Security capability is organized around products, platforms, or value streams, with security engineers embedded in product teams and a central platform team providing paved-road guardrails. Strengths: shift-left by design and developer enablement (C-07). Weaknesses: weaker coverage of enterprise-wide concerns (data governance, third-party risk) unless explicitly funded. Best fit: software-led and cloud-native organizations.

The practical CISO move is to centralize what must be consistent (policy, risk appetite, identity, assurance, incident command) and federate or embed what benefits from proximity (application security, cloud platform engineering, business-unit risk ownership).

**RACI sketch (illustrative).**

| Activity | CISO | Business/Product owner | CIO/Engineering | Board/Risk cttee |
|----------|------|------------------------|-----------------|------------------|
| Risk appetite and policy | A/R | C | C | A |
| Control implementation | A | R | R | I |
| Vulnerability remediation (M-04) | A | C | R | I |
| Incident command | A/R | C | C | I |
| Risk acceptance | C | A/R | C | I |
| Board reporting | R | I | I | A |

A = Accountable, R = Responsible, C = Consulted, I = Informed. Note the deliberate pattern: business owners are accountable for accepting risk and responsible for remediating in their domain, while the CISO is accountable for the control framework and reporting. This separation prevents the CISO from owning risks the business will not fund.

**Spans and layers.** Aim for a flat structure: typically three to four layers from CISO to individual contributor in a large enterprise, with team-lead spans of control commonly in the range of five to eight direct reports. These are practitioner rules of thumb, not benchmarked figures [UNVERIFIED - confirm before use]. The governing principle is verifiable: minimize layers between the CISO and the engineers closest to risk, and avoid spans so wide that coaching and detection-quality review degrade.

**Budget and team benchmarks.** As of 2025, peer benchmark data indicates security spend of roughly 11 percent of the IT budget, specifically 10.9 percent, down about one percentage point from 11.9 percent in 2024, the first such decline after several years in which security claimed a steadily larger share [33]. Reported security spend as a share of revenue sits in the low single digits and varies materially by sector and size, so confirm any revenue ratio against a sector-matched benchmark before publishing it [UNVERIFIED - confirm before use]. Anchor this to Security Spend Efficiency (M-27) and treat the plateau as a board-relevant signal that the era of automatic budget growth is closing and that efficiency, not headcount, is the new lever. On staffing, avoid quoting a single headcount ratio: the 2025 ISC2 Workforce Study pivoted away from a workforce-gap headcount estimate to a skills-gap focus, with a majority of organizations reporting critical or significant skills needs and AI the most-cited needed skill [31]. A defensible team-size or analyst-per-asset ratio for a specific organization is [UNVERIFIED - confirm before use] and should be derived from that organization's own workload and risk profile, tracked via M-29.

**Sourcing mix (FTE, managed services, automation).** Treat sourcing as a portfolio decision. Reserve full-time employees (FTEs) for judgment-heavy, context-dependent, and accountable roles: architecture, risk, incident command, detection engineering, and business partnering. Use managed services (managed detection and response, vulnerability operations, identity operations) for 24x7 coverage, surge capacity, and commodity operations where skills are scarce and expensive. Use automation and policy-as-code (M-16) to remove toil and scale coverage: automated guardrails, CSPM remediation, and detection-as-code reduce the marginal cost of consistency. The CISO's job is to push repeatable work down the FTE-to-automation stack so scarce human judgment concentrates on the risks that cannot be automated.

After this section: most load-bearing citations are [31] (ISC2 Workforce Study 2025, skills-gap focus) and [33] (IANS 2025 Security Budget Benchmark, with Artico Search).

## 10) Sector and Geography Modifiers

This section is the authoritative regulatory and sector treatment that C-08, C-09, and C-13 cross-reference. It describes what tightens or loosens by sector, then summarizes the regulatory landscape by jurisdiction.

**Financial services.** The tightest regime. Operational resilience, third-party and concentration risk, and rapid incident reporting are intensified. In the European Union (EU), the Digital Operational Resilience Act (DORA) has applied to EU financial entities and critical information and communication technology (ICT) third parties since 17 January 2025, mandating ICT risk management, incident reporting, resilience testing, and oversight of critical ICT providers [17]. Expect stricter Recovery Test Success (M-19) and third-party coverage (M-12) expectations. Budgets and assurance maturity run above cross-industry norms (Section 9).

**Healthcare and life sciences.** Patient safety and protected health information (PHI) dominate. In the United States (US), the HIPAA Security Rule (45 CFR Part 164 Subpart C) is the current, in-force obligation governing safeguards for electronic PHI [21]. Note: a December 2024 Notice of Proposed Rulemaking to strengthen the Security Rule exists but is not final and faces a regulatory freeze, so do not plan against its proposed provisions as if they were in force [21]. Life sciences adds intellectual-property protection and validated-system constraints that slow patching, raising the weight of Data Classification Coverage (M-20) and compensating controls.

**Critical infrastructure and operational technology (OT).** Safety, availability, and cyber-physical consequence dominate, and patch windows are narrow. In the EU, the NIS2 Directive expands cybersecurity and incident-reporting obligations across essential and important entities; its 17 October 2024 transposition deadline was largely missed, and the Commission opened infringement procedures, so the applicable national regime varies by member state and should be confirmed locally [16]. OT environments tighten segmentation and identity expectations (C-05) while loosening assumptions about rapid patching, shifting weight onto detection (M-17) and recovery (M-19).

**Public sector.** Procurement-driven controls, sovereignty, and prescriptive baselines dominate. Requirements are typically explicit and audited, so Control Coverage vs Target Framework (M-07) and Audit/Regulatory Findings (M-26) carry more weight, and timelines are longer. Government suppliers that handle controlled unclassified information face specific safeguarding baselines such as NIST SP 800-171 Rev. 3 [6].

**Regulatory modifiers by theme and jurisdiction.**

- *Incident disclosure.* US public companies must file Form 8-K Item 1.05 for a material cybersecurity incident, generally within four business days of the materiality determination, and describe risk management and governance under Regulation S-K Item 106 [20]. This makes the materiality decision (Section 11) a governance event, not just an operational one.
- *Privacy.* The EU General Data Protection Regulation (GDPR) has applied since 25 May 2018 and governs personal-data processing, lawful basis, and breach notification; it raises the weight of data security and privacy engineering (C-08) and DLP egress tracking (M-21) [19].
- *Artificial intelligence.* The EU AI Act applies in phases: prohibited practices and AI-literacy duties from 2 February 2025, general-purpose AI (GPAI) obligations from 2 August 2025, and most high-risk obligations originally from 2 August 2026 under the base Regulation, which the Digital Omnibus (political agreement 7 May 2026, not yet adopted in the Official Journal) would defer to 2 December 2027 [Volatile - verified June 2026, reverify before use] [18] [37]. This drives AI inventory (M-22) and AI risk-assessment (M-23) expectations for in-scope systems (C-09).
- *Payment data.* PCI DSS v4.0.1 is the current standard; future-dated v4.x requirements became effective 31 March 2025, and v4.0 is retired [22]. Any organization handling cardholder data should confirm it is operating against v4.0.1.
- *United Kingdom.* The NCSC Cyber Security Toolkit for Boards, organized around the Cyber Governance Code of Practice, frames UK board engagement expectations [26] and is a useful template even outside the UK (Section 11).

**APAC highlights (brief).** The region is heterogeneous and fast-moving. Several jurisdictions operate comprehensive privacy laws and breach-notification regimes (for example, Singapore, Australia, and Japan), and financial regulators in major hubs impose operational-resilience and outsourcing-risk expectations broadly comparable in intent to DORA. Cross-border data-transfer and data-localization rules vary materially by country, so confirm specific obligations per jurisdiction rather than assuming a single regional standard [UNVERIFIED - confirm before use].

## 11) Board and Regulator Engagement Toolkit

This toolkit equips the CISO to govern up. It aligns with established board guidance: the UK NCSC board toolkit [26], the NACD and ISA Director's Handbook on Cyber-Risk Oversight [27], MIT CISR and Cybersecurity at MIT Sloan research on how boards govern cyber and digital risk [28], and the WEF Global Cybersecurity Outlook 2026 [29].

**Quarterly board-deck outline (eight to ten slides).**

1. Executive summary: top three risks, what changed this quarter, and the one decision you need.
2. Risk posture: Security Program Maturity Score (M-24) trend against target tier.
3. Risk appetite: KRIs Within Risk Appetite/Tolerance (M-25), with any breaches and owners named.
4. Threat and incident landscape: notable events, M-01 and M-02 trends, and external context [25].
5. Top risk scenarios: Quantified Loss Exposure (M-28) and movement since last quarter.
6. Roadmap and investment: progress, M-07 trajectory, and Security Spend Efficiency (M-27).
7. Assurance: Audit/Regulatory Findings and Overdue Remediation (M-26).
8. Regulatory and obligations watch: changes from Section 10 affecting the enterprise.
9. Ask and decision: the explicit board action, risk acceptance, or funding request.

**Metrics pack.** Lead with outcome and risk metrics, not activity. The core board pack: M-24 (maturity), M-25 (KRIs within appetite), M-26 (findings and overdue remediation), with M-01 (MTTD) and M-02 (MTTC) as the operational-resilience indicators. Support with M-28 (loss exposure) and M-27 (spend efficiency) when the conversation turns to investment. Present every metric with a trend, a target, and a "so what," consistent with outcome-driven metric and protection-level thinking (C-14) [36].

**Risk-narrative template.** Use a five-part structure for each top risk: (1) the business activity or asset at stake; (2) the threat and likelihood in plain terms, with external evidence [30]; (3) the potential business impact, quantified where possible (M-28); (4) what is in place and the residual risk against appetite (M-25); (5) the decision, trade-off, or investment requested. This keeps the conversation in business terms (C-03) and avoids dashboard theater (Section 12).

**Incident-thresholding guidance.** Pre-agree the criteria and the decision-makers before an incident, not during one. For US public companies, the trigger for Form 8-K Item 1.05 is a determination that an incident is material, generally requiring filing within four business days of that determination [20]; the materiality determination should be made by a defined cross-functional group (security, legal, finance, and disclosure committee), without unreasonable delay. Use NIST SP 800-61r3 to structure detection, analysis, and severity classification and to map response to the CSF 2.0 functions, so the operational severity rating feeds a consistent, documented materiality conversation [4]. Maintain a written escalation matrix mapping severity to notification audiences (ELT, Board, regulators, customers) and timelines per Section 10.

**Scenario and tabletop outline.** Run at least one cross-functional exercise per quarter and track Exercise Cadence and Action Closure (M-18). A reusable structure: (1) scenario injection (for example, ransomware with data exfiltration, or a critical third-party outage); (2) detection and triage; (3) the materiality and disclosure decision (rehearse the M-26 and 8-K path); (4) crisis communications and stakeholder notification; (5) recovery decisions against RTO/RPO (M-19); (6) hot-wash and action assignment. Rotate executive and board participation so decision-makers practice their roles. Boards increasingly expect this kind of rehearsed oversight [27], and AI-enabled threats are reshaping scenario design [29].

## 12) Failure Modes and Anti-Patterns

These eight systemic failure modes are detailed here once. Competency-level anti-patterns in Section 3 are narrower and specific to each competency.

1. **Controls-first with no business value.** Deploying controls and frameworks without tying them to business risk or outcomes, producing cost and friction the business resents. *Corrective move:* anchor every control to a risk scenario and an outcome metric (M-07 against M-28), and lead with the business activity at stake (C-02, C-13).
2. **Dashboard theater.** Reporting volumes of activity (alerts handled, scans run) that look busy but say nothing about risk or whether the enterprise is safer. *Corrective move:* shift to outcome-driven metrics with trends, targets, and a "so what," using the board pack in Section 11 (C-14, C-03).
3. **Tool sprawl.** Accumulating overlapping tools that raise cost, fragment data, and exceed the team's capacity to operate them well. *Corrective move:* rationalize to a platform and capability map, retire redundant tools, and reinvest the savings, tracking the result through Security Spend Efficiency (M-27) (C-04, C-02).
4. **Unmanaged technical debt.** Letting unpatched systems, legacy identity, and brittle architecture accumulate until remediation is slow and risky. *Corrective move:* make debt visible as risk, set and enforce remediation SLAs (M-04, M-05, M-06), and fund paydown in the roadmap (C-05, C-01).
5. **Weak identity program.** Treating identity as an IT chore rather than the primary control plane, leaving privileged access and authentication gaps that attackers exploit. *Corrective move:* drive phishing-resistant authentication coverage (M-08) and privileged-access recertification (M-09) toward target, given that stolen credentials are a leading initial-access vector [30] (C-05).
6. **Over-indexing on compliance.** Treating audit pass as security, so the program optimizes for findings closure while real risk goes unaddressed. *Corrective move:* use compliance as a floor, not the goal; pair M-26 with risk-based measures (M-24, M-25) so assurance and actual risk reduction move together (C-13, C-14).
7. **Under-investing in incident response and exercises.** Having plans on paper that have never been rehearsed, so the first real test happens during a live crisis. *Corrective move:* run quarterly tabletops and recovery tests, closing actions and proving recoverability (M-18, M-19), and pre-agree the disclosure path in Section 11 (C-11).
8. **Unmanaged AI risk.** Allowing AI and model adoption to outrun inventory and governance, creating shadow AI and ungoverned data flows. *Corrective move:* establish a sanctioned AI inventory (M-22) and require risk assessments for high-impact use cases (M-23), since AI is the most-cited driver of change for security leaders [29] (C-09, C-13).

## 13) Glossary and Abbreviations

- **ALE (Annualized Loss Expectancy):** the expected monetary loss from a risk over a year, used in quantitative risk analysis; see FAIR.
- **ATT&CK (MITRE ATT&CK):** a public knowledge base of adversary tactics and techniques used to plan and measure detection coverage.
- **BCM/DR (Business Continuity Management / Disaster Recovery):** the disciplines that keep critical operations running during disruption and restore systems after one.
- **CNAPP (Cloud-Native Application Protection Platform):** an integrated platform that secures cloud workloads and applications across build and runtime.
- **CSF (NIST Cybersecurity Framework):** a voluntary framework organized around six functions (Govern, Identify, Protect, Detect, Respond, Recover) [1].
- **CSPM (Cloud Security Posture Management):** tooling that detects and helps remediate misconfigurations in cloud environments.
- **DAST (Dynamic Application Security Testing):** testing a running application from the outside for vulnerabilities; see SAST and SCA.
- **DLP (Data Loss Prevention):** controls that detect and prevent unauthorized movement of sensitive data.
- **DORA (Digital Operational Resilience Act):** EU regulation on operational resilience for financial entities and critical ICT providers [17].
- **FAIR (Factor Analysis of Information Risk):** an open standard for quantifying cyber risk as loss-event frequency times loss magnitude [15].
- **GPAI (General-Purpose AI):** AI models with broad applicability, subject to specific obligations under the EU AI Act [18].
- **IaC (Infrastructure as Code):** managing and provisioning infrastructure through machine-readable definition files, enabling policy-as-code controls.
- **KPI (Key Performance Indicator):** a measure of whether a program is achieving its objectives.
- **KRI (Key Risk Indicator):** a forward-looking measure signaling rising risk, tracked against appetite and tolerance.
- **MTTC (Mean Time to Contain):** average time from detection to containment of an incident (M-02).
- **MTTD (Mean Time to Detect):** average time from initial compromise to detection (M-01).
- **NIS2 (Network and Information Security Directive 2):** EU directive expanding cybersecurity and incident-reporting obligations [16].
- **ODM (Outcome-Driven Metrics):** metrics that link security operations to business outcomes, often paired with Protection-Level Agreements (PLAs) [36].
- **PETs (Privacy-Enhancing Technologies):** techniques (for example, tokenization, differential privacy) that protect data while enabling its use.
- **PLA (Protection-Level Agreement):** an agreed, business-facing target for the level of protection a control or service provides [36].
- **RMF (NIST Risk Management Framework):** a seven-step process for managing security and privacy risk (Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor) [2].
- **RPO (Recovery Point Objective):** the maximum tolerable amount of data loss, measured as time, after a disruption.
- **RTO (Recovery Time Objective):** the maximum tolerable time to restore a system or process after a disruption.
- **SAST (Static Application Security Testing):** analyzing source code for vulnerabilities without executing it; see DAST and SCA.
- **SBOM (Software Bill of Materials):** a formal inventory of the components in a software product, used for supply-chain integrity.
- **SCA (Software Composition Analysis):** identifying and assessing risk in open-source and third-party components.
- **SSDF (Secure Software Development Framework):** NIST SP 800-218, secure-development practices across four groups [7].
- **ZTNA / Zero Trust:** an identity-centric security model that assumes no implicit trust and verifies every access request; ZTNA (Zero Trust Network Access) is the access-control technology pattern [23].

## 14) References

Numbered sources cited across all three parts, grouped by type. Every URL was verified live on the access date 2026-05-29. More than half are primary or official sources (standards bodies, regulators, and recognized authorities). Citations in the text use these numbers (for example [4]).

### Standards and frameworks
1. NIST Cybersecurity Framework (CSF) 2.0, 2024 (six functions including the new Govern). https://www.nist.gov/cyberframework
2. NIST SP 800-37 Rev. 2, Risk Management Framework, 2018. https://csrc.nist.gov/pubs/sp/800/37/r2/final
3. NIST SP 800-53 Rev. 5, Security and Privacy Controls. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
4. NIST SP 800-61 Rev. 3, Incident Response Recommendations (a CSF 2.0 Community Profile), 2025. https://csrc.nist.gov/pubs/sp/800/61/r3/final
5. NIST SP 800-160 Vol. 1 Rev. 1, Engineering Trustworthy Secure Systems, 2022. https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final
6. NIST SP 800-171 Rev. 3, Protecting Controlled Unclassified Information, 2024. https://csrc.nist.gov/pubs/sp/800/171/r3/final
7. NIST SP 800-218, Secure Software Development Framework (SSDF) v1.1, 2022. https://csrc.nist.gov/pubs/sp/800/218/final
8. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), January 2023. https://www.nist.gov/itl/ai-risk-management-framework Voluntary framework structured around Govern, Map, Measure, Manage; the de facto US AI governance baseline cited by reference.
9. NIST NICE Workforce Framework for Cybersecurity (SP 800-181 Rev. 1), 2020. https://csrc.nist.gov/pubs/sp/800/181/r1/final
10. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/standard/27001
11. ISO/IEC 27002:2022, Information security controls (93 controls, 4 themes). https://www.iso.org/standard/75652.html
12. ISO/IEC 42001:2023, Artificial Intelligence Management System. https://www.iso.org/standard/42001
13. ISACA COBIT 2019 (40 governance and management objectives, 5 domains). https://www.isaca.org/resources/cobit
14. CIS Critical Security Controls v8.1, 2024 (18 Controls; adds a Governance function). https://www.cisecurity.org/controls/v8-1
15. FAIR / Open FAIR Body of Knowledge (Open Group; FAIR Institute). https://www.opengroup.org/open-fair

### Regulators and authorities
16. EU NIS2 Directive (Directive (EU) 2022/2555); transposition deadline 17 Oct 2024 (largely missed). https://digital-strategy.ec.europa.eu/en/policies/nis2-directive
17. EU DORA (Regulation (EU) 2022/2554); applies from 17 Jan 2025. https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/digital-operational-resilience-act-dora
18. EU AI Act (Regulation (EU) 2024/1689). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai In force August 2024; phased application, with Annex III high-risk obligations from 2 August 2026 under the base Regulation. High-risk dates would be deferred by the pending Digital Omnibus; see separate entry.
19. EU GDPR (Regulation (EU) 2016/679); applicable since 25 May 2018. https://eur-lex.europa.eu/eli/reg/2016/679/oj
20. US SEC Cybersecurity Disclosure Rules, 2023 (Form 8-K Item 1.05; Reg S-K Item 106). https://www.sec.gov/newsroom/press-releases/2023-139
21. HIPAA Security Rule (45 CFR Part 164 Subpart C), current; Dec 2024 NPRM is proposed, not final. https://www.hhs.gov/hipaa/for-professionals/security/index.html
22. PCI DSS v4.0.1, 2024; future-dated v4.x requirements effective 31 Mar 2025. https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1
23. CISA Zero Trust Maturity Model v2.0, 2023 (five pillars). https://www.cisa.gov/resources-tools/resources/zero-trust-maturity-model
24. CISA Cross-Sector Cybersecurity Performance Goals (CPGs). https://www.cisa.gov/cross-sector-cybersecurity-performance-goals
25. ENISA Threat Landscape 2025, Oct 2025. https://www.enisa.europa.eu/publications/enisa-threat-landscape-2025
26. UK NCSC Cyber Security Toolkit for Boards. https://www.ncsc.gov.uk/collection/board-toolkit

### Governance and board
27. NACD / ISA Director's Handbook on Cyber-Risk Oversight, 2023 edition (six principles). https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/nacd-directors-handbook-on-cyber-risk-oversight/
28. MIT CISR / Cybersecurity at MIT Sloan (CAMS), board cyber-governance research. https://cisr.mit.edu/
29. WEF Global Cybersecurity Outlook 2026 (with Accenture), Jan 2026. https://www.weforum.org/publications/global-cybersecurity-outlook-2026/

### Benchmarks and workforce
30. Verizon 2025 Data Breach Investigations Report (DBIR), 18th annual edition. https://www.verizon.com/business/resources/reports/dbir/
31. ISC2 Cybersecurity Workforce Study 2025, Dec 2025 (skills-gap focus). https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study
32. IBM Cost of a Data Breach Report 2025 (global average US$4.44M; ~241-day lifecycle). https://www.ibm.com/reports/data-breach
33. IANS Research and Artico Search, 2025 Security Budget Benchmark (security at 10.9% of IT budget). https://www.prnewswire.com/news-releases/ians-research-and-artico-search-release-security-budget-benchmark-report-302521455.html

### Executive-search and leadership (public structure only, per the Crosswalk Integrity Protocol)
34. Korn Ferry Leadership Architect (public structure: 4 Factors, 12 Clusters, 38 Competencies). https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect
35. Spencer Stuart, public CISO-role and board-readiness articles. https://www.spencerstuart.com/what-we-do/functional-roles/technology-officer/chief-information-security-officer
36. Gartner, Outcome-Driven Metrics (ODM), Protection-Level Agreements (PLAs), and CISO-effectiveness research (public). https://www.gartner.com/en/information-technology/glossary/outcome-driven-metrics

### EU AI Act Digital Omnibus (proposed amendment)
37. Digital Omnibus AI Regulation proposal (COM/2025/836). https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.

## Limitations and Confidence Note

**Most defensible.** Sections 3, 7, 10, and 12 rest on primary standards and regulations (NIST, ISO/IEC, CISA, ENISA, and EU instruments) verified live on 2026-05-29, and the formulas in Section 7 are arithmetic and source-independent. The competency model, rubric, and question bank (Sections 3, 5, 6) are internally consistent and practice-grounded, but they represent a synthesized expert point of view, not a single accredited standard, so treat them as a strong default to tune, not gospel.

**Least defensible.** The Section 4 crosswalks to Korn Ferry (Table A) and Spencer Stuart (Table B) are the weakest, by design: these are proprietary, gated instruments with no public CISO-competency mapping, so every row is [Inferred] reasoned alignment to each firm's publicly described structure, not a vendor-endorsed crosswalk. Table C (Gartner) is partly anchored to published constructs (ODM, PLA) and one documented behavior, but its per-competency assignments are inferred.

**Verify before you use this with the Board or CHRO.** Confirm time-sensitive benchmark figures against the primary reports: the Verizon DBIR 2025 phishing-simulation figures used for M-10, the IBM 2025 breach-lifecycle days [32], and the IANS 2025 budget percentages [33]. Confirm jurisdiction-specific regulatory status: NIS2 national transposition varies by member state [16], and the HIPAA Security Rule strengthening remains a proposed NPRM, not final [21].

**Estimated or illustrative.** Every KPI "typical range" marked [UNVERIFIED] is a local target to set, not a benchmark; the Section 7 worked-example numbers and the Section 9 spans-and-team ratios are illustrative inputs.
