## 3) CISO Competency Framework (Domains B and D)

### C-05 Security Architecture and Zero Trust

**Definition.** Architect identity-centric, segmented, defensible systems across identity, network, data, and endpoint on a zero-trust (never-trust, always-verify) trajectory.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains current-state architecture diagrams; enforces baseline controls (multi-factor authentication (MFA), segmentation); applies reference patterns from others. |
| Advanced | Defines target-state reference architecture; runs an architecture review board; sequences zero-trust pillars against a maturity model. |
| Expert | Drives identity-centric redesign enterprise-wide; ties architecture decisions to risk appetite and unit cost; retires legacy trust assumptions. |
| World-Class | Sets architecture doctrine adopted across business units and partners; shapes vendor roadmaps and external reference models; architecture becomes a market differentiator. |

**Evidence signals.** Approved target-state architecture with funded sequencing; zero-trust maturity progression against CISA's five pillars [S23]; reduced lateral-movement findings in red-team reports; control-coverage gains against framework targets; board-noted resilience improvements.

**KPIs and objectives and key results (OKRs).** M-07 Control Coverage vs Target Framework (leading); M-08 MFA/Phishing-Resistant Auth Coverage (leading); M-04 Critical/High Vulnerability SLA Compliance (leading); M-09 Privileged Access Review Completion (leading); M-05 Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Buying zero-trust tools without retiring implicit trust (flat networks behind new logins); treating architecture as a static diagram refreshed annually rather than a living control; perimeter-only thinking that ignores identity and data planes.

**Practice drill (30-60 days).** Pick one crown-jewel system; map its full trust chain; remove one standing implicit-trust assumption (e.g., enforce phishing-resistant MFA on its admin path).

**Try this next week.** Pull your last red-team report and circle every finding that exploited implicit trust. That list is your zero-trust backlog, ranked.

*Load-bearing sources:* [S23] CISA Zero Trust Maturity Model v2.0 (2023); [S1] NIST CSF 2.0 (2024); [S14] CIS Controls v8.1 (2024); [S5] NIST SP 800-160 Vol. 1 Rev. 1, systems security engineering (2022).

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

*Load-bearing sources:* [S1] NIST CSF 2.0 (2024); [S14] CIS Controls v8.1 (2024); [S10] ISO/IEC 27001:2022.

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

**Evidence signals.** Falling escaped-defect and recurrence rates; high gate pass rates without bypass; shrinking time-to-remediate for critical app vulnerabilities; developer-satisfaction with security tooling; mapping to NIST Secure Software Development Framework practices [S7].

**KPIs/OKRs.** M-04 Critical/High Vulnerability SLA Compliance (leading); M-16 IaC Policy-as-Code Pass Rate (leading); M-14 SBOM Coverage for Critical Apps (leading); M-05 Mean Time to Remediate Critical Vulns (lagging).

**Anti-patterns.** Gate theater: scans that warn but never block, so risk ships anyway; dumping raw tool output on developers without triage or context; treating AppSec as a pre-release checkpoint instead of a pipeline property.

**Practice drill (30-60 days).** Threat-model one new feature with its development team before code is written; convert the top finding into a reusable guardrail, not a one-off fix.

**Try this next week.** Check how many of last quarter's security gate alerts were dismissed or bypassed. A high bypass rate means your gates are noise, not control.

*Load-bearing sources:* [S7] NIST SP 800-218 SSDF v1.1 (2022); [S1] NIST CSF 2.0 (2024); [S14] CIS Controls v8.1 (2024).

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

*Load-bearing sources:* [S11] ISO/IEC 27002:2022; [S3] NIST SP 800-53 Rev. 5; [S1] NIST CSF 2.0 (2024).

---

### C-09 Emerging Technology and AI Security

**Definition.** Assure artificial intelligence (AI) and large language model (LLM) and emerging technology: model and data-pipeline risk, AI assurance and red-teaming, and AI governance and policy. (AI regulation detail: see Section 10.)

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains an inventory of AI/model use; sets baseline acceptable-use policy; reviews vendor AI claims. |
| Advanced | Runs risk and impact assessments on AI use-cases; secures the data and model pipeline; red-teams high-impact models for misuse and leakage. |
| Expert | Operationalizes AI governance aligned to a recognized framework [S8][S12]; gates deployment on assurance evidence; manages model drift and supply-chain provenance. |
| World-Class | Enables safe AI velocity at enterprise scale with continuous assurance and monitoring; shapes external AI-security standards and red-team methods; trusted, well-governed AI becomes a board-level business advantage and a customer-trust signal. |

**Evidence signals.** High sanctioned-model inventory coverage (low shadow AI); completed risk assessments for deployed use-cases; red-team findings remediated before launch; AI governance board operating with documented decisions; alignment to NIST AI RMF [S8] and ISO/IEC 42001 [S12] (see Section 10 for regulatory specifics).

**KPIs/OKRs.** M-22 Sanctioned AI/Model Inventory Coverage (leading); M-23 AI Risk/Impact Assessment Completion (leading); M-04 Critical/High Vulnerability SLA Compliance (leading); M-09 Privileged Access Review Completion (leading).

**Anti-patterns.** Banning AI on paper while shadow AI proliferates unmeasured; treating AI risk as model accuracy only, ignoring data leakage, prompt injection, and provenance; one-time approval with no monitoring for drift or misuse.

**Practice drill (30-60 days).** Stand up a lightweight AI intake: every new AI use-case gets a one-page risk assessment before access; measure inventory coverage gain.

**Try this next week.** Survey one business unit for AI tools in actual use, then compare to your sanctioned inventory. The unsanctioned delta is your starting risk picture.

*Load-bearing sources:* [S8] NIST AI RMF 1.0 (2023); [S12] ISO/IEC 42001:2023; [S29] WEF Global Cybersecurity Outlook 2026.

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

*Load-bearing sources:* [S2] NIST SP 800-37 Rev. 2 (RMF); [S15] Open FAIR Body of Knowledge; [S1] NIST CSF 2.0 (2024). (Sector/geo regulations: see Section 10.)

---

### C-14 Metrics, KRIs and Performance Management

**Definition.** Drive outcome-driven metrics over activity counts, manage key risk and performance indicators (KRIs/KPIs), apply protection-level thinking, and run a performance cadence that proves value.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports activity metrics (scans run, tickets closed); maintains dashboards; meets reporting deadlines. |
| Advanced | Distinguishes leading from lagging indicators; sets thresholds and targets; ties select metrics to risk outcomes. |
| Expert | Runs outcome-driven metrics linked to business outcomes with protection-level agreements (PLAs) [S34]; uses KRIs to trigger action, not just to inform. |
| World-Class | Metrics drive the operating cadence and capital allocation; the board reads a stable, decision-grade scorecard; metric design influences peer and industry practice. |

**Evidence signals.** A board scorecard that drives decisions (not a data dump); KRIs with defined thresholds and owned responses; metrics surviving audit scrutiny on definition and source; demonstrable link from metric movement to risk-outcome change; maturity score trended and trusted.

**KPIs/OKRs.** M-24 Security Program Maturity Score (lagging); M-25 KRIs Within Risk Appetite/Tolerance (lagging); M-26 Audit/Regulatory Findings and Overdue Remediation (lagging).

**Anti-patterns.** Vanity metrics that show effort but not risk reduction; dashboard sprawl with no owned action thresholds; redefining or cherry-picking metrics so the trend always looks good, eroding board trust.

**Practice drill (30-60 days).** Replace one activity metric in your board pack with an outcome-driven metric tied to a business consequence; attach a threshold and a named owner.

**Try this next week.** Review your last board pack and mark each metric as activity or outcome. If most are activity, you are reporting effort, not protecting value.

*Load-bearing sources:* [S34] Gartner Outcome-Driven Metrics (public, 2023); [S1] NIST CSF 2.0 (2024); [S15] Open FAIR Body of Knowledge.
