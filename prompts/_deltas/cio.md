# cio delta — role-specific seeds for the prompt engine

Consumed by `competency prompt cio`: each `<!-- BLOCK: name -->...<!-- END -->`
span is spliced into the matching `{{delta.name}}` slot in `prompts/_engine/core.md`.
Run-config numbers (title, KPI/competency ranges, output filenames) come from
`cio-framework/role.yaml`, not from here. Edit a block and re-run the assembler.

<!-- BLOCK: fanout -->
  - Agent A: Section 3 competency tables, Domains A + B (C-01..C-08, eight tables).
  - Agent B: Section 3 competency tables, Domains C + D (C-09..C-14, six tables).
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks). Must state the locked scope assumptions and a one-line preview of the 5-7 failure modes.
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank, 5-7 questions per competency).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
<!-- END -->

<!-- BLOCK: role_integrity -->
**DORA disambiguation rule (critical for this role).** The acronym "DORA" refers to two unrelated things that both appear in a CIO framework. Never use the bare term. Always disambiguate:
- "DORA (DevOps, Four Keys)" for the DevOps Research and Assessment delivery-performance metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time).
- "EU DORA (Digital Operational Resilience Act)" for the EU financial-sector resilience regulation.
This rule lives in `style.md` and is checked during reconciliation.
<!-- END -->

<!-- BLOCK: persona -->
Act as my executive coach and research partner: a seasoned Chief Information Officer (CIO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major IT leadership, governance, value, and delivery frameworks and authorities (Gartner, MIT CISR, ITIL 4 / PeopleCert, ISACA / COBIT, The Open Group / TOGAF, SFIA Foundation, ISO/IEC, TBM Council, FinOps Foundation, DAMA / EDM Council, NACD, WEF). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).
<!-- END -->

<!-- BLOCK: objective -->
Build a rigorous, research-backed, world-class CIO competency framework I can use to self-assess and develop as a sitting CIO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CIOs, where "top-decile" is grounded in observable differentiators (business value and revenue contribution, digital and AI initiative success rates, delivery throughput and reliability, IT cost-to-value, stakeholder trust, talent and operating-model maturity), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading standards, governance bodies, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.
<!-- END -->

<!-- BLOCK: context -->
- Primary audience: me, a sitting CIO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CFO / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (mid-market to Fortune 500) and operating models (centralized / federated / business-unit-aligned / product-and-platform).
- The CIO mandate varies. Account for the full spread from run-the-business (reliability, cost, service) to transform-the-business (digital growth, new revenue, AI-enabled change), and note where a competency weights differently across that spread.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.
<!-- END -->

<!-- BLOCK: operating_constraints_extra -->
- **Where security sits (CIO-specific):** treat cybersecurity as a CIO governance and partnership competency (with the CISO as peer or report), not as the spine of the role. Reference NIST CSF 2.0 and ISO/IEC 27001:2022 rather than re-deriving a security program.
<!-- END -->

<!-- BLOCK: source_seed -->
- **Standards / frameworks (IT leadership and delivery):** ITIL 4 (service management, PeopleCert/Axelos); ISACA COBIT 2019 (governance and management objectives, the EDM domain); ISO/IEC 38500 (corporate governance of IT, confirm current edition); ISO/IEC 20000-1:2018 (IT service management); TOGAF Standard, 10th Edition (The Open Group, enterprise architecture); SFIA 9 (2024, Skills Framework for the Information Age); Technology Business Management (TBM) Taxonomy (confirm current v5.x); FinOps Framework (confirm the 2025 "Scopes" / Cloud+ expansion); DORA (DevOps, Four Keys) delivery metrics from the Accelerate research and the annual State of DevOps reports; scaled-delivery references (SAFe, PMI Disciplined Agile); DAMA-DMBOK2 and EDM Council DCAM for data management maturity.
- **AI governance (CIO increasingly owns enablement):** NIST AI RMF (AI 100-1, 2023) and the Generative AI profile; ISO/IEC 42001:2023 (AI management systems); EU AI Act (phased application, confirm dates).
- **Security partnership (referenced, not owned):** NIST CSF 2.0 (2024); ISO/IEC 27001:2022.
- **Regulators / authorities relevant to the CIO:** GDPR; EU DORA (Digital Operational Resilience Act, application date confirm); EU NIS2 (transposition confirm); US SEC cybersecurity disclosure rules (2023, Form 8-K Item 1.05 and Reg S-K Item 106); HIPAA and US health-data interoperability rules; PCI DSS v4.x; digital accessibility (EU Accessibility Act, WCAG, US Section 508/ADA); data residency and sovereignty regimes; sector clouds (FedRAMP). Disambiguate EU DORA from DORA (DevOps) per 0.5.
- **Governance / board:** NACD Director's Handbook on technology and digital oversight; MIT CISR research (operating-model archetypes, the "Future Ready" pathways, digitally savvy boards, by Weill, Woerner, Sebastian and colleagues); WEF technology and digital outlooks.
- **Benchmarks / workforce / market:** Gartner IT Key Metrics Data and Gartner IT Score (maturity); Foundry (IDG) State of the CIO survey; Deloitte Global Technology Leadership Study (formerly the Global CIO Survey); McKinsey technology and IT-value research; Flexera State of the Cloud and ITAM reports; ISG / Everest Group sourcing benchmarks; TBM Council State of TBM and FinOps Foundation State of FinOps. Cite directly.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CIO role, CIO-to-board transitions, and board readiness; Gartner public CIO research and press (CIO Agenda, including its publicly described pillars such as the 2026 A.R.T. set of Agile realignment, Risk readiness, and Tenacity; Gartner IT Score; Outcome-Driven Metrics, ODM). Handle all three per Protocol 0.4.
<!-- END -->

<!-- BLOCK: competency_candidates -->
1. Enterprise Technology Strategy and Roadmapping (business-IT alignment, digital strategy, technology vision and bets)
2. IT Financial Management and Value Realization (TBM, FinOps, budgeting, run/grow/transform portfolio, business cases, ROI)
3. Digital Transformation and Innovation (digital business models, innovation portfolio, experimentation, emerging-tech adoption)
4. Enterprise and Solution Architecture (TOGAF-informed, standards, interoperability, platform strategy, technical-debt management)
5. Infrastructure, Cloud and Platform Engineering (hybrid/multi-cloud, IaC, SRE/reliability, platform engineering)
6. Application Portfolio Management and Modernization (rationalization, core/ERP systems, legacy modernization, SaaS strategy)
7. Data, Analytics and AI Enablement (data governance and management, analytics, AI strategy and governance, model risk; partner with CDO/CAIO)
8. Cybersecurity, Technology Risk and Resilience (security governance and CISO partnership, BCM/DR, operational resilience)
9. IT Service Management and Operational Excellence (ITIL/ITSM, reliability, incident/problem/change, experience-level agreements)
10. Delivery Operating Model and Engineering Culture (agile and product-centric IT, DevOps and DORA (DevOps, Four Keys), throughput, quality)
11. Sourcing, Vendor and Ecosystem Management (strategic sourcing, vendor governance, partner ecosystems, contract value)
12. Talent, Culture and Org Design (workforce and skills strategy via SFIA, succession, hiring, engagement, leadership bench)
13. Stakeholder Influence and Executive Communication (Board / CEO / CFO / business-unit leaders / customers, storytelling, demand management)
14. IT Governance and Decision Rights (COBIT / ISO/IEC 38500 informed, policy, investment governance, portfolio prioritization)
15. Performance Management and Business-Value Metrics (outcome-driven metrics, value and cost transparency, benefits realization)
16. Operating Model and Capability Maturity (centralized / federated / business-aligned / product-and-platform, RACI, spans and layers)
17. Global Regulatory and Compliance Fluency (EU AI Act, GDPR, EU DORA, NIS2, sector and accessibility rules, data sovereignty)

Resolve the known overlaps when grouping into four domains: #16 Operating Model with #10 Delivery Operating Model, #12 Org Design and Section 9; #2 IT Financial Management with #15 Performance and Value Metrics; #14 IT Governance with Section 10 Regulatory. Merge or cross-reference rather than duplicate, landing on 12-14 competencies.

Suggested domains: (A) Business Leadership and Value; (B) Technology and Architecture; (C) Delivery, Operations and Sourcing; (D) Governance, Risk and People.
<!-- END -->

<!-- BLOCK: crosswalk_targets -->
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart CIO archetypes / board-readiness traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner CIO constructs (publicly described CIO Agenda pillars, IT Score maturity, Outcome-Driven Metrics) -> note + confidence + tag.
- Table D: Competency -> SFIA 9 skills; COBIT 2019 governance and management objectives; ITIL 4 practices; TOGAF architecture domains and ADM phases; ISO/IEC 38500 principles; and where useful, MIT CISR operating-model archetypes.
<!-- END -->

<!-- BLOCK: operating_model -->
Centralized vs. federated vs. business-unit-aligned vs. product-and-platform trade-offs; plan-build-run vs. product-operating-model shift; RACI, spans and layers. Budget and team benchmarks (IT spend as a percent of revenue ranges, run/grow/transform splits, FTE-to-contractor ratios), sourcing mix (FTE / managed services / automation), each cited.
<!-- END -->

<!-- BLOCK: sector_geo -->
What tightens or loosens in financial services, healthcare/life sciences, critical infrastructure/OT, retail/consumer, manufacturing, and public sector. Regulatory modifiers: EU AI Act, GDPR, EU DORA, NIS2, US SEC disclosure, digital-accessibility regimes, data residency and sovereignty, UK and APAC highlights.
<!-- END -->

<!-- BLOCK: failure_modes -->
keep-the-lights-on with no business value, order-taker IT, big-bang transformation or ERP failure, shadow IT and ungoverned SaaS sprawl, project-centric instead of product-centric delivery, unmanaged technical debt, tool and vendor sprawl with lock-in, activity metrics and dashboard theater, under-investing in reliability and employee/customer experience, AI pilot purgatory with no realized ROI, and a misaligned operating model.
<!-- END -->
