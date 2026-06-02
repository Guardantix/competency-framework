# The World-Class CAIO Competency Framework
## Part 3 of 3: Plans, Toolkits and References (Sections 9 to 15, plus Limitations)

Version v1.0. Date 2026-06-01. Section 15 lists every source cited across the three parts, with access dates and volatility flags. The closing Limitations and Confidence note states what to reverify before board use.

---

## 9) 90/180-Day Capability Plan and Credential Pathway

A new CAIO entering an organization cannot run a full competency programme on day one. The plan below is structured as a staged sprint toward a defensible baseline, not a schedule for perfection. Adapt the timing to the mandate's archetype: an A-01 (governance-and-risk-led) CAIO will front-load the AI inventory and risk-tiering steps; an A-02 (value-and-transformation-led) CAIO will front-load the use-case portfolio and adoption baseline; an A-03 (build-and-technical-led) CAIO will front-load the platform-architecture and MLOps/LLMOps state-of-play; an A-04 (consolidated CDAO) will front-load the data-foundation readiness assessment alongside the AI inventory.

### Days 1-30: Quick Wins and Situation Awareness

**Stakeholder map and operating rhythm.** In the first two weeks, identify every peer with an AI dependency or accountability: the CIO (IT infrastructure, services), CTO (product engineering, platform), CDO or CDAO (data foundations, C-07 partnership), CISO (AI security, C-11 partnership), CRO and General Counsel (regulatory and legal risk, C-09 accountability), and CHRO (workforce and literacy, C-12 partnership). Map their current AI agendas -- what they own, what they are worried about, and where they expect the CAIO to be an asset rather than a new coordination cost.

**Board and CEO cadence.** Establish the reporting rhythm before the first deliverable is due. Agree with the CEO on a brief monthly AI-program update (one page; what changed, what is at risk, what decision is needed) and with the Board or its AI or technology committee on a quarterly review agenda structured around value, risk, and governance maturity. Section 12 provides the agenda templates; do not improvise the format -- a consistent structure builds credibility faster than a dense first-deck.

**AI inventory baseline.** Begin cataloguing AI systems in use, initiated, or under procurement. The inventory need not be complete at 30 days -- completeness is an M-13 metric you will track over time -- but you need a working instrument and a triage methodology before you can risk-tier anything. A starter registry: system name and owner, use case, data used, output type, human-oversight level, and a provisional risk tier (high / medium / low by analogy to EU AI Act categories, C-09; M-13, M-14).

**Policy baseline.** Identify which, if any, AI-use policy exists and whether it is enforced. Shadow AI and ungoverned tool sprawl (Section 13) take hold in the gap between policy publication and enforcement; documenting the gap at day 30 is more useful than drafting a new policy you cannot yet enforce.

**Quick wins to signal credibility.** Pick one or two already-in-flight AI initiatives that are stalled or at risk. Unblock one through a decision (funding, priority, resourcing) that only a CAIO can make. Publish the AI inventory framework and risk-tiering criteria so teams know the rules of engagement. These moves demonstrate authority and value faster than a strategy document.

### Days 31-60: Foundational Enablers

**AI portfolio and risk-tiering calibration.** With a 30-day inventory draft in hand, apply your risk-tiering methodology and produce an AI portfolio view: what is in production, what is in pilot, what is in exploration, and what the risk tier of each is. Identify the pilot-purgatory cases -- use cases with positive pilots but no path to production -- and schedule structured go/no-go decisions (C-02; M-01). Share the portfolio view with the CEO and the relevant domain heads; it becomes the recurring artefact you update quarterly.

**Governance and policy infrastructure.** Draft or revise the enterprise AI use policy (C-09), including the AI acceptable-use rules, the inventory and registration requirement, the go/no-go gate criteria, and the escalation path for high-risk decisions. Convene or nominate the AI governance body (standing AI Governance Board or equivalent) with clear decision rights, not just an advisory forum. Establish the RACI for AI decisions against the peer map from days 1-30 and surface it to the CEO.

**Data-foundation readiness.** Conduct a focused data-readiness assessment (C-07, M-12) in partnership with the CDO or CDAO: which of the portfolio's high-priority use cases are blocked or degraded by data quality, lineage, or access gaps? This is an input to your 90-day prioritization, not an independent programme; the CAIO diagnoses and escalates, the CDO/CDAO owns remediation.

**AI security baseline.** Co-develop with the CISO an AI threat model covering the active AI systems: prompt injection, data poisoning, model and tool supply-chain risk (C-11; M-19, M-20) [11] [12]. Agree on red-team cadence and coverage targets (M-19). The CAIO's role is to demand and track this, not to run the security programme.

**Operating-rhythm lock-in.** By day 60, the board/CEO cadence should be running, the AI inventory should have its first complete-enough version for risk tiering, and the governance body should have held its first meeting with a real agenda item.

### Days 61-90 and Through 180: Systemic Changes

The following actions should be sequenced based on archetype priority, but all should be in motion or complete by the 180-day mark.

1. **Publish an enterprise AI strategy (C-01).** A two-to-three-page strategy that names the value thesis, the build/buy/partner posture, the risk appetite, and the three to five priority use-case bets for the next 12 months. This is the document the Board needs to hold the CAIO accountable; without it, governance is reactive.
2. **Institutionalize the AI value-realization process (C-02).** Every AI initiative above a materiality threshold has an approved business case with M-02 benefits-realization milestones and a go/no-go production gate. The portfolio view from day 60 becomes the standing governance artefact refreshed quarterly.
3. **Establish eval-driven development standards (C-05, C-06).** Define the minimum evaluation and monitoring standards for AI systems in production: what evals are required, what monitoring is in place, and what the incident and drift response process is (M-07, M-10, M-11, M-16). Generative and agentic systems are evaluated, monitored systems, not deterministic software.
4. **Launch AI literacy programme (C-12, M-21).** A role-differentiated literacy programme targeting at minimum the executives, the governance team, and the highest-risk deployment teams. This is both an adoption lever (C-13) and a regulatory obligation where EU AI Act Article 4 applies [14].
5. **Establish responsible-AI and impact-assessment practice (C-08, C-09, M-14).** Define which systems require an AI impact assessment, assign responsible parties, and complete the first wave for all current high-risk systems. Connect impact assessments to the risk tier and the governance body's agenda.
6. **Regulatory compliance baseline (C-09, M-17, M-18).** Map the organization's EU AI Act provider/deployer classification, identify the Annex III high-risk systems and their August 2026 obligations (base Regulation; monitor Digital Omnibus adoption status) [14] [15], and agree on a sector-specific regulatory calendar. Include OMB M-25-21 duties if in the federal sector [23] [Volatile - verified June 2026, reverify before use].
7. **Operating-model design and RACI (C-14).** Formalize the operating model (centralized / CoE / federated / hub-and-spoke; see Section 10 for trade-offs) with a written RACI and a funding model. Clarity on who funds what AI investment prevents the CAIO from becoming a coordination cost with no budget.
8. **Sourcing strategy and model supply-chain governance (C-14, M-09).** Establish a policy for foundation-model selection, open-versus-closed posture, third-party AI risk review, and contract standards for AI vendors. Inference economics (M-09) should be in the first FinOps-for-AI review.
9. **Talent plan and retention of critical AI roles (C-12, M-22).** Agree with the CHRO on a priority AI-role map, compensation-competitiveness review, and near-term fill plan. AI talent markets are tight; a six-month reactive search for a critical role is a programme risk.
10. **First CAIO report to the Board (C-04, M-24).** Use the quarterly template from Section 12. Present the AI portfolio, value delivered versus business cases, risk-tier summary and any high-risk escalations, regulatory readiness status, and the literacy coverage metric. This anchors board confidence and the narrative of a governed, value-delivering AI programme.

---

### Credential and Capability Pathway

For an emergent role, demonstrated delivery outcomes -- use cases in production, a governed AI programme, board confidence earned, regulatory readiness held current -- outweigh any single credential. No credential substitutes for a track record of scaling AI value and governing risk in a real enterprise. That said, credentials signal domain knowledge, provide structured learning, and are increasingly asked for by boards and nomination committees.

| Credential | Body | Prerequisites | Competency domains it signals | Remarks |
|---|---|---|---|---|
| IAPP AIGP (Artificial Intelligence Governance Professional) | IAPP | None | Domain C (C-08, C-09): enterprise AI governance (enterprise sense), responsible AI, regulatory fluency | Governance-first; body of knowledge v2.1, February 2026; updated periodically [37] [Volatile - verified June 2026, reverify before use] |
| ISO/IEC 42001 Lead Implementer | PECB | None formal | Domain C (C-09, C-10): AIMS implementation, governance policy, risk controls mapped to ISO 42001 Annex A | Strongest signal for the AIMS-implementation layer of AI governance; no formal prior certification required [40] [Volatile - verified June 2026, reverify before use] |
| ISACA AAISM (Advanced in AI Security Management) | ISACA | Active CISM or CISSP required | Domain C (C-11): AI security governance and risk, adversarial risk management | Requires CISM or CISSP; signals AI security governance competence for a CISO-partnership role [38] [Volatile - verified June 2026, reverify before use] |
| ISACA AAIA (Advanced in AI Audit) | ISACA | CISA or equivalent audit/accounting designation required | Domain C (C-09, C-10): governance audit, AI risk audit, AI operations audit | Strongest signal for audit and assurance dimension of C-09 and C-10 [39] [Volatile - verified June 2026, reverify before use] |
| ISC2 AI Security Certificate | ISC2 | None (continuing education certificate) | Domain C (C-11): AI threat landscape, AI security controls, AI risk in context of cybersecurity | Six courses, 16 CPE; launched July 2025; ISC2 also integrated AI topics into core exams April 2026 [42] [Volatile - verified June 2026, reverify before use] |

**Suggested pathway by archetype.** An A-01 (governance-and-risk-led) CAIO benefits most from IAPP AIGP followed by ISO/IEC 42001 Lead Implementer. An A-02 (value-and-transformation-led) CAIO benefits most from IAPP AIGP as a governance anchor, since the value track has no equivalent credential. An A-03 (build-and-technical-led) CAIO benefits most from the ISACA AAISM if already CISM/CISSP-qualified, or the ISC2 AI Security Certificate as an accessible first step. An A-04 (consolidated CDAO) CAIO benefits from ISO/IEC 42001 Lead Implementer and IAPP AIGP together to cover the governance span. The most important learning investment for any archetype, however, is hands-on delivery: run an eval-driven development cycle, chair an AI impact assessment, defend a risk-tiering decision with a regulator or internal auditor, or manage an AI incident. Credentials demonstrate awareness; delivery demonstrates competence.

---

## 10) Operating Model Patterns and Benchmarks

How the CAIO organizes the AI function is itself a strategic choice that shapes speed, governance, talent economics, and cultural fit. No single operating model is universally correct; the right choice depends on the organization's size, pace, AI maturity, regulatory environment, and the CAIO's archetype mandate [29] [46].

### The Four Patterns

**Centralized AI function.** All AI capability -- strategy, engineering, data science, governance, and operations -- sits in a single team reporting to the CAIO. Advantages: unified governance, consistent tooling, easier talent concentration, clear accountability. Disadvantages: bottleneck risk (Section 13 failure mode: over-centralized bottleneck), slower business-unit adoption, and the perception that AI is the CAIO's responsibility rather than the business's. Best fit: early-stage AI programmes, highly regulated environments where a single accountable team reduces compliance risk, or organizations where the AI maturity of business units is too low to support distributed delivery.

**AI Center of Excellence (CoE).** A central AI CoE sets standards, builds platforms, and provides shared services (model registry, evaluation infrastructure, LLMOps tooling), while business units deploy and operate AI against those standards using their own resources. Advantages: consistent standards without a delivery bottleneck; scales without proportional headcount growth in the centre. Disadvantages: the CoE can drift into a gatekeeping bureaucracy if its standards are not kept lean; business-unit AI engineers may build around it if the central services are slow or opaque. Best fit: mid-to-large enterprises with sufficient per-business-unit technical capacity and a governance imperative.

**Federated or embedded.** AI capability is distributed into business units, with the CAIO providing a thin central layer of policy, standards, and oversight and no significant central delivery team. Advantages: maximum business-unit speed and ownership. Disadvantages: highest governance and consistency risk; shadow AI and tool sprawl (Section 13) are endemic without strong policy enforcement; talent becomes fragmented and career-pathed away from the AI community. Best fit: very large organizations with mature business-unit AI teams, or post-CoE organizations that have embedded successfully and are maintaining the central governance layer.

**Hub-and-spoke.** A hybrid: a central hub holds the platform, governance, key enabling capabilities, and the most strategically sensitive models, while dedicated "spoke" AI teams sit inside major business units with a strong dotted line to the hub. MIT CISR finds that AI is blurring IT and business-unit boundaries and forcing operating models to be rethought (December 2025, n=152) [29], and the hub-and-spoke pattern is a common response to that tension. Advantages: balances governance with speed; keeps critical platforms and risk controls central while enabling domain-specific delivery. Disadvantages: requires disciplined RACI and budget discipline; the hub/spoke interface is the most common point of friction.

### Funding Model

Central budgeting for a shared AI platform and governance function, combined with business-unit budget ownership for domain-specific AI investments, is the most common arrangement for CoE and hub-and-spoke models. Purely centralized models often struggle to recover costs from business units; purely decentralized models lose the economics of shared infrastructure. Regardless of model, the CAIO needs a clear answer to "who funds what" before the operating-model design is final: misaligned funding is the fastest way for an AI function to become a coordination cost without authority.

### RACI Summary (default for a blended A-01/A-02 enterprise CAIO)

| Decision or activity | CAIO | CIO | CTO | CDO/CDAO | CISO |
|---|---|---|---|---|---|
| Enterprise AI strategy and portfolio | **A/R** | C | C | C | I |
| AI/ML and agentic platform, MLOps/LLMOps | **A** | C | R | C | C |
| AI governance, policy, AI inventory | **A/R** | C | C | C | C |
| AI security and adversarial resilience | C | I | C | I | **A/R** |
| Governed data foundation for AI | C | I | I | **A/R** | C |
| AI literacy and workforce enablement | **R** | I | I | I | I |

### Spans, Layers, and Benchmarks

AI-function benchmarking data is thin and fast-moving, and much of what is published is vendor-sourced or not disaggregated by archetype, sector, or company size [46]. The figures below are indicative, not normative.

**Heidrick & Struggles' 2026 AI, Data and Analytics Officers report** (February 2026, public data only) documents a wide range of AI-function structures, reporting lines, and compensation arrangements for AI leadership [46] [Volatile - verified June 2026, reverify before use]; treat its structure and directional data as credible public information, but do not treat specific headcount or spend figures as settled benchmarks.

**MIT CISR's December 2025 study** (n=152 enterprises) identifies four operating models in the AI era and finds that AI-leading organizations are blurring IT and business-unit boundaries, with operating-model redesign as the primary mechanism [29]. The study does not publish specific CAIO-function headcount benchmarks; cite it for the directional pattern rather than a staffing number.

Where vendor benchmarks (Gartner, IDC, McKinsey) are available, flag the sponsor and sample carefully and treat them as directional. The single most defensible benchmark is the organization's own AI-to-production conversion rate (M-01) and value realized versus business cases (M-02): these measure whether the operating model is working, not whether it looks like a peer.

**Sourcing mix.** Most AI functions at scale operate a blend of in-house engineers and data scientists (for proprietary models, sensitive data, and governance-critical systems), foundation-model API consumption (for generative AI capabilities where the economic case for in-house training is weak), systems-integrator capacity (for large-scale deployment and integration projects), and managed AI services. The CAIO's role in sourcing is to set the open-versus-closed posture, maintain the model-supply-chain governance policy (C-14), and ensure third-party AI vendors meet the same risk, security, and responsible-AI standards as internal systems (M-15, M-19).

---

## 11) Sector and Geography Modifiers

The base framework is global and industry-agnostic. This section names where specific sector obligations or geographic regimes tighten the competency requirements or change the compliance floor. Where a regime is in flux, it carries a volatility flag; verify current status before board use.

### Financial Services

Model risk management is a formal regulatory discipline in financial services, with the US Federal Reserve and OCC's SR 11-7 (model risk management) the most-cited analogue for AI/ML model validation, monitoring, and governance (C-10). Banks, asset managers, and payment processors applying SR 11-7 by analogy to AI systems face a higher evidentiary bar for model documentation, validation, and drift monitoring than general-enterprise organizations. Fair-lending compliance (Equal Credit Opportunity Act, Fair Housing Act, and ECOA) adds a specific layer to any credit or underwriting AI: disparate-impact analysis is mandatory, and model outputs must be explainable to applicants and regulators (C-08, C-09). The EU Digital Operational Resilience Act (EU DORA, Regulation (EU) 2022/2554) creates ICT and AI-system risk management, testing, and incident reporting obligations for EU financial-sector entities; note the disambiguation -- EU DORA (Digital Operational Resilience Act) is a distinct regime from DORA (DevOps, Four Keys) research metrics, which this framework does not use.

### Healthcare and Life Sciences

The FDA's draft guidance on AI-enabled device software functions (lifecycle and marketing submissions) [21] [Volatile - verified June 2026, reverify before use: still DRAFT; do not cite as settled requirement] sets out lifecycle expectations for AI and machine-learning-based software as a medical device (SaMD). A companion Predetermined Change Control Plan guidance was finalized December 2024, but the main AI-device lifecycle guidance remained in draft as of June 2026 with the comment period closed April 2025. CAIOs in health systems or medtech deploying AI in clinical decision support or diagnostics must treat the draft guidance as the operative standard-in-formation and track its finalization. HIPAA overlaps with AI when the AI system processes protected health information; de-identification, minimum-necessary, and business-associate requirements apply to AI training pipelines as well as outputs. Clinical AI validation standards (peer-reviewed literature, prospective evaluation) impose an evidence bar for clinical deployment that exceeds the commercial norm.

### Insurance

The NAIC Model Bulletin on the Use of AI Systems by Insurers (adopted December 2023, adopted by more than half of US states by early 2026) [22] [Volatile - verified June 2026, reverify before use: state adoption is increasing] expects insurers to govern AI through documented programmes covering accountability, risk management, and non-discrimination. Underwriting and claims-adjudication AI with disparate-impact potential require the same explainability and audit trail as financial-services credit models. US state-by-state adoption of the NAIC bulletin means the compliance floor is rising at different rates across jurisdictions; a multi-state insurer CAIO needs a state-by-state readiness map updated at least annually.

### HR and Employment

NYC Local Law 144 (effective 2023, enforcement since 5 July 2023) [19] requires an annual independent bias audit of any automated employment decision tool (AEDT) used in hiring or promotion of NYC-based workers, with public posting of audit summaries and candidate notice. The EEOC's guidance on AI in employment enforces Title VII and the ADA against discriminatory AI outputs regardless of intent [20] [Volatile - verified June 2026, reverify before use]. Other US states (Illinois, Maryland, and others) have enacted or proposed AI-in-employment-specific disclosure and audit requirements; the landscape is fragmenting. Any CAIO at an organization using AI in talent acquisition, performance management, or workforce planning needs an HR-AI compliance calendar mapped to the relevant jurisdictions.

### Public Sector (US Federal)

OMB Memorandum M-25-21 (3 April 2025) is the operative authority for US federal agency CAIOs [23] [Volatile - verified June 2026, reverify before use]: it requires each covered agency to designate a CAIO within 60 days, stand up an AI Governance Board within 90 days, publish a public AI use-case inventory, and apply minimum practices to high-impact AI. The federal CAIO sits closest to the A-01 (governance-and-risk-led) archetype by statute, with additional transparency and acquisition duties under M-25-22 [24]. EO 14179 (January 2025) directed review of Biden-era AI actions and retains the agency CAIO structure; the CAIO Council is established under M-25-21 [26] [Volatile - verified June 2026, reverify before use]. Public-sector CAIOs should treat M-25-21 minimum practices as the mandatory floor and read the enterprise competencies through the lens of a governance-first mandate with public-accountability and FedRAMP procurement overlays.

### Geographic Modifiers

**EU AI Act and GPAI.** The EU AI Act [14] [Volatile - verified June 2026, reverify before use] imposes obligations phased by risk tier: prohibited practices and AI literacy (Article 4) from February 2025; GPAI provider obligations from August 2025; Annex III high-risk obligations from 2 August 2026 under the base Regulation. The Digital Omnibus proposal (COM/2025/836) would defer the Annex III high-risk date to 2 December 2027, but as of 1 June 2026 that proposal has reached political agreement (7 May 2026) but is NOT yet adopted or published in the Official Journal; the base-Regulation date of 2 August 2026 remains legally binding until Official Journal publication [15] [Volatile - verified June 2026, reverify before use: confirm before relying on the deferred date]. The GPAI Code of Practice (finalized 10 July 2025) applies to GPAI model providers under Article 56 [16]. GDPR overlaps with the AI Act where the AI system processes personal data, particularly for bias-testing and explainability [17]. Providers (who place AI systems on the EU market) and deployers (who put systems into service) have distinct obligations; mis-classifying the organization's role is a named failure mode (Section 13).

**US state patchwork.** Colorado SB 26-189, the Automated Decision-Making Technology Act (signed 14 May 2026, effective 1 January 2027) [18] [Volatile - verified June 2026, reverify before use: AG rulemaking pending], replaces the original Colorado AI Act (SB 24-205) with a notice-and-transparency framework for automated decision-making in consequential decisions. Cite SB 26-189, not the superseded SB 24-205. The US state AI-law landscape is fragmenting; a multi-state enterprise CAIO should maintain a state-by-state compliance calendar updated at least twice yearly.

**UK.** The UK has maintained a pro-innovation, sector-regulator approach rather than a horizontal AI Act: the AI Safety Institute and existing sector regulators (FCA, ICO, CQC, and others) are the operative authorities. The UK AI Opportunities Action Plan (January 2025) and the AI Safety Institute's evaluations are the primary public signals of UK AI governance direction [Volatile - verified June 2026, reverify before use].

**China.** China has enacted multiple AI-specific measures (algorithm recommendation rules, deep-synthesis rules, and the Measures on Generative AI Services), with more anticipated; any enterprise with China operations or a China-facing AI system requires legal counsel current on the Chinese-language primary texts [Volatile - verified June 2026, reverify before use].

**Data sovereignty.** EU GDPR, EU-US Data Privacy Framework, China's PIPL, and a growing number of national data-localization and sovereign-AI requirements affect where AI training data can be processed and where model outputs can flow. The CAIO must partner with the General Counsel and CDO/CDAO to map data-sovereignty constraints before deploying cross-border AI systems.

---

## 12) Board and Executive Engagement Toolkit

The CAIO's mandate is granted and renewed in the executive room. This section provides the templates and structure for building the ongoing board and CEO relationship around AI -- not for the first-impression deck, but for the standing rhythm that builds durable institutional confidence (C-04; M-24) [27].

### Quarterly Board / AI-Committee Deck Outline

A quarterly AI report to the full board or its designated AI or technology committee should be structured, consistent, and brief -- twelve to sixteen slides is the upper limit for a board setting. NACD reports that more than 62% of directors are scheduling full-board AI time and about 40% of companies are charging a committee with AI oversight, up from roughly 11% a year earlier (NACD, 2025 board-practices survey) [27] [Volatile - verified June 2026, reverify before use], which means boards are increasingly active participants, not passive recipients.

**Recommended structure:**

1. **AI portfolio summary** (two slides). The active use-case portfolio: what is in production, what is in pilot, what is at the go/no-go gate, and what has been discontinued. M-01 (use-case-to-production conversion rate) is the headline anti-pilot-purgatory metric; show it alongside M-02 (value realized versus approved business cases) so value is paired with conversion.
2. **Value and investment narrative** (two slides). AI-attributable revenue or cost impact (M-03) against a stated baseline, with the caveats on attribution; AI portfolio return or payback (M-04). Be explicit about what you can and cannot attribute -- a board that learns attribution methodology from you is harder to mislead by a subsequent AI vendor.
3. **Governance and risk summary** (three slides). AI inventory coverage (M-13) and high-risk impact-assessment coverage (M-14); active risk tiering and any escalated high-risk decisions; regulatory readiness coverage (M-18) with the current EU AI Act and sectoral compliance calendar; control conformance to NIST AI RMF or ISO/IEC 42001 (M-17). Flag volatility: boards should know which regulatory dates are legally binding and which are subject to pending adoption [14] [15].
4. **AI incident and safety summary** (one slide). AI incident rate (M-11) for the period; incident severity and resolution; AI security test coverage (M-19) and any significant adversarial findings.
5. **Adoption and workforce summary** (two slides). AI adoption/active-usage rate (M-05); AI literacy coverage (M-21); AI tool user satisfaction (M-23). Adoption metrics without value metrics flatter the programme; present them together.
6. **Decisions required** (one slide). The one to three decisions the board is being asked to make or endorse: a high-risk go/no-go, a significant investment commitment, a policy change, or a regulatory-response approach.
7. **Forward look** (one slide). The next quarter's priority risks, the next significant regulatory milestone, and the CAIO's assessment of the programme's trajectory.

### AI Value-and-Risk Transparency Pack

For the CEO and the executive committee, a monthly one-to-two-page update with: what changed in the AI portfolio this month (new productions, stalled pilots, discontinued cases); the risk-tiering changes and any new high-risk escalations; the operational health indicators (M-10, M-11); and the one decision the CEO needs to make before the next board meeting. Keep it under two pages; a CEO who asks for more detail has found something interesting.

### Responsible-AI and Risk-Narrative Template

When presenting a high-risk AI system for approval or review, a responsible-AI narrative template provides: the use-case definition and business-value case; the risk tier and the basis for that tiering; the impact assessment findings and who reviewed them; the fairness and explainability measures in place; the human-oversight design; the monitoring and incident-response plan; and the regulatory compliance status. This template turns a go/no-go decision into a governed process rather than a political negotiation.

### AI Portfolio and Investment Narrative

For budget cycles, the CAIO needs a portfolio narrative that: frames the AI investment as a risk-adjusted book (not a list of projects) with a portfolio return (M-04); separates platform investment (which enables many future use cases) from use-case investment (which delivers specific value); and shows the risk and governance cost as part of the total, not as overhead to be minimized. Boards and CFOs who see governance as a cost centre can be redirected by showing the counterfactual cost of an ungoverned AI incident.

### AI Maturity and Ambition Story

Periodically (annually or when the strategy is refreshed), a maturity narrative positions the organization's AI programme against a scaled maturity model (Gartner-style, or the NIST AI RMF maturity tiers publicly described) and proposes the next ambition level [35]. The narrative should be honest: a maturity level that the board cannot verify from the evidence signals in the quarterly deck is a red flag, not a confidence builder.

### Scenario and Tabletop Outlines

**Scenario 1: AI incident (harmful or non-compliant output).** A deployed generative or agentic AI system produces an output that causes harm, violates policy, or triggers regulatory attention. The tabletop should test: How is the incident detected? What is the escalation path to the CAIO, CEO, and board? What is the public or regulatory communication response? What is the immediate containment step (isolate, suspend, or roll back the model)? What is the post-incident review process and timeline? The incident response standard should be defined before the incident -- the AI incident response protocol is a deliverable of the 90-day plan.

**Scenario 2: Major AI go/no-go decision.** A business unit proposes deploying an AI system in a high-risk use case (credit scoring, clinical decision support, large-scale employee-monitoring AI). The tabletop tests the governance process: Does the impact assessment cover the material risks? Is the human-oversight design adequate? What is the regulatory classification and obligation? Does the CISO sign off on the security posture? Does legal sign off on the regulatory risk? Who makes the final go/no-go decision, and on what authority? This scenario exposes gaps in the governance infrastructure before they matter.

---

## 13) Failure Modes and Anti-Patterns

This is the single source of full treatment for CAIO failure modes. One-line previews appear in Sections 1 and 3; all substance is here. The failure modes apply across archetypes, weighted by archetype note where they weight differently.

**Pilot purgatory and unrealized ROI.** The most prevalent failure mode: AI use cases accumulate in pilot without ever reaching sustained production. The root causes are typically a combination of an unclear production path in the original business case, insufficient MLOps/LLMOps infrastructure to productionize reliably, organizational resistance to changing the workflow the AI is meant to improve, and an absence of a formal go/no-go production gate. The anti-pilot-purgatory metric (M-01) and the benefits-realization metric (M-02) are the primary diagnostic signals. Only about 25% of organizations have moved 40% or more of their AI pilots into production (Deloitte, January 2026, n=3,235) [33]; the median is stuck.

**Governance theater.** Publishing an AI policy, forming an AI ethics committee, and announcing a set of responsible-AI principles -- without a live AI inventory, enforced gates, actual decision rights, or anyone accountable for follow-through. Governance theater provides liability cover without reducing risk. It is detectable by asking: Can you show me the AI inventory? Can you show me the last impact assessment? Can you show me the last AI governance body meeting minutes and what decision was made? If the answer is no to any of these, the governance is theater.

**Ethics-washing.** Asserting responsible-AI values in public communications while deploying AI systems without the operational infrastructure to enforce those values: no fairness testing, no explainability tooling, no contestation mechanism, no independent audit. Ethics-washing erodes internal and external trust faster than it builds it; the evidence signal is the gap between the stated responsible-AI commitment and the coverage of M-14 (impact assessments) and M-17 (control conformance).

**Shadow AI and ungoverned tool sprawl.** Business units and individual employees adopting generative AI tools -- often consumer-grade, with data-sharing terms that expose confidential data to third-party training -- outside any governance framework, because the CAIO's governance process is too slow or opaque to be useful. Shadow AI is partly a governance failure and partly a service-delivery failure: if the CAIO's AI governance process takes three months and the business unit can get a tool on a credit card in three hours, the incentives are aligned against governance. The remedy is a fast-track sanctioned-tool process, not just stricter controls.

**Treating generative and agentic systems as deterministic software.** Deploying probabilistic, instruction-following, tool-using AI systems with no evaluation pipeline, no production monitoring, no drift detection, and no adversarial testing -- because the delivery team shipped it the same way they would ship a rules engine. Generative AI produces variable outputs; agentic AI takes real-world actions. Both require evals, monitoring (M-11, M-16), human-oversight design, and red-teaming (M-19). This failure mode is especially dangerous in agentic systems because the blast radius of a tool-call error is larger than a mistaken text output [12].

**Over-centralized bottleneck versus ungoverned federation.** The CAIO who centralizes every AI decision, review, and approval becomes a bottleneck that slows business-unit AI delivery and drives shadow AI. The CAIO who federates without adequate governance standards, tooling, and monitoring loses coherence, safety, and regulatory coverage. The design challenge is a governance-services model that is fast enough to be used and rigorous enough to be trusted; the hub-and-spoke operating model (Section 10) addresses this, but it requires genuine investment in the central platform and standards, not just a governance body that meets quarterly.

**Neglecting data foundations.** Treating the governed data foundation as a given rather than as a dependency that requires active management. AI systems are only as good as the data they run on; data quality, lineage, access, and unstructured-data readiness (C-07; M-12) are partnership obligations between the CAIO and the CDO/CDAO, not background assumptions. The failure mode is most visible when a high-priority AI initiative stalls at production because the training or inference data does not meet the quality or access standards the AI requires.

**Chasing model novelty over business value.** Pursuing the latest foundation model or agentic framework as a technical objective, without a business case, a deployment plan, or a governance review. Model novelty does not compound into business value; a rigorous use-case portfolio process (C-02) and an evaluation-driven development standard (C-05) are the guardrails.

**Unmanaged model and AI supply-chain risk.** Using foundation-model APIs, open-source models, or third-party AI vendors without applying the same risk, security, and responsible-AI standards as internal systems. Third-party AI supply-chain risk includes model poisoning (data or weights), terms-of-service changes that affect data handling, vendor failure or acquisition, and lock-in. The CAIO's supply-chain governance policy (C-14) should require a third-party AI risk review at procurement and at the annual vendor-review cycle.

**Under-investing in AI security.** Treating AI security as a subset of conventional cybersecurity and leaving it entirely to the CISO, without a shared AI-specific threat model. AI systems introduce novel attack surfaces -- prompt injection, data poisoning, model extraction, tool-call abuse in agentic systems -- that conventional security controls do not address [11] [13]. The CISO partnership (C-11) requires the CAIO to understand the AI threat model well enough to commission and review red-team findings, set M-19 coverage targets, and escalate AI security incidents appropriately. Under-investment is particularly expensive in agentic systems with real-world tool access.

**Mismanaging the workforce and change dimension.** Launching AI deployments that displace or significantly alter jobs without a workforce communication plan, a reskilling offer, or engagement with the CHRO and employee-relations teams. Workforce anxiety about AI is real and organizationally costly; it suppresses adoption, generates shadow-AI resistance, and creates regulatory exposure in jurisdictions with worker-consultation obligations. The CAIO's change-leadership competency (C-13) is the named antidote, but it requires genuine partnership with the CHRO and a genuine upskilling commitment, not a town-hall reassurance.

**A hollow mandate that duplicates the CDO or CTO.** A CAIO appointment with no distinct enterprise decision rights -- no authority over AI policy, no go/no-go power, no budget ownership -- is a coordination cost, not a C-suite executive. The hollow mandate is often the result of an organization wanting the optics of a CAIO without the accountability and decision-rights restructuring that a real CAIO requires. The symptom is a CAIO whose scope is indistinguishable from an AI lead within the CTO's or CDO's organization; the remedy is explicit, written decision rights agreed with the CEO and board before the CAIO is appointed.

**EU AI Act provider/deployer mis-classification.** Organizations deploying third-party AI systems into their own operations and treating themselves as purely a deployer -- and therefore exempt from provider obligations -- when the customization, fine-tuning, or integration work they have done crosses the regulatory threshold for provider status under the EU AI Act. The consequence is that the organization is subject to provider obligations (conformity assessment, technical documentation, CE marking) it has not prepared for. The CAIO needs legal counsel current on the Act's provider/deployer distinction to classify each system correctly [14] [Volatile - verified June 2026, reverify before use].

---

## 14) Glossary and Abbreviations

This glossary defines terms used in a technical or disambiguated sense throughout this framework. Where a term is overloaded or contested, the definition states the sense used here.

**AIMS.** Artificial Intelligence Management System. A structured system for governing AI risk, performance, and accountability in an organization. ISO/IEC 42001:2023 is the first internationally certified AIMS standard [4].

**AI governance (enterprise sense).** Board- and executive-level oversight, policy, accountability structures, and risk and compliance management for an organization's AI programme. Distinguished throughout this framework from model governance / MLOps (see below). The enterprise-governance sense encompasses the AI inventory, AI use policy, decision rights, the AI governance body, impact assessments, and regulatory compliance. This is the sense in which C-09 uses the term.

**AI governance (model governance / MLOps sense).** The technical lifecycle controls for AI and machine-learning models: model and prompt versioning, validation, evaluation pipelines, monitoring, drift detection and remediation, and rollback. This sense is used in C-06 and C-10. The two senses are kept rigorously distinct throughout; "AI governance" alone is never used where the sense is ambiguous.

**AI TRiSM.** AI Trust, Risk, and Security Management. Gartner's publicly described framework of four capability layers for governing AI risk: explainability (making AI outputs interpretable and auditable), ModelOps (deploying and operating AI reliably), AI application security (defending against adversarial attacks and prompt injection), and privacy (protecting personal data in AI systems) [35].

**Agentic AI.** An AI system that plans and executes multi-step tasks by selecting and calling tools (APIs, code execution, web search, and so on) autonomously or with minimal human intervention, rather than simply returning a text response. Agentic systems introduce distinct operational and security risks, including goal hijack, tool misuse, identity and privilege abuse, and memory poisoning [12].

**Archetype (A-01 to A-04).** The four CAIO mandate types defined in Section 2 and locked in Section 2.3: A-01 (Governance-and-Risk-Led), A-02 (Value-and-Transformation-Led), A-03 (Build-and-Technical-Led), A-04 (Consolidated Chief Data and AI Officer / CDAO variant). All competency archetype-weighting notes reference these locked IDs. Most sitting CAIOs are a blend; the labels name where the mandate's center of gravity sits.

**CAIO.** Chief AI Officer. The senior-most executive accountable for an organization's enterprise-wide AI value, governance, and capability. Distinct from: CDAO (see below), CDO (Chief Data Officer, data-only mandate), and "Head of AI" (an AI lead without enterprise decision rights). The CAIO's mandate is enterprise-wide and requires explicit decision rights over AI policy, portfolio, and go/no-go; without them, the title is hollow. The US federal CAIO is a mandated role under OMB M-25-21 [23], distinct from and more narrowly scoped than the general-enterprise CAIO described by this framework.

**CDAO.** Chief Data and AI Officer. An executive who consolidates the data and AI remits in one seat, sharing an operating model and budget across the governed data foundation and the AI programme. The CDAO is the A-04 archetype of this framework. Distinct from the standalone CAIO, who treats the data foundation as a CDO/CDAO partnership dependency rather than an owned remit.

**CDO.** Chief Data Officer. An executive accountable for data strategy, quality, lineage, access, and the governed data foundation. The CAIO/CDO boundary in this framework: the CAIO depends on the data foundation and co-owns the data-readiness-for-AI agenda (C-07), but does not own data management itself.

**CoE.** Center of Excellence. In AI operating-model terms, a central AI function that sets standards, builds shared platforms, and provides enabling services while business units deliver against those standards. One of the four operating-model patterns in Section 10.

**Eval / Evaluation pipeline.** A systematic test of an AI model or agent against a defined set of inputs and acceptance criteria, used to validate quality, safety, and grounding before deployment and to monitor for drift in production. Not equivalent to traditional software testing; probabilistic AI outputs require repeated, statistically meaningful sampling against acceptance thresholds (M-07).

**GPAI.** General-Purpose AI. Under the EU AI Act, AI models trained on large amounts of data and capable of performing a wide range of tasks, including large language models. GPAI providers have distinct obligations under the Act from deployers of specific-purpose AI systems, with the GPAI Code of Practice (finalized 10 July 2025) providing implementation guidance [16].

**Head of AI.** A senior AI leader -- often at the VP or Director level -- who lacks CAIO-level enterprise decision rights. Distinguished from a CAIO throughout this framework: a Head of AI coordinates and enables; a CAIO has accountable authority over policy, portfolio, and go/no-go decisions enterprise-wide.

**LLMOps.** Large Language Model Operations. The MLOps discipline applied specifically to large language model deployment, evaluation, monitoring, prompt management, and FinOps (inference cost discipline). A component of C-06.

**MLOps.** Machine Learning Operations. The engineering discipline for reliably deploying, operating, monitoring, and maintaining machine-learning models in production, including CI/CD for models, evaluation pipelines, drift detection, and rollback. A component of C-06.

**Model risk management (MRM).** A formal risk-management discipline for identifying, measuring, and managing risks arising from the use of quantitative models, with SR 11-7 (Federal Reserve / OCC, 2011) the most-cited standard. Applied by analogy in this framework to AI and ML models, especially in regulated sectors (C-10). Distinct from enterprise AI governance (enterprise sense) and from model governance / MLOps.

**NIST AI RMF.** The NIST AI Risk Management Framework (AI 100-1, January 2023): a voluntary US framework structured around four functions -- Govern, Map, Measure, Manage -- for identifying and managing AI risks [1].

**Pilot purgatory.** A state in which AI use cases have passed a successful pilot but do not progress to sustained production, accumulating as unrealized ROI. The primary anti-pilot-purgatory metric is M-01 (AI use-case-to-production conversion rate). Full treatment of this failure mode is in Section 13.

**Provider / deployer (EU AI Act).** Under Regulation (EU) 2024/1689, a provider places an AI system on the EU market or puts it into service; a deployer uses a third-party AI system under their authority. The distinction is not purely contractual: an organization that fine-tunes, adapts, or significantly modifies a third-party AI system may be reclassified as a provider. Provider mis-classification is a named failure mode (Section 13) [14].

**RAG.** Retrieval-Augmented Generation. An architecture for grounding a generative AI system's outputs in a retrieved document corpus, reducing hallucination and enabling the system to answer from organization-specific knowledge without full model fine-tuning.

**SaMD.** Software as a Medical Device. AI-based or machine-learning-based software that meets the regulatory definition of a medical device and is subject to FDA oversight in the US, including the FDA's draft AI-device guidance [21].

---


## 15) References

Numbered endnotes, grouped by type. Every citation in this report resolves to an entry here. All URLs were fetched or resolved live on the access date shown (2026-06-01). Because the Chief AI Officer role and its surrounding standards and regulations move on a timescale of months, items that can plausibly change within 6 to 12 months carry a [Volatile - verified June 2026, reverify before use] flag. Prevalence and adoption figures are cited with their sample and date; where two reputable sources disagree, the spread is reported rather than an average.

### AI risk, management and governance standards

1. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), NIST. https://www.nist.gov/itl/ai-risk-management-framework (accessed 2026-06-01). January 2023; voluntary, structured around Govern, Map, Measure, Manage. The de facto US governance baseline US regulators cite by reference.
2. NIST Generative AI Profile (NIST AI 600-1), NIST. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (accessed 2026-06-01). July 2024; companion to AI RMF 1.0 mapping generative-AI risks to the four RMF functions.
3. NIST Adversarial Machine Learning: A Taxonomy and Terminology (NIST AI 100-2 E2025), NIST. https://csrc.nist.gov/pubs/ai/100/2/e2025/final (accessed 2026-06-01). March 2025 edition, superseding the 2023 edition; classifies evasion, poisoning, privacy and abuse attacks across predictive and generative AI. [Volatile - verified June 2026, reverify before use: NIST plans annual editions.]
4. ISO/IEC 42001:2023, Artificial intelligence management system (AIMS), ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/42001 (accessed 2026-06-01). The first certifiable international AI management-system standard; the AI analogue of ISO/IEC 27001.
5. ISO/IEC 23894:2023, AI guidance on risk management, ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/77304.html (accessed 2026-06-01). AI-specific risk guidance complementing ISO 31000; intended companion to ISO/IEC 42001.
6. ISO/IEC 22989:2022, AI concepts and terminology, ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/74296.html (accessed 2026-06-01). The common AI vocabulary underpinning the SC 42 standards family.
7. ISO/IEC 38507:2022, Governance implications of the use of AI by organizations, ISO/IEC JTC 1/SC 40. https://www.iso.org/standard/56641.html (accessed 2026-06-01). Extends IT governance (ISO/IEC 38500 family) to AI, including selection of human-oversight models for the governing body.
8. OECD Recommendation on Artificial Intelligence (AI Principles), OECD. https://oecd.ai/en/ai-principles (accessed 2026-06-01). Originally 2019, updated May 2024 (sustainability, bias, GPAI); 47 adherents including the EU and US; five values-based principles and five policy recommendations.
9. UNESCO Recommendation on the Ethics of Artificial Intelligence, UNESCO. https://www.unesco.org/en/artificial-intelligence/recommendation-ethics (accessed 2026-06-01). November 2021; the first global normative instrument on AI ethics, adopted by all 193 member states, with 11 policy action areas.
10. CSA AI Controls Matrix (AICM), Cloud Security Alliance. https://cloudsecurityalliance.org/artifacts/ai-controls-matrix (accessed 2026-06-01). v1.0 (July 2025); 243 control objectives across 18 domains, aligned to ISO 42001, ISO 27001 and NIST AI RMF. [Volatile - verified June 2026, reverify before use: active roadmap.]

### AI security

11. OWASP Top 10 for LLM Applications 2025, OWASP GenAI Security Project. https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ (accessed 2026-06-01). Released November 2024; the ten most critical LLM risks (prompt injection, sensitive-information disclosure, supply chain, data and model poisoning, excessive agency, and more). [Volatile - verified June 2026, reverify before use: OWASP revises this list.]
12. OWASP Top 10 for Agentic AI Applications 2026, OWASP GenAI Security Project. https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (accessed 2026-06-01). December 2025; agent-specific risks (goal hijack, tool misuse, identity and privilege abuse, memory and context poisoning, rogue agents). [Volatile - verified June 2026, reverify before use: first edition, cadence not yet set.]
13. MITRE ATLAS (Adversarial Threat Landscape for AI Systems), MITRE. https://atlas.mitre.org/ (accessed 2026-06-01). A living ATT&CK-style knowledge base of adversarial-AI tactics, techniques and case studies. [Volatile - verified June 2026, reverify before use: tactic and technique counts change every release; do not cite a specific count without checking the live matrix.]

### Regulation and law

14. EU AI Act, Regulation (EU) 2024/1689, European Parliament and Council of the EU. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (accessed 2026-06-01). In force August 2024; phased: prohibited practices and AI literacy from 2 Feb 2025, GPAI obligations from 2 Aug 2025, Annex III high-risk from 2 Aug 2026 under the base Regulation. See the Digital Omnibus entry for the proposed deferral. [Volatile - verified June 2026, reverify before use.]
15. Digital Omnibus AI Regulation proposal (COM/2025/836), European Commission / Parliament / Council. https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal (accessed 2026-06-01). Commission proposal 19 Nov 2025; political agreement 7 May 2026 would defer Annex III high-risk to 2 Dec 2027, embedded Annex I to 2 Aug 2028, and watermarking to 2 Dec 2026 — but as of 1 June 2026 it is NOT yet adopted or published in the Official Journal, so the base-Regulation 2 Aug 2026 date remains legally binding until then. [Volatile - verified June 2026, reverify before use: confirm Official Journal text before relying on the deferred dates.]
16. EU General-Purpose AI (GPAI) Code of Practice, European Commission / EU AI Office. https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai (accessed 2026-06-01). Final voluntary code, 10 July 2025; transparency, copyright and safety/security for GPAI model providers under Article 56; Commission enforcement of GPAI obligations from 2 Aug 2026.
17. GDPR, Regulation (EU) 2016/679, European Parliament and Council of the EU. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679 (accessed 2026-06-01). Applies fully to AI processing personal data; AI Act Article 10(5) permits limited special-category processing for bias testing under conditions. The two regimes are complementary.
18. Colorado SB 26-189, Automated Decision-Making Technology Act, Colorado General Assembly. https://leg.colorado.gov/bills/sb26-189 (accessed 2026-06-01). Signed 14 May 2026; effective 1 Jan 2027; repeals and replaces the original Colorado AI Act (SB 24-205) with a narrower notice-and-transparency framework. [Volatile - verified June 2026, reverify before use: AG rulemaking pending; cite SB 26-189, not the superseded SB 24-205.]
19. NYC Local Law 144, Automated Employment Decision Tools, NYC Department of Consumer and Worker Protection. https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page (accessed 2026-06-01). Effective 2023; enforcement since 5 July 2023; requires annual independent bias audits of AEDTs used in NYC hiring or promotion, with public summaries and candidate notice.
20. US federal enforcement-by-reference (FTC/EEOC and the NIST AI RMF), FTC / EEOC / NIST. https://www.ftc.gov/business-guidance/blog/2024/09/operation-ai-comply-continuing-crackdown-overpromises-ai-use-deception (accessed 2026-06-01). FTC, EEOC, CFPB and others reference NIST AI RMF principles; FTC's Operation AI Comply (Sept 2024) brought five actions against deceptive AI claims; underlying Title VII / ADA protections remain in force. [Volatile - verified June 2026, reverify before use: US enforcement posture is shifting.]
21. FDA draft guidance, AI-enabled device software functions (lifecycle and marketing submissions), US Food and Drug Administration. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing (accessed 2026-06-01). Draft issued Jan 2025 (comment period closed Apr 2025); the companion Predetermined Change Control Plan guidance was finalized Dec 2024. [Volatile - verified June 2026, reverify before use: still draft; do not cite as settled requirement.]
22. NAIC Model Bulletin on the Use of AI Systems by Insurers, National Association of Insurance Commissioners. https://content.naic.org/sites/default/files/inline-files/2023-12-4%20Model%20Bulletin_Adopted_0.pdf (accessed 2026-06-01). Adopted December 2023; expects insurers to govern AI through documented programs covering accountability, risk management and non-discrimination; adopted by more than half of US states by early 2026. [Volatile - verified June 2026, reverify before use: state adoption is increasing.]

### Public-sector and federal AI policy

23. OMB Memorandum M-25-21, Accelerating Federal Use of AI, US Office of Management and Budget. https://www.whitehouse.gov/wp-content/uploads/2025/04/M-25-21-Accelerating-Federal-Use-of-Artificial-Intelligence-through-Innovation-Governance-and-Public-Trust.pdf (accessed 2026-06-01). 3 April 2025; rescinds M-24-10; requires agency Chief AI Officers within 60 days, AI Governance Boards within 90 days, public AI use-case inventories, and minimum practices for high-impact AI; establishes the CAIO Council. The operative federal CAIO authority.
24. OMB Memorandum M-25-22, Driving Efficient Acquisition of AI in Government, US Office of Management and Budget. https://www.whitehouse.gov/wp-content/uploads/2025/04/M-25-22-Driving-Efficient-Acquisition-of-Artificial-Intelligence-in-Government.pdf (accessed 2026-06-01). 3 April 2025; companion to M-25-21 governing how agencies acquire AI (competition, performance tracking, cross-functional procurement).
25. Executive Order 14179, Removing Barriers to American Leadership in AI, The White House. https://www.federalregister.gov/documents/2025/01/31/2025-02172/removing-barriers-to-american-leadership-in-artificial-intelligence (accessed 2026-06-01). Signed 23 Jan 2025; directs review and potential rescission of EO 14110-era actions. The CAIO and AI Governance Board requirements flow from OMB M-25-21, not the EO text. Historical baseline: EO 14110 (Oct 2023) and OMB M-24-10 (Mar 2024). [Volatile - verified June 2026, reverify before use.]
26. Federal Chief AI Officer (CAIO) Council, US Office of Management and Budget. https://www.cio.gov/ (accessed 2026-06-01). Established by M-25-21 as the primary interagency AI coordination body, with all CFO Act agencies represented. [Volatile - verified June 2026, reverify before use: membership and agency CAIO appointments change; cite M-25-21 for the mandate.]

### Governance, board and global research

27. NACD 2024 Blue Ribbon Commission, Technology Leadership in the Boardroom, National Association of Corporate Directors. https://www.nacdonline.org/all-governance/governance-resources/governance-research/blue-ribbon-commission-reports/BRC/2024/tech-leadership-in-the-boardroom/ (accessed 2026-06-01). October 2024; board guidance on governing AI, data and cyber risk. NACD's 2025 board-practices survey reports more than 62% of directors scheduling full-board AI agenda time and about 40% of companies charging a committee with AI oversight (up from roughly 11% a year earlier). [Volatile - verified June 2026, reverify before use.]
28. WEF AI Governance Alliance Briefing Paper Series, World Economic Forum. https://www.weforum.org/publications/ai-governance-alliance-briefing-paper-series/ (accessed 2026-06-01). January 2024; the Presidio AI Framework plus responsible-transformation and global-governance papers; a 250+ member normative output, not a benchmark study.
29. MIT CISR, Enterprise IT Operating Models in the AI Era, MIT Center for Information Systems Research. https://cisr.mit.edu/publication/2025_1201_EntITOperatingModels_ThorogoodWoerner (accessed 2026-06-01). December 2025 (n=152 enterprises); identifies four operating models and finds AI is blurring IT and business-unit boundaries, requiring rethought operating models.
30. Stanford HAI Artificial Intelligence Index Report 2026, Stanford Institute for Human-Centered AI. https://hai.stanford.edu/ai-index/2026-ai-index-report (accessed 2026-06-01). April 2026 (covers 2025); organizational AI adoption around 88%; 47 countries legislating AI while governance lags technical capability. [Volatile - verified June 2026, reverify before use: updated annually.]
31. IAPP AI Governance Profession Report 2025, IAPP and Credo AI. https://iapp.org/resources/article/ai-governance-profession-report (accessed 2026-06-01). April 2025 (n=670+, 45 countries); 77% of organizations working on AI governance (about 90% among AI users); about half of AI-governance professionals sit in ethics, compliance, privacy or legal. [Volatile - verified June 2026, reverify before use.]

### Benchmarks and market research

32. McKinsey, The State of AI in 2025, McKinsey & Company / QuantumBlack. https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai (accessed 2026-06-01). November 2025 (n=1,993 across 105 nations). 'AI high performers' (attributing 5%+ of EBIT to AI with significant value) are about 6% of respondents and far likelier to pursue enterprise-wide transformation; useful for grounding 'top-decile' proxies. [Volatile - verified June 2026, reverify before use.]
33. Deloitte, State of Generative AI in the Enterprise (7th edition), Deloitte. https://www.deloitte.com/us/en/what-we-do/capabilities/applied-artificial-intelligence/content/state-of-ai-in-the-enterprise.html (accessed 2026-06-01). January 2026 (n=3,235, 24 countries); only about 25% of organizations have moved 40%+ of AI pilots into production; sanctioned-AI workforce access roughly rose from under 40% to about 60% in a year. [Volatile - verified June 2026, reverify before use.]
34. IBM Institute for Business Value, CEO study on AI-era C-suite roles, IBM Institute for Business Value. https://newsroom.ibm.com/2026-05-04-ibm-study-ceos-are-reshaping-c-suite-roles-for-the-ai-era (accessed 2026-06-01). May 2026 CEO study (n=2,000) reports 76% of organizations with a CAIO, up from 26% in IBM's 2025 CAIO-specific study (n=600+ CAIOs, July 2025), which also found centralized-model CAIOs delivering up to 36% higher ROI. Cite either figure only with its sample and date; the two are frequently misquoted. [Volatile - verified June 2026, reverify before use.]
35. Gartner, AI TRiSM (Trust, Risk and Security Management), Gartner. https://www.gartner.com/en/information-technology/glossary/ai-trism (accessed 2026-06-01). Publicly described as four capability layers (explainability, ModelOps, AI application security, privacy). Gartner's '50% improvement in adoption by 2026' is a 2023 forward forecast, not a measured outcome, and must be tagged [UNVERIFIED - Gartner analyst forecast] if used. [Volatile - verified June 2026, reverify before use.]
36. Foundry (CIO.com), State of the CIO 2026, Foundry. https://foundryco.com/research/state-of-the-cio/ (accessed 2026-06-01). 2026 (n=662 IT leaders + 249 line-of-business); about 19% report AI initiatives met or exceeded business goals; 40% cite a lack of in-house expertise as a scaling barrier. [Volatile - verified June 2026, reverify before use.]

### Profession and credentials

37. IAPP AIGP (Artificial Intelligence Governance Professional), IAPP. https://iapp.org/certify/aigp (accessed 2026-06-01). Governance-first credential, no prerequisites; body of knowledge versioned and refreshed (v2.1, February 2026). [Volatile - verified June 2026, reverify before use: body of knowledge is updated periodically.]
38. ISACA AAISM (Advanced in AI Security Management), ISACA. https://www.isaca.org/credentialing/aaism (accessed 2026-06-01). Requires an active CISM or CISSP; AI security governance and risk specialization. [Volatile - verified June 2026, reverify before use: domains track EU AI Act and NIST AI RMF updates.]
39. ISACA AAIA (Advanced in AI Audit), ISACA. https://www.isaca.org/credentialing/aaia (accessed 2026-06-01). Requires CISA or an equivalent audit/accounting designation; domains cover governance and risk, AI operations, and AI auditing. [Volatile - verified June 2026, reverify before use.]
40. PECB ISO/IEC 42001 Lead Implementer, PECB. https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001/iso-iec-42001-lead-implementer (accessed 2026-06-01). Implementing and managing an AI management system (AIMS) per ISO/IEC 42001; no formal prior certification required.
41. PECB ISO/IEC 42001 Lead Auditor, PECB. https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001/iso-iec-42001-lead-auditor (accessed 2026-06-01). Auditing an AIMS using ISO/IEC 17021-1 and ISO 19011 principles; no formal prior certification required.
42. ISC2 AI Security Certificate, ISC2. https://www.isc2.org/professional-development/certificates/build-ai-strategy (accessed 2026-06-01). A continuing-education certificate (six courses, 16 CPE) launched July 2025, not a standalone exam; ISC2 separately integrated AI topics into its core exams (April 2026). [Volatile - verified June 2026, reverify before use.]

### Executive-search and leadership (public structure only)

43. Korn Ferry Leadership Architect, Korn Ferry. https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect (accessed 2026-06-01). Public structure only: 38 competencies in 12 clusters and 4 factors (Thought, Results, People, Self), plus 10 Career Stallers and Stoppers. Detailed definitions and guides are proprietary and not reproduced.
44. Spencer Stuart, The Rise of the Chief Artificial Intelligence Officer, Spencer Stuart. https://www.spencerstuart.com/research-and-insight/rise-of-the-chief-artificial-intelligence-officer (accessed 2026-06-01). February 2024; public CAIO thought leadership on reporting lines, required attributes and early adoption; public framing only.
45. Russell Reynolds, leading through AI transformation (RRA Systems View), Russell Reynolds Associates. https://www.russellreynolds.com/en/insights/articles/the-rra-systems-view-on-leading-through-ai-transformation (accessed 2026-06-01). August 2024; a public systems view of C-suite AI leadership and AI-leadership career pathways; public framing only.
46. Heidrick & Struggles, 2025 AI, Data and Analytics Officers report, Heidrick & Struggles. https://www.heidrick.com/en/insights/data-analytics-artificial-intelligence/2025-ai-data-analytics-officers-ai-report (accessed 2026-06-01). February 2026; public reporting on how organizations structure, govern and reward AI leadership (operating models, compensation, governance). Public structure and data only. [Volatile - verified June 2026, reverify before use.]
47. Gartner, survey on CDAO responsibility for AI strategy, Gartner. https://www.gartner.com/en/newsroom/press-releases/2025-05-12-gartner-survey-finds-seventy-percent-of-cdaos-are-responsible-for-artificial-intelligence-strategy-and-operating-model (accessed 2026-06-01). May 2025; about 70% of CDAOs own AI strategy and the operating model, and while a majority of organizations have a head of AI most lack an explicit CAIO title; useful for the CAIO/CDAO consolidation debate. [Volatile - verified June 2026, reverify before use.]


**Defensibility.** Section 5 Table D (AI standards crosswalk: NIST AI RMF, ISO/IEC 42001, EU AI Act, OECD AI Principles) carries the greatest evidentiary weight -- these are fully public, versioned instruments. Tables A-C (Korn Ferry, Spencer Stuart / Russell Reynolds / Heidrick, Gartner) are inherently weaker for an emergent role: no firm yet publishes a mature CAIO-specific competency instrument, so mappings to general leadership constructs or adjacent-role (CDAO/CTO/CDO) public write-ups are tagged [Inferred] or [Proxy-adjacent]. Table D is the anchor; Tables A-C are supporting context with explicit emergence caveats.

**Verify before board use.** (1) EU AI Act high-risk date: 2 August 2026 under the base Regulation is legally binding; the Digital Omnibus proposal would defer it to 2 December 2027, but as of 1 June 2026 it has political agreement only, not Official Journal adoption -- present both with the "provisional" caveat [15] [Volatile - verified June 2026, reverify before use]. (2) US federal AI policy: OMB M-25-21 is the operative CAIO authority, but direction is volatile [23] [Volatile - verified June 2026, reverify before use]. (3) IBM CAIO prevalence figures (76%, n=2,000, May 2026 CEO study; 26%, n=600+, July 2025 CAIO study) reflect different samples; never cite bare [34] [Volatile - verified June 2026, reverify before use]. (4) FDA AI-device guidance is still DRAFT [21] [Volatile - verified June 2026, reverify before use]. (5) Credentials: IAPP AIGP body-of-knowledge version, ISACA AAISM/AAIA prerequisites, and ISC2 certificate structure should be confirmed directly with each credentialing body [37] [38] [39] [42] [Volatile - verified June 2026, reverify before use]. (6) Colorado SB 26-189 AG rulemaking is pending [18] [Volatile - verified June 2026, reverify before use].

**Inferences and proxies.** "World-class" anchors are triangulated from adjacent-role evidence (CDAO, CTO, CISO) and observable outcomes -- the CAIO population is thin and recent. The four archetypes (A-01 to A-04) are this framework's own construct; they are not a proprietary instrument. Most AI value metrics (Section 8) carry an Emerging or Proxy maturity tag reflecting the honest state of AI metric practice.
