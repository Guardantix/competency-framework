## 1) Cover and Snapshot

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
- Engages roughly three times more non-information-technology than information-technology stakeholders, a behavior associated with top-performing CISOs [gartner-odm].
- Reserves recurring time for professional development (about 69% of top performers do so), sustaining the breadth the role now demands [gartner-odm].
- Frames metrics as outcomes linked to business protection levels rather than tool-level activity [gartner-odm].
- Treats artificial intelligence (AI) as a board-level driver of change and a governed risk class, reflecting that 94% of leaders name AI the most significant driver of change [wef-cyber-outlook].
- Manages third-party and supply-chain concentration as a first-order exposure, given third-party involvement in roughly 30% of breaches in 2025 [verizon-dbir].
- Reduces the human-element attack surface through measurable culture programs, given the human element factors into about 60% of breaches [verizon-dbir].
- Closes the identity gap by driving phishing-resistant authentication, as stolen credentials account for roughly 22% of breaches as initial access [verizon-dbir].
- Builds a skills-resilient organization, prioritizing AI and other critical skills amid a workforce study reporting that roughly 59% of organizations cite critical or significant skills needs [isc2-workforce].
- Demonstrates measurable risk reduction and program maturity over time, not point-in-time compliance.
- Shows recovery assurance through tested recovery objectives, not assumed resilience.
- Quantifies loss exposure in business terms (for example annualized loss expectancy) to defend investment trade-offs.
- Sustains succession and bench depth so program maturity does not regress when key people leave.

---

## 2) Executive Summary

This framework equips a sitting CISO to self-assess against a world-class bar and to brief the CEO, Board, and Chief Human Resources Officer (CHRO) on the gaps that matter. It is competency-based (C-01 through C-14), evidence-anchored to public standards and benchmarks, and instrumented with a locked metric registry (M-01 through M-29).

> **Assumptions (working scope):** The user did not specify industry, company size, or operating model. This framework therefore assumes a **global, general-enterprise scope**; it is **industry-agnostic**; and it is **adaptable from mid-market to Fortune 500** and **across centralized, federated, and product-aligned operating models**. Where scale or operating model changes the answer, the relevant section flags the modifier rather than assuming a single model. Sector- and geography-specific obligations are developed in Section 10; operating-model patterns in Section 9.

**Key findings:**
- The CISO role has converged toward enterprise risk leadership. The differentiators between great and median are now observable in board outcomes, risk reduction, and talent and program maturity, not in technical depth alone [gartner-odm][wef-cyber-outlook].
- AI is the dominant force reshaping the agenda: 94% of leaders name it the most significant driver of change, and cyber-enabled fraud is rising as a top executive concern [wef-cyber-outlook]. This elevates C-09 (Emerging Technology and AI Security) and C-13 (Governance, Risk, Compliance and Regulatory Fluency).
- The threat reality is human- and trust-centered: third-party involvement in roughly 30% of breaches, the human element in about 60%, and stolen credentials in about 22% as initial access [verizon-dbir], reinforcing C-12, C-04, and C-05.
- The workforce constraint has shifted from headcount to skills: roughly 59% of organizations report critical or significant skills needs, with AI the most-cited needed skill [isc2-workforce], making C-04 (Culture, Talent and Operating Model) a strategic, not administrative, competency.
- Phishing and social engineering remain dominant initial-access vectors and ransomware the most disruptive incident type per 2025 threat-landscape analysis [enisa-threat-landscape], keeping C-10 and C-11 central to resilience.
- Value must be proven with outcome-driven metrics and protection-level thinking; top performers engage far more broadly across the business and protect their own development time [gartner-odm].
- Regulatory pressure is structural and global (NIS2, DORA, GDPR, SEC disclosure, HIPAA, PCI), so governance fluency (C-13) and disclosure-grade metrics (C-14) are board-level requirements, not back-office tasks.

**What changes across scale and operating model:**
- **Mid-market:** the CISO is hands-on and resource-constrained; competencies compress, prioritization and outcome metrics matter more than breadth, and external partners fill capability gaps.
- **Fortune 500:** the CISO leads through leaders; influence (C-03), operating-model design (C-04), and portfolio governance (C-02, C-14) dominate; technical competencies are delivered through teams.
- **Centralized model:** clear accountability and consistent control, with the risk of becoming a bottleneck distant from product reality.
- **Federated model:** speed and business proximity, with the risk of inconsistent control and fragmented assurance; demands strong standards, metrics, and governance.
- **Product-aligned model:** security embedded with engineering and product lines; strong on shift-left and developer enablement (C-07), but requires deliberate enterprise-level aggregation of risk and reporting.

**Failure modes (one-line preview):** Recurring patterns that derail otherwise capable CISOs (for example compliance-as-security, metrics theater, tool sprawl without outcomes, and isolation from the business) are previewed here only; the full set, with totals, is developed in Section 12.

---

## 3) CISO Competency Framework

Fourteen competencies (C-01 to C-14) across four domains: A Business and Leadership (C-01 to C-04), B Architecture and Technical (C-05 to C-09), C Operations and Resilience (C-10 to C-12), and D Governance, Risk and Regulatory (C-13 to C-14). Each entry gives a definition, four proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors, evidence signals, KPIs referenced by ID, competency-specific anti-patterns, a 30-to-60-day practice drill, and a coaching callout. Metrics are referenced by ID only; full definitions live in Part 2, Section 7.

---

### C-01 Enterprise Security Strategy and Roadmapping

**Definition.** Set a multi-year security strategy tied to business strategy and risk appetite,
then sequence it into a fundable, measurable roadmap that survives leadership and budget cycles.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a control-coverage view against a named framework (for example NIST Cybersecurity Framework, CSF) [nist-csf]; builds an annual plan, but it is mostly a project list rather than a strategy tied to business outcomes. |
| Advanced | Links each roadmap theme to a business driver and a stated risk-appetite statement; sequences initiatives into 12-to-36-month horizons with funding asks and dependency mapping. |
| Expert | Runs the strategy as a portfolio with explicit trade-offs (build vs buy, accept vs treat); re-baselines when business strategy shifts; defends the roadmap to the Board with scenario options, not a single plan. |
| World-Class | Strategy is indistinguishable from enterprise strategy: security is a named enabler of new markets, products, and mergers and acquisitions (M&A); the roadmap anticipates regulatory and threat-landscape shifts [enisa-threat-landscape][wef-cyber-outlook] and is adopted by peers as a reference model. |

**Evidence signals.** Board-approved multi-year strategy on a page; a roadmap traceable to risk
appetite and business objectives; rising maturity trend; reduced gap between target and
implemented controls; strategy cited in budget and product decisions.

**Key metrics (by ID).** M-07 Control Coverage vs Target Framework (leading); M-24 Security
Program Maturity Score (lagging); M-25 KRIs Within Risk Appetite/Tolerance (lagging); M-28
Quantified Loss Exposure, ALE/FAIR (lagging). These pair coverage and maturity (the roadmap's
leading view) with appetite alignment and quantified exposure (the value and risk lens shared
with C-02).

**Anti-patterns.** A roadmap that is a tool-procurement list with no business linkage; a
"strategy" refreshed only at budget time and ignored between cycles; chasing the latest framework
or threat headline instead of sequencing against stated risk appetite.

**Practice drill (30-60 days).** Rewrite your roadmap so every initiative names the business
driver and the risk it reduces; delete or park anything that cannot.

**Try this next week.** Take your current roadmap to one business-unit leader and ask which two
items would most help their objectives. Re-sequence based on what you hear.

Most load-bearing citations: [nist-csf] NIST CSF 2.0 (2024); [enisa-threat-landscape] ENISA Threat Landscape (2025);
[wef-cyber-outlook] WEF Global Cybersecurity Outlook (2026).

---

### C-02 Business and Financial Acumen

**Definition.** Run security as a value-and-risk portfolio: budgeting, unit economics, value
realization, and risk-based investment trade-offs framed in business and financial terms.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Builds and tracks a security budget; explains spend by category; reports activity (tools bought, projects done) rather than value delivered. |
| Advanced | Ties spend to risk reduction; uses spend efficiency benchmarks and presents cost per unit of risk reduced; defends asks with return-on-control logic, not fear. |
| Expert | Quantifies loss exposure (for example annualized loss expectancy, ALE, via Factor Analysis of Information Risk, FAIR) [fair] and uses it to prioritize investment; runs trade-off conversations in the language of the Chief Financial Officer. |
| World-Class | Treats the program as a managed portfolio with explicit risk-adjusted returns; reallocates dynamically as exposure shifts; the finance and audit functions trust security numbers as decision-grade. |

**Evidence signals.** A defensible budget tied to risk; spend-efficiency trend vs peers; ALE
or FAIR-style exposure models accepted by finance; value-realization reporting; investment
decisions made on quantified trade-offs.

**Key metrics (by ID).** M-27 Security Spend Efficiency (lagging); M-28 Quantified Loss Exposure,
ALE/FAIR (lagging); M-24 Security Program Maturity Score (lagging). Leading-indicator coverage
for this competency is light in the registry; pair these lagging measures with C-01 roadmap
metrics for forward visibility.

**Anti-patterns.** Justifying spend with fear, uncertainty, and doubt instead of quantified
exposure; presenting a budget with no link to risk reduced; treating unspent budget as success
rather than asking whether risk was actually reduced.

**Practice drill (30-60 days).** Pick your three largest line items and express each as cost per
unit of risk reduced; bring the model to your next finance review.

**Try this next week.** Ask your CFO which one security number they would actually use in a
capital decision, then commit to producing that number quarterly.

Most load-bearing citations: [fair] FAIR / Open FAIR (Open Group; FAIR Institute);
[gartner-odm] Gartner Outcome-Driven Metrics and CISO effectiveness (public, 2023).

---

### C-03 Stakeholder Influence and Board Communication

**Definition.** Earn trust and drive decisions with the Board, executive leadership team,
regulators, and customers through clear risk narratives and durable influence.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports to the Board with status and heat-maps; communication is technical and reactive; influence depends on being asked. |
| Advanced | Frames cyber as business risk using a consistent narrative; tailors the message to each audience; uses board-oriented guidance (for example the National Association of Corporate Directors and Internet Security Alliance, NACD/ISA, cyber-risk oversight principles, or the UK National Cyber Security Centre, NCSC, board toolkit) [ncsc-board-toolkit][nacd-cyber-handbook] to structure engagement. |
| Expert | Shapes decisions ahead of the meeting through pre-wires and one-on-ones; presents options with recommendations and clear residual risk; trusted as an advisor across non-security executives. |
| World-Class | Sets the enterprise risk conversation; the Board seeks the CISO's view on strategy and crises; influence extends to regulators, customers, and peers. Top performers engage markedly more non-IT than IT stakeholders [gartner-odm]. |

**Evidence signals.** Board feedback and self-assessment scores; decisions changed by your input;
regulator and customer interactions that build trust; share of key risk indicators (KRIs)
operating within appetite as evidence the narrative reflects reality; minimal surprises to the
Board.

**Key metrics (by ID).** M-25 KRIs Within Risk Appetite/Tolerance (lagging); M-26 Audit/Regulatory
Findings and Overdue Remediation (lagging); M-24 Security Program Maturity Score (lagging). These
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

Most load-bearing citations: [ncsc-board-toolkit] UK NCSC Cyber Security Toolkit for Boards; [nacd-cyber-handbook] NACD/ISA
Director's Handbook on Cyber-Risk Oversight (2023); [gartner-odm] Gartner CISO effectiveness (2023).

---

### C-04 Culture, Talent and Operating Model

**Definition.** Build security culture, design the operating model, and grow and retain talent
with credible succession. Operating-model design (centralized, federated, or product-aligned),
RACI, and benchmarks are treated in detail in Section 9; this entry summarizes and cross-references
"see Section 9."

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs required training and phishing simulations; tracks completion; the team structure is inherited rather than designed. |
| Advanced | Drives measurable behavior change (training plus simulation plus reinforcement); shapes the operating model deliberately (see Section 9); has named successors for key roles. |
| Expert | Embeds security accountability into business units via security champions; manages skills gaps against workforce evidence [isc2-workforce]; talent brand attracts and retains specialists; low time-to-hire for critical roles. |
| World-Class | Security culture is owned by the business, not policed by the team; the operating model flexes with enterprise change; succession is deep and the function is a recognized talent exporter. |

**Evidence signals.** Phishing failure-rate trend; training completion; voluntary attrition and
vacancy/time-to-hire trend; succession depth for key roles; engagement scores; champions network
coverage. Operating-model health indicators are detailed in Section 9.

**Key metrics (by ID).** M-10 Phishing Simulation Failure (Click) Rate (leading); M-11 Security
Training Completion (leading); M-29 Security Role Vacancy / Time-to-Hire (lagging).

**Anti-patterns.** Treating training completion as culture (a tick-box that does not change
behavior); building a hero culture with no succession, so the program depends on one or two
people; copying another firm's operating model without fitting it to your enterprise (see
Section 9).

**Practice drill (30-60 days).** Name a successor for each of your top three roles and give each
one a stretch assignment that builds toward it.

**Try this next week.** Recruit one respected non-security manager as a security champion in their
team and agree a single behavior you will improve together.

Most load-bearing citations: [isc2-workforce] ISC2 Cybersecurity Workforce Study (2025); [nist-nice] NIST NICE
Workforce Framework (SP 800-181 Rev. 1). Operating-model detail: see Section 9.

---

### C-05 Security Architecture and Zero Trust

**Definition.** Architect identity-centric, segmented, defensible systems across identity, network, data, and endpoint on a zero-trust (never-trust, always-verify) trajectory.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains current-state architecture diagrams; enforces baseline controls (multi-factor authentication (MFA), segmentation); applies reference patterns from others. |
| Advanced | Defines target-state reference architecture; runs an architecture review board; sequences zero-trust pillars against a maturity model. |
| Expert | Drives identity-centric redesign enterprise-wide; ties architecture decisions to risk appetite and unit cost; retires legacy trust assumptions. |
| World-Class | Sets architecture doctrine adopted across business units and partners; shapes vendor roadmaps and external reference models; architecture becomes a market differentiator. |

**Evidence signals.** Approved target-state architecture with funded sequencing; zero-trust maturity progression against CISA's five pillars [cisa-ztmm]; reduced lateral-movement findings in red-team reports; control-coverage gains against framework targets; board-noted resilience improvements.

**KPIs and objectives and key results (OKRs).** M-07 Control Coverage vs Target Framework (leading); M-08 MFA/Phishing-Resistant Auth Coverage (leading); M-04 Critical/High Vulnerability SLA Compliance (leading); M-09 Privileged Access Review Completion (leading); M-05 Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Buying zero-trust tools without retiring implicit trust (flat networks behind new logins); treating architecture as a static diagram refreshed annually rather than a living control; perimeter-only thinking that ignores identity and data planes.

**Practice drill (30-60 days).** Pick one crown-jewel system; map its full trust chain; remove one standing implicit-trust assumption (e.g., enforce phishing-resistant MFA on its admin path).

**Try this next week.** Pull your last red-team report and circle every finding that exploited implicit trust. That list is your zero-trust backlog, ranked.

*Load-bearing sources:* [cisa-ztmm] CISA Zero Trust Maturity Model v2.0 (2023); [nist-csf] NIST CSF 2.0 (2024); [cis-controls] CIS Controls v8.1 (2024); [nist-800-160] NIST SP 800-160 Vol. 1 Rev. 1, systems security engineering (2022).

---

### C-06 Cloud and Platform Security

**Definition.** Secure infrastructure, platform, and software-as-a-service (IaaS/PaaS/SaaS) and platforms through infrastructure-as-code (IaC), posture management, Kubernetes, secrets, and shared-responsibility execution at scale.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Enables cloud security posture management (CSPM); triages misconfiguration alerts; documents the shared-responsibility split per provider. |
| Advanced | Embeds policy-as-code in pipelines; manages secrets centrally; standardizes secure landing zones and Kubernetes baselines. |
| Expert | Drives prevention-at-source via guardrails and golden paths; consolidates to a cloud-native application protection platform (CNAPP); ties misconfiguration rates to engineering ownership. |
| World-Class | Operates self-service secure platforms where insecure builds cannot ship; influences provider and tooling roadmaps; cloud security posture is auditable in near real time across all estates, including acquisitions absorbed without a security gap. |

**Evidence signals.** Declining critical-misconfiguration rate per 100 resources; high IaC policy-gate pass rate; clean cloud sections in audits; multi-cloud posture parity; engineering teams owning remediation without security escalation.

**KPIs/OKRs.** M-15 Cloud Critical Misconfiguration Rate via CSPM (leading); M-16 IaC Policy-as-Code Pass Rate (leading); M-06 Patch/Update Coverage within SLA (leading).

**Anti-patterns.** Lift-and-shift that recreates data-center controls in cloud and ignores native ones; treating shared responsibility as the provider's job by default; alerting on misconfigurations without prevention, so the same drift recurs.

**Practice drill (30-60 days).** Move one recurring misconfiguration class from detect-and-fix to a blocking policy-as-code gate; measure the drop in repeat findings.

**Try this next week.** Ask your cloud team which single misconfiguration generates the most alerts, then commit to a guardrail that prevents it rather than another dashboard.

*Load-bearing sources:* [nist-csf] NIST CSF 2.0 (2024); [cis-controls] CIS Controls v8.1 (2024); [iso-27001] ISO/IEC 27001:2022.

---

### C-07 Product, Application Security and Secure SDLC

**Definition.** Embed security across the software development life cycle (SDLC): DevSecOps, static/dynamic/composition analysis (SAST/DAST/SCA), threat modeling, and developer enablement through shift-left practices and guardrails.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Runs SAST/SCA scans in build; tracks findings to closure; provides secure-coding training. |
| Advanced | Integrates DAST and threat modeling on critical apps; sets risk-based release gates; curates a paved-road pipeline. |
| Expert | Makes secure defaults the path of least resistance; reduces mean time to remediate at source; aligns to a recognized secure-development framework. |
| World-Class | Security is invisible enablement: developers self-serve secure-by-default components; reusable patterns lower whole-portfolio risk without slowing delivery; the function influences open-source and industry secure-SDLC practice and publishes patterns others adopt. |

**Evidence signals.** Falling escaped-defect and recurrence rates; high gate pass rates without bypass; shrinking time-to-remediate for critical app vulnerabilities; developer-satisfaction with security tooling; mapping to NIST Secure Software Development Framework practices [nist-ssdf].

**KPIs/OKRs.** M-04 Critical/High Vulnerability SLA Compliance (leading); M-16 IaC Policy-as-Code Pass Rate (leading); M-14 SBOM Coverage for Critical Apps (leading); M-05 Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Gate theater: scans that warn but never block, so risk ships anyway; dumping raw tool output on developers without triage or context; treating AppSec as a pre-release checkpoint instead of a pipeline property.

**Practice drill (30-60 days).** Threat-model one new feature with its development team before code is written; convert the top finding into a reusable guardrail, not a one-off fix.

**Try this next week.** Check how many of last quarter's security gate alerts were dismissed or bypassed. A high bypass rate means your gates are noise, not control.

*Load-bearing sources:* [nist-ssdf] NIST SP 800-218 SSDF v1.1 (2022); [nist-csf] NIST CSF 2.0 (2024); [cis-controls] CIS Controls v8.1 (2024).

---

### C-08 Data Security and Privacy Engineering

**Definition.** Classify, protect, and govern data through classification, data loss prevention (DLP), encryption and key management, privacy-enhancing technologies (PETs), and handling of personally identifiable information (PII) and protected health information (PHI). (Privacy-law obligations: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Applies a classification scheme; deploys DLP in monitor mode; manages encryption at rest and in transit. |
| Advanced | Drives discovery to find shadow sensitive data; tunes DLP to enforce; centralizes key management with rotation. |
| Expert | Engineers privacy by design with PETs (tokenization, masking, minimization); ties protection to data value and exposure; reduces sensitive-data sprawl. |
| World-Class | Data protection is intrinsic to systems by default; demonstrable minimization shrinks the attack surface and compliance scope; sets data-handling standards partners adopt. |

**Evidence signals.** Rising classification coverage of in-scope data; declining confirmed sensitive-data egress events; clean regulator and audit outcomes on data handling (see Section 10 for obligations); reduced data footprint after minimization; key-management audit findings closed.

**KPIs/OKRs.** M-20 Data Classification Coverage (leading); M-08 MFA/Phishing-Resistant Auth Coverage (leading); M-21 DLP/Sensitive-Data Egress Events (lagging).

**Anti-patterns.** Classifying data but never protecting differentially by class; deploying DLP that floods analysts with false positives and gets tuned to silence; hoarding data with no minimization, so every breach is maximally severe.

**Practice drill (30-60 days).** Run discovery on one high-risk repository; classify what's found and delete or minimize one category of data you do not need to retain.

**Try this next week.** Ask where your most sensitive data actually lives versus where policy assumes it lives. The gap is your real exposure.

*Load-bearing sources:* [iso-27002] ISO/IEC 27002:2022; [nist-800-53] NIST SP 800-53 Rev. 5; [nist-csf] NIST CSF 2.0 (2024).

---

### C-09 Emerging Technology and AI Security

**Definition.** Assure artificial intelligence (AI) and large language model (LLM) and emerging technology: model and data-pipeline risk, AI assurance and red-teaming, and AI governance and policy. (AI regulation detail: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains an inventory of AI/model use; sets baseline acceptable-use policy; reviews vendor AI claims. |
| Advanced | Runs risk and impact assessments on AI use-cases; secures the data and model pipeline; red-teams high-impact models for misuse and leakage. |
| Expert | Operationalizes AI governance aligned to a recognized framework [nist-ai-rmf][iso-42001]; gates deployment on assurance evidence; manages model drift and supply-chain provenance. |
| World-Class | Enables safe AI velocity at enterprise scale with continuous assurance and monitoring; shapes external AI-security standards and red-team methods; trusted, well-governed AI becomes a board-level business advantage and a customer-trust signal. |

**Evidence signals.** High sanctioned-model inventory coverage (low shadow AI); completed risk assessments for deployed use-cases; red-team findings remediated before launch; AI governance board operating with documented decisions; alignment to NIST AI RMF [nist-ai-rmf] and ISO/IEC 42001 [iso-42001] (see Section 10 for regulatory specifics).

**KPIs/OKRs.** M-22 Sanctioned AI/Model Inventory Coverage (leading); M-23 AI Risk/Impact Assessment Completion (leading); M-04 Critical/High Vulnerability SLA Compliance (leading); M-09 Privileged Access Review Completion (leading).

**Anti-patterns.** Banning AI on paper while shadow AI proliferates unmeasured; treating AI risk as model accuracy only, ignoring data leakage, prompt injection, and provenance; one-time approval with no monitoring for drift or misuse.

**Practice drill (30-60 days).** Stand up a lightweight AI intake: every new AI use-case gets a one-page risk assessment before access; measure inventory coverage gain.

**Try this next week.** Survey one business unit for AI tools in actual use, then compare to your sanctioned inventory. The unsanctioned delta is your starting risk picture.

*Load-bearing sources:* [nist-ai-rmf] NIST AI RMF 1.0 (2023); [iso-42001] ISO/IEC 42001:2023; [wef-cyber-outlook] WEF Global Cybersecurity Outlook 2026.

---

### C-10 Threat Management and Detection Engineering

**Definition.** Use threat intelligence and MITRE ATT&CK-informed detection engineering, hunting,
and purple teaming to find and close detection gaps before adversaries exploit them.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates a Security Operations Center (SOC) on vendor rules; measures alert volume; detection coverage is unmeasured against any threat model. |
| Advanced | Maps detections to prioritized ATT&CK techniques and tracks coverage; consumes threat intelligence to drive priorities; measures and works to reduce mean time to detect (MTTD). |
| Expert | Runs continuous detection engineering and hunting; validates detections through purple teaming; ties priorities to the current threat landscape (for example phishing and social engineering as dominant initial access) [enisa-threat-landscape][verizon-dbir]. |
| World-Class | Detection program is intelligence-led and self-improving; gaps are found by the team before incidents reveal them; coverage and MTTD are best-in-class and benchmarked externally. |

**Evidence signals.** Detection coverage vs prioritized ATT&CK techniques; MTTD and mean time to
contain (MTTC) trend; hunt findings that became detections; purple-team results closing gaps;
phishing-simulation outcomes informing detection priorities; declining dwell time.

**Key metrics (by ID).** M-17 Detection Coverage vs MITRE ATT&CK (leading); M-10 Phishing
Simulation Failure (Click) Rate (leading); M-01 Mean Time to Detect, MTTD (lagging); M-02 Mean
Time to Contain, MTTC (lagging).

**Anti-patterns.** Treating alert volume as a measure of effectiveness rather than coverage of
relevant techniques; deploying detections without validating them against real adversary behavior;
buying tools to fill gaps that were never mapped against a threat model.

**Practice drill (30-60 days).** Pick the ten ATT&CK techniques most relevant to your sector and
confirm with a purple-team test which ones you can actually detect.

**Try this next week.** Ask your detection team to show coverage as a percentage of prioritized
ATT&CK techniques, not as an alert count, and agree the next gap to close.

Most load-bearing citations: [enisa-threat-landscape] ENISA Threat Landscape (2025); [verizon-dbir] Verizon DBIR (2025);
[nist-csf] NIST CSF 2.0 Detect function (2024).

---

### C-11 Incident Response, Crisis and Cyber Resilience

**Definition.** Lead incident response (IR), crisis management, business continuity and disaster
recovery (BCM/DR), tabletop exercises, recovery assurance, and cyber-insurance readiness so the
enterprise withstands and recovers from disruption.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Has an IR plan and runs occasional exercises; recovery objectives exist on paper; crisis roles are not rehearsed across the executive team. |
| Advanced | Runs a regular exercise cadence with tracked action closure; aligns IR to recognized guidance (for example NIST SP 800-61 Rev. 3 mapped to CSF functions) [nist-800-61]; tests recovery against stated recovery time and recovery point objectives (RTO/RPO). |
| Expert | Integrates IR, crisis, and BCM/DR into one resilience capability; exercises with the Board and external parties; meets disclosure obligations under timelines such as the US Securities and Exchange Commission (SEC) rules [sec-cyber-disclosure]; validates cyber-insurance assumptions. |
| World-Class | Resilience is proven, not assumed: recovery is regularly demonstrated to target, crises are managed calmly across the enterprise, and the program adapts faster than the threat. |

**Evidence signals.** Exercise cadence and action-item closure; recovery-test success vs RTO/RPO;
MTTC and mean time to recover (MTTRec) trend; post-incident lessons actually implemented;
regulator and insurer interactions; Board confidence in crisis readiness.

**Key metrics (by ID).** M-18 Exercise Cadence and Action Closure (leading); M-19 Recovery Test
Success, RTO/RPO met (leading); M-01 MTTD (lagging); M-02 MTTC (lagging); M-03 Mean Time to
Recover, MTTRec (lagging).

**Anti-patterns.** Treating the IR plan as a document rather than a rehearsed capability;
exercising the technical team but never the executives who must lead a crisis; assuming backups
restore without testing recovery to target.

**Practice drill (30-60 days).** Run one executive tabletop on a realistic scenario and track
every action item to closure within the quarter.

**Try this next week.** Pick one critical system and ask for evidence of the last successful
recovery test against its RTO/RPO; if none exists, schedule it.

Most load-bearing citations: [nist-800-61] NIST SP 800-61 Rev. 3 (2025); [sec-cyber-disclosure] US SEC Cybersecurity
Disclosure Rules (2023); [cisa-cpg] CISA Cross-Sector Cybersecurity Performance Goals.

---

### C-12 Third-Party and Supply Chain Security

**Definition.** Manage third-party and supply-chain risk: vendor risk management, software bill of
materials (SBOM), software integrity and provenance, and concentration or critical-supplier risk.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a vendor inventory and sends questionnaires at onboarding; assessments are point-in-time and rarely refreshed; SBOM is not collected. |
| Advanced | Tiers vendors by criticality and assesses critical vendors on a current cycle; tracks finding closure; begins ingesting SBOMs for critical applications. |
| Expert | Manages concentration and fourth-party risk; uses SBOMs to respond fast to new component vulnerabilities; aligns to resilience obligations for critical suppliers (for example EU Digital Operational Resilience Act, DORA, expectations for financial entities) [eu-dora]. |
| World-Class | Supply-chain risk is continuously monitored and quantified; provenance and integrity are verified; the program demonstrably reduces exposure as third-party breach involvement rises across the market [verizon-dbir]. |

**Evidence signals.** Critical third-party assessment coverage; finding closure rate and time;
SBOM coverage for critical apps; concentration-risk register; demonstrated ability to identify
affected vendors quickly during a component-level incident; reduced third-party-originated events.

**Key metrics (by ID).** M-12 Critical Third-Party Assessment Coverage (leading); M-13
Third-Party Finding Closure (lagging); M-14 SBOM Coverage for Critical Apps (leading).

**Anti-patterns.** Treating an onboarding questionnaire as ongoing assurance; assessing only
direct vendors and ignoring concentration and fourth-party dependencies; collecting SBOMs but
never using them to triage new vulnerabilities.

**Practice drill (30-60 days).** Rank your vendors by business criticality and confirm the top
ten have a current assessment and an owner; close the gaps.

**Try this next week.** Ask which single supplier, if breached or unavailable, would hurt the
business most, then check when that supplier was last assessed.

Most load-bearing citations: [verizon-dbir] Verizon DBIR (2025); [eu-dora] EU DORA (2023, applies 2025);
[cis-controls] Center for Internet Security (CIS) Critical Security Controls v8.1 (2024).

---

### C-13 Governance, Risk, Compliance and Regulatory Fluency

**Definition.** Set risk appetite and tolerance, run control frameworks and the risk-management life cycle, quantify risk, drive assurance/audit, and maintain regulatory fluency. (Sector, geography, and specific-regulation detail: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maps controls to a chosen framework; tracks audit findings; knows which regimes apply (detail in Section 10). |
| Advanced | Operates a risk register with appetite and tolerance statements; runs an assurance calendar; reports key risk indicators (KRIs) to governance forums. |
| Expert | Quantifies material risks in financial terms (Factor Analysis of Information Risk, FAIR); aligns the program to the NIST Risk Management Framework (RMF); turns audit findings into systemic fixes, not point closures. |
| World-Class | Risk appetite drives investment decisions enterprise-wide; quantified exposure informs board and capital allocation choices; the CISO contributes to standards bodies and regulatory consultation, anticipating regimes before they bind and positioning the enterprise ahead of peers. |

**Evidence signals.** Documented, board-endorsed risk appetite with KRIs operating within tolerance; quantified loss exposure trended over time; declining open and overdue audit/regulatory findings; clean regulator engagements; maturity score progression. (Regime-specific obligations: see Section 10.)

**KPIs and OKRs.** M-25 KRIs Within Risk Appetite/Tolerance (lagging); M-26 Audit/Regulatory Findings and Overdue Remediation (lagging); M-24 Security Program Maturity Score (lagging); M-28 Quantified Loss Exposure ALE/FAIR (lagging); M-07 Control Coverage vs Target Framework (leading).

**Anti-patterns.** Compliance as the ceiling (passing audits while material risk goes unmanaged); risk registers that list risks but never tie to appetite or decisions; closing findings individually without fixing the systemic control gap that produced them.

**Practice drill (30-60 days).** Take your top three risks and express each as a quantified loss range (frequency x magnitude); use one to reframe a budget conversation.

**Try this next week.** Ask whether your risk appetite statement has changed a single investment decision this year. If not, it is documentation, not governance.

*Load-bearing sources:* [nist-800-37] NIST SP 800-37 Rev. 2 (RMF); [fair] Open FAIR Body of Knowledge; [nist-csf] NIST CSF 2.0 (2024). (Sector/geo regulations: see Section 10.)

---

### C-14 Metrics, KRIs and Performance Management

**Definition.** Drive outcome-driven metrics over activity counts, manage key risk and performance indicators (KRIs/KPIs), apply protection-level thinking, and run a performance cadence that proves value.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports activity metrics (scans run, tickets closed); maintains dashboards; meets reporting deadlines. |
| Advanced | Distinguishes leading from lagging indicators; sets thresholds and targets; ties select metrics to risk outcomes. |
| Expert | Runs outcome-driven metrics linked to business outcomes with protection-level agreements (PLAs) [gartner-odm]; uses KRIs to trigger action, not just to inform. |
| World-Class | Metrics drive the operating cadence and capital allocation; the board reads a stable, decision-grade scorecard; metric design influences peer and industry practice. |

**Evidence signals.** A board scorecard that drives decisions (not a data dump); KRIs with defined thresholds and owned responses; metrics surviving audit scrutiny on definition and source; demonstrable link from metric movement to risk-outcome change; maturity score trended and trusted.

**KPIs/OKRs.** M-24 Security Program Maturity Score (lagging); M-25 KRIs Within Risk Appetite/Tolerance (lagging); M-26 Audit/Regulatory Findings and Overdue Remediation (lagging).

**Anti-patterns.** Vanity metrics that show effort but not risk reduction; dashboard sprawl with no owned action thresholds; redefining or cherry-picking metrics so the trend always looks good, eroding board trust.

**Practice drill (30-60 days).** Replace one activity metric in your board pack with an outcome-driven metric tied to a business consequence; attach a threshold and a named owner.

**Try this next week.** Review your last board pack and mark each metric as activity or outcome. If most are activity, you are reporting effort, not protecting value.

*Load-bearing sources:* [gartner-odm] Gartner Outcome-Driven Metrics (public, 2023); [nist-csf] NIST CSF 2.0 (2024); [fair] Open FAIR Body of Knowledge.

---

## 4) Crosswalk Tables

**Crosswalk Integrity Protocol applied.** Each row is tagged with **Confidence** (High/Medium/Low) and a **Provenance** tag, either **[Public-documented]** (the cited source itself states the link or the construct is the same named concept) or **[Inferred]** (a thematic mapping made by this framework). These are orthogonal: an obvious mapping can be High confidence yet still [Inferred] because the source publishes no CISO-competency crosswalk. Where a framework does not publicly cover a competency, the row is marked Low or "gap" rather than forced.

### Table A: Competency to Korn Ferry Leadership Architect (public structure) [korn-ferry]

Mapped at the Factor level (Thought, Results, People, Self). The 38 proprietary competency definitions are not reproduced. ([korn-ferry] is the sole public source for this crosswalk.) **Blanket rationale:** Korn Ferry publishes the 4-Factor public structure but no public CISO-competency mapping; rows below are inferred by thematic correspondence and are High confidence where the factor fit is unambiguous.

| ID | Korn Ferry Factor | Confidence | Provenance |
|----|-------------------|------------|------------|
| C-01 | Thought (strategic) | High | [Inferred] |
| C-02 | Results / Thought | High | [Inferred] |
| C-03 | People | High | [Inferred] |
| C-04 | People / Self | High | [Inferred] |
| C-05 | Thought (technical) | Medium | [Inferred] |
| C-06 | Thought (technical) | Medium | [Inferred] |
| C-07 | Thought / Results | Medium | [Inferred] |
| C-08 | Thought / Results | Medium | [Inferred] |
| C-09 | Thought (strategic) | Medium | [Inferred] |
| C-10 | Results | Medium | [Inferred] |
| C-11 | Results / Self (composure) | High | [Inferred] |
| C-12 | Results / People | Medium | [Inferred] |
| C-13 | Thought / Results | High | [Inferred] |
| C-14 | Results | High | [Inferred] |

**Load-bearing citations:** [korn-ferry] Korn Ferry Leadership Architect public structure (4 Factors, 12 Clusters, 38 Competencies), 2026 access (sole public source for this crosswalk).

### Table B: Competency to Spencer Stuart public CISO themes [spencer-stuart]

Mapped to Spencer Stuart's publicly documented themes (strategy, communication, collaboration, influence, board interaction, convergence of information-risk and security leadership). The Builder/Scaler/Turnaround archetypes are not used. **Blanket rationale:** Spencer Stuart publishes role themes, not a competency crosswalk; rows are inferred by thematic correspondence.

| ID | Spencer Stuart theme | Confidence | Provenance |
|----|----------------------|------------|------------|
| C-01 | Strategy | High | [Inferred] |
| C-02 | Strategy / convergence of risk and security | High | [Inferred] |
| C-03 | Communication / board interaction / influence | High | [Inferred] |
| C-04 | Collaboration / leadership | High | [Inferred] |
| C-05 | Convergence of risk and security | Medium | [Inferred] |
| C-06 | Convergence of risk and security | Low | [Inferred] |
| C-07 | Collaboration (with engineering) | Medium | [Inferred] |
| C-08 | Convergence of risk and security | Medium | [Inferred] |
| C-09 | Strategy (emerging risk) | Medium | [Inferred] |
| C-10 | Convergence of risk and security | Low | [Inferred] |
| C-11 | Board interaction / crisis leadership | High | [Inferred] |
| C-12 | Collaboration / convergence of risk and security | Medium | [Inferred] |
| C-13 | Convergence of risk and security / board interaction | High | [Inferred] |
| C-14 | Communication / board interaction | High | [Inferred] |

**Load-bearing citations:** [spencer-stuart] Spencer Stuart public CISO-role write-ups on board readiness and the convergence of information-risk and security leadership, 2026 access (sole public source for this crosswalk).

### Table C: Competency to Gartner public constructs [gartner-odm]

Mapped to Outcome-Driven Metrics (ODM), Protection-Level Agreements (PLAs), and published top-performer CISO-effectiveness behaviors. **Blanket rationale:** Gartner publishes the ODM/PLA constructs and effectiveness behaviors; the per-competency assignment is inferred by thematic correspondence.

| ID | Gartner construct | Confidence | Provenance |
|----|-------------------|------------|------------|
| C-01 | ODM / PLA (strategy to outcomes) | High | [Inferred] |
| C-02 | ODM (spend-to-outcome) | High | [Inferred] |
| C-03 | Top-performer stakeholder behaviors (engage ~3x non-IT) | High | [Public-documented] |
| C-04 | Top-performer behaviors (reserve development time, ~69%) | Medium | [Inferred] |
| C-05 | PLA (protection levels) | Medium | [Inferred] |
| C-06 | PLA (protection levels) | Medium | [Inferred] |
| C-07 | ODM / PLA | Medium | [Inferred] |
| C-08 | PLA (data protection levels) | Medium | [Inferred] |
| C-09 | ODM (emerging risk to outcome) | Low | [Inferred] |
| C-10 | ODM (detection outcomes) | Medium | [Inferred] |
| C-11 | PLA / ODM (resilience outcomes) | High | [Inferred] |
| C-12 | ODM / PLA (third-party outcomes) | Medium | [Inferred] |
| C-13 | ODM / PLA (risk-to-outcome) | High | [Inferred] |
| C-14 | ODM and PLA (the core construct) | High | [Public-documented] |

**Load-bearing citations:** [gartner-odm] Gartner ODM/PLA glossary and 2023 CISO-effectiveness press release (69% reserve development time; ~3x non-IT stakeholder engagement), 2026 access (sole public source for this crosswalk).

### Table D: Competency to standards and authority frameworks

Mapped to NIST NICE [nist-nice], ISO/IEC 27001/27002 themes [iso-27001][iso-27002], COBIT 2019 [cobit], CIS Controls v8.1 [cis-controls], and ENISA/CISA playbooks [enisa-threat-landscape][cisa-ztmm][cisa-cpg]. Each competency is mapped to its 2-4 most relevant frameworks; thin-coverage cells are marked "gap." Acronyms: National Initiative for Cybersecurity Education (NICE); Control Objectives for Information and Related Technologies (COBIT); Center for Internet Security (CIS); European Union Agency for Cybersecurity (ENISA); Cybersecurity and Infrastructure Security Agency (CISA); information security management system (ISMS); Zero Trust Maturity Model (ZTMM); knowledge and skill statements (KSAs); incident response (IR).

| ID | Primary framework anchors | Confidence | Provenance |
|----|---------------------------|------------|------------|
| C-01 | COBIT EDM/APO [cobit]; ISO 27001 ISMS [iso-27001] | High | [Inferred] |
| C-02 | COBIT APO (portfolio/budget) [cobit] | Medium | [Inferred] |
| C-03 | COBIT EDM (stakeholder) [cobit]; NICE oversight roles [nist-nice] | Medium | [Inferred] |
| C-04 | NICE workforce roles/KSAs [nist-nice]; ISO 27002 People theme [iso-27002] | High | [Public-documented] |
| C-05 | ISO 27002 Technological [iso-27002]; CIS Controls [cis-controls]; CISA ZTMM [cisa-ztmm] | High | [Public-documented] |
| C-06 | CIS Controls [cis-controls]; ISO 27002 Technological [iso-27002] | High | [Inferred] |
| C-07 | CIS Control 16 (App Software Security) [cis-controls]; ISO 27002 [iso-27002] | High | [Public-documented] |
| C-08 | ISO 27002 (data/crypto) [iso-27002]; CIS Control 3 (Data Protection) [cis-controls] | High | [Public-documented] |
| C-09 | gap (thin in [nist-nice]-[cis-controls]/[cisa-ztmm]-[enisa-threat-landscape]; see [nist-ai-rmf]/[iso-42001] in Section 10) | Low | [Inferred] |
| C-10 | CIS Controls 8/13 [cis-controls]; ENISA Threat Landscape [enisa-threat-landscape] | High | [Public-documented] |
| C-11 | CIS Control 17 (IR Management) [cis-controls]; CISA CPGs [cisa-cpg] | High | [Public-documented] |
| C-12 | CIS Control 15 (Service Provider Mgmt) [cis-controls]; ISO 27002 supplier [iso-27002] | High | [Public-documented] |
| C-13 | ISO 27001 ISMS [iso-27001]; COBIT MEA [cobit]; CISA CPGs [cisa-cpg] | High | [Public-documented] |
| C-14 | COBIT MEA (monitor/evaluate) [cobit]; CISA CPGs [cisa-cpg] | Medium | [Inferred] |

**Load-bearing citations:** [cis-controls] CIS Controls v8.1, 2024; [iso-27002] ISO/IEC 27002:2022 (93 controls, 4 themes); [cobit] ISACA COBIT 2019 (40 objectives, 5 domains); [nist-nice] NIST NICE SP 800-181 Rev. 1, 2020; [cisa-cpg] CISA Cross-Sector Cybersecurity Performance Goals, 2022.
