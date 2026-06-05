# The World-Class CIO Competency Framework
## Part 3 of 3: Plans, Toolkits and References (Sections 8 to 14, plus Limitations)

Version v1.0. Date 2026-05-29. Section 14 lists every source cited across the three parts. The closing Limitations and Confidence note states what to verify before board use.

---

## 8) 90/180-Day Capability Plan

This plan turns the competency model into a sequenced agenda for a CIO entering or resetting a mandate. It assumes the federated/hybrid reference operating model and a balanced run-the-business and transform-the-business posture. Calibrate the pace to your context: a turnaround compresses it, a stable estate lets you invest earlier in transformation.

### Quick wins (first 30 days)
Spend the first month listening and instrumenting, not restructuring. Concrete moves:
- Run a structured listening tour: CEO, CFO, every business-unit leader, the CISO, the CDO/CAIO, and your direct reports. Capture each stakeholder's definition of success and their single biggest frustration with IT.
- Stand up a baseline scorecard from data you already have: IT spend as a share of revenue (M-01), the run/grow/transform split (M-02), service availability and major-incident trend (M-20, M-22), and current business-partner sentiment (M-31). A rough baseline beats a perfect one delayed.
- Triage the live risk and delivery picture: open audit and regulator findings (M-26), at-risk major programs, and any operational-resilience gaps (M-27).
- Deliver one visible reliability or experience improvement that the business already feels, to buy credibility for the harder work ahead.

### Foundational enablers (by day 60)
- Publish a value-and-cost transparency view framed in TBM [7] and FinOps [8] terms, connecting spend to services and outcomes (M-01, M-02, M-03). This is the spine of every later board conversation (see Section 11).
- Establish decision rights and an investment/portfolio intake so demand is prioritized, not absorbed (C-13). Calibrate the portfolio against the run/grow/transform target you will defend with the CFO (M-02).
- Confirm the architecture and technical-debt baseline (C-05), the application-estate map (C-07), and the data/AI inventory with its governance coverage (M-13, M-14).
- Set the operating rhythm and reporting cadence below. Name accountable owners for each competency domain.

### Systemic changes (90 and 180 days), as a numbered action plan
1. **Reset the operating model toward product and platform** where value density is highest, keeping plan-build-run where it still fits (C-09; pattern trade-offs in Section 9). Stand up the first two or three durable product teams with named business owners.
2. **Rebalance the portfolio** to the agreed run/grow/transform mix (M-02) and kill or descope low-value work, redirecting funding to the bets on the roadmap (C-01, M-08).
3. **Launch a modernization and rationalization wave**: a prioritized application-retirement and technical-debt program (M-10, M-11) with funding ring-fenced so it survives the next budget cycle.
4. **Industrialize delivery and reliability**: instrument the DORA (DevOps, Four Keys) metrics (M-15 to M-18), set experience-level alongside service-level targets (M-21), and close the highest-severity resilience gaps to RTO/RPO (M-27).
5. **Move AI from pilots to governed value**: a tiered AI use-case inventory under formal governance (M-14, C-08) with two or three use cases instrumented for realized ROI (M-09), aligned to the regulatory obligations in Section 10.
6. **Re-architect the sourcing mix** (FTE, managed services, automation) to the target balance (M-25) and renegotiate the vendor scorecard against contracted value (M-24, C-11).
7. **Execute the talent plan** below: close the most acute critical-skills and succession gaps (M-30) and act on the engagement and regretted-attrition signal (M-29).

### Stakeholder map
| Stakeholder | What they need from you | Primary signal |
|-------------|-------------------------|----------------|
| Board / technology committee | Risk assurance, value story, digital-ambition trajectory | M-26, M-03, M-27 |
| CEO | Strategy enablement, growth bets, credible delivery | M-08, M-07 |
| CFO | Cost transparency, benefits proof, portfolio discipline | M-01, M-02, M-03 |
| Business-unit leaders | Responsiveness, partnership, outcomes | M-31, M-21 |
| CISO (peer or report) | Aligned risk posture, resilience investment | M-28, M-27 |
| CDO / CAIO | Governed data and AI foundation | M-13, M-14 |
| CHRO | Workforce, skills, org design | M-29, M-30 |

### Operating rhythm and reporting cadence
- **Weekly:** leadership team on delivery flow, incidents, and at-risk programs.
- **Monthly:** business-relationship reviews with each unit (demand, satisfaction, value); a financial and portfolio review with finance.
- **Quarterly:** board or technology-committee update (Section 11), a portfolio re-prioritization, and a resilience/risk review.
- **CEO/CFO:** a standing monthly CEO touchpoint and a monthly CFO review of spend, benefits realization (M-03), and the run/grow/transform trajectory (M-02), feeding the quarterly board deck.

### Investment and portfolio calibration
Anchor the portfolio to a defensible spend envelope (M-01) and a target run/grow/transform split (M-02), then prove benefits against approved cases (M-03) and report risk-adjusted portfolio return (M-04). Shift the mix toward grow and transform only as reliability and cost discipline earn the headroom.

### Talent actions
Map critical roles and successor readiness (M-30) against the target operating model, act fast on regretted attrition (M-29), and open the highest-leverage hires (product leadership, platform engineering, data and AI) early, since they gate everything in the numbered plan above (C-14).

---

## 9) Operating Model Patterns and Benchmarks

This section owns the operating-model benchmark detail that C-09 cross-references. It covers the structural patterns, the delivery-model shift, decision rights, and the budget and team benchmarks a CIO is expected to defend.

### Structural patterns and trade-offs
| Pattern | Strength | Weakness | Best fit |
|---------|----------|----------|----------|
| Centralized | Scale economies, standards, control, easier compliance | Slow to local needs, can become an order-taker bottleneck | Cost-led mandates, heavy regulation, shared-service core |
| Federated (hybrid) | Balances enterprise standards with local autonomy | Ambiguous decision rights if RACI is weak | The reference default for most multi-unit enterprises |
| Business-unit-aligned | Maximum responsiveness and business ownership | Duplication, fragmented estate, weak leverage | Diversified groups with very different unit economics |
| Product-and-platform | Durable teams, fast flow, clear ownership of outcomes | Demands platform investment and culture change | Digital-intensive businesses; the modern target state |

The federated/hybrid model is the working default (see Section 8). Most enterprises run a blend: a centralized platform and standards core with federated or product-aligned delivery at the edge. MIT CISR's operating-model and "Future Ready" research frames this archetype choice and the pathways between them [20].

### Plan-build-run vs the product operating model (both views)
- **Plan-build-run (project-centric):** funds and staffs temporary projects, hands work to a separate run organization. Strong for discrete, bounded change and traditional capital governance; weak on continuity, ownership, and flow.
- **Product operating model:** funds durable, business-owned products end to end, with platform teams providing self-service capability. Strong on flow, ownership, and outcomes; demands platform investment, a funding model that survives annual cycles, and a culture shift (C-09).
- **Practical implication:** few enterprises flip wholesale. The defensible move is selective: product-and-platform where value density and change rate are high, plan-build-run where work is bounded and stable. State which model governs which estate, and instrument the shift with the DORA (DevOps, Four Keys) metrics (M-15 to M-19).

### RACI, spans and layers
Make decision rights explicit (architecture standards, investment approval, vendor selection, data and AI governance) using a RACI that names a single accountable owner per decision; ambiguity here is the most common failure of the federated model. On structure, the working heuristic is to widen managerial spans of control and reduce layers between the CIO and the engineer (commonly toward the mid-single-digits in layer count for mid-to-large IT organizations), favoring durable teams over deep hierarchies. Treat specific span and layer targets as design choices, not universal benchmarks. [UNVERIFIED - confirm before use]

### Budget and team benchmarks
Present all of these as ranges and confirm exact figures against the current source before board use.
- **IT spend as a share of revenue (M-01):** varies widely by sector, commonly low single digits in asset-heavy industries and higher in information-intensive sectors such as financial services, software, and technology. Use peer-set and sector benchmarks rather than a single cross-industry number, and treat any precise public figure as directional. [40][48] [UNVERIFIED - confirm exact public range before board use]
- **Run/grow/transform split (M-02):** the persistent pattern is that the majority of spend remains run (keep-the-lights-on), with the strategic objective to shift share toward grow and transform over time. Set your own target and trend it; do not anchor to a fixed cross-industry ratio. [48] [UNVERIFIED - confirm exact split before board use]
- **FTE-to-contractor ratio:** a deliberate balance of permanent staff for core capability and contingent labor for flex and specialist scarcity; the right ratio is mandate-specific. Trend it as a sourcing-mix signal (M-25). [UNVERIFIED]
- **Sourcing mix (FTE / managed services / automation):** the structural shift is from staff augmentation toward managed services and as-a-service, with automation absorbing repeatable work. The ISG Index tracks this market trend toward managed and as-a-service sourcing; use it directionally rather than for a specific dollar figure [41]. Govern the mix as M-25 and vendor value as M-24.
- **Cloud cost efficiency:** self-reported cloud waste sits in roughly the 27-32% range in recent industry surveys, which is why FinOps optimization is a standing priority (M-06) [42][49]. Confirm the exact figure before board use.

Load-bearing citations: MIT Sloan CISR, operating-model archetypes and Future Ready research, accessed 2026-05-29 [20]; ISG, ISG Index sourcing benchmark, accessed 2026-05-29 [41]; Flexera, State of the Cloud 2025, accessed 2026-05-29 [42]; TBM Council, State of TBM, accessed 2026-05-29 [48].

---

## 10) Sector and Geography Modifiers

This section owns the regulation catalogue that C-13 cross-references. The 14 competencies are stable across contexts; what changes is the weighting and the regulatory load. Below, what tightens or loosens by sector, then the regulatory modifiers with status and dates.

### What tightens or loosens by sector
- **Financial services:** resilience, third-party risk, and governance tighten hardest. EU DORA (Digital Operational Resilience Act) [25] sets ICT resilience and concentration-risk obligations; cyber and audit scrutiny is intense (C-12, C-13). Innovation continues but inside heavy control.
- **Healthcare and life sciences:** privacy, security, and data interoperability dominate. HIPAA [28] governs health-data privacy and security; US interoperability and info-blocking rules [29] push data sharing. Validation and patient safety raise the change-control bar (C-10, C-12).
- **Critical infrastructure and OT:** availability, safety, and network-and-information-system security tighten. NIS2 [26] expands in-scope sectors and management accountability in the EU; IT/OT convergence raises resilience stakes (C-12, M-27). Change is conservative by design.
- **Retail and consumer:** payment-data security and digital experience lead. PCI DSS v4.0.1 [30] governs cardholder data; accessibility and customer experience are competitive and legal pressures (C-10, C-08).
- **Manufacturing:** OT security, supply-chain data, and platform standardization matter most; modernization of legacy and ERP estates is the recurring program (C-07). Resilience of connected operations rises with digitization.
- **Public sector:** procurement rules, accessibility, and sovereignty tighten. Accessibility obligations (Section 508 [33], ADA Title II [34] in the US) and cloud-authorization regimes (such as FedRAMP [35] in the US) apply; transformation pace is governance-bound (C-13).

### Regulatory modifiers (status and dates)
- **EU AI Act (Regulation (EU) 2024/1689) [23]:** phased application. In force 1 August 2024; prohibited-practice bans apply since 2 February 2025; general-purpose AI (GPAI) obligations since 2 August 2025. The high-risk timeline has been deferred by the "Digital Omnibus" [50] (European Commission proposal 19 November 2025; provisional Council and Parliament agreement 7 May 2026): standalone Annex III high-risk obligations move from 2 August 2026 to 2 December 2027, and high-risk AI embedded in regulated products (Annex I) to 2 August 2028. As of 2026-05-29 this deferral is provisional, pending formal adoption and publication in the Official Journal, so confirm the final text before relying on the 2 December 2027 date. [UNVERIFIED - confirm final adoption before use]
- **GDPR (Regulation (EU) 2016/679) [24]:** the EU data-protection baseline, applicable since 25 May 2018. Governs personal-data processing across all sectors operating in the EU.
- **EU DORA (Digital Operational Resilience Act, Regulation (EU) 2022/2554) [25]:** applies since 17 January 2025 to EU financial entities and their ICT third-party providers. ICT risk management, incident reporting, resilience testing, and third-party oversight.
- **NIS2 Directive (Directive (EU) 2022/2555) [26]:** transposition deadline was 17 October 2024, but uptake is uneven across member states (some still transposing through 2025, with infringement procedures opened). Expands cybersecurity obligations and management accountability across more sectors.
- **US SEC cybersecurity disclosure rules [27]:** effective 5 September 2023. Form 8-K Item 1.05 requires disclosure of a material cyber incident within four business days; Regulation S-K Item 106 requires annual disclosure of risk management, strategy, and governance.
- **Digital accessibility:** the EU Accessibility Act (Directive (EU) 2019/882) [31] applies from 28 June 2025; WCAG 2.2 is the current W3C Recommendation [32]; US Section 508 [33] governs federal ICT; ADA Title II's 2024 web rule [34] phases in for state and local government (large entities by about 24 April 2026).
- **PCI DSS v4.0.1 [30]:** current (June 2024); the future-dated v4.0 requirements became mandatory on 31 March 2025. Applies wherever cardholder data is handled.
- **HIPAA [28] and US health interoperability [29]:** HIPAA Privacy and Security Rules govern health data (a Security Rule strengthening was proposed but not final as of 2026-05-29); HTI-1, info-blocking enforcement, and TEFCA drive interoperability.
- **Data residency and sovereignty [36]:** a multi-jurisdiction concern shaping cloud and data-platform choices; treat the EU data-strategy framing as orientation and localize the analysis per jurisdiction.

### UK and APAC highlights
The UK operates UK GDPR alongside domestic data-protection reform that has moved through successive bills aimed at simplification; confirm the specific instrument and its status before reliance [UNVERIFIED - confirm before use]. Across APAC, the broad trend is toward stronger data-protection regimes and data-localization requirements in several major economies; treat this as a directional planning signal and localize per country rather than assuming a single standard [UNVERIFIED - confirm before use].

Load-bearing citations: EU AI Act implementation timeline, accessed 2026-05-29 [23]; EU DORA (Digital Operational Resilience Act), EIOPA, accessed 2026-05-29 [25]; NIS2 Directive, EUR-Lex, accessed 2026-05-29 [26]; US SEC cybersecurity disclosure press release, accessed 2026-05-29 [27].

---

## 11) Board and Executive Engagement Toolkit

Use these as reusable templates. They connect the competency model and KPI registry to the language the board, CEO, and CFO use. Board engagement mechanics referenced by C-04 are detailed here.

### Quarterly board / technology-committee deck outline
1. **Headline and asks:** the two or three decisions you need, stated first.
2. **Value and cost:** spend trajectory and benefits realized (M-01, M-02, M-03).
3. **Risk and resilience:** posture, open findings, resilience readiness (M-28, M-26, M-27).
4. **Delivery and reliability:** flow and stability trend (M-15 to M-19) and availability and experience (M-20, M-21).
5. **Digital ambition and bets:** initiative success and digital contribution (M-08, M-07).
6. **People:** critical-skills and engagement signal (M-30, M-29).
7. **Appendix:** the transparency pack and scenario material below.

### Value-and-cost transparency pack (TBM / FinOps framed)
A standing pack, framed in TBM [7] and FinOps [8] terms, that shows: spend as a share of revenue (M-01); the run/grow/transform split and its trend (M-02); benefits realized against approved cases (M-03); and cloud cost efficiency (M-06). The message: every dollar maps to a service and an outcome, and value is proven, not asserted.

### Technology-risk narrative template
Structure the risk story on NIST CSF 2.0 [17] (Govern, Identify, Protect, Detect, Respond, Recover) and align the board-facing framing to the NACD director cyber-risk oversight principles [19]: here is our posture and maturity (M-28), here are the top residual risks and their owners, here is our operational-resilience readiness (M-27) framed against EU DORA (Digital Operational Resilience Act) [25] expectations where in scope, and here is the trend in audit and regulator findings (M-26). Tie each material risk to a decision or investment ask.

### Investment and portfolio narrative
Present the active book as a portfolio: risk-adjusted return or NPV (M-04), the run/grow/transform allocation (M-02), and benefits realization (M-03). Show what you funded, what you stopped, and why, so the board sees active management rather than a wish list.

### Digital-ambition and maturity story
Tell a trajectory story: current function maturity and target, framed qualitatively with Gartner IT Score [38] and MIT CISR [20] (operating-model archetype and transformation pathway), and the digital ambition the bets are meant to deliver (M-08, M-07). Where the board itself is the audience, reinforce the case that board digital savvy correlates with company performance [21]. Keep maturity descriptors qualitative; the detailed level descriptors are gated.

### Scenario and tabletop outline
- **Operational-resilience event:** a major outage or cyber incident in a critical service. Walk decision rights, incident command, RTO/RPO performance (M-27), regulator and disclosure obligations (US SEC [27], EU DORA [25] where in scope), and communications. Capture lessons against the resilience plan (C-12).
- **Major-program go/no-go:** a stage gate on a large transformation or ERP program. Test the business case and benefits assumptions (M-03), delivery health (M-15 to M-19), risk and dependency exposure, and a pre-agreed set of stop, continue, or descope criteria so the decision is evidence-based, not sunk-cost driven.

A one-page executive dashboard (an ASCII or simple table summarizing M-01, M-02, M-03, M-20, M-27, M-28, M-08, M-29 against target and trend) works well as the standing cover page.

Load-bearing citations: NIST CSF 2.0, NIST, accessed 2026-05-29 [17]; TBM Taxonomy v5.0.1, TBM Council, accessed 2026-05-29 [7]; FinOps Framework 2025, FinOps Foundation, accessed 2026-05-29 [8]; MIT Sloan CISR, accessed 2026-05-29 [20].

---

## 12) Failure Modes and Anti-Patterns

This section owns the full treatment of the failure modes that Section 2 only previews. Each follows symptom, consequence, corrective move.

- **Keep-the-lights-on with no business value.** Symptom: nearly all spend and attention on run, little on grow or transform (M-02 skewed). Consequence: IT is a cost center the business routes around. Corrective move: rebalance the portfolio and publish a value story tied to outcomes (M-03, C-02).
- **Order-taker IT.** Symptom: IT executes requests without shaping demand or challenging value. Consequence: low partner trust and a fragmented estate. Corrective move: install demand management and decision rights, and measure partner satisfaction (M-31, C-04).
- **Big-bang transformation or ERP failure.** Symptom: a multi-year monolith program with deferred value and rising scope. Consequence: budget overrun, business disruption, abandonment. Corrective move: stage-gate with go/no-go criteria, deliver incrementally, and test benefits assumptions early (M-03, Section 11).
- **Shadow IT and ungoverned SaaS sprawl.** Symptom: business units buy and run technology outside governance, and asset visibility erodes (a pattern Flexera's IT asset-management research tracks [43]). Consequence: security, compliance, and cost exposure. Corrective move: a sanctioned, fast intake plus a SaaS inventory and governance (C-13, M-26), making the governed path the easy path.
- **Project-centric instead of product-centric delivery.** Symptom: temporary teams, hand-offs to run, no durable ownership. Consequence: weak flow and continuity. Corrective move: shift high-value estates to product and platform and instrument flow (M-15 to M-19, C-09, Section 9).
- **Unmanaged technical debt.** Symptom: debt accrues invisibly; change slows and risk rises. Consequence: brittle estate, rising cost of change (McKinsey frames tech debt as roughly 20-40% of estate value [40], confirm before board use). Corrective move: make debt visible, prioritize it, and ring-fence remediation funding (M-11, C-05).
- **Tool and vendor sprawl with lock-in.** Symptom: overlapping tools and concentrated dependence on few vendors. Consequence: wasted spend and weak negotiating leverage. Corrective move: rationalize the portfolio, score vendors against value, and manage concentration risk (M-24, M-25, C-11).
- **Activity metrics and dashboard theater.** Symptom: reporting busyness (tickets closed, story points) rather than outcomes. Consequence: misallocated effort and eroded board trust. Corrective move: adopt outcome-driven metrics and report value, not activity (M-03, M-08, C-02).
- **Under-investing in reliability and experience.** Symptom: deferred reliability work; SLAs met on paper while users suffer. Consequence: outages, attrition of goodwill, lost revenue. Corrective move: fund reliability and add experience-level alongside service-level targets (M-20, M-21, C-10).
- **AI pilot purgatory with no realized ROI.** Symptom: many pilots, little production value, no governance. Consequence: spend without return and rising AI risk. Corrective move: a governed, tiered use-case inventory and a path from pilot to measured value (M-14, M-09, C-08, Section 10).
- **Misaligned operating model.** Symptom: structure, funding, and decision rights contradict the strategy (for example, product ambition on a project funding model). Consequence: friction, slow delivery, accountability gaps. Corrective move: redesign the operating model and RACI to match the mandate (C-09, C-14, Section 9).

---

## 13) Glossary and Abbreviations

- **ADM**: Architecture Development Method; the iterative process at the core of TOGAF [5].
- **CAIO**: Chief AI Officer; executive accountable for AI strategy, governance, and adoption.
- **CDO**: Chief Data Officer; executive accountable for the data strategy and governance foundation.
- **CISO**: Chief Information Security Officer; leads information security, peer or report to the CIO.
- **COBIT**: Control Objectives for Information and Related Technologies; ISACA's governance and management framework for enterprise IT [2].
- **DCAM**: Data Management Capability Assessment Model; the EDM Council's data-management maturity model [11].
- **DAMA-DMBOK**: DAMA International's Data Management Body of Knowledge, the reference for data-management practice [10].
- **DORA (DevOps, Four Keys)**: DevOps Research and Assessment delivery-performance metrics: deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability [9].
- **EU DORA (Digital Operational Resilience Act)**: EU regulation on ICT operational resilience for financial entities and their ICT providers [25].
- **EU AI Act**: Regulation (EU) 2024/1689; the EU's risk-based regulation of artificial intelligence [23].
- **FinOps**: the operational practice and framework for managing and optimizing cloud and technology spend [8].
- **ITIL**: the service-management framework of best-practice ITSM processes and practices [1].
- **ITSM**: IT Service Management; the discipline of designing, delivering, and operating IT services.
- **NIST CSF**: NIST Cybersecurity Framework (version 2.0 adds the Govern function) [17].
- **NIST AI RMF**: NIST AI Risk Management Framework; functions Govern, Map, Measure, Manage [14].
- **ODM**: Outcome-Driven Metrics; Gartner's approach linking IT metrics to business outcomes [39].
- **OKR**: Objectives and Key Results; a goal-setting method pairing an objective with measurable results.
- **RACI**: Responsible, Accountable, Consulted, Informed; a model for assigning decision and task roles.
- **RTO/RPO**: Recovery Time Objective and Recovery Point Objective; the maximum tolerable downtime and data loss for a service.
- **SFIA**: Skills Framework for the Information Age; a global skills and competency framework [6].
- **SLA**: Service-Level Agreement; a committed level of service (for example, availability) between provider and consumer.
- **SRE**: Site Reliability Engineering; an engineering discipline applying software practice to operations and reliability.
- **TBM**: Technology Business Management; the taxonomy and discipline connecting technology cost to business value [7].
- **TOGAF**: The Open Group Architecture Framework; an enterprise-architecture framework and method [5].
- **XLA**: Experience-Level Agreement; a target for the experienced quality of a service, complementing the SLA.
- **Run/grow/transform**: a categorization of IT spend across keeping the business running, growing it, and transforming it (M-02).


## 14) References

Numbered endnotes, grouped by type. Every citation used in this report resolves to an entry here. All URLs were fetched or resolved live on the access date shown. Where a primary catalogue page (notably iso.org) intermittently blocked automated retrieval, the edition was cross-confirmed against the standards committee listing or another authoritative source. Access date for all entries: 2026-05-29.

### Standards and frameworks (IT leadership and delivery)

1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4 (accessed 2026-05-29). Current generation; see the Limitations note on the emerging next generation.
2. COBIT 2019, ISACA. https://www.isaca.org/resources/cobit (accessed 2026-05-29). Governance and management of enterprise IT, including the Evaluate, Direct, Monitor (EDM) domain.
3. ISO/IEC 38500:2024, ISO/IEC. https://www.iso.org/standard/81684.html (accessed 2026-05-29). Edition 3, February 2024; corporate governance of IT.
4. ISO/IEC 20000-1:2018, ISO/IEC. https://www.iso.org/standard/70636.html (accessed 2026-05-29). IT service management system requirements.
5. TOGAF Standard, 10th Edition, The Open Group. https://www.opengroup.org/togaf/10thedition (accessed 2026-05-29). Released April 2022; enterprise architecture and the ADM.
6. SFIA 9, SFIA Foundation. https://sfia-online.org/en/sfia-9/sfia-9 (accessed 2026-05-29). October 2024; skills and competency framework.
7. TBM Taxonomy v5.0.1, TBM Council. https://www.tbmcouncil.org/learn-tbm/tbm-taxonomy/ (accessed 2026-05-29). Technology Business Management cost-and-value taxonomy.
8. FinOps Framework 2025 (Scopes / Cloud+), FinOps Foundation. https://www.finops.org/insights/2025-finops-framework/ (accessed 2026-05-29). Extends FinOps to broader technology spend.
9. Accelerate State of DevOps Report 2024, DORA (DevOps, Four Keys) / Google Cloud. https://dora.dev/research/2024/dora-report/ (accessed 2026-05-29). The four delivery metrics plus reliability.
10. DAMA-DMBOK2, DAMA International. https://www.dama.org/cpages/body-of-knowledge (accessed 2026-05-29). Data Management Body of Knowledge, 2nd edition.
11. EDM Council DCAM, EDM Council. https://edmcouncil.org/frameworks/dcam/ (accessed 2026-05-29). Data Management Capability Assessment Model; v3 (2025), v3.1 current point release.
12. SAFe 6.0, Scaled Agile, Inc. https://framework.scaledagile.com/ (accessed 2026-05-29). Scaled agile delivery framework.
13. PMI Disciplined Agile, Project Management Institute. https://www.pmi.org/disciplined-agile (accessed 2026-05-29). Scaled and portfolio agile toolkit.
14. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), January 2023, NIST. https://www.nist.gov/itl/ai-risk-management-framework (accessed 2026-05-29). Voluntary framework structured around Govern, Map, Measure, Manage; the de facto US AI governance baseline cited by reference.
15. NIST AI 600-1, Generative AI Profile, NIST. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (accessed 2026-05-29). July 2024 companion profile.
16. ISO/IEC 42001:2023, ISO/IEC. https://www.iso.org/standard/42001 (accessed 2026-05-29). AI management system, December 2023.
17. NIST CSF 2.0, NIST. https://www.nist.gov/cyberframework (accessed 2026-05-29). Cybersecurity Framework 2.0, February 2024; adds the GOVERN function.
18. ISO/IEC 27001:2022, ISO/IEC. https://www.iso.org/standard/27001 (accessed 2026-05-29). Information security management systems, October 2022.

### Governance and board

19. NACD Director's Handbook on Cyber-Risk Oversight, National Association of Corporate Directors. https://www.nacdonline.org/all-governance/governance-resources/principles-and-frameworks/ (accessed 2026-05-29). Fifth edition (2026), with the Internet Security Alliance.
20. MIT CISR, operating-model archetypes and Future Ready research, MIT Sloan Center for Information Systems Research. https://cisr.mit.edu/ (accessed 2026-05-29). The four operating-model archetypes and four transformation pathways.
21. MIT CISR, digitally savvy boards and executives, MIT Sloan CISR. https://cisr.mit.edu/publication (accessed 2026-05-29). Research linking board digital savvy to performance.
22. WEF Future of Jobs Report 2025, World Economic Forum. https://www.weforum.org/publications/the-future-of-jobs-report-2025/ (accessed 2026-05-29). Skills and technology outlook.

### Regulators and authorities

23. EU AI Act (Regulation (EU) 2024/1689), European Union. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (accessed 2026-05-29). In force August 2024; phased application, with Annex III high-risk obligations from 2 August 2026 under the base Regulation. High-risk dates would be deferred by the pending Digital Omnibus; see separate entry.
24. GDPR (Regulation (EU) 2016/679), European Union. https://eur-lex.europa.eu/eli/reg/2016/679/oj (accessed 2026-05-29). Applies since 25 May 2018.
25. EU DORA (Digital Operational Resilience Act, Regulation (EU) 2022/2554), European Union. https://www.eiopa.europa.eu/digital-operational-resilience-act-dora_en (accessed 2026-05-29). Applies since 17 January 2025.
26. EU NIS2 Directive (Directive (EU) 2022/2555), European Union. https://eur-lex.europa.eu/eli/dir/2022/2555/oj (accessed 2026-05-29). Transposition deadline 17 October 2024; uneven national transposition.
27. US SEC cybersecurity disclosure rules (2023), US Securities and Exchange Commission. https://www.sec.gov/newsroom/press-releases/2023-139 (accessed 2026-05-29). Form 8-K Item 1.05 and Regulation S-K Item 106.
28. HIPAA, US HHS Office for Civil Rights. https://www.hhs.gov/hipaa/index.html (accessed 2026-05-29). Privacy and Security Rules; a Security Rule update is proposed, not final.
29. US health-data interoperability (ONC/ASTP HTI-1, CMS info-blocking, TEFCA), US HHS. https://www.healthit.gov/topic/information-blocking (accessed 2026-05-29).
30. PCI DSS v4.0.1, PCI Security Standards Council. https://www.pcisecuritystandards.org/document_library/ (accessed 2026-05-29). Future-dated v4.0 requirements mandatory since 31 March 2025.
31. EU Accessibility Act (Directive (EU) 2019/882), European Union. https://eur-lex.europa.eu/eli/dir/2019/882/oj (accessed 2026-05-29). Applies from 28 June 2025.
32. WCAG 2.2 (and 2.1), W3C. https://www.w3.org/TR/WCAG22/ (accessed 2026-05-29). Current web content accessibility guidelines.
33. US Section 508, US GSA. https://www.section508.gov/ (accessed 2026-05-29). Federal ICT accessibility, aligned to WCAG.
34. ADA Title II web rule (2024), US Department of Justice. https://www.ada.gov/resources/2024-03-08-web-rule/ (accessed 2026-05-29). State and local government web and app accessibility.
35. FedRAMP, US GSA. https://www.fedramp.gov/ (accessed 2026-05-29). Federal cloud authorization; FedRAMP 20x modernization underway.
36. Data residency and sovereignty (EU data strategy), European Commission. https://commission.europa.eu/strategy-and-policy/priorities-2019-2024/europe-fit-digital-age/european-data-strategy_en (accessed 2026-05-29). Orientation source on a multi-jurisdiction topic.

### Research and analyst

37. Gartner 2026 CIO Agenda ("A.R.T."), Gartner. https://www.gartner.com/en/articles/cio-agenda (accessed 2026-05-29). Publicly described pillars: Agile realignment, Risk readiness, Tenacity.
38. Gartner IT Score, Gartner. https://www.gartner.com/en/information-technology/products/it-score (accessed 2026-05-29). Function maturity diagnostic; detailed descriptors gated.
39. Gartner Outcome-Driven Metrics (ODM), Gartner. https://www.gartner.com/en/information-technology/glossary/outcome-driven-metrics (accessed 2026-05-29). Links IT metrics to business outcomes; metric trees gated.
40. McKinsey, tech debt and technology value, McKinsey and Company. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/tech-debt-reclaiming-tech-equity (accessed 2026-05-29). Tech debt framed as a share of the technology estate.
41. ISG Index, Information Services Group. https://isg-one.com/research/isg-index (accessed 2026-05-29). Quarterly sourcing and managed-services benchmark.
42. Flexera 2025 State of the Cloud, Flexera. https://www.flexera.com/about-us/press-center/new-flexera-report-finds-84-percent-of-organizations-struggle-to-manage-cloud-spend (accessed 2026-05-29). Press release announces the Flexera 2025 State of the Cloud report and states that estimated wasted cloud spend is falling; the specific self-reported waste percentage (a directional figure in the roughly 27 to 32 percent range) is not printed on the public page, so confirm the exact number against the current report.
43. Flexera 2025 State of ITAM, Flexera. https://www.flexera.com/ (accessed 2026-05-29). IT asset management trends.

### Executive-search insights (public only)

44. Korn Ferry Leadership Architect (public structure), Korn Ferry. https://www.kornferry.com/capabilities/talent-acquisition/leadership-architect (accessed 2026-05-29). Public structure described as four factors, twelve clusters, plus stallers and derailers.
45. Spencer Stuart, CIO role and board readiness, Spencer Stuart. https://www.spencerstuart.com/research-and-insight (accessed 2026-05-29). Public insight articles on the CIO role and the route to the boardroom.

### Industry surveys

46. Foundry State of the CIO 2026, Foundry (an IDG company). https://www.foundryco.com/tools-for-marketers/state-of-the-cio/ (accessed 2026-05-29). CIO role and priorities survey.
47. Deloitte Global Technology Leadership Study, Deloitte. https://www2.deloitte.com/us/en/insights/topics/leadership/global-technology-leadership-study.html (accessed 2026-05-29). Formerly the Global CIO Survey.
48. TBM Council State of TBM, TBM Council. https://www.tbmcouncil.org/ (accessed 2026-05-29). Annual TBM adoption benchmark.
49. FinOps Foundation State of FinOps 2025, FinOps Foundation. https://data.finops.org/2025-report/ (accessed 2026-05-29). FinOps priorities and waste-reduction focus.

### EU AI Act Digital Omnibus (proposed amendment)

50. Digital Omnibus AI Regulation proposal (COM/2025/836), European Commission. https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal (accessed 2026-05-29). Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.


## Limitations and Confidence Note

This framework is a synthesis of public sources, not an audited benchmark study. Read it as a defensible starting point, and verify the items below before you use specific figures or mappings with your Board, CEO, or CFO.

**Most defensible.** The competency architecture (Section 3), the metric definitions and formulas (Section 7), and the open-standards crosswalk (Section 4, Table D) rest on published, primary frameworks (TOGAF, COBIT 2019, ITIL 4, SFIA 9, ISO/IEC 38500:2024, DORA (DevOps, Four Keys)) and are high confidence. The regulation catalogue (Section 10) was verified live against primary sources on 2026-05-29.

**Least defensible.** The proprietary crosswalks (Section 4, Tables A, B, C) map to publicly documented structure only. Most Korn Ferry and Spencer Stuart cells are reasoned alignments tagged `[Inferred]`, because neither firm publishes a CIO-competency crosswalk; validate these against the licensed instrument before quoting them. Benchmark figures (cloud waste, IT spend as a percent of revenue, tech-debt share, the run/grow/transform split) are directional and self-reported; treat them as ranges, not targets, and confirm exact numbers against the cited report.

**Verify before reliance.** First, the EU AI Act high-risk timeline: the deferral to 2 December 2027 (Annex III) and 2 August 2028 (Annex I) comes from the Digital Omnibus, a provisional Council and Parliament agreement dated 7 May 2026 that was not yet adopted in the Official Journal on the access date. Confirm the final text before planning to it. Second, ITIL 4 remains current, but a next generation is emerging; confirm before certification decisions. Worked-example calculations in Section 7 use illustrative assumptions, which are labeled. Where a figure could not be verified, it is tagged `[UNVERIFIED - confirm before use]` rather than estimated.
