# World-Class CISO Competency Framework
v1.0 · 2026-05-29

> This framework is delivered as three parts that form one document. Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across all three parts.

<details><summary>Provenance</summary>

- `ciso-framework-part1-framework-and-crosswalks.md` `f9e121e5c385`
- `ciso-framework-part2-assessment-and-metrics.md` `e6ede43cb68e`
- `ciso-framework-part3-plans-toolkits-references.md` `6341874aca78`

</details>

**Contents**

- [Part 1 of 3 — Framework and Crosswalks](#part-1-of-3--framework-and-crosswalks)
  - [1) Cover and Snapshot](#1-cover-and-snapshot)
  - [2) Executive Summary](#2-executive-summary)
  - [3) CISO Competency Framework](#3-ciso-competency-framework)
  - [4) Crosswalk Tables](#4-crosswalk-tables)
- [Part 2 of 3 — Assessment and Metrics](#part-2-of-3--assessment-and-metrics)
  - [5) Assessment Rubric and Self-Diagnostics](#5-assessment-rubric-and-self-diagnostics)
  - [6) Interview / Reflection Question Bank](#6-interview--reflection-question-bank)
  - [7) KPI/OKR and Formulas Library](#7-kpiokr-and-formulas-library)
- [Part 3 of 3 — Plans, Toolkits and References](#part-3-of-3--plans-toolkits-and-references)
  - [8) 90/180-Day Capability Plan](#8-90180-day-capability-plan)
  - [9) Operating Model Patterns and Benchmarks](#9-operating-model-patterns-and-benchmarks)
  - [10) Sector and Geography Modifiers](#10-sector-and-geography-modifiers)
  - [11) Board and Regulator Engagement Toolkit](#11-board-and-regulator-engagement-toolkit)
  - [12) Failure Modes and Anti-Patterns](#12-failure-modes-and-anti-patterns)
  - [13) Glossary and Abbreviations](#13-glossary-and-abbreviations)
  - [14) References](#14-references)
  - [Limitations and Confidence Note](#limitations-and-confidence-note)

## Part 1 of 3 — Framework and Crosswalks

*Sections 1–4*

### 1) Cover and Snapshot

**World-Class CISO Competency Framework**
**Version:** v1.0
**Date:** 2026-05-29

This framework defines what a world-class Chief Information Security Officer (CISO) looks like, expressed as 14 observable competencies (C-01 through C-14) across four domains, with crosswalks to recognized public frameworks and an outcome-driven metric set for self-assessment.

**What "world-class CISO" means (definition):**
- Runs security as an enterprise risk-and-value function tied to business strategy and stated risk appetite, not as a technical control shop.
- Holds durable, two-way trust with the Board, executive leadership team (ELT), regulators, and customers, and converts risk into decisions.
- Sets a multi-year strategy and sequences it into a fundable, measurable roadmap that survives leadership and budget cycles.
- Builds defensible, identity-centric architecture and resilient operations that detect, contain, and recover quickly under real conditions.
- Leads through people: an accountable culture, an operating model fit to the enterprise, and a talent and succession bench that outlasts any one leader.
- Governs with fluency across the regulatory landscape (for example NIS2, DORA, GDPR, SEC disclosure, HIPAA, PCI) and proves control effectiveness through assurance.
- Demonstrates value with outcome-driven metrics and key risk indicators (KRIs), not activity counts.

**Differentiators (what great looks like versus the median):**
- Engages roughly three times more non-information-technology than information-technology stakeholders, a behavior associated with top-performing CISOs [[36]](#14-references).
- Reserves recurring time for professional development (about 69% of top performers do so), sustaining the breadth the role now demands [[36]](#14-references).
- Frames metrics as outcomes linked to business protection levels rather than tool-level activity [[36]](#14-references).
- Treats artificial intelligence (AI) as a board-level driver of change and a governed risk class, reflecting that 94% of leaders name AI the most significant driver of change [[29]](#14-references).
- Manages third-party and supply-chain concentration as a first-order exposure, given third-party involvement in roughly 30% of breaches in 2025 [[30]](#14-references).
- Reduces the human-element attack surface through measurable culture programs, given the human element factors into about 60% of breaches [[30]](#14-references).
- Closes the identity gap by driving phishing-resistant authentication, as stolen credentials account for roughly 22% of breaches as initial access [[30]](#14-references).
- Builds a skills-resilient organization, prioritizing AI and other critical skills amid a workforce study reporting that roughly 59% of organizations cite critical or significant skills needs [[31]](#14-references).
- Demonstrates measurable risk reduction and program maturity over time, not point-in-time compliance.
- Shows recovery assurance through tested recovery objectives, not assumed resilience.
- Quantifies loss exposure in business terms (for example annualized loss expectancy) to defend investment trade-offs.
- Sustains succession and bench depth so program maturity does not regress when key people leave.

---

### 2) Executive Summary

This framework equips a sitting CISO to self-assess against a world-class bar and to brief the CEO, Board, and Chief Human Resources Officer (CHRO) on the gaps that matter. It is competency-based (C-01 through C-14), evidence-anchored to public standards and benchmarks, and instrumented with a locked metric registry (M-01 through M-29).

> **Assumptions (working scope):** The user did not specify industry, company size, or operating model. This framework therefore assumes a **global, general-enterprise scope**; it is **industry-agnostic**; and it is **adaptable from mid-market to Fortune 500** and **across centralized, federated, and product-aligned operating models**. Where scale or operating model changes the answer, the relevant section flags the modifier rather than assuming a single model. Sector- and geography-specific obligations are developed in Section 10; operating-model patterns in Section 9.

**Key findings:**
- The CISO role has converged toward enterprise risk leadership. The differentiators between great and median are now observable in board outcomes, risk reduction, and talent and program maturity, not in technical depth alone [[36]](#14-references)[[29]](#14-references).
- AI is the dominant force reshaping the agenda: 94% of leaders name it the most significant driver of change, and cyber-enabled fraud is rising as a top executive concern [[29]](#14-references). This elevates [C-09](#c-09-emerging-technology-and-ai-security) (Emerging Technology and AI Security) and [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) (Governance, Risk, Compliance and Regulatory Fluency).
- The threat reality is human- and trust-centered: third-party involvement in roughly 30% of breaches, the human element in about 60%, and stolen credentials in about 22% as initial access [[30]](#14-references), reinforcing [C-12](#c-12-third-party-and-supply-chain-security), [C-04](#c-04-culture-talent-and-operating-model), and [C-05](#c-05-security-architecture-and-zero-trust).
- The workforce constraint has shifted from headcount to skills: roughly 59% of organizations report critical or significant skills needs, with AI the most-cited needed skill [[31]](#14-references), making [C-04](#c-04-culture-talent-and-operating-model) (Culture, Talent and Operating Model) a strategic, not administrative, competency.
- Phishing and social engineering remain dominant initial-access vectors and ransomware the most disruptive incident type per 2025 threat-landscape analysis [[25]](#14-references), keeping [C-10](#c-10-threat-management-and-detection-engineering) and [C-11](#c-11-incident-response-crisis-and-cyber-resilience) central to resilience.
- Value must be proven with outcome-driven metrics and protection-level thinking; top performers engage far more broadly across the business and protect their own development time [[36]](#14-references).
- Regulatory pressure is structural and global (NIS2, DORA, GDPR, SEC disclosure, HIPAA, PCI), so governance fluency ([C-13](#c-13-governance-risk-compliance-and-regulatory-fluency)) and disclosure-grade metrics ([C-14](#c-14-metrics-kris-and-performance-management)) are board-level requirements, not back-office tasks.

**What changes across scale and operating model:**
- **Mid-market:** the CISO is hands-on and resource-constrained; competencies compress, prioritization and outcome metrics matter more than breadth, and external partners fill capability gaps.
- **Fortune 500:** the CISO leads through leaders; influence ([C-03](#c-03-stakeholder-influence-and-board-communication)), operating-model design ([C-04](#c-04-culture-talent-and-operating-model)), and portfolio governance ([C-02](#c-02-business-and-financial-acumen), [C-14](#c-14-metrics-kris-and-performance-management)) dominate; technical competencies are delivered through teams.
- **Centralized model:** clear accountability and consistent control, with the risk of becoming a bottleneck distant from product reality.
- **Federated model:** speed and business proximity, with the risk of inconsistent control and fragmented assurance; demands strong standards, metrics, and governance.
- **Product-aligned model:** security embedded with engineering and product lines; strong on shift-left and developer enablement ([C-07](#c-07-product-application-security-and-secure-sdlc)), but requires deliberate enterprise-level aggregation of risk and reporting.

**Failure modes (one-line preview):** Recurring patterns that derail otherwise capable CISOs (for example compliance-as-security, metrics theater, tool sprawl without outcomes, and isolation from the business) are previewed here only; the full set, with totals, is developed in Section 12.

---

### 3) CISO Competency Framework

Fourteen competencies (C-01 to C-14) across four domains: A Business and Leadership (C-01 to C-04), B Architecture and Technical (C-05 to C-09), C Operations and Resilience (C-10 to C-12), and D Governance, Risk and Regulatory (C-13 to C-14). Each entry gives a definition, four proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors, evidence signals, KPIs referenced by ID, competency-specific anti-patterns, a 30-to-60-day practice drill, and a coaching callout. Metrics are referenced by ID only; full definitions live in Part 2, Section 7.

---

#### C-01 Enterprise Security Strategy and Roadmapping

**Definition.** Set a multi-year security strategy tied to business strategy and risk appetite,
then sequence it into a fundable, measurable roadmap that survives leadership and budget cycles.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a control-coverage view against a named framework (for example NIST Cybersecurity Framework, CSF) [[1]](#14-references); builds an annual plan, but it is mostly a project list rather than a strategy tied to business outcomes. |
| Advanced | Links each roadmap theme to a business driver and a stated risk-appetite statement; sequences initiatives into 12-to-36-month horizons with funding asks and dependency mapping. |
| Expert | Runs the strategy as a portfolio with explicit trade-offs (build vs buy, accept vs treat); re-baselines when business strategy shifts; defends the roadmap to the Board with scenario options, not a single plan. |
| World-Class | Strategy is indistinguishable from enterprise strategy: security is a named enabler of new markets, products, and mergers and acquisitions (M&A); the roadmap anticipates regulatory and threat-landscape shifts [[25]](#14-references)[[29]](#14-references) and is adopted by peers as a reference model. |

**Evidence signals.** Board-approved multi-year strategy on a page; a roadmap traceable to risk
appetite and business objectives; rising maturity trend; reduced gap between target and
implemented controls; strategy cited in budget and product decisions.

**Key metrics (by ID).** [M-07](#7-kpiokr-and-formulas-library) Control Coverage vs Target Framework (leading); [M-24](#7-kpiokr-and-formulas-library) Security
Program Maturity Score (lagging); [M-25](#7-kpiokr-and-formulas-library) KRIs Within Risk Appetite/Tolerance (lagging); [M-28](#7-kpiokr-and-formulas-library)
Quantified Loss Exposure, ALE/FAIR (lagging). These pair coverage and maturity (the roadmap's
leading view) with appetite alignment and quantified exposure (the value and risk lens shared
with [C-02](#c-02-business-and-financial-acumen)).

**Anti-patterns.** A roadmap that is a tool-procurement list with no business linkage; a
"strategy" refreshed only at budget time and ignored between cycles; chasing the latest framework
or threat headline instead of sequencing against stated risk appetite.

**Practice drill (30-60 days).** Rewrite your roadmap so every initiative names the business
driver and the risk it reduces; delete or park anything that cannot.

**Try this next week.** Take your current roadmap to one business-unit leader and ask which two
items would most help their objectives. Re-sequence based on what you hear.

Most load-bearing citations: [[1]](#14-references) NIST CSF 2.0 (2024); [[25]](#14-references) ENISA Threat Landscape (2025);
[[29]](#14-references) WEF Global Cybersecurity Outlook (2026).

---

#### C-02 Business and Financial Acumen

**Definition.** Run security as a value-and-risk portfolio: budgeting, unit economics, value
realization, and risk-based investment trade-offs framed in business and financial terms.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Builds and tracks a security budget; explains spend by category; reports activity (tools bought, projects done) rather than value delivered. |
| Advanced | Ties spend to risk reduction; uses spend efficiency benchmarks and presents cost per unit of risk reduced; defends asks with return-on-control logic, not fear. |
| Expert | Quantifies loss exposure (for example annualized loss expectancy, ALE, via Factor Analysis of Information Risk, FAIR) [[15]](#14-references) and uses it to prioritize investment; runs trade-off conversations in the language of the Chief Financial Officer. |
| World-Class | Treats the program as a managed portfolio with explicit risk-adjusted returns; reallocates dynamically as exposure shifts; the finance and audit functions trust security numbers as decision-grade. |

**Evidence signals.** A defensible budget tied to risk; spend-efficiency trend vs peers; ALE
or FAIR-style exposure models accepted by finance; value-realization reporting; investment
decisions made on quantified trade-offs.

**Key metrics (by ID).** [M-27](#7-kpiokr-and-formulas-library) Security Spend Efficiency (lagging); [M-28](#7-kpiokr-and-formulas-library) Quantified Loss Exposure,
ALE/FAIR (lagging); [M-24](#7-kpiokr-and-formulas-library) Security Program Maturity Score (lagging). Leading-indicator coverage
for this competency is light in the registry; pair these lagging measures with [C-01](#c-01-enterprise-security-strategy-and-roadmapping) roadmap
metrics for forward visibility.

**Anti-patterns.** Justifying spend with fear, uncertainty, and doubt instead of quantified
exposure; presenting a budget with no link to risk reduced; treating unspent budget as success
rather than asking whether risk was actually reduced.

**Practice drill (30-60 days).** Pick your three largest line items and express each as cost per
unit of risk reduced; bring the model to your next finance review.

**Try this next week.** Ask your CFO which one security number they would actually use in a
capital decision, then commit to producing that number quarterly.

Most load-bearing citations: [[15]](#14-references) FAIR / Open FAIR (Open Group; FAIR Institute);
[[36]](#14-references) Gartner Outcome-Driven Metrics and CISO effectiveness (public, 2023).

---

#### C-03 Stakeholder Influence and Board Communication

**Definition.** Earn trust and drive decisions with the Board, executive leadership team,
regulators, and customers through clear risk narratives and durable influence.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports to the Board with status and heat-maps; communication is technical and reactive; influence depends on being asked. |
| Advanced | Frames cyber as business risk using a consistent narrative; tailors the message to each audience; uses board-oriented guidance (for example the National Association of Corporate Directors and Internet Security Alliance, NACD/ISA, cyber-risk oversight principles, or the UK National Cyber Security Centre, NCSC, board toolkit) [[26]](#14-references)[[27]](#14-references) to structure engagement. |
| Expert | Shapes decisions ahead of the meeting through pre-wires and one-on-ones; presents options with recommendations and clear residual risk; trusted as an advisor across non-security executives. |
| World-Class | Sets the enterprise risk conversation; the Board seeks the CISO's view on strategy and crises; influence extends to regulators, customers, and peers. Top performers engage markedly more non-IT than IT stakeholders [[36]](#14-references). |

**Evidence signals.** Board feedback and self-assessment scores; decisions changed by your input;
regulator and customer interactions that build trust; share of key risk indicators (KRIs)
operating within appetite as evidence the narrative reflects reality; minimal surprises to the
Board.

**Key metrics (by ID).** [M-25](#7-kpiokr-and-formulas-library) KRIs Within Risk Appetite/Tolerance (lagging); [M-26](#7-kpiokr-and-formulas-library) Audit/Regulatory
Findings and Overdue Remediation (lagging); [M-24](#7-kpiokr-and-formulas-library) Security Program Maturity Score (lagging). These
are the board-facing measures the narrative carries. Influence and communication outcomes are also
partly qualitative, so weigh board feedback, decision outcomes, and regulator and customer trust
alongside them.

**Anti-patterns.** Drowning the Board in technical detail or red/amber/green with no decision ask;
surprising the Board with bad news that should have been pre-wired; speaking only when summoned
rather than shaping the agenda.

**Practice drill (30-60 days).** Before your next board paper, write the single decision you want
and the one number that supports it; build the deck backward from that.

**Try this next week.** Hold one pre-meeting with a director or executive peer to test your key
message and surface objections before the room does.

Most load-bearing citations: [[26]](#14-references) UK NCSC Cyber Security Toolkit for Boards; [[27]](#14-references) NACD/ISA
Director's Handbook on Cyber-Risk Oversight (2026); [[36]](#14-references) Gartner CISO effectiveness (2023).

---

#### C-04 Culture, Talent and Operating Model

**Definition.** Build security culture, design the operating model, and grow and retain talent
with credible succession. Operating-model design (centralized, federated, or product-aligned),
RACI, and benchmarks are treated in detail in Section 9; this entry summarizes and cross-references
"see Section 9."

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs required training and phishing simulations; tracks completion; the team structure is inherited rather than designed. |
| Advanced | Drives measurable behavior change (training plus simulation plus reinforcement); shapes the operating model deliberately (see Section 9); has named successors for key roles. |
| Expert | Embeds security accountability into business units via security champions; manages skills gaps against workforce evidence [[31]](#14-references); talent brand attracts and retains specialists; low time-to-hire for critical roles. |
| World-Class | Security culture is owned by the business, not policed by the team; the operating model flexes with enterprise change; succession is deep and the function is a recognized talent exporter. |

**Evidence signals.** Phishing failure-rate trend; training completion; voluntary attrition and
vacancy/time-to-hire trend; succession depth for key roles; engagement scores; champions network
coverage. Operating-model health indicators are detailed in Section 9.

**Key metrics (by ID).** [M-10](#7-kpiokr-and-formulas-library) Phishing Simulation Failure (Click) Rate (leading); [M-11](#7-kpiokr-and-formulas-library) Security
Training Completion (leading); [M-29](#7-kpiokr-and-formulas-library) Security Role Vacancy / Time-to-Hire (lagging).

**Anti-patterns.** Treating training completion as culture (a tick-box that does not change
behavior); building a hero culture with no succession, so the program depends on one or two
people; copying another firm's operating model without fitting it to your enterprise (see
Section 9).

**Practice drill (30-60 days).** Name a successor for each of your top three roles and give each
one a stretch assignment that builds toward it.

**Try this next week.** Recruit one respected non-security manager as a security champion in their
team and agree a single behavior you will improve together.

Most load-bearing citations: [[31]](#14-references) ISC2 Cybersecurity Workforce Study (2025); [[9]](#14-references) NIST NICE
Workforce Framework (SP 800-181 Rev. 1). Operating-model detail: see Section 9.

---

#### C-05 Security Architecture and Zero Trust

**Definition.** Architect identity-centric, segmented, defensible systems across identity, network, data, and endpoint on a zero-trust (never-trust, always-verify) trajectory.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains current-state architecture diagrams; enforces baseline controls (multi-factor authentication (MFA), segmentation); applies reference patterns from others. |
| Advanced | Defines target-state reference architecture; runs an architecture review board; sequences zero-trust pillars against a maturity model. |
| Expert | Drives identity-centric redesign enterprise-wide; ties architecture decisions to risk appetite and unit cost; retires legacy trust assumptions. |
| World-Class | Sets architecture doctrine adopted across business units and partners; shapes vendor roadmaps and external reference models; architecture becomes a market differentiator. |

**Evidence signals.** Approved target-state architecture with funded sequencing; zero-trust maturity progression against CISA's five pillars [[23]](#14-references); reduced lateral-movement findings in red-team reports; control-coverage gains against framework targets; board-noted resilience improvements.

**KPIs and objectives and key results (OKRs).** [M-07](#7-kpiokr-and-formulas-library) Control Coverage vs Target Framework (leading); [M-08](#7-kpiokr-and-formulas-library) MFA/Phishing-Resistant Auth Coverage (leading); [M-04](#7-kpiokr-and-formulas-library) Critical/High Vulnerability SLA Compliance (leading); [M-09](#7-kpiokr-and-formulas-library) Privileged Access Review Completion (leading); [M-05](#7-kpiokr-and-formulas-library) Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Buying zero-trust tools without retiring implicit trust (flat networks behind new logins); treating architecture as a static diagram refreshed annually rather than a living control; perimeter-only thinking that ignores identity and data planes.

**Practice drill (30-60 days).** Pick one crown-jewel system; map its full trust chain; remove one standing implicit-trust assumption (e.g., enforce phishing-resistant MFA on its admin path).

**Try this next week.** Pull your last red-team report and circle every finding that exploited implicit trust. That list is your zero-trust backlog, ranked.

*Load-bearing sources:* [[23]](#14-references) CISA Zero Trust Maturity Model v2.0 (2023); [[1]](#14-references) NIST CSF 2.0 (2024); [[14]](#14-references) CIS Controls v8.1 (2024); [[5]](#14-references) NIST SP 800-160 Vol. 1 Rev. 1, systems security engineering (2022).

---

#### C-06 Cloud and Platform Security

**Definition.** Secure infrastructure, platform, and software-as-a-service (IaaS/PaaS/SaaS) and platforms through infrastructure-as-code (IaC), posture management, Kubernetes, secrets, and shared-responsibility execution at scale.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Enables cloud security posture management (CSPM); triages misconfiguration alerts; documents the shared-responsibility split per provider. |
| Advanced | Embeds policy-as-code in pipelines; manages secrets centrally; standardizes secure landing zones and Kubernetes baselines. |
| Expert | Drives prevention-at-source via guardrails and golden paths; consolidates to a cloud-native application protection platform (CNAPP); ties misconfiguration rates to engineering ownership. |
| World-Class | Operates self-service secure platforms where insecure builds cannot ship; influences provider and tooling roadmaps; cloud security posture is auditable in near real time across all estates, including acquisitions absorbed without a security gap. |

**Evidence signals.** Declining critical-misconfiguration rate per 100 resources; high IaC policy-gate pass rate; clean cloud sections in audits; multi-cloud posture parity; engineering teams owning remediation without security escalation.

**KPIs/OKRs.** [M-15](#7-kpiokr-and-formulas-library) Cloud Critical Misconfiguration Rate via CSPM (leading); [M-16](#7-kpiokr-and-formulas-library) IaC Policy-as-Code Pass Rate (leading); [M-06](#7-kpiokr-and-formulas-library) Patch/Update Coverage within SLA (leading).

**Anti-patterns.** Lift-and-shift that recreates data-center controls in cloud and ignores native ones; treating shared responsibility as the provider's job by default; alerting on misconfigurations without prevention, so the same drift recurs.

**Practice drill (30-60 days).** Move one recurring misconfiguration class from detect-and-fix to a blocking policy-as-code gate; measure the drop in repeat findings.

**Try this next week.** Ask your cloud team which single misconfiguration generates the most alerts, then commit to a guardrail that prevents it rather than another dashboard.

*Load-bearing sources:* [[1]](#14-references) NIST CSF 2.0 (2024); [[14]](#14-references) CIS Controls v8.1 (2024); [[10]](#14-references) ISO/IEC 27001:2022.

---

#### C-07 Product, Application Security and Secure SDLC

**Definition.** Embed security across the software development life cycle (SDLC): DevSecOps, static/dynamic/composition analysis (SAST/DAST/SCA), threat modeling, and developer enablement through shift-left practices and guardrails.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs SAST/SCA scans in build; tracks findings to closure; provides secure-coding training. |
| Advanced | Integrates DAST and threat modeling on critical apps; sets risk-based release gates; curates a paved-road pipeline. |
| Expert | Makes secure defaults the path of least resistance; reduces mean time to remediate at source; aligns to a recognized secure-development framework. |
| World-Class | Security is invisible enablement: developers self-serve secure-by-default components; reusable patterns lower whole-portfolio risk without slowing delivery; the function influences open-source and industry secure-SDLC practice and publishes patterns others adopt. |

**Evidence signals.** Falling escaped-defect and recurrence rates; high gate pass rates without bypass; shrinking time-to-remediate for critical app vulnerabilities; developer-satisfaction with security tooling; mapping to NIST Secure Software Development Framework practices [[7]](#14-references).

**KPIs/OKRs.** [M-04](#7-kpiokr-and-formulas-library) Critical/High Vulnerability SLA Compliance (leading); [M-16](#7-kpiokr-and-formulas-library) IaC Policy-as-Code Pass Rate (leading); [M-14](#7-kpiokr-and-formulas-library) SBOM Coverage for Critical Apps (leading); [M-05](#7-kpiokr-and-formulas-library) Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Gate theater: scans that warn but never block, so risk ships anyway; dumping raw tool output on developers without triage or context; treating AppSec as a pre-release checkpoint instead of a pipeline property.

**Practice drill (30-60 days).** Threat-model one new feature with its development team before code is written; convert the top finding into a reusable guardrail, not a one-off fix.

**Try this next week.** Check how many of last quarter's security gate alerts were dismissed or bypassed. A high bypass rate means your gates are noise, not control.

*Load-bearing sources:* [[7]](#14-references) NIST SP 800-218 SSDF v1.1 (2022); [[1]](#14-references) NIST CSF 2.0 (2024); [[14]](#14-references) CIS Controls v8.1 (2024).

---

#### C-08 Data Security and Privacy Engineering

**Definition.** Classify, protect, and govern data through classification, data loss prevention (DLP), encryption and key management, privacy-enhancing technologies (PETs), and handling of personally identifiable information (PII) and protected health information (PHI). (Privacy-law obligations: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Applies a classification scheme; deploys DLP in monitor mode; manages encryption at rest and in transit. |
| Advanced | Drives discovery to find shadow sensitive data; tunes DLP to enforce; centralizes key management with rotation. |
| Expert | Engineers privacy by design with PETs (tokenization, masking, minimization); ties protection to data value and exposure; reduces sensitive-data sprawl. |
| World-Class | Data protection is intrinsic to systems by default; demonstrable minimization shrinks the attack surface and compliance scope; sets data-handling standards partners adopt. |

**Evidence signals.** Rising classification coverage of in-scope data; declining confirmed sensitive-data egress events; clean regulator and audit outcomes on data handling (see Section 10 for obligations); reduced data footprint after minimization; key-management audit findings closed.

**KPIs/OKRs.** [M-20](#7-kpiokr-and-formulas-library) Data Classification Coverage (leading); [M-08](#7-kpiokr-and-formulas-library) MFA/Phishing-Resistant Auth Coverage (leading); [M-21](#7-kpiokr-and-formulas-library) DLP/Sensitive-Data Egress Events (lagging).

**Anti-patterns.** Classifying data but never protecting differentially by class; deploying DLP that floods analysts with false positives and gets tuned to silence; hoarding data with no minimization, so every breach is maximally severe.

**Practice drill (30-60 days).** Run discovery on one high-risk repository; classify what's found and delete or minimize one category of data you do not need to retain.

**Try this next week.** Ask where your most sensitive data actually lives versus where policy assumes it lives. The gap is your real exposure.

*Load-bearing sources:* [[11]](#14-references) ISO/IEC 27002:2022; [[3]](#14-references) NIST SP 800-53 Rev. 5; [[1]](#14-references) NIST CSF 2.0 (2024).

---

#### C-09 Emerging Technology and AI Security

**Definition.** Assure artificial intelligence (AI) and large language model (LLM) and emerging technology: model and data-pipeline risk, AI assurance and red-teaming, and AI governance and policy. (AI regulation detail: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains an inventory of AI/model use; sets baseline acceptable-use policy; reviews vendor AI claims. |
| Advanced | Runs risk and impact assessments on AI use-cases; secures the data and model pipeline; red-teams high-impact models for misuse and leakage. |
| Expert | Operationalizes AI governance aligned to a recognized framework [[8]](#14-references)[[12]](#14-references); gates deployment on assurance evidence; manages model drift and supply-chain provenance. |
| World-Class | Enables safe AI velocity at enterprise scale with continuous assurance and monitoring; shapes external AI-security standards and red-team methods; trusted, well-governed AI becomes a board-level business advantage and a customer-trust signal. |

**Evidence signals.** High sanctioned-model inventory coverage (low shadow AI); completed risk assessments for deployed use-cases; red-team findings remediated before launch; AI governance board operating with documented decisions; alignment to NIST AI RMF [[8]](#14-references) and ISO/IEC 42001 [[12]](#14-references) (see Section 10 for regulatory specifics).

**KPIs/OKRs.** [M-22](#7-kpiokr-and-formulas-library) Sanctioned AI/Model Inventory Coverage (leading); [M-23](#7-kpiokr-and-formulas-library) AI Risk/Impact Assessment Completion (leading); [M-04](#7-kpiokr-and-formulas-library) Critical/High Vulnerability SLA Compliance (leading); [M-09](#7-kpiokr-and-formulas-library) Privileged Access Review Completion (leading).

**Anti-patterns.** Banning AI on paper while shadow AI proliferates unmeasured; treating AI risk as model accuracy only, ignoring data leakage, prompt injection, and provenance; one-time approval with no monitoring for drift or misuse.

**Practice drill (30-60 days).** Stand up a lightweight AI intake: every new AI use-case gets a one-page risk assessment before access; measure inventory coverage gain.

**Try this next week.** Survey one business unit for AI tools in actual use, then compare to your sanctioned inventory. The unsanctioned delta is your starting risk picture.

*Load-bearing sources:* [[8]](#14-references) NIST AI RMF 1.0 (2023); [[12]](#14-references) ISO/IEC 42001:2023; [[29]](#14-references) WEF Global Cybersecurity Outlook 2026.

---

#### C-10 Threat Management and Detection Engineering

**Definition.** Use threat intelligence and MITRE ATT&CK-informed detection engineering, hunting,
and purple teaming to find and close detection gaps before adversaries exploit them.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates a Security Operations Center (SOC) on vendor rules; measures alert volume; detection coverage is unmeasured against any threat model. |
| Advanced | Maps detections to prioritized ATT&CK techniques and tracks coverage; consumes threat intelligence to drive priorities; measures and works to reduce mean time to detect (MTTD). |
| Expert | Runs continuous detection engineering and hunting; validates detections through purple teaming; ties priorities to the current threat landscape (for example phishing and social engineering as dominant initial access) [[25]](#14-references)[[30]](#14-references). |
| World-Class | Detection program is intelligence-led and self-improving; gaps are found by the team before incidents reveal them; coverage and MTTD are best-in-class and benchmarked externally. |

**Evidence signals.** Detection coverage vs prioritized ATT&CK techniques; MTTD and mean time to
contain (MTTC) trend; hunt findings that became detections; purple-team results closing gaps;
phishing-simulation outcomes informing detection priorities; declining dwell time.

**Key metrics (by ID).** [M-17](#7-kpiokr-and-formulas-library) Detection Coverage vs MITRE ATT&CK (leading); [M-10](#7-kpiokr-and-formulas-library) Phishing
Simulation Failure (Click) Rate (leading); [M-01](#7-kpiokr-and-formulas-library) Mean Time to Detect, MTTD (lagging); [M-02](#7-kpiokr-and-formulas-library) Mean
Time to Contain, MTTC (lagging).

**Anti-patterns.** Treating alert volume as a measure of effectiveness rather than coverage of
relevant techniques; deploying detections without validating them against real adversary behavior;
buying tools to fill gaps that were never mapped against a threat model.

**Practice drill (30-60 days).** Pick the ten ATT&CK techniques most relevant to your sector and
confirm with a purple-team test which ones you can actually detect.

**Try this next week.** Ask your detection team to show coverage as a percentage of prioritized
ATT&CK techniques, not as an alert count, and agree the next gap to close.

Most load-bearing citations: [[25]](#14-references) ENISA Threat Landscape (2025); [[30]](#14-references) Verizon DBIR (2025);
[[1]](#14-references) NIST CSF 2.0 Detect function (2024).

---

#### C-11 Incident Response, Crisis and Cyber Resilience

**Definition.** Lead incident response (IR), crisis management, business continuity and disaster
recovery (BCM/DR), tabletop exercises, recovery assurance, and cyber-insurance readiness so the
enterprise withstands and recovers from disruption.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Has an IR plan and runs occasional exercises; recovery objectives exist on paper; crisis roles are not rehearsed across the executive team. |
| Advanced | Runs a regular exercise cadence with tracked action closure; aligns IR to recognized guidance (for example NIST SP 800-61 Rev. 3 mapped to CSF functions) [[4]](#14-references); tests recovery against stated recovery time and recovery point objectives (RTO/RPO). |
| Expert | Integrates IR, crisis, and BCM/DR into one resilience capability; exercises with the Board and external parties; meets disclosure obligations under timelines such as the US Securities and Exchange Commission (SEC) rules [[20]](#14-references); validates cyber-insurance assumptions. |
| World-Class | Resilience is proven, not assumed: recovery is regularly demonstrated to target, crises are managed calmly across the enterprise, and the program adapts faster than the threat. |

**Evidence signals.** Exercise cadence and action-item closure; recovery-test success vs RTO/RPO;
MTTC and mean time to recover (MTTRec) trend; post-incident lessons actually implemented;
regulator and insurer interactions; Board confidence in crisis readiness.

**Key metrics (by ID).** [M-18](#7-kpiokr-and-formulas-library) Exercise Cadence and Action Closure (leading); [M-19](#7-kpiokr-and-formulas-library) Recovery Test
Success, RTO/RPO met (leading); [M-01](#7-kpiokr-and-formulas-library) MTTD (lagging); [M-02](#7-kpiokr-and-formulas-library) MTTC (lagging); [M-03](#7-kpiokr-and-formulas-library) Mean Time to
Recover, MTTRec (lagging).

**Anti-patterns.** Treating the IR plan as a document rather than a rehearsed capability;
exercising the technical team but never the executives who must lead a crisis; assuming backups
restore without testing recovery to target.

**Practice drill (30-60 days).** Run one executive tabletop on a realistic scenario and track
every action item to closure within the quarter.

**Try this next week.** Pick one critical system and ask for evidence of the last successful
recovery test against its RTO/RPO; if none exists, schedule it.

Most load-bearing citations: [[4]](#14-references) NIST SP 800-61 Rev. 3 (2025); [[20]](#14-references) US SEC Cybersecurity
Disclosure Rules (2023); [[24]](#14-references) CISA Cross-Sector Cybersecurity Performance Goals.

---

#### C-12 Third-Party and Supply Chain Security

**Definition.** Manage third-party and supply-chain risk: vendor risk management, software bill of
materials (SBOM), software integrity and provenance, and concentration or critical-supplier risk.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a vendor inventory and sends questionnaires at onboarding; assessments are point-in-time and rarely refreshed; SBOM is not collected. |
| Advanced | Tiers vendors by criticality and assesses critical vendors on a current cycle; tracks finding closure; begins ingesting SBOMs for critical applications. |
| Expert | Manages concentration and fourth-party risk; uses SBOMs to respond fast to new component vulnerabilities; aligns to resilience obligations for critical suppliers (for example EU Digital Operational Resilience Act, DORA, expectations for financial entities) [[17]](#14-references). |
| World-Class | Supply-chain risk is continuously monitored and quantified; provenance and integrity are verified; the program demonstrably reduces exposure as third-party breach involvement rises across the market [[30]](#14-references). |

**Evidence signals.** Critical third-party assessment coverage; finding closure rate and time;
SBOM coverage for critical apps; concentration-risk register; demonstrated ability to identify
affected vendors quickly during a component-level incident; reduced third-party-originated events.

**Key metrics (by ID).** [M-12](#7-kpiokr-and-formulas-library) Critical Third-Party Assessment Coverage (leading); [M-13](#7-kpiokr-and-formulas-library)
Third-Party Finding Closure (lagging); [M-14](#7-kpiokr-and-formulas-library) SBOM Coverage for Critical Apps (leading).

**Anti-patterns.** Treating an onboarding questionnaire as ongoing assurance; assessing only
direct vendors and ignoring concentration and fourth-party dependencies; collecting SBOMs but
never using them to triage new vulnerabilities.

**Practice drill (30-60 days).** Rank your vendors by business criticality and confirm the top
ten have a current assessment and an owner; close the gaps.

**Try this next week.** Ask which single supplier, if breached or unavailable, would hurt the
business most, then check when that supplier was last assessed.

Most load-bearing citations: [[30]](#14-references) Verizon DBIR (2025); [[17]](#14-references) EU DORA (2023, applies 2025);
[[14]](#14-references) Center for Internet Security (CIS) Critical Security Controls v8.1 (2024).

---

#### C-13 Governance, Risk, Compliance and Regulatory Fluency

**Definition.** Set risk appetite and tolerance, run control frameworks and the risk-management life cycle, quantify risk, drive assurance/audit, and maintain regulatory fluency. (Sector, geography, and specific-regulation detail: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maps controls to a chosen framework; tracks audit findings; knows which regimes apply (detail in Section 10). |
| Advanced | Operates a risk register with appetite and tolerance statements; runs an assurance calendar; reports key risk indicators (KRIs) to governance forums. |
| Expert | Quantifies material risks in financial terms (Factor Analysis of Information Risk, FAIR); aligns the program to the NIST Risk Management Framework (RMF); turns audit findings into systemic fixes, not point closures. |
| World-Class | Risk appetite drives investment decisions enterprise-wide; quantified exposure informs board and capital allocation choices; the CISO contributes to standards bodies and regulatory consultation, anticipating regimes before they bind and positioning the enterprise ahead of peers. |

**Evidence signals.** Documented, board-endorsed risk appetite with KRIs operating within tolerance; quantified loss exposure trended over time; declining open and overdue audit/regulatory findings; clean regulator engagements; maturity score progression. (Regime-specific obligations: see Section 10.)

**KPIs and OKRs.** [M-25](#7-kpiokr-and-formulas-library) KRIs Within Risk Appetite/Tolerance (lagging); [M-26](#7-kpiokr-and-formulas-library) Audit/Regulatory Findings and Overdue Remediation (lagging); [M-24](#7-kpiokr-and-formulas-library) Security Program Maturity Score (lagging); [M-28](#7-kpiokr-and-formulas-library) Quantified Loss Exposure ALE/FAIR (lagging); [M-07](#7-kpiokr-and-formulas-library) Control Coverage vs Target Framework (leading).

**Anti-patterns.** Compliance as the ceiling (passing audits while material risk goes unmanaged); risk registers that list risks but never tie to appetite or decisions; closing findings individually without fixing the systemic control gap that produced them.

**Practice drill (30-60 days).** Take your top three risks and express each as a quantified loss range (frequency x magnitude); use one to reframe a budget conversation.

**Try this next week.** Ask whether your risk appetite statement has changed a single investment decision this year. If not, it is documentation, not governance.

*Load-bearing sources:* [[2]](#14-references) NIST SP 800-37 Rev. 2 (RMF); [[15]](#14-references) Open FAIR Body of Knowledge; [[1]](#14-references) NIST CSF 2.0 (2024). (Sector/geo regulations: see Section 10.)

---

#### C-14 Metrics, KRIs and Performance Management

**Definition.** Drive outcome-driven metrics over activity counts, manage key risk and performance indicators (KRIs/KPIs), apply protection-level thinking, and run a performance cadence that proves value.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports activity metrics (scans run, tickets closed); maintains dashboards; meets reporting deadlines. |
| Advanced | Distinguishes leading from lagging indicators; sets thresholds and targets; ties select metrics to risk outcomes. |
| Expert | Runs outcome-driven metrics linked to business outcomes with protection-level agreements (PLAs) [[36]](#14-references); uses KRIs to trigger action, not just to inform. |
| World-Class | Metrics drive the operating cadence and capital allocation; the board reads a stable, decision-grade scorecard; metric design influences peer and industry practice. |

**Evidence signals.** A board scorecard that drives decisions (not a data dump); KRIs with defined thresholds and owned responses; metrics surviving audit scrutiny on definition and source; demonstrable link from metric movement to risk-outcome change; maturity score trended and trusted.

**KPIs/OKRs.** [M-24](#7-kpiokr-and-formulas-library) Security Program Maturity Score (lagging); [M-25](#7-kpiokr-and-formulas-library) KRIs Within Risk Appetite/Tolerance (lagging); [M-26](#7-kpiokr-and-formulas-library) Audit/Regulatory Findings and Overdue Remediation (lagging).

**Anti-patterns.** Vanity metrics that show effort but not risk reduction; dashboard sprawl with no owned action thresholds; redefining or cherry-picking metrics so the trend always looks good, eroding board trust.

**Practice drill (30-60 days).** Replace one activity metric in your board pack with an outcome-driven metric tied to a business consequence; attach a threshold and a named owner.

**Try this next week.** Review your last board pack and mark each metric as activity or outcome. If most are activity, you are reporting effort, not protecting value.

*Load-bearing sources:* [[36]](#14-references) Gartner Outcome-Driven Metrics (public, 2023); [[1]](#14-references) NIST CSF 2.0 (2024); [[15]](#14-references) Open FAIR Body of Knowledge.

---

### 4) Crosswalk Tables

**Crosswalk Integrity Protocol applied.** Each row is tagged with **Confidence** (High/Medium/Low) and a **Provenance** tag, either **[Public-documented]** (the cited source itself states the link or the construct is the same named concept) or **[Inferred]** (a thematic mapping made by this framework). These are orthogonal: an obvious mapping can be High confidence yet still [Inferred] because the source publishes no CISO-competency crosswalk. Where a framework does not publicly cover a competency, the row is marked Low or "gap" rather than forced.

#### Table A: Competency to Korn Ferry Leadership Architect (public structure) [34]

Mapped at the Factor level (Thought, Results, People, Self). The 38 proprietary competency definitions are not reproduced. ([[34]](#14-references) is the sole public source for this crosswalk.) **Blanket rationale:** Korn Ferry publishes the 4-Factor public structure but no public CISO-competency mapping; rows below are inferred by thematic correspondence and are High confidence where the factor fit is unambiguous.

| ID | Korn Ferry Factor | Confidence | Provenance |
|----|-------------------|------------|------------|
| [C-01](#c-01-enterprise-security-strategy-and-roadmapping) | Thought (strategic) | High | [Inferred] |
| [C-02](#c-02-business-and-financial-acumen) | Results / Thought | High | [Inferred] |
| [C-03](#c-03-stakeholder-influence-and-board-communication) | People | High | [Inferred] |
| [C-04](#c-04-culture-talent-and-operating-model) | People / Self | High | [Inferred] |
| [C-05](#c-05-security-architecture-and-zero-trust) | Thought (technical) | Medium | [Inferred] |
| [C-06](#c-06-cloud-and-platform-security) | Thought (technical) | Medium | [Inferred] |
| [C-07](#c-07-product-application-security-and-secure-sdlc) | Thought / Results | Medium | [Inferred] |
| [C-08](#c-08-data-security-and-privacy-engineering) | Thought / Results | Medium | [Inferred] |
| [C-09](#c-09-emerging-technology-and-ai-security) | Thought (strategic) | Medium | [Inferred] |
| [C-10](#c-10-threat-management-and-detection-engineering) | Results | Medium | [Inferred] |
| [C-11](#c-11-incident-response-crisis-and-cyber-resilience) | Results / Self (composure) | High | [Inferred] |
| [C-12](#c-12-third-party-and-supply-chain-security) | Results / People | Medium | [Inferred] |
| [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) | Thought / Results | High | [Inferred] |
| [C-14](#c-14-metrics-kris-and-performance-management) | Results | High | [Inferred] |

**Load-bearing citations:** [[34]](#14-references) Korn Ferry Leadership Architect public structure (4 Factors, 12 Clusters, 38 Competencies), 2026 access (sole public source for this crosswalk).

#### Table B: Competency to Spencer Stuart public CISO themes [35]

Mapped to Spencer Stuart's publicly documented themes (strategy, communication, collaboration, influence, board interaction, convergence of information-risk and security leadership). The Builder/Scaler/Turnaround archetypes are not used. **Blanket rationale:** Spencer Stuart publishes role themes, not a competency crosswalk; rows are inferred by thematic correspondence.

| ID | Spencer Stuart theme | Confidence | Provenance |
|----|----------------------|------------|------------|
| [C-01](#c-01-enterprise-security-strategy-and-roadmapping) | Strategy | High | [Inferred] |
| [C-02](#c-02-business-and-financial-acumen) | Strategy / convergence of risk and security | High | [Inferred] |
| [C-03](#c-03-stakeholder-influence-and-board-communication) | Communication / board interaction / influence | High | [Inferred] |
| [C-04](#c-04-culture-talent-and-operating-model) | Collaboration / leadership | High | [Inferred] |
| [C-05](#c-05-security-architecture-and-zero-trust) | Convergence of risk and security | Medium | [Inferred] |
| [C-06](#c-06-cloud-and-platform-security) | Convergence of risk and security | Low | [Inferred] |
| [C-07](#c-07-product-application-security-and-secure-sdlc) | Collaboration (with engineering) | Medium | [Inferred] |
| [C-08](#c-08-data-security-and-privacy-engineering) | Convergence of risk and security | Medium | [Inferred] |
| [C-09](#c-09-emerging-technology-and-ai-security) | Strategy (emerging risk) | Medium | [Inferred] |
| [C-10](#c-10-threat-management-and-detection-engineering) | Convergence of risk and security | Low | [Inferred] |
| [C-11](#c-11-incident-response-crisis-and-cyber-resilience) | Board interaction / crisis leadership | High | [Inferred] |
| [C-12](#c-12-third-party-and-supply-chain-security) | Collaboration / convergence of risk and security | Medium | [Inferred] |
| [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) | Convergence of risk and security / board interaction | High | [Inferred] |
| [C-14](#c-14-metrics-kris-and-performance-management) | Communication / board interaction | High | [Inferred] |

**Load-bearing citations:** [[35]](#14-references) Spencer Stuart public CISO-role write-ups on board readiness and the convergence of information-risk and security leadership, 2026 access (sole public source for this crosswalk).

#### Table C: Competency to Gartner public constructs [36]

Mapped to Outcome-Driven Metrics (ODM), Protection-Level Agreements (PLAs), and published top-performer CISO-effectiveness behaviors. **Blanket rationale:** Gartner publishes the ODM/PLA constructs and effectiveness behaviors; the per-competency assignment is inferred by thematic correspondence.

| ID | Gartner construct | Confidence | Provenance |
|----|-------------------|------------|------------|
| [C-01](#c-01-enterprise-security-strategy-and-roadmapping) | ODM / PLA (strategy to outcomes) | High | [Inferred] |
| [C-02](#c-02-business-and-financial-acumen) | ODM (spend-to-outcome) | High | [Inferred] |
| [C-03](#c-03-stakeholder-influence-and-board-communication) | Top-performer stakeholder behaviors (engage ~3x non-IT) | High | [Public-documented] |
| [C-04](#c-04-culture-talent-and-operating-model) | Top-performer behaviors (reserve development time, ~69%) | Medium | [Inferred] |
| [C-05](#c-05-security-architecture-and-zero-trust) | PLA (protection levels) | Medium | [Inferred] |
| [C-06](#c-06-cloud-and-platform-security) | PLA (protection levels) | Medium | [Inferred] |
| [C-07](#c-07-product-application-security-and-secure-sdlc) | ODM / PLA | Medium | [Inferred] |
| [C-08](#c-08-data-security-and-privacy-engineering) | PLA (data protection levels) | Medium | [Inferred] |
| [C-09](#c-09-emerging-technology-and-ai-security) | ODM (emerging risk to outcome) | Low | [Inferred] |
| [C-10](#c-10-threat-management-and-detection-engineering) | ODM (detection outcomes) | Medium | [Inferred] |
| [C-11](#c-11-incident-response-crisis-and-cyber-resilience) | PLA / ODM (resilience outcomes) | High | [Inferred] |
| [C-12](#c-12-third-party-and-supply-chain-security) | ODM / PLA (third-party outcomes) | Medium | [Inferred] |
| [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) | ODM / PLA (risk-to-outcome) | High | [Inferred] |
| [C-14](#c-14-metrics-kris-and-performance-management) | ODM and PLA (the core construct) | High | [Public-documented] |

**Load-bearing citations:** [[36]](#14-references) Gartner ODM/PLA glossary and 2023 CISO-effectiveness press release (69% reserve development time; ~3x non-IT stakeholder engagement), 2026 access (sole public source for this crosswalk).

#### Table D: Competency to standards and authority frameworks

Mapped to NIST NICE [[9]](#14-references), ISO/IEC 27001/27002 themes [[10]](#14-references)[[11]](#14-references), COBIT 2019 [[13]](#14-references), CIS Controls v8.1 [[14]](#14-references), and ENISA/CISA playbooks [[25]](#14-references)[[23]](#14-references)[[24]](#14-references). Each competency is mapped to its 2-4 most relevant frameworks; thin-coverage cells are marked "gap." Acronyms: National Initiative for Cybersecurity Education (NICE); Control Objectives for Information and Related Technologies (COBIT); Center for Internet Security (CIS); European Union Agency for Cybersecurity (ENISA); Cybersecurity and Infrastructure Security Agency (CISA); information security management system (ISMS); Zero Trust Maturity Model (ZTMM); knowledge and skill statements (KSAs); incident response (IR).

| ID | Primary framework anchors | Confidence | Provenance |
|----|---------------------------|------------|------------|
| [C-01](#c-01-enterprise-security-strategy-and-roadmapping) | COBIT EDM/APO [[13]](#14-references); ISO 27001 ISMS [[10]](#14-references) | High | [Inferred] |
| [C-02](#c-02-business-and-financial-acumen) | COBIT APO (portfolio/budget) [[13]](#14-references) | Medium | [Inferred] |
| [C-03](#c-03-stakeholder-influence-and-board-communication) | COBIT EDM (stakeholder) [[13]](#14-references); NICE oversight roles [[9]](#14-references) | Medium | [Inferred] |
| [C-04](#c-04-culture-talent-and-operating-model) | NICE workforce roles/KSAs [[9]](#14-references); ISO 27002 People theme [[11]](#14-references) | High | [Public-documented] |
| [C-05](#c-05-security-architecture-and-zero-trust) | ISO 27002 Technological [[11]](#14-references); CIS Controls [[14]](#14-references); CISA ZTMM [[23]](#14-references) | High | [Public-documented] |
| [C-06](#c-06-cloud-and-platform-security) | CIS Controls [[14]](#14-references); ISO 27002 Technological [[11]](#14-references) | High | [Inferred] |
| [C-07](#c-07-product-application-security-and-secure-sdlc) | CIS Control 16 (App Software Security) [[14]](#14-references); ISO 27002 [[11]](#14-references) | High | [Public-documented] |
| [C-08](#c-08-data-security-and-privacy-engineering) | ISO 27002 (data/crypto) [[11]](#14-references); CIS Control 3 (Data Protection) [[14]](#14-references) | High | [Public-documented] |
| [C-09](#c-09-emerging-technology-and-ai-security) | gap (thin in [[9]](#14-references)-[[14]](#14-references)/[[23]](#14-references)-[[25]](#14-references); see [[8]](#14-references)/[[12]](#14-references) in Section 10) | Low | [Inferred] |
| [C-10](#c-10-threat-management-and-detection-engineering) | CIS Controls 8/13 [[14]](#14-references); ENISA Threat Landscape [[25]](#14-references) | High | [Public-documented] |
| [C-11](#c-11-incident-response-crisis-and-cyber-resilience) | CIS Control 17 (IR Management) [[14]](#14-references); CISA CPGs [[24]](#14-references) | High | [Public-documented] |
| [C-12](#c-12-third-party-and-supply-chain-security) | CIS Control 15 (Service Provider Mgmt) [[14]](#14-references); ISO 27002 supplier [[11]](#14-references) | High | [Public-documented] |
| [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) | ISO 27001 ISMS [[10]](#14-references); COBIT MEA [[13]](#14-references); CISA CPGs [[24]](#14-references) | High | [Public-documented] |
| [C-14](#c-14-metrics-kris-and-performance-management) | COBIT MEA (monitor/evaluate) [[13]](#14-references); CISA CPGs [[24]](#14-references) | Medium | [Inferred] |

**Load-bearing citations:** [[14]](#14-references) CIS Controls v8.1, 2024; [[11]](#14-references) ISO/IEC 27002:2022 (93 controls, 4 themes); [[13]](#14-references) ISACA COBIT 2019 (40 objectives, 5 domains); [[9]](#14-references) NIST NICE SP 800-181 Rev. 1, 2020; [[24]](#14-references) CISA Cross-Sector Cybersecurity Performance Goals, 2022.

## Part 2 of 3 — Assessment and Metrics

*Sections 5–7*

### 5) Assessment Rubric and Self-Diagnostics

This rubric turns the 14 competencies into a repeatable self-assessment. Score each competency 0 to 4 using the generic anchors below, then roll the scores up by domain to a weighted overall index. The anchors align to the Section 3 ladder: level 1 is Practitioner, level 2 Advanced (defined), level 3 Expert (managed and quantified), level 4 World-Class (optimizing). This is consistent with the 0 to 4 maturity index behind the Security Program Maturity Score ([M-24](#7-kpiokr-and-formulas-library)) and the staged logic in published models such as the CISA Zero Trust Maturity Model and NIST CSF 2.0 tiers [[23]](#14-references)[[1]](#14-references).

#### 5.1 The 0 to 4 scale (generic behavioral anchors)

| Level | Label | Behavioral anchor (applies to any competency) |
|-------|-------|------------------------------------------------|
| 0 | Absent | No capability, owner, or evidence. The activity does not happen, or happens only by accident. Risk is unmanaged and invisible to leadership. |
| 1 | Ad hoc (Practitioner) | The capability exists but is reactive and person-dependent. Outcomes vary by who is on shift. Documentation is thin; no consistent metric. |
| 2 | Defined (Advanced) | Documented policy, standard, and process exist and are followed across the relevant scope. Roles and SLAs are assigned. Basic activity metrics are tracked. |
| 3 | Managed and quantified (Expert) | The capability is measured against targets, reported on a cadence, and tied to risk appetite. Leading and lagging KPIs trend in the right direction; gaps trigger action. |
| 4 | World-class and optimizing (World-Class) | The capability is benchmarked externally, continuously improved, integrated with business decisions, and resilient to staff turnover. Metrics drive investment and Board-level trade-offs. |

When in doubt between two levels, score the lower one unless you can produce the evidence listed in Section 5.6. Maturity is what you can demonstrate, not what you intend.

#### 5.2 Default domain weights (tune to your context)

Weight domains to your risk profile, then keep the weights stable for at least a year so trend lines stay comparable. Defaults below are a balanced starting point; a heavily regulated firm may raise Domain D, while a fast-scaling product company may raise Domain B.

| Domain | Competencies | Default weight |
|--------|--------------|----------------|
| A. Business and Leadership | C-01 to C-04 | 30% |
| B. Architecture and Technical | C-05 to C-09 | 25% |
| C. Operations and Resilience | C-10 to C-12 | 25% |
| D. Governance, Risk and Regulatory | C-13 to C-14 | 20% |

#### 5.3 Computing the weighted overall score

1. Average the competency scores within each domain to get a domain score (0 to 4).
2. Multiply each domain score by its weight.
3. Sum the four weighted domain scores for the overall index (0 to 4).

Worked example: domain averages A 2.5, B 2.0, C 3.0, D 2.5. Overall = (2.5 x 0.30) + (2.0 x 0.25) + (3.0 x 0.25) + (2.5 x 0.20) = 2.50. As a percentage of world-class, divide by 4: 63%. Report both so the Board sees absolute maturity and headroom.

#### 5.4 Heatmap template

Populate Current and Target on the 0 to 4 scale. Gap = Target minus Current. Priority is a function of gap size and business criticality (set High where a large gap meets a high-impact risk).

| ID | Competency | Current (0-4) | Target (0-4) | Gap | Priority |
|----|------------|---------------|--------------|-----|----------|
| [C-01](#c-01-enterprise-security-strategy-and-roadmapping) | Enterprise Security Strategy and Roadmapping | | | | |
| [C-02](#c-02-business-and-financial-acumen) | Business and Financial Acumen | | | | |
| [C-03](#c-03-stakeholder-influence-and-board-communication) | Stakeholder Influence and Board Communication | | | | |
| [C-04](#c-04-culture-talent-and-operating-model) | Culture, Talent and Operating Model | | | | |
| [C-05](#c-05-security-architecture-and-zero-trust) | Security Architecture and Zero Trust | | | | |
| [C-06](#c-06-cloud-and-platform-security) | Cloud and Platform Security | | | | |
| [C-07](#c-07-product-application-security-and-secure-sdlc) | Product, Application Security and Secure SDLC | | | | |
| [C-08](#c-08-data-security-and-privacy-engineering) | Data Security and Privacy Engineering | | | | |
| [C-09](#c-09-emerging-technology-and-ai-security) | Emerging Technology and AI Security | | | | |
| [C-10](#c-10-threat-management-and-detection-engineering) | Threat Management and Detection Engineering | | | | |
| [C-11](#c-11-incident-response-crisis-and-cyber-resilience) | Incident Response, Crisis and Cyber Resilience | | | | |
| [C-12](#c-12-third-party-and-supply-chain-security) | Third-Party and Supply Chain Security | | | | |
| [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) | Governance, Risk, Compliance and Regulatory Fluency | | | | |
| [C-14](#c-14-metrics-kris-and-performance-management) | Metrics, KRIs and Performance Management | | | | |

#### 5.5 Gap-to-goal plan template

For each competency where the gap is 1 or more (start with High priority), complete one row. Keep actions specific and time-boxed, and name a single accountable owner.

| Competency | Current | Target | Key actions | Owner | KPI to watch | Review date |
|------------|---------|--------|-------------|-------|--------------|-------------|
| C-0X | | | | | M-XX | |

#### 5.6 Artifacts to review (self-assessment evidence checklist)

Pull these before scoring; a level 3 or 4 claim should be backed by current, dated artifacts.

- Strategy and policy: security strategy and multi-year roadmap, policy set, standards, exception register.
- Operations: runbooks and playbooks, on-call and escalation procedures, detection-engineering backlog.
- Governance: Board and risk-committee decks, charter, risk appetite/tolerance statement, risk register.
- Metrics: KRI/KPI dashboards, scorecards, and the trend history behind [M-24](#7-kpiokr-and-formulas-library) and [M-25](#7-kpiokr-and-formulas-library).
- Assurance: internal audit and external audit reports, regulator letters and correspondence, attestations (for example ISO 27001 or SOC 2) [[10]](#14-references).
- Resilience: incident response after-action reports, tabletop exercise records and action-closure logs, BCM/DR and recovery-test results.
- Architecture and data: current-state architecture diagrams, identity and segmentation design, data classification inventory, AI/model inventory.
- Third party: critical-vendor register, assessment evidence, and SBOM coverage records.

Load-bearing citations: NIST CSF 2.0 (2024) [[1]](#14-references); CISA Zero Trust Maturity Model v2.0 (2023) [[23]](#14-references); ISO/IEC 27001:2022 [[10]](#14-references).

### 6) Interview / Reflection Question Bank

Use these prompts for self-reflection, for coaching a successor, or for hiring a CISO. Each set mixes behavioral ("tell me about a time"), situational ("what would you do if"), and case prompts. Answer with specifics, evidence, and metrics; vague or purely technical answers are the warning sign. Reference KPI IDs are noted where a strong answer should cite a number.

#### C-01 Enterprise Security Strategy and Roadmapping

1. Walk me through how your current security strategy maps to the enterprise business strategy and stated risk appetite.
2. How did you sequence the roadmap into fundable phases, and what did you deliberately defer?
3. Tell me about a time the business strategy shifted (a merger, a new market) and you re-cut the roadmap.
4. Case: the Board cuts your proposed budget by 20%. Which roadmap items survive and why?
5. How do you measure whether the strategy is working, beyond spend?

**Great answer includes:** an explicit line from business objectives and risk appetite to a phased, costed roadmap, with control-coverage and maturity targets ([M-07](#7-kpiokr-and-formulas-library), [M-24](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** a tool-driven or compliance-checklist roadmap with no business linkage or sequencing logic.
**Evidence to request:** current strategy document, multi-year roadmap, prioritization model, Board approval record.

#### C-02 Business and Financial Acumen

1. How do you frame a security investment to a CFO who treats it as pure cost?
2. Tell me about a time you justified or defended spend using risk reduction, not fear.
3. How do you benchmark your security spend, and what ratio do you target?
4. Case: present the business case for a $2M control investment. What is the expected loss reduction?
5. How do you decide between buying insurance, accepting risk, and funding a control?

**Great answer includes:** spend efficiency and unit-economics thinking ([M-27](#7-kpiokr-and-formulas-library)) and quantified loss exposure such as Annualized Loss Expectancy (ALE) or Factor Analysis of Information Risk (FAIR) ([M-28](#7-kpiokr-and-formulas-library)) used to rank investments.
**Red-flag answers:** budget framed only as headcount and tools, or risk described only qualitatively.
**Evidence to request:** budget and variance reports, business cases, FAIR or ALE analyses, spend benchmark.

#### C-03 Stakeholder Influence and Board Communication

1. How do you structure a 20-minute Board update so directors can make a decision?
2. Tell me about a time you changed an executive's or director's mind on a risk.
3. How do you communicate a live incident to the Board without causing panic or false comfort?
4. Case: a director asks "are we secure?" How do you answer honestly and usefully?
5. How do you tailor the same risk message for the CFO, the General Counsel, and an auditor?

**Great answer includes:** a risk narrative tied to appetite/tolerance with Key Risk Indicators (KRIs) in or out of bounds ([M-25](#7-kpiokr-and-formulas-library)), and decisions requested, not just status.
**Red-flag answers:** dense technical slides, red/green theater, or "we are fully secure."
**Evidence to request:** Board and risk-committee decks, talking points, examples of decisions influenced. Reference [[26]](#14-references)[[27]](#14-references).

#### C-04 Culture, Talent and Operating Model

1. How is your security function structured (centralized, federated, product-aligned) and why?
2. Tell me about a key hire you lost or a vacancy that hurt, and how you responded.
3. How do you build security culture beyond mandatory training?
4. Case: a critical detection-engineering role has been open for five months. What do you do?
5. What is your succession plan for your top two leaders?

**Great answer includes:** a deliberate operating model, succession depth, and culture measured by behavior change ([M-10](#7-kpiokr-and-formulas-library), [M-11](#7-kpiokr-and-formulas-library)) and staffing health ([M-29](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** training-completion as the only culture metric, or no succession bench.
**Evidence to request:** org chart, operating-model rationale, vacancy and time-to-hire data, succession plan, engagement results. Reference [[31]](#14-references).

#### C-05 Security Architecture and Zero Trust

1. Describe your zero-trust trajectory across identity, network, data, and endpoint.
2. Tell me about an architecture decision you reversed and what you learned.
3. How do you handle legacy systems that cannot meet your target architecture?
4. Case: a business unit wants a flat network for speed. How do you respond?
5. How do you measure architectural risk reduction over time?

**Great answer includes:** identity-centric, segmented design on a staged zero-trust path, evidenced by multi-factor authentication (MFA) and phishing-resistant coverage ([M-08](#7-kpiokr-and-formulas-library)), privileged-access reviews ([M-09](#7-kpiokr-and-formulas-library)), and control coverage ([M-07](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** zero trust described as a single product purchase.
**Evidence to request:** target and current architecture diagrams, segmentation map, identity design, exception register. Reference [[23]](#14-references)[[1]](#14-references).

#### C-06 Cloud and Platform Security

1. How do you operationalize shared responsibility across IaaS, PaaS, and SaaS?
2. Tell me about a cloud misconfiguration incident and what changed afterward.
3. How do you secure infrastructure-as-code and Kubernetes at scale?
4. Case: developers want to bypass the IaC security gate to ship faster. Your move?
5. How do you keep secrets out of code and pipelines?

**Great answer includes:** guardrails over gates, with Cloud Security Posture Management (CSPM) misconfiguration rate ([M-15](#7-kpiokr-and-formulas-library)), Infrastructure-as-Code (IaC) policy pass rate ([M-16](#7-kpiokr-and-formulas-library)), and patch coverage ([M-06](#7-kpiokr-and-formulas-library)) trended.
**Red-flag answers:** cloud treated as the provider's problem, or manual point-in-time reviews only.
**Evidence to request:** CSPM and Cloud-Native Application Protection Platform (CNAPP) dashboards, IaC policy-as-code config, secrets-management approach, shared-responsibility matrix.

#### C-07 Product, Application Security and Secure SDLC

1. How is security embedded in the SDLC rather than bolted on at the end?
2. Tell me about a time you reduced developer friction while improving security outcomes.
3. How do you prioritize SAST/DAST/SCA findings so teams act on them?
4. Case: a flagship release is days away and a critical app vuln appears. What do you do?
5. How do you scale threat modeling without becoming a bottleneck?

**Great answer includes:** shift-left with guardrails and enablement, evidenced by vulnerability service-level-agreement (SLA) compliance ([M-04](#7-kpiokr-and-formulas-library)), remediation time ([M-05](#7-kpiokr-and-formulas-library)), Software Bill of Materials (SBOM) coverage ([M-14](#7-kpiokr-and-formulas-library)), and IaC pass rate ([M-16](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** security as a release-gate veto with no developer partnership.
**Evidence to request:** secure software development lifecycle (SDLC) standard, application-security tooling coverage, threat-model samples, remediation SLA data. Reference [[7]](#14-references).

#### C-08 Data Security and Privacy Engineering

1. How do you know where your sensitive data is and who can access it?
2. Tell me about a data-loss event or near miss and the control changes that followed.
3. How do you approach encryption and key management across environments?
4. Case: marketing wants to load customer PII into a new SaaS analytics tool. Your process?
5. How do privacy-enhancing technologies fit your data strategy?

**Great answer includes:** classification coverage ([M-20](#7-kpiokr-and-formulas-library)), data-loss-prevention (DLP) and egress monitoring ([M-21](#7-kpiokr-and-formulas-library)), and access controls ([M-08](#7-kpiokr-and-formulas-library)), with privacy-by-design and a cross-reference to legal obligations.
**Red-flag answers:** encryption claimed everywhere with no classification or key-management detail.
**Evidence to request:** data classification inventory, DLP reports, key-management policy, data-flow diagrams.

#### C-09 Emerging Technology and AI Security

1. How do you maintain an inventory of AI and models in use, including shadow AI?
2. Tell me about an AI use case you assessed and how you decided to allow or block it.
3. How do you red-team or assure an LLM-enabled application?
4. Case: a business unit deploys a customer-facing chatbot without telling you. What now?
5. How does your AI governance connect to enterprise risk and policy?

**Great answer includes:** AI inventory coverage ([M-22](#7-kpiokr-and-formulas-library)) and risk/impact assessment completion ([M-23](#7-kpiokr-and-formulas-library)), plus model and data-pipeline risk controls and vulnerability SLA discipline ([M-04](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** AI treated as ungoverned innovation or banned outright with no path to yes.
**Evidence to request:** AI and model inventory, AI policy, assessment records, red-team results. Reference [[8]](#14-references)[[12]](#14-references)[[18]](#14-references).

#### C-10 Threat Management and Detection Engineering

1. How do you decide which threats and ATT&CK techniques to prioritize for detection?
2. Tell me about a detection gap you found through hunting or purple teaming.
3. How do you measure detection quality, not just alert volume?
4. Case: threat intelligence flags a campaign targeting your sector. First 48 hours?
5. How do you tune out false positives without missing real activity?

**Great answer includes:** intelligence-led detections mapped to MITRE ATT&CK (Adversarial Tactics, Techniques and Common Knowledge), measured by coverage ([M-17](#7-kpiokr-and-formulas-library)) and detection speed ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library)), with phishing-click trends informing controls ([M-10](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** reliance on default vendor rules and alert counts as a success metric.
**Evidence to request:** detection coverage map, hunt and purple-team reports, Mean Time to Detect (MTTD) trend, intel feeds in use. Reference [[25]](#14-references)[[30]](#14-references).

#### C-11 Incident Response, Crisis and Cyber Resilience

1. Walk me through your IR lifecycle and how it maps to a recognized framework.
2. Tell me about your most significant incident: what went well and what failed.
3. How do you run crisis management and decide on Board and regulator notification?
4. Case: ransomware encrypts a core system on a Friday night. First three decisions?
5. How do you prove you can actually recover, not just plan to?

**Great answer includes:** tested incident response (IR) with strong detection-to-containment-to-recovery times ([M-01](#7-kpiokr-and-formulas-library), [M-02](#7-kpiokr-and-formulas-library), [M-03](#7-kpiokr-and-formulas-library)), exercise cadence with action closure ([M-18](#7-kpiokr-and-formulas-library)), and recovery tests meeting Recovery Time and Recovery Point Objectives (RTO/RPO) ([M-19](#7-kpiokr-and-formulas-library)).
**Red-flag answers:** a plan that has never been exercised, or recovery assumed but never tested.
**Evidence to request:** IR plan, after-action reports, tabletop records, recovery-test results, cyber-insurance readiness. Reference [[4]](#14-references)[[20]](#14-references).

#### C-12 Third-Party and Supply Chain Security

1. How do you identify and tier your critical and concentration-risk suppliers?
2. Tell me about a third-party incident and how it changed your program.
3. How do you assess and monitor vendors beyond a one-time questionnaire?
4. Case: a critical SaaS provider discloses a breach. What is your response sequence?
5. How do you use SBOM and software provenance in vendor decisions?

**Great answer includes:** risk-tiered coverage ([M-12](#7-kpiokr-and-formulas-library)), finding-closure discipline ([M-13](#7-kpiokr-and-formulas-library)), and SBOM coverage for critical apps ([M-14](#7-kpiokr-and-formulas-library)), with concentration risk explicitly managed.
**Red-flag answers:** a questionnaire-only program with no continuous monitoring or criticality tiering.
**Evidence to request:** critical-vendor register, assessment evidence, finding-closure data, SBOM records, concentration analysis. Reference [[30]](#14-references)[[17]](#14-references).

#### C-13 Governance, Risk, Compliance and Regulatory Fluency

1. How do you set and operationalize risk appetite and tolerance?
2. Tell me about a time you quantified a risk to drive a decision.
3. How do you stay current and compliant across the regimes that apply to you (for example NIS2, DORA, GDPR, SEC, HIPAA, PCI)?
4. Case: a new regulation takes effect in nine months. How do you build readiness?
5. How do you run assurance and close audit and regulator findings?

**Great answer includes:** risk appetite tied to KRIs in bounds ([M-25](#7-kpiokr-and-formulas-library)), FAIR-style quantification ([M-28](#7-kpiokr-and-formulas-library)), control coverage ([M-07](#7-kpiokr-and-formulas-library)), and findings under control ([M-26](#7-kpiokr-and-formulas-library)), with accurate, current regulatory fluency.
**Red-flag answers:** compliance equated with security, or overdue findings normalized.
**Evidence to request:** risk appetite statement, risk register, audit and regulator letters, remediation tracker, compliance mapping. Reference [[16]](#14-references)[[17]](#14-references)[[19]](#14-references)[[20]](#14-references)[[22]](#14-references)[[2]](#14-references)[[15]](#14-references).

#### C-14 Metrics, KRIs and Performance Management

1. How do you choose outcome metrics over activity metrics?
2. Tell me about a metric you retired because it drove the wrong behavior.
3. How do you connect security KPIs to business outcomes and protection levels?
4. Case: the Board asks for a single number to track security health. What do you give them and how do you defend it?
5. What is your performance-management cadence, and how does it change decisions?

**Great answer includes:** outcome-driven metrics and protection-level thinking, anchored by maturity ([M-24](#7-kpiokr-and-formulas-library)), KRIs within appetite ([M-25](#7-kpiokr-and-formulas-library)), and findings management ([M-26](#7-kpiokr-and-formulas-library)), reviewed on a disciplined cadence.
**Red-flag answers:** vanity dashboards full of activity counts with no link to risk or decisions.
**Evidence to request:** key-performance-indicator (KPI) and KRI catalog, scorecards, trend history, cadence calendar, examples of metric-driven decisions. Reference [[36]](#14-references)[[1]](#14-references).

### 7) KPI/OKR and Formulas Library

This section is the single source of truth for the 29 metrics (M-01 through M-29). Every other section (notably Section 3 competency KPIs, Section 5 rubric, and Section 11 board metrics pack) references these metrics by ID and name only and must not redefine them. Each entry below carries nine attributes: ID, name, definition, formula, unit, data source, leading/lagging tag, and a typical range or target with a citation where one is defensible.

A note on benchmarks before the catalog: most of these are operational program targets that an organization sets against its own risk appetite, not externally published constants. Where a credible external benchmark exists, it is cited. Where it does not, the entry reads `[UNVERIFIED - confirm before use]`, which means a CISO should set the target locally and confirm any number before publishing it to a board. Inventing a plausible range would be worse than admitting the gap.

#### 7.1 Metric catalog (M-01 to M-29)

Each block follows the same order: Definition | Formula | Unit | Data source | Lead/Lag | Typical range or target.

**[M-01](#7-kpiokr-and-formulas-library) Mean Time to Detect (MTTD)**
- Definition: Average elapsed time from initial compromise or first malicious activity to the moment detection occurs.
- Formula: MTTD = (sum of (detection timestamp minus compromise/initial-activity timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: SIEM/XDR alerting, incident-management/ticketing system, post-incident timeline reconstruction.
- Tag: Lagging.
- Typical range/target: The IBM Cost of a Data Breach Report 2025 reports a global mean breach lifecycle (identify plus contain) of 241 days, the identify portion being the larger share [[32]](#14-references). Mature programs target detection in hours to a few days for high-priority telemetry; set MTTD targets per detection surface. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**[M-02](#7-kpiokr-and-formulas-library) Mean Time to Contain (MTTC)**
- Definition: Average elapsed time from detection to containment (threat actor activity stopped and lateral movement halted).
- Formula: MTTC = (sum of (containment timestamp minus detection timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: Incident-management system, SOAR/response runbooks, IR case records.
- Tag: Lagging.
- Typical range/target: Within the 241-day breach lifecycle reported for 2025, the contain portion is the smaller share and is the component most improved by automation [[32]](#14-references). Mature programs target containment for critical incidents in hours. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**[M-03](#7-kpiokr-and-formulas-library) Mean Time to Recover (MTTRec)**
- Definition: Average elapsed time from containment to restoration of normal operations for affected services.
- Formula: MTTRec = (sum of (normal-operations-restored timestamp minus containment timestamp) across incidents) / (number of incidents in period).
- Unit: hours.
- Data source: Incident-management system, change/restore records, service-management (ITSM) tooling.
- Tag: Lagging.
- Typical range/target: Bound to declared recovery-time objectives (RTOs) per service tier; see [M-19](#7-kpiokr-and-formulas-library) for RTO/RPO test success. Org-specific operational target: `[UNVERIFIED - confirm before use]`.

**[M-04](#7-kpiokr-and-formulas-library) Critical/High Vulnerability SLA Compliance**
- Definition: Share of critical and high-severity vulnerabilities remediated within the policy service-level agreement (SLA) window.
- Formula: Compliance % = (critical/high vulns remediated within SLA / total critical/high vulns due in period) x 100.
- Unit: %.
- Data source: Vulnerability-management platform, asset inventory, remediation/patch tickets.
- Tag: Leading.
- Typical range/target: Programs target high on-SLA closure; policy SLA windows for critical/high are short (shortest for critical) but are set per organization. Specific target and SLA window: `[UNVERIFIED - confirm before use]`.

**[M-05](#7-kpiokr-and-formulas-library) Mean Time to Remediate Critical Vulns (MTTR-vuln)**
- Definition: Average elapsed days to remediate a critical vulnerability from detection/disclosure to verified fix.
- Formula: MTTR-vuln = (sum of (remediation-verified date minus detection date) for critical vulns) / (number of critical vulns remediated in period).
- Unit: days.
- Data source: Vulnerability-management platform, remediation tickets, configuration/patch records.
- Tag: Lagging.
- Typical range/target: Driven by the policy SLA window (see [M-04](#7-kpiokr-and-formulas-library)). The Verizon 2025 DBIR underscores urgency: exploitation of known vulnerabilities remains a major initial-access vector [[30]](#14-references). Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-06](#7-kpiokr-and-formulas-library) Patch/Update Coverage within SLA**
- Definition: Share of in-scope assets patched within the SLA window for the relevant update.
- Formula: Coverage % = (in-scope assets patched within SLA / total in-scope assets due for the update) x 100.
- Unit: %.
- Data source: Patch-management/endpoint-management tooling, asset inventory.
- Tag: Leading.
- Typical range/target: Mature programs target high coverage within the SLA window. Specific target: `[UNVERIFIED - confirm before use]`.

**[M-07](#7-kpiokr-and-formulas-library) Control Coverage vs Target Framework**
- Definition: Proportion of target framework controls implemented (e.g., NIST CSF 2.0 or CIS Controls v8.1).
- Formula: Coverage % = (number of target controls implemented / total target controls in scope) x 100.
- Unit: %.
- Data source: GRC platform, control self-assessments, framework mapping (e.g., to [[1]](#14-references) CSF 2.0 or [[14]](#14-references) CIS v8.1).
- Tag: Leading.
- Typical range/target: Target is set by the program against the chosen framework baseline (e.g., CSF 2.0 [[1]](#14-references), CIS v8.1 [[14]](#14-references)); a maturing program sets a phased coverage roadmap. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-08](#7-kpiokr-and-formulas-library) MFA / Phishing-Resistant Auth Coverage**
- Definition: Share of accounts (especially privileged) protected by multi-factor authentication (MFA) or phishing-resistant authentication.
- Formula: Coverage % = (accounts on MFA/phishing-resistant auth / total in-scope accounts) x 100 (report privileged subset separately).
- Unit: %.
- Data source: Identity provider (IdP), privileged access management (PAM), directory services.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports stolen credentials as a leading initial-access vector (around 22% of breaches), which makes near-total privileged coverage the goal [[30]](#14-references); target 100% for privileged accounts. Workforce-wide target: `[UNVERIFIED - confirm before use]`.

**[M-09](#7-kpiokr-and-formulas-library) Privileged Access Review Completion**
- Definition: Share of privileged accounts reviewed/recertified on the defined cycle.
- Formula: Completion % = (privileged accounts reviewed/recertified on cycle / total privileged accounts due for review) x 100.
- Unit: %.
- Data source: PAM, identity governance and administration (IGA), access-review records.
- Tag: Leading.
- Typical range/target: Programs target 100% on-cycle completion. Org-specific cycle and target: `[UNVERIFIED - confirm before use]`.

**[M-10](#7-kpiokr-and-formulas-library) Phishing Simulation Failure (Click) Rate**
- Definition: Share of users who click or submit credentials in phishing simulations.
- Formula: Click rate % = (users who clicked or submitted in simulation / users who received the simulation) x 100.
- Unit: %.
- Data source: Security awareness/phishing-simulation platform.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports a median phishing-simulation click-through rate of approximately 1.5%, described as having plateaued, while trained users report at roughly 21% [[30]](#14-references). Lower is better; track report rate alongside click rate.

**[M-11](#7-kpiokr-and-formulas-library) Security Training Completion**
- Definition: Share of the workforce completing required security training on time.
- Formula: Completion % = (workforce completing required training on time / total workforce required to complete) x 100.
- Unit: %.
- Data source: Learning management system (LMS), HR roster for denominator.
- Tag: Leading.
- Typical range/target: Programs target high completion by the due date. Specific target: `[UNVERIFIED - confirm before use]`.

**[M-12](#7-kpiokr-and-formulas-library) Critical Third-Party Assessment Coverage**
- Definition: Share of critical vendors with a current risk assessment on file.
- Formula: Coverage % = (critical vendors with current assessment / total critical vendors) x 100.
- Unit: %.
- Data source: Third-party risk management (TPRM) platform, vendor/contract inventory.
- Tag: Leading.
- Typical range/target: The Verizon 2025 DBIR reports third-party involvement in roughly 30% of breaches (about double the prior year), which makes near-total coverage of critical vendors the goal [[30]](#14-references); target 100% of critical vendors. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-13](#7-kpiokr-and-formulas-library) Third-Party Finding Closure**
- Definition: Closure rate (or mean time to close) for findings raised against third parties.
- Formula: Closure rate % = (third-party findings closed within target / total third-party findings due in period) x 100. (Alternatively, mean time to close = sum of close durations / number of findings closed.)
- Unit: % or days.
- Data source: TPRM platform, vendor remediation tracking, contract/SLA records.
- Tag: Lagging.
- Typical range/target: Set against vendor remediation SLAs. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-14](#7-kpiokr-and-formulas-library) SBOM Coverage for Critical Apps**
- Definition: Share of critical applications with a current, ingested software bill of materials (SBOM).
- Formula: Coverage % = (critical apps with current ingested SBOM / total critical apps) x 100.
- Unit: %.
- Data source: SBOM/SCA tooling, application inventory, CI/CD pipeline.
- Tag: Leading.
- Typical range/target: Programs target full coverage of critical apps over a phased rollout. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-15](#7-kpiokr-and-formulas-library) Cloud Critical Misconfiguration Rate (CSPM)**
- Definition: Critical cloud misconfigurations normalized per 100 cloud resources.
- Formula: Rate = (critical misconfigurations detected / total cloud resources in scope) x 100.
- Unit: count per 100 resources.
- Data source: Cloud security posture management (CSPM) / cloud-native application protection platform (CNAPP).
- Tag: Leading.
- Typical range/target: Lower is better; trend toward zero critical misconfigurations. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-16](#7-kpiokr-and-formulas-library) IaC Policy-as-Code Pass Rate**
- Definition: Share of infrastructure-as-code (IaC) builds passing security policy gates.
- Formula: Pass rate % = (IaC builds passing policy gates / total IaC builds evaluated) x 100.
- Unit: %.
- Data source: CI/CD pipeline, policy-as-code engine (e.g., OPA), IaC scanning tools.
- Tag: Leading.
- Typical range/target: Mature pipelines target high pass rates with failing builds blocked at the gate. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-17](#7-kpiokr-and-formulas-library) Detection Coverage vs MITRE ATT&CK**
- Definition: Share of prioritized MITRE ATT&CK techniques with validated detections.
- Formula: Coverage % = (prioritized ATT&CK techniques with validated detection / total prioritized ATT&CK techniques) x 100.
- Unit: %.
- Data source: Detection-engineering backlog, SIEM/XDR rule inventory, purple-team/validation results.
- Tag: Leading.
- Typical range/target: Coverage is measured against a prioritized technique set, not the full matrix; set a phased target. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-18](#7-kpiokr-and-formulas-library) Exercise Cadence and Action Closure**
- Definition: Frequency of tabletop/exercises and the share of resulting action items closed.
- Formula: Action closure % = (exercise action items closed within target / total exercise action items raised) x 100; cadence = number of exercises per period.
- Unit: count and %.
- Data source: Exercise/tabletop records, IR program tracker, action-item register.
- Tag: Leading.
- Typical range/target: Programs run exercises on a recurring cadence for key scenarios and target high action-item closure. Specific cadence and target: `[UNVERIFIED - confirm before use]`.

**[M-19](#7-kpiokr-and-formulas-library) Recovery Test Success (RTO/RPO met)**
- Definition: Share of recovery tests that meet recovery-time and recovery-point objectives (RTO/RPO).
- Formula: Success % = (recovery tests meeting RTO and RPO / total recovery tests run) x 100.
- Unit: %.
- Data source: BCM/DR test records, backup/restore logs, service-tier RTO/RPO definitions.
- Tag: Leading.
- Typical range/target: Programs target high success against declared RTO/RPO. Org-specific RTO/RPO and target: `[UNVERIFIED - confirm before use]`.

**[M-20](#7-kpiokr-and-formulas-library) Data Classification Coverage**
- Definition: Share of in-scope data assets classified per policy.
- Formula: Coverage % = (in-scope data assets classified / total in-scope data assets) x 100.
- Unit: %.
- Data source: Data discovery/classification tooling, data catalog, asset inventory.
- Tag: Leading.
- Typical range/target: Programs target high coverage over a phased rollout. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-21](#7-kpiokr-and-formulas-library) DLP / Sensitive-Data Egress Events**
- Definition: Count of confirmed sensitive-data egress / data loss prevention (DLP) events.
- Formula: Count = number of confirmed (true-positive) sensitive-data egress/DLP events in period.
- Unit: count per period.
- Data source: DLP platform, CASB, email/endpoint/network egress monitoring.
- Tag: Lagging.
- Typical range/target: Lower is better; track confirmed events and trend. Org-specific threshold: `[UNVERIFIED - confirm before use]`.

**[M-22](#7-kpiokr-and-formulas-library) Sanctioned AI/Model Inventory Coverage**
- Definition: Share of deployed AI systems/models recorded in the governed inventory.
- Formula: Coverage % = (deployed AI/models in governed inventory / total deployed AI/models) x 100.
- Unit: %.
- Data source: AI/model inventory, governance register, discovery scans (shadow-AI detection).
- Tag: Leading.
- Typical range/target: Target full inventory coverage of deployed AI; align governance to [[8]](#14-references) NIST AI RMF and [[12]](#14-references) ISO/IEC 42001. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-23](#7-kpiokr-and-formulas-library) AI Risk/Impact Assessment Completion**
- Definition: Share of deployed AI use-cases with a completed risk/impact assessment.
- Formula: Completion % = (deployed AI use-cases with completed assessment / total deployed AI use-cases) x 100.
- Unit: %.
- Data source: AI governance register, risk-assessment records, model inventory.
- Tag: Leading.
- Typical range/target: Target completion for all deployed AI use-cases, especially high-risk per [[18]](#14-references) EU AI Act and [[8]](#14-references) NIST AI RMF. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-24](#7-kpiokr-and-formulas-library) Security Program Maturity Score**
- Definition: Composite maturity index (e.g., normalized CSF tier or equivalent).
- Formula: Index = weighted average of domain/function maturity scores, normalized to a 0-4 scale.
- Unit: index 0-4.
- Data source: Maturity assessment (self or third-party), GRC platform, framework mapping (e.g., [[1]](#14-references) CSF 2.0).
- Tag: Lagging.
- Typical range/target: Set a target tier on the roadmap; report trajectory rather than a single point. Org-specific target tier: `[UNVERIFIED - confirm before use]`.

**[M-25](#7-kpiokr-and-formulas-library) KRIs Within Risk Appetite/Tolerance**
- Definition: Share of key risk indicators (KRIs) operating within stated appetite/tolerance.
- Formula: % within appetite = (KRIs within appetite/tolerance / total KRIs tracked) x 100.
- Unit: %.
- Data source: GRC platform, risk register, KRI dashboard.
- Tag: Lagging.
- Typical range/target: Target the large majority of KRIs within appetite, with breaches escalated; align to [[15]](#14-references) FAIR-informed appetite statements. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-26](#7-kpiokr-and-formulas-library) Audit/Regulatory Findings and Overdue Remediation**
- Definition: Count of open audit/regulatory findings and the share past their remediation due date.
- Formula: Overdue % = (open findings past due date / total open findings) x 100; report open-finding count alongside.
- Unit: count and %.
- Data source: GRC/audit-management platform, remediation tracker, regulator correspondence.
- Tag: Lagging.
- Typical range/target: Target zero overdue findings; trend open-finding count down. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-27](#7-kpiokr-and-formulas-library) Security Spend Efficiency**
- Definition: Security spend as a share of IT budget; and cost per unit of risk reduced.
- Formula: Spend ratio % = (security spend / total IT budget) x 100; efficiency ratio = security spend / quantified risk reduced (link to [M-28](#7-kpiokr-and-formulas-library)).
- Unit: % and ratio.
- Data source: Finance/budget systems, security cost center, risk-quantification model.
- Tag: Lagging.
- Typical range/target: Benchmarks vary widely by sector and size; do not publish a single ratio without a sector-matched source. Org-specific benchmark: `[UNVERIFIED - confirm before use]`.

**[M-28](#7-kpiokr-and-formulas-library) Quantified Loss Exposure (ALE/FAIR)**
- Definition: Annualized loss expectancy (ALE) / quantified risk exposure using a FAIR-style method.
- Formula: ALE = Loss Event Frequency (LEF) x Loss Magnitude (LM); equivalently ALE = Single Loss Expectancy (SLE) x Annualized Rate of Occurrence (ARO), where SLE = asset value x exposure factor [[15]](#14-references).
- Unit: currency.
- Data source: FAIR risk-quantification model/tooling, loss-event data, control and threat inputs, finance for asset/impact valuation.
- Tag: Lagging.
- Typical range/target: Output is organization- and scenario-specific; there is no universal range. Report exposure by scenario and track reduction. Org-specific target: `[UNVERIFIED - confirm before use]`.

**[M-29](#7-kpiokr-and-formulas-library) Security Role Vacancy / Time-to-Hire**
- Definition: Vacancy rate for security roles and mean time to fill.
- Formula: Vacancy rate % = (open security roles / total budgeted security roles) x 100; time-to-hire = mean (offer-accept date minus requisition-open date).
- Unit: % and days.
- Data source: HRIS/applicant tracking system (ATS), security org headcount plan.
- Tag: Lagging.
- Typical range/target: The ISC2 2025 Workforce Study reports roughly 59% of organizations citing critical or significant skills needs, which pressures both vacancy and time-to-fill [[31]](#14-references). Org-specific target: `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the catalog (access date 2026-05-29 for all): [[32]](#14-references) IBM Cost of a Data Breach Report 2025 (breach lifecycle), 2025; [[30]](#14-references) Verizon DBIR, 2025 (phishing click rate, third-party involvement, stolen credentials); [[31]](#14-references) ISC2 Workforce Study, 2025 (skills needs); [[15]](#14-references) FAIR/Open FAIR (ALE method); [[1]](#14-references) NIST CSF 2.0 and [[14]](#14-references) CIS Controls v8.1 (control coverage baselines).

#### 7.2 Worked example calculations

Each example states its assumptions, shows the arithmetic with units, and ties back to a metric ID. Numbers are illustrative inputs chosen to demonstrate the formula, not benchmarks.

**Example 1: MTTD ([M-01](#7-kpiokr-and-formulas-library))**
- Assumptions: In the quarter there were 4 incidents. Reconstructed timelines (compromise to detection): Incident A 12 hours, Incident B 30 hours, Incident C 6 hours, Incident D 96 hours.
- Calculation: MTTD = (12 + 30 + 6 + 96) hours / 4 incidents = 144 / 4 = 36 hours.
- Result: MTTD = 36 hours for the quarter. Interpretation: detection averages 1.5 days; the 96-hour outlier (Incident D) should be reviewed for a detection-coverage gap (see [M-17](#7-kpiokr-and-formulas-library)). Context: IBM 2025 reports a 241-day mean breach lifecycle, so a 36-hour MTTD on monitored surfaces is strong, but only for telemetry actually in scope [[32]](#14-references).

**Example 2: MTTR-style, Mean Time to Contain ([M-02](#7-kpiokr-and-formulas-library))**
- Assumptions: Same 4 incidents. Detection-to-containment durations: A 4 hours, B 10 hours, C 2 hours, D 20 hours.
- Calculation: MTTC = (4 + 10 + 2 + 20) hours / 4 incidents = 36 / 4 = 9 hours.
- Result: MTTC = 9 hours. Interpretation: once detected, containment is fast; the gap is detection (MTTD 36 hours) not response. Within the 2025 breach lifecycle, containment is the component most reduced by automation, consistent with this profile [[32]](#14-references).

**Example 3: Critical/High Vulnerability SLA Compliance % ([M-04](#7-kpiokr-and-formulas-library))**
- Assumptions: SLA window for critical/high is the organization's policy (assumed for this example only). In the period, 250 critical/high vulnerabilities were due. Of those, 230 were remediated within the SLA window and 20 were not.
- Calculation: Compliance % = (230 / 250) x 100 = 92%.
- Result: SLA compliance = 92%. Interpretation: compare this computed value against the program's own target (set locally, not an externally fixed constant); the 20 late items should be triaged by exploitability, given that known-vulnerability exploitation remains a major initial-access vector [[30]](#14-references). The program target to compare against: `[UNVERIFIED - confirm before use]`.

**Example 4: Third-Party Finding Closure rate ([M-13](#7-kpiokr-and-formulas-library))**
- Assumptions: In the period, 60 third-party findings were due for closure per vendor remediation SLAs. Of those, 48 were closed within target and 12 remained open past target.
- Calculation: Closure rate % = (48 / 60) x 100 = 80%.
- Result: Closure rate = 80%. Interpretation: with third-party involvement in roughly 30% of breaches per the 2025 DBIR, an 80% closure rate leaves material residual exposure; the 12 overdue findings need vendor escalation [[30]](#14-references). Closure-rate target is set against vendor SLAs `[UNVERIFIED - confirm before use]`.

**Example 5: Control Coverage vs Target Framework % ([M-07](#7-kpiokr-and-formulas-library))**
- Assumptions: Target framework is NIST CSF 2.0 [[1]](#14-references) mapped to an internal control set of 110 target controls in scope. Of those, 88 are fully implemented, 22 are partial or not yet implemented (partials counted as not implemented for this binary calculation).
- Calculation: Coverage % = (88 / 110) x 100 = 80%.
- Result: Control coverage = 80% against the CSF 2.0 baseline. Interpretation: report the 22 gaps by CSF function (Govern, Identify, Protect, Detect, Respond, Recover) to prioritize the roadmap [[1]](#14-references). The roadmap target tier is set locally `[UNVERIFIED - confirm before use]`.

**Example 6 (optional): Quantified Loss Exposure / ALE via FAIR-style method ([M-28](#7-kpiokr-and-formulas-library))**
- Assumptions (illustrative FAIR-style inputs, not a benchmark): For a single ransomware scenario, Loss Event Frequency (LEF) = 0.5 events per year (one event every two years). Loss Magnitude (LM) per event = $3,000,000 (combining response, downtime, and recovery costs).
- Calculation: ALE = LEF x LM = 0.5 x $3,000,000 = $1,500,000 per year [[15]](#14-references).
- Result: Annualized loss expectancy for this scenario = $1,500,000. Interpretation: if a proposed control investment of $400,000 per year is expected to cut LEF to 0.2, the revised ALE = 0.2 x $3,000,000 = $600,000, a $900,000 reduction in expected annual loss, supporting the investment on a risk-reduction basis (link to [M-27](#7-kpiokr-and-formulas-library) spend efficiency). All input values are illustrative `[UNVERIFIED - confirm before use]`.

Load-bearing citations for the worked examples (access date 2026-05-29 for all): [[32]](#14-references) IBM Cost of a Data Breach Report 2025; [[30]](#14-references) Verizon DBIR 2025; [[1]](#14-references) NIST CSF 2.0; [[15]](#14-references) FAIR / Open FAIR Body of Knowledge.

## Part 3 of 3 — Plans, Toolkits and References

*Sections 8–14*

### 8) 90/180-Day Capability Plan

This plan sequences a sitting Chief Information Security Officer (CISO) from quick wins to systemic change. Treat it as a working backlog, not a checklist: re-baseline against the competency self-assessment (Section 3) and the metric baselines (Section 7) before committing dates.

**Days 0-30: Quick wins and baselining.**

1. Establish a single-page risk-on-a-page view and a current-state read of the most board-relevant metrics: Security Program Maturity Score ([M-24](#7-kpiokr-and-formulas-library)), KRIs Within Risk Appetite/Tolerance ([M-25](#7-kpiokr-and-formulas-library)), Mean Time to Detect ([M-01](#7-kpiokr-and-formulas-library)), and Mean Time to Contain ([M-02](#7-kpiokr-and-formulas-library)). Do not wait for perfect data; publish what exists and label gaps. ([C-14](#c-14-metrics-kris-and-performance-management), [C-03](#c-03-stakeholder-influence-and-board-communication))
2. Confirm crown-jewel assets, top enterprise risk scenarios, and the current Quantified Loss Exposure ([M-28](#7-kpiokr-and-formulas-library)) for the top three scenarios using a Factor Analysis of Information Risk (FAIR) style estimate. ([C-13](#c-13-governance-risk-compliance-and-regulatory-fluency), [C-02](#c-02-business-and-financial-acumen))
3. Validate that phishing-resistant or multi-factor authentication coverage ([M-08](#7-kpiokr-and-formulas-library)) on privileged accounts is at or near 100 percent; close the most exposed gaps first. This is the highest-leverage quick win against credential-driven intrusion, the dominant initial-access vector in recent breach data [[30]](#14-references). ([C-05](#c-05-security-architecture-and-zero-trust))
4. Stand up or confirm an incident-response retainer, contact tree, and breach-notification decision path, including SEC Form 8-K Item 1.05 materiality triggers (see Section 11). ([C-11](#c-11-incident-response-crisis-and-cyber-resilience), [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency))

**Days 31-60: Foundational enablers.**

5. Ratify a written risk-appetite and risk-tolerance statement with the Executive Leadership Team (ELT), expressed as KRI thresholds per scenario (calibration guidance below). This converts [M-25](#7-kpiokr-and-formulas-library) from a number into a governance instrument. ([C-13](#c-13-governance-risk-compliance-and-regulatory-fluency), [C-03](#c-03-stakeholder-influence-and-board-communication))
6. Define the operating rhythm and accountability model: a weekly operations review, a monthly risk-and-program review with business owners, and a quarterly Board or risk-committee report. Align the model to the operating-model pattern chosen in Section 9. ([C-04](#c-04-culture-talent-and-operating-model), [C-14](#c-14-metrics-kris-and-performance-management))
7. Establish baseline KPI dashboards for detection, vulnerability, and third-party domains, drawing definitions from Section 7. Prioritize Control Coverage vs Target Framework ([M-07](#7-kpiokr-and-formulas-library)) against the chosen framework so investment debates have a denominator. ([C-01](#c-01-enterprise-security-strategy-and-roadmapping), [C-14](#c-14-metrics-kris-and-performance-management))
8. Assess talent posture: measure Security Role Vacancy and Time-to-Hire ([M-29](#7-kpiokr-and-formulas-library)), identify single points of failure, and draft a succession map for the top three roles. ([C-04](#c-04-culture-talent-and-operating-model))

**Days 61-90: Systemic changes begin.**

9. Publish the multi-year strategy and the funded, sequenced roadmap tied to business strategy and risk appetite, with [M-07](#7-kpiokr-and-formulas-library) and [M-24](#7-kpiokr-and-formulas-library) as the headline trajectory measures. ([C-01](#c-01-enterprise-security-strategy-and-roadmapping), [C-02](#c-02-business-and-financial-acumen))
10. Run the first cross-functional tabletop exercise (ransomware and a third-party outage are high-value scenarios) and capture action items under Exercise Cadence and Action Closure ([M-18](#7-kpiokr-and-formulas-library)). ([C-11](#c-11-incident-response-crisis-and-cyber-resilience))
11. Launch or refresh the third-party program: set Critical Third-Party Assessment Coverage ([M-12](#7-kpiokr-and-formulas-library)) targets and a finding-closure SLA ([M-13](#7-kpiokr-and-formulas-library)), prioritizing concentration and critical-supplier risk. ([C-12](#c-12-third-party-and-supply-chain-security))
12. Calibrate the AI governance baseline: inventory deployed models ([M-22](#7-kpiokr-and-formulas-library)) and require risk assessments for high-impact use cases ([M-23](#7-kpiokr-and-formulas-library)), since AI is the most-cited driver of change for security leaders [[29]](#14-references). ([C-09](#c-09-emerging-technology-and-ai-security), [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency))

**Days 91-180: Embed and prove value.**

13. Mature detection engineering toward measurable ATT&CK coverage ([M-17](#7-kpiokr-and-formulas-library)) and demonstrate a downward trend in [M-01](#7-kpiokr-and-formulas-library) and [M-02](#7-kpiokr-and-formulas-library) from the 30-day baseline. ([C-10](#c-10-threat-management-and-detection-engineering), [C-11](#c-11-incident-response-crisis-and-cyber-resilience))
14. Demonstrate value realization: report Security Spend Efficiency ([M-27](#7-kpiokr-and-formulas-library)) and at least one quantified risk-reduction outcome against [M-28](#7-kpiokr-and-formulas-library), linking spend to risk reduced rather than activity. ([C-02](#c-02-business-and-financial-acumen), [C-14](#c-14-metrics-kris-and-performance-management))
15. Close the talent loop: convert the succession map into development plans, reduce [M-29](#7-kpiokr-and-formulas-library) toward target, and address the skills gaps that most constrain the roadmap, since a majority of organizations report critical or significant skills needs (IANS and ISC2 context, see Section 9) [[31]](#14-references). ([C-04](#c-04-culture-talent-and-operating-model))
16. Institutionalize recovery assurance: run a recovery test against Recovery Test Success ([M-19](#7-kpiokr-and-formulas-library)) and confirm Recovery Time Objective and Recovery Point Objective (RTO/RPO) targets are achievable, not aspirational. ([C-11](#c-11-incident-response-crisis-and-cyber-resilience))

**Stakeholder map.** CEO and Board or risk committee: risk appetite, material decisions, and capital. Chief Financial Officer: budget, unit economics, and loss-exposure framing. Chief Information Officer and engineering leaders: roadmap delivery and shared accountability for [M-04](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library), and [M-16](#7-kpiokr-and-formulas-library). Chief Human Resources Officer: talent, culture, and [M-11](#7-kpiokr-and-formulas-library)/[M-29](#7-kpiokr-and-formulas-library). General Counsel and Privacy Officer: regulatory and disclosure obligations (Section 10). Business-unit leaders: risk ownership and KRI accountability. Audit and external regulators: assurance and findings ([M-26](#7-kpiokr-and-formulas-library)).

**Board-reporting cadence.** Quarterly to the Board or risk committee using the metrics pack and risk narrative in Section 11; monthly to the ELT; immediate, out-of-cycle escalation for material incidents per the thresholding guidance in Section 11.

**Risk-appetite calibration.** For each top scenario, set a green/amber/red KRI threshold tied to a tolerable loss band ([M-28](#7-kpiokr-and-formulas-library)) and an explicit owner. Review thresholds quarterly and after any material incident or strategy change, so appetite stays a living control rather than a one-time statement ([M-25](#7-kpiokr-and-formulas-library)). ([C-13](#c-13-governance-risk-compliance-and-regulatory-fluency))

**Talent actions.** Track [M-29](#7-kpiokr-and-formulas-library); build a succession bench for critical roles; reserve recurring development time for yourself and your leaders, a behavior associated with top-performing CISOs [[36]](#14-references); and decide build-versus-buy for scarce skills using the sourcing mix in Section 9. ([C-04](#c-04-culture-talent-and-operating-model))

### 9) Operating Model Patterns and Benchmarks

This section is the authoritative treatment that [C-04](#c-04-culture-talent-and-operating-model) cross-references. It covers structural patterns, a Responsible-Accountable-Consulted-Informed (RACI) sketch, spans and layers, budget and team benchmarks, and the sourcing mix.

**Centralized versus federated versus product-aligned.** Three patterns dominate, and most large enterprises run a hybrid.

- *Centralized.* A single security function owns strategy, policy, and most execution. Strengths: consistency, clear accountability, and efficient tooling spend. Weaknesses: a bottleneck on delivery, distance from business context, and a tendency toward controls-first behavior (see Section 12). Best fit: smaller or single-line-of-business organizations, or turnaround situations needing tight control.
- *Federated.* A central team sets standards, risk appetite, and assurance while embedded security leads execute within business units or regions. Strengths: business proximity, scalability, and faster local decisions. Weaknesses: inconsistency, duplicated tooling, and harder aggregate reporting. Best fit: large, multi-business or multi-geography enterprises. This pattern depends on a strong central metrics spine ([C-14](#c-14-metrics-kris-and-performance-management)) to prevent fragmentation.
- *Product-aligned.* Security capability is organized around products, platforms, or value streams, with security engineers embedded in product teams and a central platform team providing paved-road guardrails. Strengths: shift-left by design and developer enablement ([C-07](#c-07-product-application-security-and-secure-sdlc)). Weaknesses: weaker coverage of enterprise-wide concerns (data governance, third-party risk) unless explicitly funded. Best fit: software-led and cloud-native organizations.

The practical CISO move is to centralize what must be consistent (policy, risk appetite, identity, assurance, incident command) and federate or embed what benefits from proximity (application security, cloud platform engineering, business-unit risk ownership).

**RACI sketch (illustrative).**

| Activity | CISO | Business/Product owner | CIO/Engineering | Board/Risk cttee |
|----------|------|------------------------|-----------------|------------------|
| Risk appetite and policy | A/R | C | C | A |
| Control implementation | A | R | R | I |
| Vulnerability remediation ([M-04](#7-kpiokr-and-formulas-library)) | A | C | R | I |
| Incident command | A/R | C | C | I |
| Risk acceptance | C | A/R | C | I |
| Board reporting | R | I | I | A |

A = Accountable, R = Responsible, C = Consulted, I = Informed. Note the deliberate pattern: business owners are accountable for accepting risk and responsible for remediating in their domain, while the CISO is accountable for the control framework and reporting. This separation prevents the CISO from owning risks the business will not fund.

**Spans and layers.** Aim for a flat structure: typically three to four layers from CISO to individual contributor in a large enterprise, with team-lead spans of control commonly in the range of five to eight direct reports. These are practitioner rules of thumb, not benchmarked figures [UNVERIFIED - confirm before use]. The governing principle is verifiable: minimize layers between the CISO and the engineers closest to risk, and avoid spans so wide that coaching and detection-quality review degrade.

**Budget and team benchmarks.** As of 2025, peer benchmark data indicates security spend of roughly 11 percent of the IT budget, specifically 10.9 percent, down about one percentage point from 11.9 percent in 2024, the first such decline after several years in which security claimed a steadily larger share [[33]](#14-references). Reported security spend as a share of revenue sits in the low single digits and varies materially by sector and size, so confirm any revenue ratio against a sector-matched benchmark before publishing it [UNVERIFIED - confirm before use]. Anchor this to Security Spend Efficiency ([M-27](#7-kpiokr-and-formulas-library)) and treat the plateau as a board-relevant signal that the era of automatic budget growth is closing and that efficiency, not headcount, is the new lever. On staffing, avoid quoting a single headcount ratio: the 2025 ISC2 Workforce Study pivoted away from a workforce-gap headcount estimate to a skills-gap focus, with a majority of organizations reporting critical or significant skills needs and AI the most-cited needed skill [[31]](#14-references). A defensible team-size or analyst-per-asset ratio for a specific organization is [UNVERIFIED - confirm before use] and should be derived from that organization's own workload and risk profile, tracked via [M-29](#7-kpiokr-and-formulas-library).

**Sourcing mix (FTE, managed services, automation).** Treat sourcing as a portfolio decision. Reserve full-time employees (FTEs) for judgment-heavy, context-dependent, and accountable roles: architecture, risk, incident command, detection engineering, and business partnering. Use managed services (managed detection and response, vulnerability operations, identity operations) for 24x7 coverage, surge capacity, and commodity operations where skills are scarce and expensive. Use automation and policy-as-code ([M-16](#7-kpiokr-and-formulas-library)) to remove toil and scale coverage: automated guardrails, CSPM remediation, and detection-as-code reduce the marginal cost of consistency. The CISO's job is to push repeatable work down the FTE-to-automation stack so scarce human judgment concentrates on the risks that cannot be automated.

After this section: most load-bearing citations are [[31]](#14-references) (ISC2 Workforce Study 2025, skills-gap focus) and [[33]](#14-references) (IANS 2025 Security Budget Benchmark, with Artico Search).

### 10) Sector and Geography Modifiers

This section is the authoritative regulatory and sector treatment that [C-08](#c-08-data-security-and-privacy-engineering), [C-09](#c-09-emerging-technology-and-ai-security), and [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency) cross-reference. It describes what tightens or loosens by sector, then summarizes the regulatory landscape by jurisdiction.

**Financial services.** The tightest regime. Operational resilience, third-party and concentration risk, and rapid incident reporting are intensified. In the European Union (EU), the Digital Operational Resilience Act (DORA) has applied to EU financial entities and critical information and communication technology (ICT) third parties since 17 January 2025, mandating ICT risk management, incident reporting, resilience testing, and oversight of critical ICT providers [[17]](#14-references). Expect stricter Recovery Test Success ([M-19](#7-kpiokr-and-formulas-library)) and third-party coverage ([M-12](#7-kpiokr-and-formulas-library)) expectations. Budgets and assurance maturity run above cross-industry norms (Section 9).

**Healthcare and life sciences.** Patient safety and protected health information (PHI) dominate. In the United States (US), the HIPAA Security Rule (45 CFR Part 164 Subpart C) is the current, in-force obligation governing safeguards for electronic PHI [[21]](#14-references). Note: a December 2024 Notice of Proposed Rulemaking to strengthen the Security Rule exists but is not final and faces a regulatory freeze, so do not plan against its proposed provisions as if they were in force [[21]](#14-references). Life sciences adds intellectual-property protection and validated-system constraints that slow patching, raising the weight of Data Classification Coverage ([M-20](#7-kpiokr-and-formulas-library)) and compensating controls.

**Critical infrastructure and operational technology (OT).** Safety, availability, and cyber-physical consequence dominate, and patch windows are narrow. In the EU, the NIS2 Directive expands cybersecurity and incident-reporting obligations across essential and important entities; its 17 October 2024 transposition deadline was largely missed, and the Commission opened infringement procedures, so the applicable national regime varies by member state and should be confirmed locally [[16]](#14-references). OT environments tighten segmentation and identity expectations ([C-05](#c-05-security-architecture-and-zero-trust)) while loosening assumptions about rapid patching, shifting weight onto detection ([M-17](#7-kpiokr-and-formulas-library)) and recovery ([M-19](#7-kpiokr-and-formulas-library)).

**Public sector.** Procurement-driven controls, sovereignty, and prescriptive baselines dominate. Requirements are typically explicit and audited, so Control Coverage vs Target Framework ([M-07](#7-kpiokr-and-formulas-library)) and Audit/Regulatory Findings ([M-26](#7-kpiokr-and-formulas-library)) carry more weight, and timelines are longer. Government suppliers that handle controlled unclassified information face specific safeguarding baselines such as NIST SP 800-171 Rev. 3 [[6]](#14-references).

**Regulatory modifiers by theme and jurisdiction.**

- *Incident disclosure.* US public companies must file Form 8-K Item 1.05 for a material cybersecurity incident, generally within four business days of the materiality determination, and describe risk management and governance under Regulation S-K Item 106 [[20]](#14-references). This makes the materiality decision (Section 11) a governance event, not just an operational one.
- *Privacy.* The EU General Data Protection Regulation (GDPR) has applied since 25 May 2018 and governs personal-data processing, lawful basis, and breach notification; it raises the weight of data security and privacy engineering ([C-08](#c-08-data-security-and-privacy-engineering)) and DLP egress tracking ([M-21](#7-kpiokr-and-formulas-library)) [[19]](#14-references).
- *Artificial intelligence.* The EU AI Act applies in phases: prohibited practices and AI-literacy duties from 2 February 2025, general-purpose AI (GPAI) obligations from 2 August 2025, and most high-risk obligations originally from 2 August 2026 under the base Regulation, which the Digital Omnibus (political agreement 7 May 2026, not yet adopted in the Official Journal) would defer to 2 December 2027 [Volatile - verified June 2026, reverify before use] [[18]](#14-references) [[37]](#14-references). This drives AI inventory ([M-22](#7-kpiokr-and-formulas-library)) and AI risk-assessment ([M-23](#7-kpiokr-and-formulas-library)) expectations for in-scope systems ([C-09](#c-09-emerging-technology-and-ai-security)).
- *Payment data.* PCI DSS v4.0.1 is the current standard; future-dated v4.x requirements became effective 31 March 2025, and v4.0 is retired [[22]](#14-references). Any organization handling cardholder data should confirm it is operating against v4.0.1.
- *United Kingdom.* The NCSC Cyber Security Toolkit for Boards, organized around the Cyber Governance Code of Practice, frames UK board engagement expectations [[26]](#14-references) and is a useful template even outside the UK (Section 11).

**APAC highlights (brief).** The region is heterogeneous and fast-moving. Several jurisdictions operate comprehensive privacy laws and breach-notification regimes (for example, Singapore, Australia, and Japan), and financial regulators in major hubs impose operational-resilience and outsourcing-risk expectations broadly comparable in intent to DORA. Cross-border data-transfer and data-localization rules vary materially by country, so confirm specific obligations per jurisdiction rather than assuming a single regional standard [UNVERIFIED - confirm before use].

### 11) Board and Regulator Engagement Toolkit

This toolkit equips the CISO to govern up. It aligns with established board guidance: the UK NCSC board toolkit [[26]](#14-references), the NACD and ISA Director's Handbook on Cyber-Risk Oversight [[27]](#14-references), MIT CISR and Cybersecurity at MIT Sloan research on how boards govern cyber and digital risk [[28]](#14-references), and the WEF Global Cybersecurity Outlook 2026 [[29]](#14-references).

**Quarterly board-deck outline (eight to ten slides).**

1. Executive summary: top three risks, what changed this quarter, and the one decision you need.
2. Risk posture: Security Program Maturity Score ([M-24](#7-kpiokr-and-formulas-library)) trend against target tier.
3. Risk appetite: KRIs Within Risk Appetite/Tolerance ([M-25](#7-kpiokr-and-formulas-library)), with any breaches and owners named.
4. Threat and incident landscape: notable events, [M-01](#7-kpiokr-and-formulas-library) and [M-02](#7-kpiokr-and-formulas-library) trends, and external context [[25]](#14-references).
5. Top risk scenarios: Quantified Loss Exposure ([M-28](#7-kpiokr-and-formulas-library)) and movement since last quarter.
6. Roadmap and investment: progress, [M-07](#7-kpiokr-and-formulas-library) trajectory, and Security Spend Efficiency ([M-27](#7-kpiokr-and-formulas-library)).
7. Assurance: Audit/Regulatory Findings and Overdue Remediation ([M-26](#7-kpiokr-and-formulas-library)).
8. Regulatory and obligations watch: changes from Section 10 affecting the enterprise.
9. Ask and decision: the explicit board action, risk acceptance, or funding request.

**Metrics pack.** Lead with outcome and risk metrics, not activity. The core board pack: [M-24](#7-kpiokr-and-formulas-library) (maturity), [M-25](#7-kpiokr-and-formulas-library) (KRIs within appetite), [M-26](#7-kpiokr-and-formulas-library) (findings and overdue remediation), with [M-01](#7-kpiokr-and-formulas-library) (MTTD) and [M-02](#7-kpiokr-and-formulas-library) (MTTC) as the operational-resilience indicators. Support with [M-28](#7-kpiokr-and-formulas-library) (loss exposure) and [M-27](#7-kpiokr-and-formulas-library) (spend efficiency) when the conversation turns to investment. Present every metric with a trend, a target, and a "so what," consistent with outcome-driven metric and protection-level thinking ([C-14](#c-14-metrics-kris-and-performance-management)) [[36]](#14-references).

**Risk-narrative template.** Use a five-part structure for each top risk: (1) the business activity or asset at stake; (2) the threat and likelihood in plain terms, with external evidence [[30]](#14-references); (3) the potential business impact, quantified where possible ([M-28](#7-kpiokr-and-formulas-library)); (4) what is in place and the residual risk against appetite ([M-25](#7-kpiokr-and-formulas-library)); (5) the decision, trade-off, or investment requested. This keeps the conversation in business terms ([C-03](#c-03-stakeholder-influence-and-board-communication)) and avoids dashboard theater (Section 12).

**Incident-thresholding guidance.** Pre-agree the criteria and the decision-makers before an incident, not during one. For US public companies, the trigger for Form 8-K Item 1.05 is a determination that an incident is material, generally requiring filing within four business days of that determination [[20]](#14-references); the materiality determination should be made by a defined cross-functional group (security, legal, finance, and disclosure committee), without unreasonable delay. Use NIST SP 800-61r3 to structure detection, analysis, and severity classification and to map response to the CSF 2.0 functions, so the operational severity rating feeds a consistent, documented materiality conversation [[4]](#14-references). Maintain a written escalation matrix mapping severity to notification audiences (ELT, Board, regulators, customers) and timelines per Section 10.

**Scenario and tabletop outline.** Run at least one cross-functional exercise per quarter and track Exercise Cadence and Action Closure ([M-18](#7-kpiokr-and-formulas-library)). A reusable structure: (1) scenario injection (for example, ransomware with data exfiltration, or a critical third-party outage); (2) detection and triage; (3) the materiality and disclosure decision (rehearse the [M-26](#7-kpiokr-and-formulas-library) and 8-K path); (4) crisis communications and stakeholder notification; (5) recovery decisions against RTO/RPO ([M-19](#7-kpiokr-and-formulas-library)); (6) hot-wash and action assignment. Rotate executive and board participation so decision-makers practice their roles. Boards increasingly expect this kind of rehearsed oversight [[27]](#14-references), and AI-enabled threats are reshaping scenario design [[29]](#14-references).

### 12) Failure Modes and Anti-Patterns

These eight systemic failure modes are detailed here once. Competency-level anti-patterns in Section 3 are narrower and specific to each competency.

1. **Controls-first with no business value.** Deploying controls and frameworks without tying them to business risk or outcomes, producing cost and friction the business resents. *Corrective move:* anchor every control to a risk scenario and an outcome metric ([M-07](#7-kpiokr-and-formulas-library) against [M-28](#7-kpiokr-and-formulas-library)), and lead with the business activity at stake ([C-02](#c-02-business-and-financial-acumen), [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency)).
2. **Dashboard theater.** Reporting volumes of activity (alerts handled, scans run) that look busy but say nothing about risk or whether the enterprise is safer. *Corrective move:* shift to outcome-driven metrics with trends, targets, and a "so what," using the board pack in Section 11 ([C-14](#c-14-metrics-kris-and-performance-management), [C-03](#c-03-stakeholder-influence-and-board-communication)).
3. **Tool sprawl.** Accumulating overlapping tools that raise cost, fragment data, and exceed the team's capacity to operate them well. *Corrective move:* rationalize to a platform and capability map, retire redundant tools, and reinvest the savings, tracking the result through Security Spend Efficiency ([M-27](#7-kpiokr-and-formulas-library)) ([C-04](#c-04-culture-talent-and-operating-model), [C-02](#c-02-business-and-financial-acumen)).
4. **Unmanaged technical debt.** Letting unpatched systems, legacy identity, and brittle architecture accumulate until remediation is slow and risky. *Corrective move:* make debt visible as risk, set and enforce remediation SLAs ([M-04](#7-kpiokr-and-formulas-library), [M-05](#7-kpiokr-and-formulas-library), [M-06](#7-kpiokr-and-formulas-library)), and fund paydown in the roadmap ([C-05](#c-05-security-architecture-and-zero-trust), [C-01](#c-01-enterprise-security-strategy-and-roadmapping)).
5. **Weak identity program.** Treating identity as an IT chore rather than the primary control plane, leaving privileged access and authentication gaps that attackers exploit. *Corrective move:* drive phishing-resistant authentication coverage ([M-08](#7-kpiokr-and-formulas-library)) and privileged-access recertification ([M-09](#7-kpiokr-and-formulas-library)) toward target, given that stolen credentials are a leading initial-access vector [[30]](#14-references) ([C-05](#c-05-security-architecture-and-zero-trust)).
6. **Over-indexing on compliance.** Treating audit pass as security, so the program optimizes for findings closure while real risk goes unaddressed. *Corrective move:* use compliance as a floor, not the goal; pair [M-26](#7-kpiokr-and-formulas-library) with risk-based measures ([M-24](#7-kpiokr-and-formulas-library), [M-25](#7-kpiokr-and-formulas-library)) so assurance and actual risk reduction move together ([C-13](#c-13-governance-risk-compliance-and-regulatory-fluency), [C-14](#c-14-metrics-kris-and-performance-management)).
7. **Under-investing in incident response and exercises.** Having plans on paper that have never been rehearsed, so the first real test happens during a live crisis. *Corrective move:* run quarterly tabletops and recovery tests, closing actions and proving recoverability ([M-18](#7-kpiokr-and-formulas-library), [M-19](#7-kpiokr-and-formulas-library)), and pre-agree the disclosure path in Section 11 ([C-11](#c-11-incident-response-crisis-and-cyber-resilience)).
8. **Unmanaged AI risk.** Allowing AI and model adoption to outrun inventory and governance, creating shadow AI and ungoverned data flows. *Corrective move:* establish a sanctioned AI inventory ([M-22](#7-kpiokr-and-formulas-library)) and require risk assessments for high-impact use cases ([M-23](#7-kpiokr-and-formulas-library)), since AI is the most-cited driver of change for security leaders [[29]](#14-references) ([C-09](#c-09-emerging-technology-and-ai-security), [C-13](#c-13-governance-risk-compliance-and-regulatory-fluency)).

### 13) Glossary and Abbreviations

- **ALE (Annualized Loss Expectancy):** the expected monetary loss from a risk over a year, used in quantitative risk analysis; see FAIR.
- **ATT&CK (MITRE ATT&CK):** a public knowledge base of adversary tactics and techniques used to plan and measure detection coverage.
- **BCM/DR (Business Continuity Management / Disaster Recovery):** the disciplines that keep critical operations running during disruption and restore systems after one.
- **CNAPP (Cloud-Native Application Protection Platform):** an integrated platform that secures cloud workloads and applications across build and runtime.
- **CSF (NIST Cybersecurity Framework):** a voluntary framework organized around six functions (Govern, Identify, Protect, Detect, Respond, Recover) [[1]](#14-references).
- **CSPM (Cloud Security Posture Management):** tooling that detects and helps remediate misconfigurations in cloud environments.
- **DAST (Dynamic Application Security Testing):** testing a running application from the outside for vulnerabilities; see SAST and SCA.
- **DLP (Data Loss Prevention):** controls that detect and prevent unauthorized movement of sensitive data.
- **DORA (Digital Operational Resilience Act):** EU regulation on operational resilience for financial entities and critical ICT providers [[17]](#14-references).
- **FAIR (Factor Analysis of Information Risk):** an open standard for quantifying cyber risk as loss-event frequency times loss magnitude [[15]](#14-references).
- **GPAI (General-Purpose AI):** AI models with broad applicability, subject to specific obligations under the EU AI Act [[18]](#14-references).
- **IaC (Infrastructure as Code):** managing and provisioning infrastructure through machine-readable definition files, enabling policy-as-code controls.
- **KPI (Key Performance Indicator):** a measure of whether a program is achieving its objectives.
- **KRI (Key Risk Indicator):** a forward-looking measure signaling rising risk, tracked against appetite and tolerance.
- **MTTC (Mean Time to Contain):** average time from detection to containment of an incident ([M-02](#7-kpiokr-and-formulas-library)).
- **MTTD (Mean Time to Detect):** average time from initial compromise to detection ([M-01](#7-kpiokr-and-formulas-library)).
- **NIS2 (Network and Information Security Directive 2):** EU directive expanding cybersecurity and incident-reporting obligations [[16]](#14-references).
- **ODM (Outcome-Driven Metrics):** metrics that link security operations to business outcomes, often paired with Protection-Level Agreements (PLAs) [[36]](#14-references).
- **PETs (Privacy-Enhancing Technologies):** techniques (for example, tokenization, differential privacy) that protect data while enabling its use.
- **PLA (Protection-Level Agreement):** an agreed, business-facing target for the level of protection a control or service provides [[36]](#14-references).
- **RMF (NIST Risk Management Framework):** a seven-step process for managing security and privacy risk (Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor) [[2]](#14-references).
- **RPO (Recovery Point Objective):** the maximum tolerable amount of data loss, measured as time, after a disruption.
- **RTO (Recovery Time Objective):** the maximum tolerable time to restore a system or process after a disruption.
- **SAST (Static Application Security Testing):** analyzing source code for vulnerabilities without executing it; see DAST and SCA.
- **SBOM (Software Bill of Materials):** a formal inventory of the components in a software product, used for supply-chain integrity.
- **SCA (Software Composition Analysis):** identifying and assessing risk in open-source and third-party components.
- **SSDF (Secure Software Development Framework):** NIST SP 800-218, secure-development practices across four groups [[7]](#14-references).
- **ZTNA / Zero Trust:** an identity-centric security model that assumes no implicit trust and verifies every access request; ZTNA (Zero Trust Network Access) is the access-control technology pattern [[23]](#14-references).

### 14) References

Numbered sources cited across all three parts, grouped by type. Every URL was verified live on the access date 2026-05-29. More than half are primary or official sources (standards bodies, regulators, and recognized authorities). Citations in the text use these numbers (for example [[4]](#14-references)).

#### Standards and frameworks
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

#### Regulators and authorities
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

#### Governance and board
27. NACD / ISA Director's Handbook on Cyber-Risk Oversight, 2026 edition (fifth edition; six principles). https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/2026-cyber-risk-oversight/
28. MIT CISR / Cybersecurity at MIT Sloan (CAMS), board cyber-governance research. https://cisr.mit.edu/
29. WEF Global Cybersecurity Outlook 2026 (with Accenture), Jan 2026. https://www.weforum.org/publications/global-cybersecurity-outlook-2026/

#### Benchmarks and workforce
30. Verizon 2025 Data Breach Investigations Report (DBIR), 18th annual edition. https://www.verizon.com/business/resources/reports/dbir/
31. ISC2 Cybersecurity Workforce Study 2025, Dec 2025 (skills-gap focus). https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study
32. IBM Cost of a Data Breach Report 2025 (global average US$4.44M; ~241-day lifecycle). https://www.ibm.com/reports/data-breach
33. IANS Research and Artico Search, 2025 Security Budget Benchmark (security at 10.9% of IT budget). https://www.prnewswire.com/news-releases/ians-research-and-artico-search-release-security-budget-benchmark-report-302521455.html

#### Executive-search and leadership (public structure only, per the Crosswalk Integrity Protocol)
34. Korn Ferry Leadership Architect (public structure: 4 Factors, 12 Clusters, 38 Competencies). https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect
35. Spencer Stuart, public CISO-role and board-readiness articles. https://www.spencerstuart.com/what-we-do/functional-roles/technology-officer/chief-information-security-officer
36. Gartner, Outcome-Driven Metrics (ODM), Protection-Level Agreements (PLAs), and CISO-effectiveness research (public). https://www.gartner.com/en/information-technology/glossary/outcome-driven-metrics

#### EU AI Act Digital Omnibus (proposed amendment)
37. Digital Omnibus AI Regulation proposal (COM/2025/836). https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.

### Limitations and Confidence Note

**Most defensible.** Sections 3, 7, 10, and 12 rest on primary standards and regulations (NIST, ISO/IEC, CISA, ENISA, and EU instruments) verified live on 2026-05-29, and the formulas in Section 7 are arithmetic and source-independent. The competency model, rubric, and question bank (Sections 3, 5, 6) are internally consistent and practice-grounded, but they represent a synthesized expert point of view, not a single accredited standard, so treat them as a strong default to tune, not gospel.

**Least defensible.** The Section 4 crosswalks to Korn Ferry (Table A) and Spencer Stuart (Table B) are the weakest, by design: these are proprietary, gated instruments with no public CISO-competency mapping, so every row is [Inferred] reasoned alignment to each firm's publicly described structure, not a vendor-endorsed crosswalk. Table C (Gartner) is partly anchored to published constructs (ODM, PLA) and one documented behavior, but its per-competency assignments are inferred.

**Verify before you use this with the Board or CHRO.** Confirm time-sensitive benchmark figures against the primary reports: the Verizon DBIR 2025 phishing-simulation figures used for [M-10](#7-kpiokr-and-formulas-library), the IBM 2025 breach-lifecycle days [[32]](#14-references), and the IANS 2025 budget percentages [[33]](#14-references). Confirm jurisdiction-specific regulatory status: NIS2 national transposition varies by member state [[16]](#14-references), and the HIPAA Security Rule strengthening remains a proposed NPRM, not final [[21]](#14-references).

**Estimated or illustrative.** Every KPI "typical range" marked [UNVERIFIED] is a local target to set, not a benchmark; the Section 7 worked-example numbers and the Section 9 spans-and-team ratios are illustrative inputs.
