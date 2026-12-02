### Domain C. AI Governance, Risk, Ethics and Assurance

Domain C is where the CAIO earns trust as a steward rather than an advocate. It covers four interlocking but distinct layers: responsible AI practice and ethics-board stewardship (C-08), enterprise AI governance, policy and regulatory fluency (C-09), model and AI risk management (C-10), and AI security and adversarial resilience as a CISO partnership (C-11). The disambiguation rule applies throughout: "AI governance" in this domain means the enterprise policy, inventory and assurance layer (C-09) -- not the model-lifecycle controls (C-10) and not the security perimeter (C-11). Domain C weighs most heavily for A-01 (Governance-and-Risk-Led); it is table stakes for every archetype as regulatory obligations accumulate and boards begin asking harder questions. Metric definitions and formulas are in Section 8; the full regulation catalogue is in Section 11 (cross-reference, do not duplicate here); operating-model benchmarks are in Section 10.

#### C-08 Responsible AI, Ethics and Trust

**Definition.** Operationalizes fairness, transparency, explainability, human oversight and contestability -- aligning with OECD AI Principles [oecd-ai-principles] and UNESCO Recommendation on the Ethics of AI [unesco-ai-ethics] -- so trust is engineered into AI systems through governance machinery, not asserted through marketing.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where responsible AI is the mandate's center of gravity; High for A-02 (Value-and-Transformation-Led), A-03 (Build-and-Technical-Led), and A-04 (CDAO variant), where ethics-washing is the specific named failure mode (Section 13).

| Level | Observable behaviors |
|---|---|
| Practitioner | Applies an existing responsible-AI checklist to a use case; surfaces a fairness or explainability issue in a model-review gate; documents who approved a high-risk deployment. |
| Advanced | Charters and runs an AI ethics board or review committee with real decision rights and a clear escalation path; maps OECD/UNESCO principles [oecd-ai-principles][unesco-ai-ethics] to the organization's AI development lifecycle; introduces bias testing and explainability requirements into the build process. |
| Expert | Designs contestability and human-override mechanisms into deployed AI systems; produces impact assessments that surface harm across population subgroups; the ethics review is a genuine gate, not a rubber stamp; builds the institutional record that a regulator or Board can read. |
| World-Class | Responsible-AI practice is embedded in engineering culture, not a compliance overlay; the organization's AI systems are auditable and reproducible; third-party auditors find no material gap; the CAIO is cited as a sector reference for trustworthy-AI practice; adjacent C-suite (CLO, CISO, CHRO) treat the ethics function as a credible partner, not a friction point. |

**Evidence signals.** An AI ethics board charter and its decision log; bias-testing results across deployment-lifecycle gates; impact-assessment reports for high-risk systems; explainability documentation (the "why this output" record); a human-override and contestability workflow; third-party audit outcomes; published transparency reports or public AI use-case inventories.

**KPIs/OKRs.**
- M-11 AI incident rate (count of harmful or non-compliant outputs per period) -- lagging; Emerging maturity. The primary audit signal.
- M-14 High-risk AI impact-assessment coverage (% of high-risk systems with a completed, current assessment) -- leading; Emerging maturity. Keeps the pipeline visible.
- M-17 Control conformance to AI framework (% of NIST AI RMF / ISO 42001 controls implemented and evidenced [nist-ai-rmf][iso-42001]) -- lagging; Emerging maturity. Shows the governance architecture is real.

**Anti-patterns.** Publishing a principles document that reaches no engineer (ethics-washing); treating the AI ethics board as a post-hoc communications function rather than a pre-deployment gate; outsourcing fairness decisions to the model vendor without reviewing the outputs.

**Practice drill.** For 30 to 45 days, attend one AI model-review or deployment-approval meeting per week as an observer; assess whether responsible-AI criteria were applied, documented, and enforced -- not just mentioned.

**Try this next week.** Pick one deployed AI system that touches a high-stakes decision (hiring, lending, clinical, benefits) and ask: who could contest an output from this system, and how? If the answer is unclear, you have found your first design gap.

---

#### C-09 AI Governance, Policy and Regulatory Fluency

**Definition.** Runs enterprise AI governance -- the NIST AI RMF Govern function [nist-ai-rmf], ISO/IEC 42001 AIMS [iso-42001], the AI use policy, the AI inventory and registry, and decision-rights allocation across the business -- while maintaining operational fluency in the legal landscape the enterprise operates under: EU AI Act provider and deployer obligations [eu-ai-act], US state and sectoral regimes, IP and privacy overlaps. The full regulation catalogue lives in Section 11 and is cross-referenced, not duplicated, here.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where this is the primary mandate; High for A-04 (CDAO variant), whose consolidated remit spans the data and AI policy layers; Medium for A-02 and A-03, who must still meet obligations but lead from value or build and rely on C-09 expertise.

| Level | Observable behaviors |
|---|---|
| Practitioner | Maintains an AI inventory for an owned function; applies the organization's AI use policy to a project; maps a use case to a regulatory tier. |
| Advanced | Operates the enterprise AI registry as a living record; assigns risk tiers under NIST AI RMF [nist-ai-rmf] and ISO/IEC 42001 [iso-42001] consistently; translates EU AI Act deployer obligations [eu-ai-act] and US sectoral requirements into internal controls; maintains a regulatory horizon calendar. |
| Expert | Designs and runs the full enterprise AI governance architecture (policy, registry, decision rights, review cadence); achieves ISO/IEC 42001 AIMS certification or a Board-accepted equivalent; maintains demonstrable regulatory readiness before obligations become enforcement; negotiates AI IP and data-processing terms with legal fluency. |
| World-Class | The enterprise AI governance program is a strategic differentiator and a regulator-trusted reference; the CAIO anticipates regulatory evolution -- EU AI Act Digital Omnibus timeline changes [eu-ai-act-digital-omnibus], new state regimes like Colorado SB 26-189 [colorado-ai-act] -- and moves the enterprise ahead of them; public-sector peers and industry bodies cite the organization's governance architecture as a benchmark. |

**Evidence signals.** The enterprise AI inventory and tiering record; the AI use policy and its version history; NIST AI RMF Govern-function outputs or ISO/IEC 42001 certification [nist-ai-rmf][iso-42001]; impact-assessment coverage for high-risk AI; regulatory readiness assessments and audit outcomes; Board and audit-committee AI-governance briefings; contract terms for AI data processing and IP.

**KPIs/OKRs.**
- M-13 AI inventory coverage (% of AI systems in use registered in the enterprise registry) -- leading; Emerging maturity. The foundational governance signal; you cannot govern what you cannot see.
- M-14 High-risk AI impact-assessment coverage (% of high-risk AI systems with a completed, current assessment) -- leading; Emerging maturity. Cross-referenced with C-08.
- M-17 Control conformance to AI framework (% of applicable NIST AI RMF / ISO 42001 controls implemented and evidenced [nist-ai-rmf][iso-42001]) -- lagging; Emerging maturity. Shows the architecture is live, not documented.
- M-18 Regulatory readiness coverage (% of in-scope AI systems meeting their mapped regulatory obligations) -- lagging; Emerging maturity. The enforcement-readiness signal. Flag each system against EU AI Act article/tier and the relevant US sectoral regime.

**Anti-patterns.** An AI inventory that lasts the audit cycle and then stagnates; treating regulatory fluency as a legal team function the CAIO does not need to own; writing a governance framework to a standard without achieving implementation depth -- the document passes, the practice does not.

**Practice drill.** Over 30 days, pull the enterprise AI inventory and personally classify five uncategorized systems against the EU AI Act risk tiers [eu-ai-act] and one US sectoral obligation; surface the gaps in writing to the governance committee.

**Try this next week.** Ask: if our regulator requested our AI inventory and supporting documentation today, could we produce it within 48 hours? Identify the one gap that makes the answer "no."

---

#### C-10 AI Risk and Model Risk Management

**Definition.** Tiers AI risk, validates and monitors models, and manages drift and evaluation failure. Apply model-risk management to the model type and context: use the interagency guidance for models within its banking scope [fed-sr-26-2], and adapt evaluation and oversight for generative and agentic systems, drawing on the voluntary NIST generative AI profile where relevant [nist-ai-genai-profile] and the public AI TRiSM framing [gartner-ai-trism]. This is the model-governance / MLOps layer, distinct from enterprise governance (C-09) and security (C-11).

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where model risk management rigor is a Board expectation; High for A-04 (CDAO variant), whose consolidated remit includes the model-monitoring layer; Medium for A-02 and A-03, where model risk is real but owned through the MLOps partnership with C-06.

| Level | Observable behaviors |
|---|---|
| Practitioner | Classifies a model into a risk tier; tracks model performance against a defined threshold; flags a drift event and escalates it with context. |
| Advanced | Maintains a model inventory with validation status and monitoring coverage; runs pre-deployment validation against documented acceptance criteria; applies NIST AI RMF Map/Measure functions [nist-ai-rmf] and ISO/IEC 23894 risk-management guidance [iso-23894] to new deployments; detects and remediates drift within a target window. |
| Expert | Designs tiering, validation, monitoring, and incident response for each model type. Can produce an inventory with applicability decisions, validation and monitoring records, and named owners for exceptions. Separates the scope of bank supervisory guidance [fed-sr-26-2] from voluntary generative AI practices [nist-ai-genai-profile] and can explain both to the board risk committee or an independent reviewer. |
| World-Class | Model risk management is an embedded, automated discipline -- drift detection triggers remediation without manual escalation; the organization publishes model-risk governance practices that regulators and peers reference; the CAIO and CRO co-own a unified AI risk taxonomy that the Board uses for enterprise risk reporting. |

**Evidence signals.** The model inventory with tiering and validation status; validation reports and their sign-off trail; model-monitoring dashboards (drift, accuracy degradation, anomaly rates); incident logs for model failures; a documented remediation-and-retraining cadence; AI risk reporting into the Board's risk committee; alignment artifacts with NIST AI RMF or ISO/IEC 23894 [nist-ai-rmf][iso-23894].

**KPIs/OKRs.**
- M-15 Model risk coverage (% of in-scope models that are validated and under active monitoring) -- leading; Emerging maturity. The foundational model-risk signal.
- M-16 Drift detection and remediation rate (% of monitored models where drift is detected and remediated within the target time) -- leading; Emerging maturity. Operational discipline, not just detection.
- M-11 AI incident rate (count of AI incidents per usage period) -- lagging; Emerging maturity. The outcome signal for the model-risk program; rising incidents with stable coverage means the validation gate has gaps.

**Anti-patterns.** Treating model validation as a one-time pre-launch activity rather than a continuous monitoring function; assuming the revised interagency guidance directly covers generative or agentic systems, or interpreting that scope exclusion as a reason not to govern them; measuring only model accuracy in isolation while fairness and adversarial robustness go unmonitored.

**Practice drill.** For 45 to 60 days, review one monitored model's performance dashboard each week; assess whether the drift signal, threshold, and remediation trigger are calibrated to the actual business consequence of a bad output -- not just a statistical threshold.

**Try this next week.** Pick your highest-business-impact AI model and ask: what is the detection-to-remediation time when it drifts? If the answer is "we would find out from the business," the monitoring is not production-grade.

---

#### C-11 AI Security and Adversarial Resilience

**Definition.** Defends AI systems against prompt injection, data poisoning, and model and tool supply-chain attack -- using OWASP Top 10 for LLM Applications [owasp-llm-top10], OWASP Top 10 for Agentic AI Applications [owasp-agentic-top10], and MITRE ATLAS adversarial AI tactics [mitre-atlas] as the primary threat frameworks -- as a CISO partnership, not a re-derived security program. The CAIO/CISO boundary is set in Section 2: the CISO owns the enterprise security posture; the CAIO ensures AI-specific threat modeling is embedded in that posture and that AI development teams understand the AI attack surface.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led) and A-03 (Build-and-Technical-Led), where the AI attack surface is central to the mandate; High for A-04 (CDAO variant); Medium for A-02 (Value-and-Transformation-Led). Agentic systems sharply raise the security weight regardless of archetype -- an autonomous agent with tool access and memory presents a qualitatively different attack surface than a batch prediction model.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies prompt injection and data-poisoning risks in a project review; escalates an AI-specific security gap to the CISO team; reads a MITRE ATLAS case study [mitre-atlas] and maps it to an internal system. |
| Advanced | Incorporates AI threat modeling into the AI development lifecycle gate; applies OWASP LLM and agentic top-ten risks [owasp-llm-top10][owasp-agentic-top10] to deployment decisions; co-owns the AI-specific red-team exercise with the CISO; tracks open AI security findings to remediation. |
| Expert | Designs the AI security testing program -- adversarial probing, red-teaming, supply-chain review for foundation models and third-party AI APIs -- jointly with the CISO; establishes AI-specific incident-response playbooks; governs the foundation-model and tool supply chain for security assurance requirements; models the security implication of moving from batch prediction to autonomous agents [owasp-agentic-top10][mitre-atlas]. |
| World-Class | The CAIO-CISO partnership produces an AI threat model that is current, evidence-based, and integrated into the enterprise security program; AI red-team findings drive model architecture decisions and supply-chain contract terms; the organization's AI security posture is a Board-reported control, not a footnote; the CAIO is a recognized voice on agentic-AI security at sector or industry level. |

**Evidence signals.** AI-specific threat model documents; red-team and adversarial-testing reports for LLM and agentic deployments; AI security test coverage metrics (% of AI systems with current adversarial testing); supply-chain security assurance documentation for foundation models and third-party AI APIs; AI-specific incident-response playbooks and tabletop exercise records; joint CAIO-CISO governance artefacts; Board-level AI security reporting. [Volatile - verified June 2026, reverify before use: OWASP LLM and agentic top-ten lists are updated; MITRE ATLAS technique catalogue evolves; reverify current threat landscape.]

**KPIs/OKRs.**
- M-19 AI security test coverage (% of AI systems with current red-team / adversarial testing against the AI threat model) -- leading; Emerging maturity. The pipeline health signal.
- M-20 AI security incident response time (mean time to detect and respond to AI-specific security incidents: prompt injection, data poisoning, model exfiltration) -- lagging; Proxy maturity. The operational outcome.
- M-11 AI incident rate (count of AI incidents per period, security-origin subset) -- lagging; Emerging maturity. Cross-referenced with C-08 and C-10 for the full incident picture.

**Anti-patterns.** Treating AI security as identical to application security without adapting controls to probabilistic, prompt-driven systems; leaving foundation-model and API supply-chain security entirely to the vendor's trust-and-safety team; running a red-team exercise on batch models but not on agentic deployments where the attack surface is materially larger.

**Practice drill.** Over 30 to 45 days, sit in on one CISO-led threat-modeling or red-team session per month; bring the OWASP LLM or agentic top-ten list [owasp-llm-top10][owasp-agentic-top10] and ask whether the AI-specific attack vectors are on the scope.

**Try this next week.** Map your three most critical AI systems -- especially any autonomous agents -- to the OWASP agentic top-ten risk categories [owasp-agentic-top10]; note which risks have a current control and which do not. Share the gap list with your CISO.

---

### Domain D. Leadership, Talent, Change and Operating Model

Domain D is the CAIO's organizational mandate: building the scarce AI talent base and organization-wide literacy that make adoption possible (C-12), leading the human side of AI transformation -- culture, workforce anxiety, and the adoption disciplines that turn deployed AI into durable change (C-13), and choosing and running the AI operating model while governing the foundation-model, platform, and third-party supply chain (C-14). These three competencies are deeply interdependent: the right operating model (C-14) shapes who gets hired and how literacy scales (C-12), and both fail without the change leadership that earns the workforce (C-13). Domain D weights steadily across all four archetypes but shifts emphasis: A-02 (Value-and-Transformation-Led) weights change leadership most; A-03 (Build-and-Technical-Led) weights engineering talent and supply-chain governance most; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most. Operating-model benchmarks live in Section 10 (cross-reference, do not duplicate here); metric definitions are in Section 8.

#### C-12 AI Talent, Literacy and Workforce Enablement

**Definition.** Wins scarce AI talent -- ML engineers, AI product managers, safety/ethics specialists, and the generalist AI-fluent workforce -- while building organization-wide AI literacy at scale, including fulfilling the EU AI Act Article 4 obligation to provide appropriate AI literacy training to those who operate or oversee AI systems [eu-ai-act]. Role redesign, upskilling pathways, and responsible AI practice are the mechanisms; the talent market context is set in Section 9.

**Archetype weighting.** High across all four archetypes; A-02 (Value-and-Transformation-Led) weights organization-wide literacy and adoption-enabling training most; A-03 (Build-and-Technical-Led) weights deep technical talent -- ML engineers, AI platform engineers, evaluation specialists -- most; A-04 (CDAO variant) weights data-and-AI talent as a consolidated pipeline.

| Level | Observable behaviors |
|---|---|
| Practitioner | Delivers a role-appropriate AI literacy module to a team; contributes to one AI job description with realistic, current requirements; tracks a small AI-talent pipeline. |
| Advanced | Designs and runs a tiered AI literacy program -- end-user, practitioner, and builder tracks -- with completion tracking and EU AI Act Article 4 coverage [eu-ai-act]; builds and maintains a talent pipeline for critical AI roles; partners with the CHRO on AI-role design and compensation benchmarking for a market where supply is tight. |
| Expert | Drives organization-wide AI literacy coverage with measurable behavior change (not just training completions); designs career pathways that retain scarce AI talent without requiring constant salary escalation; enables the workforce to use AI safely and well in redesigned roles; the Article 4 obligation is met with documented evidence [eu-ai-act], not a checkbox. |
| World-Class | AI literacy is a demonstrated competitive advantage -- the enterprise can adopt new AI capabilities faster than peers because the workforce is genuinely ready; critical AI talent is retained through career development, not just compensation; the CAIO's workforce-enablement model is cited by peers and analysts as a reference [ibm-ibv-caio]; workforce trust in AI tools is reflected in satisfaction and adoption metrics. |

**Evidence signals.** AI literacy training completion by role track with EU AI Act Article 4 coverage documentation [eu-ai-act]; literacy assessment outcomes and behavior-change measures (not just completion rates); AI talent fill and retention data; role-redesign documentation and CHRO partnership artifacts; employee AI-tool satisfaction and adoption rates; talent benchmark analysis against the external market.

**KPIs/OKRs.**
- M-21 AI literacy coverage (% of in-scope workforce completing role-appropriate AI literacy training -- supports EU AI Act Article 4 [eu-ai-act]) -- leading; Emerging maturity. The reach signal; pair with a quality or behavior-change measure to avoid gaming.
- M-22 AI talent fill and retention rate (combined fill rate of priority AI roles and retention of critical AI talent) -- lagging; Proxy maturity. The talent-supply signal; Proxy because AI-specific roles are still evolving in definition.
- M-23 AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. Connects literacy to adoption confidence; cross-referenced with C-13.

**Anti-patterns.** Counting training completions as a proxy for AI literacy without measuring whether the behavior changed; designing AI-literacy programs as one-size-fits-all when an ML engineer and a finance manager need fundamentally different content; treating EU AI Act Article 4 [eu-ai-act] as a compliance checkbox rather than an opportunity to build genuine capability.

**Practice drill.** Over 30 days, attend one AI literacy session as a participant (not a presenter); assess whether the content is accurate, role-relevant, and actionable for the audience in the room -- and where it falls short.

**Try this next week.** Ask five employees in non-technical roles what they understand about how the AI tools they use make decisions. The answers will tell you whether your literacy program is changing behavior or just filling a completion report.

---

#### C-13 Change Leadership and AI Adoption

**Definition.** Leads the human side of AI -- managing workforce fear and the automation and job-redesign conversation honestly, building the cultural readiness and psychological safety that allow experimentation, and applying the operating disciplines (reinforcement, measurement, feedback loops) that turn deployed AI into durable adoption. Product-side adoption design lives in C-03; this competency owns the organizational change capacity.

**Archetype weighting.** Very High for A-02 (Value-and-Transformation-Led), where adoption is where the mandate is won or lost; High for A-01 (Governance-and-Risk-Led) and A-04 (CDAO variant), where trust and legitimacy enable governance to function; Medium for A-03 (Build-and-Technical-Led), where the focus is on engineering culture and less on enterprise-wide adoption.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies the adoption blockers for a specific AI deployment (fear, skill gap, incentive mismatch, unclear workflow); runs a structured listening session with the affected team; communicates AI capabilities and limitations honestly. |
| Advanced | Designs a change program for an AI deployment that addresses the workforce-fear and automation-conversation explicitly, not euphemistically; measures adoption beyond launch-day usage (active, recurring use); builds feedback loops so AI tools improve from user input rather than user workarounds. |
| Expert | Creates the organizational conditions for AI experimentation and productive failure -- psychological safety, clear escalation, no blame for flagging a bad AI output; manages the automation conversation at scale with candor about role redesign; the change capacity the CAIO builds allows the enterprise to adopt successive AI waves without repeated crisis. |
| World-Class | AI adoption is culturally embedded -- the workforce actively surface improvement opportunities rather than waiting for the CAIO to push; workforce trust in AI tools is a Board-reported strategic asset, not an HR metric [mckinsey-state-of-ai][deloitte-state-of-genai]; the CAIO's approach to the automation and displacement conversation is cited as a model of transparent, human-centered leadership. |

**Evidence signals.** AI adoption and active-usage metrics beyond launch; user-satisfaction and trust survey results; documented workforce listening and feedback sessions; change-program design documents including the automation-conversation playbook; psychological-safety assessments for AI-adjacent teams; usage patterns showing sustained, deepening engagement rather than declining post-launch; CEO and Board confidence in the AI adoption trajectory.

**KPIs/OKRs.**
- M-05 AI adoption / active-usage rate (% of target users actively using a deployed AI capability over a defined period) -- leading; Emerging maturity. The primary adoption signal; track cohort curves, not point-in-time snapshots.
- M-23 AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. The trust signal; cross-referenced with C-12.
- M-21 AI literacy coverage (% of in-scope workforce completing role-appropriate literacy training [eu-ai-act]) -- leading; Emerging maturity. Cross-referenced with C-12; literacy is the prerequisite for adoption.

**Anti-patterns.** Measuring adoption by launch-day activation while active usage declines within 30 days; running the automation conversation as a communications exercise rather than a genuine dialogue (announcing job safety without redesigning roles); treating psychological safety as a soft topic and failing to build the structural conditions -- clear escalation, no blame for surfacing errors -- that make it real.

**Practice drill.** For 30 days, hold one structured listening session per week with a team actively using an AI tool; ask specifically: what worries you about this tool, what would make it more trustworthy, and what would happen to your work if it disappeared tomorrow?

**Try this next week.** Find the AI deployment in your portfolio with the highest day-one activation rate and check its active-usage rate 60 days later. If the gap is large, your adoption program starts after launch, not before it.

---

#### C-14 AI Operating Model, Vendor and Supply-Chain Management

**Definition.** Chooses and runs the AI operating model -- centralized AI CoE, federated, hub-and-spoke, or hybrid -- with clear RACI and a funding model that can survive budget pressure, while governing the foundation-model, platform and third-party AI supply chain: open vs. closed model tradeoffs, lock-in exposure, contractual AI-specific terms (data processing, IP, acceptable use, model access). The design-pattern trade-offs and benchmarks live in Section 10 and are cross-referenced, not duplicated, here.

**Archetype weighting.** High across all four archetypes; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most -- the data governance and AI delivery functions share the same structure and funding; A-03 (Build-and-Technical-Led) weights the model and platform supply chain most, given the build-vs-buy frontier is a primary leadership decision; A-01 and A-02 both weight operating-model design as the structural enabler of governance and adoption respectively.

| Level | Observable behaviors |
|---|---|
| Practitioner | Documents the current AI operating model (who decides, who builds, who funds) for a function; identifies a vendor lock-in risk in an existing AI contract; escalates a supply-chain dependency concern. |
| Advanced | Evaluates centralized vs. federated vs. hub-and-spoke design against the enterprise's maturity, risk tolerance and speed requirements [mit-cisr-operating-models]; designs the RACI for the AI function with clear boundaries to engineering, data, product and the CISO; reviews AI vendor contracts for data-processing, IP and model-access terms; benchmarks the operating model against documented peer practice [heidrick-ai-officers]. |
| Expert | Runs the chosen AI operating model with a transparent funding model the CFO and business-unit leaders trust; manages the foundation-model supply chain -- evaluating open vs. closed tradeoffs with a documented rationale, managing API concentration risk, and holding vendors to contractual AI-specific obligations; operates the model across a change of architecture (e.g. moving from managed API to self-hosted foundation model) without service disruption. |
| World-Class | The AI operating model is a strategic advantage -- enabling the enterprise to adopt new capabilities faster than peers, absorbing AI market volatility (model deprecations, pricing changes, new open models) without crisis; the CAIO's vendor governance program is a benchmark for supply-chain risk management [mit-cisr-operating-models]; the Board receives an annual AI operating-model review that covers structural design, funding, and supply-chain concentration, not just project status. |

**Evidence signals.** The AI operating model design document with RACI and funding model; governance-committee records showing decision-rights clarity; AI vendor contract terms (data processing, IP, acceptable use, model access) and review records; foundation-model and API dependency mapping (concentration risk); a supply-chain assurance record covering open and closed model options; annual Board or audit-committee operating-model review; benchmarking against peer operating-model practice [heidrick-ai-officers][mit-cisr-operating-models][gartner-cdao-ai-strategy].

**KPIs/OKRs.**
- M-09 Inference unit cost / cost-per-task (fully loaded cost of AI per unit of business work, including foundation-model API costs) -- leading; Emerging maturity. The FinOps for AI signal; tracks operating-model cost efficiency and surfaces vendor-pricing exposure.
- M-04 AI portfolio return / payback (risk-adjusted return or payback period of the active AI investment book) -- lagging; Proxy maturity. Shows whether the operating model is delivering portfolio-level returns, not just individual-use-case wins.
- M-13 AI inventory coverage (% of AI systems registered in the enterprise registry) -- leading; Emerging maturity. Cross-referenced with C-09; the operating model cannot govern what it cannot see.
- M-01 AI use-case-to-production conversion rate (% of initiated use cases reaching sustained production) -- leading; Emerging maturity. The throughput signal; a low rate often points to an operating-model bottleneck, not just a technical one.

**Anti-patterns.** Choosing a federated operating model because it requires less central authority, then discovering that neither governance nor capability scales; treating the foundation-model and API supply chain as a technology procurement decision rather than a strategic dependency requiring Board-level visibility; building an operating model for the AI environment of 2024 without designing in the flexibility to absorb the model-market volatility of 2025 and beyond.

**Practice drill.** Over 45 to 60 days, map every foundation-model and third-party AI API the enterprise uses, its business criticality, and the contractual protections (notice period on deprecation, data-processing terms, pricing-change clauses); identify the three highest concentration risks and bring them to the next governance review.

**Try this next week.** Ask your CFO and two business-unit leaders this question: if you had to explain our AI operating model to the Board today -- who decides, who builds, who funds, and who governs risk -- could you? If the answers differ materially, you have a clarity gap.

---
