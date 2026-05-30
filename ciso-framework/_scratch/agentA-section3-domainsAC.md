## 3) CISO Competency Framework (Domains A and C)

This block develops seven competencies: four from Domain A (Business and Leadership) and three
from Domain C (Operations and Resilience). Each entry gives a definition, four proficiency levels
(Practitioner, Advanced, Expert, World-Class), evidence signals, key metrics by registry ID
(leading vs lagging), competency-specific anti-patterns, a practice drill, and a coaching callout.
Metrics are referenced by ID only; full definitions live in Section 7. Acronyms are expanded on
first use within this block.

---

### C-01 Enterprise Security Strategy and Roadmapping

**Definition.** Set a multi-year security strategy tied to business strategy and risk appetite,
then sequence it into a fundable, measurable roadmap that survives leadership and budget cycles.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a control-coverage view against a named framework (for example NIST Cybersecurity Framework, CSF) [S1]; builds an annual plan, but it is mostly a project list rather than a strategy tied to business outcomes. |
| Advanced | Links each roadmap theme to a business driver and a stated risk-appetite statement; sequences initiatives into 12-to-36-month horizons with funding asks and dependency mapping. |
| Expert | Runs the strategy as a portfolio with explicit trade-offs (build vs buy, accept vs treat); re-baselines when business strategy shifts; defends the roadmap to the Board with scenario options, not a single plan. |
| World-Class | Strategy is indistinguishable from enterprise strategy: security is a named enabler of new markets, products, and mergers and acquisitions (M&A); the roadmap anticipates regulatory and threat-landscape shifts [S25][S29] and is adopted by peers as a reference model. |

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

Most load-bearing citations: [S1] NIST CSF 2.0 (2024); [S25] ENISA Threat Landscape (2025);
[S29] WEF Global Cybersecurity Outlook (2026).

---

### C-02 Business and Financial Acumen

**Definition.** Run security as a value-and-risk portfolio: budgeting, unit economics, value
realization, and risk-based investment trade-offs framed in business and financial terms.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Builds and tracks a security budget; explains spend by category; reports activity (tools bought, projects done) rather than value delivered. |
| Advanced | Ties spend to risk reduction; uses spend efficiency benchmarks and presents cost per unit of risk reduced; defends asks with return-on-control logic, not fear. |
| Expert | Quantifies loss exposure (for example annualized loss expectancy, ALE, via Factor Analysis of Information Risk, FAIR) [S15] and uses it to prioritize investment; runs trade-off conversations in the language of the Chief Financial Officer. |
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

Most load-bearing citations: [S15] FAIR / Open FAIR (Open Group; FAIR Institute);
[S34] Gartner Outcome-Driven Metrics and CISO effectiveness (public, 2023).

---

### C-03 Stakeholder Influence and Board Communication

**Definition.** Earn trust and drive decisions with the Board, executive leadership team,
regulators, and customers through clear risk narratives and durable influence.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Reports to the Board with status and heat-maps; communication is technical and reactive; influence depends on being asked. |
| Advanced | Frames cyber as business risk using a consistent narrative; tailors the message to each audience; uses board-oriented guidance (for example the National Association of Corporate Directors and Internet Security Alliance, NACD/ISA, cyber-risk oversight principles, or the UK National Cyber Security Centre, NCSC, board toolkit) [S26][S27] to structure engagement. |
| Expert | Shapes decisions ahead of the meeting through pre-wires and one-on-ones; presents options with recommendations and clear residual risk; trusted as an advisor across non-security executives. |
| World-Class | Sets the enterprise risk conversation; the Board seeks the CISO's view on strategy and crises; influence extends to regulators, customers, and peers. Top performers engage markedly more non-IT than IT stakeholders [S34]. |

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

Most load-bearing citations: [S26] UK NCSC Cyber Security Toolkit for Boards; [S27] NACD/ISA
Director's Handbook on Cyber-Risk Oversight (2023); [S34] Gartner CISO effectiveness (2023).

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
| Expert | Embeds security accountability into business units via security champions; manages skills gaps against workforce evidence [S31]; talent brand attracts and retains specialists; low time-to-hire for critical roles. |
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

Most load-bearing citations: [S31] ISC2 Cybersecurity Workforce Study (2025); [S9] NIST NICE
Workforce Framework (SP 800-181 Rev. 1). Operating-model detail: see Section 9.

---

### C-10 Threat Management and Detection Engineering

**Definition.** Use threat intelligence and MITRE ATT&CK-informed detection engineering, hunting,
and purple teaming to find and close detection gaps before adversaries exploit them.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Operates a Security Operations Center (SOC) on vendor rules; measures alert volume; detection coverage is unmeasured against any threat model. |
| Advanced | Maps detections to prioritized ATT&CK techniques and tracks coverage; consumes threat intelligence to drive priorities; measures and works to reduce mean time to detect (MTTD). |
| Expert | Runs continuous detection engineering and hunting; validates detections through purple teaming; ties priorities to the current threat landscape (for example phishing and social engineering as dominant initial access) [S25][S30]. |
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

Most load-bearing citations: [S25] ENISA Threat Landscape (2025); [S30] Verizon DBIR (2025);
[S1] NIST CSF 2.0 Detect function (2024).

---

### C-11 Incident Response, Crisis and Cyber Resilience

**Definition.** Lead incident response (IR), crisis management, business continuity and disaster
recovery (BCM/DR), tabletop exercises, recovery assurance, and cyber-insurance readiness so the
enterprise withstands and recovers from disruption.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Has an IR plan and runs occasional exercises; recovery objectives exist on paper; crisis roles are not rehearsed across the executive team. |
| Advanced | Runs a regular exercise cadence with tracked action closure; aligns IR to recognized guidance (for example NIST SP 800-61 Rev. 3 mapped to CSF functions) [S4]; tests recovery against stated recovery time and recovery point objectives (RTO/RPO). |
| Expert | Integrates IR, crisis, and BCM/DR into one resilience capability; exercises with the Board and external parties; meets disclosure obligations under timelines such as the US Securities and Exchange Commission (SEC) rules [S20]; validates cyber-insurance assumptions. |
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

Most load-bearing citations: [S4] NIST SP 800-61 Rev. 3 (2025); [S20] US SEC Cybersecurity
Disclosure Rules (2023); [S24] CISA Cross-Sector Cybersecurity Performance Goals.

---

### C-12 Third-Party and Supply Chain Security

**Definition.** Manage third-party and supply-chain risk: vendor risk management, software bill of
materials (SBOM), software integrity and provenance, and concentration or critical-supplier risk.

**Proficiency levels.**

| Level | Observable behaviors |
|-------|----------------------|
| Practitioner | Maintains a vendor inventory and sends questionnaires at onboarding; assessments are point-in-time and rarely refreshed; SBOM is not collected. |
| Advanced | Tiers vendors by criticality and assesses critical vendors on a current cycle; tracks finding closure; begins ingesting SBOMs for critical applications. |
| Expert | Manages concentration and fourth-party risk; uses SBOMs to respond fast to new component vulnerabilities; aligns to resilience obligations for critical suppliers (for example EU Digital Operational Resilience Act, DORA, expectations for financial entities) [S17]. |
| World-Class | Supply-chain risk is continuously monitored and quantified; provenance and integrity are verified; the program demonstrably reduces exposure as third-party breach involvement rises across the market [S30]. |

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

Most load-bearing citations: [S30] Verizon DBIR (2025); [S17] EU DORA (2023, applies 2025);
[S14] Center for Internet Security (CIS) Critical Security Controls v8.1 (2024).
