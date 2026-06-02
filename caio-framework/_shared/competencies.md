# _shared/competencies.md — Locked Competency Contract

The final CAIO competency set: **14 competencies in 4 domains.** These IDs and names are
fixed. Every sub-agent uses them exactly, including Section 4 (tables), Section 5
(crosswalks), Section 6 (rubric) and Section 7 (question bank). Do not rename, renumber,
merge or add competencies; the candidate-list overlaps are already merged here.

The "Primary KPI refs" line lists the registry IDs (`_shared/kpi-registry.md`) Section 4
should reference (3 to 5 per competency, by ID only, never redefined). Each competency also
carries its archetype weighting (which of A-01..A-04 weight it heavily vs lightly), using
the roster in `_shared/role-definition.md`.

---

## Domain A — AI Strategy, Value and Business Alignment
*The CAIO as the executive who turns AI ambition into a sequenced, value-realizing portfolio the business owns, and who carries that story to the Board.*

### C-01 AI Vision, Strategy and Business Alignment
Definition: Set an enterprise AI strategy tied to business value, a defensible build/buy/partner posture, and an executive narrative that survives the hype cycle, owned with the business rather than for it.
Primary KPI refs: M-01, M-02, M-03, M-04. Weighting: Very High for A-02 (value/transformation); High for A-01 and A-03; the consolidated A-04 (CDAO) weights the data-to-AI strategy line heavily.
Candidate #1. The role definition and archetypes are locked in Section 2 and referenced here, never re-argued.

### C-02 AI Value Realization and Portfolio Management
Definition: Select use cases by ROI, feasibility and risk, scale beyond pilots (escape pilot purgatory), and prove benefits against approved cases with outcome-driven value and cost transparency.
Primary KPI refs: M-01, M-02, M-03, M-04. Weighting: Very High for A-02; High for A-01 and A-04; Medium for A-03 (build-led tilts toward platform leverage over portfolio ROI).
Merges candidate #2 (AI Value Realization and Portfolio Management) with candidate #17 (Performance Management and AI Value Metrics). Metric immaturity is treated honestly in Section 8.

### C-03 AI Product Management and Experimentation
Definition: Frame problems, run eval-driven development with human-in-the-loop design, and integrate AI into real workflows so usage and value compound, not just demos.
Primary KPI refs: M-05, M-06, M-07, M-08. Weighting: High for A-02 and A-03; Medium for A-01; product discipline rises as the mandate moves from governance toward value and build.
Candidate #11. Adoption mechanics are developed with C-13 (Change Leadership); the eval/quality dimension cross-references C-05.

### C-04 Stakeholder Influence, Board and Executive Communication
Definition: Demystify AI for the Board, CEO, CHRO, General Counsel and CISO, manage hype and expectations, and earn the trust and decision rights the mandate needs. Board mechanics are detailed in Section 12.
Primary KPI refs: M-24, M-02, M-05, M-23. Weighting: High across all four archetypes; the single most archetype-neutral competency, since every CAIO mandate is granted and renewed in the executive room.
Candidate #15. Board engagement mechanics live in Section 12 (cross-reference, do not duplicate).

## Domain B — AI Technology, Data and Delivery
*The CAIO as the senior-most AI technologist: model and agentic architecture, the MLOps/LLMOps engine, and the data foundation AI runs on (in partnership with the CDO/CDAO).*

### C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture
Definition: Hold credible command of ML, generative and agentic systems, RAG, model selection and evaluation (evals), and reference architectures, enough to make and defend technical bets without re-deriving them.
Primary KPI refs: M-07, M-08, M-10. Weighting: Very High for A-03 (build/technical); High for A-04; Medium for A-01 and A-02, who lead it through trusted lieutenants.
Candidate #9. Engineering and operations are C-06; product framing is C-03.

### C-06 AI Engineering, MLOps/LLMOps and Operations
Definition: Stand up the deployment, observability, reliability and cost discipline of AI in production (MLOps/LLMOps, evaluation pipelines, FinOps for AI including inference economics).
Primary KPI refs: M-08, M-09, M-10, M-11. Weighting: Very High for A-03; High for A-04; Medium for A-01 and A-02. Inference-cost discipline rises with scale regardless of archetype.
Candidate #10. Treats generative and agentic systems as evaluated, monitored systems, not deterministic software (a Section 13 failure mode).

### C-07 Data Foundations and Readiness for AI
Definition: Secure the governed data foundation AI depends on (quality, lineage, access, unstructured-data readiness) as a CDO/CDAO partnership, referencing data-management standards rather than re-deriving a data program.
Primary KPI refs: M-12, M-13, M-14. Weighting: Very High for A-04 (the consolidated Chief Data and AI Officer); High for A-03; Medium for A-01 and A-02, who treat it as a partnership dependency.
Candidate #8. Framed as a partnership competency, not the spine of the role; the CAIO/CDAO boundary is set in Section 2.

## Domain C — AI Governance, Risk, Ethics and Assurance
*The CAIO as steward of trustworthy AI: responsible-AI practice, enterprise AI governance and policy, model and AI risk, regulatory fluency, and AI security.*

### C-08 Responsible AI, Ethics and Trust
Definition: Operationalize fairness, transparency, explainability, human oversight and contestability (OECD/UNESCO principles, ethics-board stewardship) so trust is engineered, not asserted.
Primary KPI refs: M-11, M-14, M-17. Weighting: Very High for A-01 (governance/risk); High across A-02, A-03, A-04. Ethics-washing is the named anti-pattern (Section 13).
Candidate #3. The enterprise-governance machinery is C-09; the model-lifecycle controls are C-10.

### C-09 AI Governance, Policy and Regulatory Fluency
Definition: Run enterprise AI governance (NIST AI RMF Govern, ISO/IEC 42001 AIMS, AI use policy, AI inventory/registry, decision rights) and stay fluent in the law the enterprise must operate under (EU AI Act roles and tiers, US state and sectoral regimes, IP and privacy overlap). Sector/geo detail is in Section 11.
Primary KPI refs: M-13, M-14, M-17, M-18. Weighting: Very High for A-01; High for A-04; Medium for A-02 and A-03, who must still meet obligations but lead from value or build.
Merges candidate #4 (AI Governance and Policy, enterprise sense) with candidate #6 (Regulatory, Legal and IP Fluency). Uses the enterprise-vs-model-governance disambiguation rule. Regulation catalogue lives in Section 11.

### C-10 AI Risk and Model Risk Management
Definition: Tier AI risk, validate and monitor models, manage drift and evaluation, and apply model risk management (AI TRiSM; SR 11-7 by analogy in regulated contexts) to generative and agentic systems.
Primary KPI refs: M-15, M-16, M-11. Weighting: Very High for A-01; High for A-04; Medium for A-02 and A-03. Model risk management rigor rises sharply in regulated sectors (Section 11).
Candidate #5. Distinct from enterprise governance (C-09): this is the model and AI lifecycle control layer, the model-governance/MLOps sense of the disambiguation rule.

### C-11 AI Security and Adversarial Resilience
Definition: Defend AI systems against prompt injection, data poisoning, and model and tool supply-chain attack (OWASP for LLM and agentic apps, MITRE ATLAS) as a CISO partnership, not a re-derived security program.
Primary KPI refs: M-19, M-20, M-11. Weighting: Very High for A-01 and A-03; High for A-04; Medium for A-02. Agentic systems sharply raise the security weight regardless of archetype.
Candidate #7. A CISO partnership competency; the boundary with the CISO is set in Section 2.

## Domain D — Leadership, Talent, Change and Operating Model
*The CAIO as the leader who builds the AI operating model, scarce talent, organization-wide literacy, and the change capacity to make adoption stick.*

### C-12 AI Talent, Literacy and Workforce Enablement
Definition: Win scarce AI talent and build organization-wide AI literacy (including the EU AI Act Article 4 obligation), upskilling and redesigning roles so the workforce can use AI safely and well.
Primary KPI refs: M-21, M-22, M-23. Weighting: High across all four archetypes; A-02 weights literacy-for-adoption most, A-03 weights scarce engineering talent most.
Candidate #13. Article 4 AI-literacy obligation is a regulatory as well as a people lever; cross-reference C-09.

### C-13 Change Leadership and AI Adoption
Definition: Lead the human side of AI, culture, managing workforce fear and the automation conversation, and the operating disciplines that turn deployed AI into durable adoption.
Primary KPI refs: M-05, M-23, M-21. Weighting: Very High for A-02; High for A-01 and A-04; Medium for A-03. Adoption is where value-led mandates are won or lost.
Candidate #14. Product-side adoption design is C-03; this is the organizational change capacity.

### C-14 AI Operating Model, Vendor and Supply-Chain Management
Definition: Choose and run the AI operating model (centralized / CoE / federated / hub-and-spoke) with clear RACI and a funding model, and govern the foundation-model, platform and third-party AI supply chain (open vs closed, lock-in, contracts). Operating-model benchmarks are in Section 10.
Primary KPI refs: M-09, M-04, M-13, M-01. Weighting: High across all four archetypes; A-04 weights the consolidated data-and-AI operating model most; A-03 weights the model/platform supply chain most.
Merges candidate #16 (AI Operating Model and Capability Maturity) with candidate #12 (Vendor, Model and AI Supply Chain Management): how the AI function is structured and how it is sourced are one decision. Pattern trade-offs and benchmarks live in Section 10.

---

## Merge ledger (already merged; downstream agents must NOT re-create these)
- Candidate #17 (Performance / AI Value Metrics) -> inside **C-02**; metric definitions in Section 8.
- Candidate #4 (AI Governance/Policy) + #6 (Regulatory/Legal/IP) -> merged into **C-09**; regulation catalogue in Section 11.
- Candidate #16 (AI Operating Model) + #12 (Vendor/Model/Supply-Chain) -> merged into **C-14**; operating-model benchmarks in Section 10.
- Candidate #11 (AI Product) is **C-03**; organization-wide adoption is **C-13** (cross-reference, do not duplicate).

## Domain-to-agent assignment for Section 4 (clean split, zero shared competencies)
- **Agent A:** Domain A (C-01..C-04) + Domain B (C-05..C-07). Seven competency tables.
- **Agent B:** Domain C (C-08..C-11) + Domain D (C-12..C-14). Seven competency tables.

## Section 4 table template (every competency uses exactly this shape)
Definition; archetype weighting (A-01..A-04); proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors; evidence signals; KPIs/OKRs (M-IDs only, leading vs lagging, with metric maturity); anti-patterns (one-line, full treatment in Section 13); a 30 to 60 day practice drill; a "Try this next week" callout.
