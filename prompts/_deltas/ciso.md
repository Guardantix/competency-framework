# ciso delta — role-specific seeds for the prompt engine

Consumed by `competency prompt ciso`: each `<!-- BLOCK: name -->...<!-- END -->`
span is spliced into the matching `{{delta.name}}` slot in `prompts/_engine/core.md`.
Run-config numbers (title, KPI/competency ranges, output filenames) come from
`ciso-framework/role.yaml`, not from here. Edit a block and re-run the assembler.

<!-- BLOCK: fanout -->
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
<!-- END -->

<!-- BLOCK: role_integrity -->
**DORA disambiguation rule (critical for this role).** For a CISO, "DORA" almost always means EU DORA (Digital Operational Resilience Act), the EU financial-sector operational-resilience regulation. Never write the bare term "DORA": always write "EU DORA (Digital Operational Resilience Act)" for the regulation, and if the DevOps delivery metrics ever surface, "DORA (DevOps, Four Keys)". This rule lives in `style.md` and is checked during reconciliation.
<!-- END -->

<!-- BLOCK: persona -->
Act as my executive coach and research partner: a seasoned Chief Information Security Officer (CISO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major security frameworks and authorities (NIST, ISO/IEC, ISACA, CIS, ENISA, CISA, WEF, MIT CISR, NCSC). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).
<!-- END -->

<!-- BLOCK: objective -->
Build a rigorous, research-backed, world-class CISO competency framework I can use to self-assess and develop as a sitting CISO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CISOs, where "top-decile" is grounded in observable differentiators (board outcomes, risk reduction, talent and program maturity), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading standards, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.
<!-- END -->

<!-- BLOCK: context -->
- Primary audience: me, a sitting CISO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (mid-market to Fortune 500) and operating models (centralized / federated / product-aligned).
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.
<!-- END -->

<!-- BLOCK: operating_constraints_extra -->
<!-- END -->

<!-- BLOCK: source_seed -->
- **Standards / frameworks:** NIST CSF 2.0 (2024, note the new "Govern" function); NIST SP 800-37, 800-53r5, 800-61 (confirm latest revision), 800-160, 800-171, 800-218 (SSDF); NIST AI RMF (AI 100-1, 2023); NICE Framework (SP 800-181r1); ISO/IEC 27001:2022 and 27002:2022; ISO/IEC 42001:2023 (AI management systems); ISACA COBIT 2019; CIS Controls v8 / v8.1; FAIR (Open Group) for risk quantification.
- **Regulators / authorities:** EU NIS2 (transposition deadline confirm); EU DORA (application date confirm); EU AI Act (phased application confirm); GDPR; US SEC cybersecurity disclosure rules (2023, Form 8-K Item 1.05 and Reg S-K Item 106); HIPAA Security Rule; PCI DSS v4.x; CISA (Zero Trust Maturity Model v2, Cross-Sector Cybersecurity Performance Goals, CISO resources); ENISA Threat Landscape; UK NCSC guidance.
- **Governance / board:** NACD Director's Handbook on Cyber-Risk Oversight (with CISA/ISA); MIT CISR governance research; WEF Global Cybersecurity Outlook.
- **Benchmarks / workforce:** Verizon DBIR; ISC2 Cybersecurity Workforce Study; reputable analyst/market surveys (cite directly).
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CISO role and board readiness; Gartner public research notes/press on CISO effectiveness, outcome-driven metrics (ODM), and related constructs. Handle all three per Protocol 0.4.
<!-- END -->

<!-- BLOCK: competency_candidates -->
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably #15 Operating Model with #12 Culture/Org Design and Section 9, and #16 Regulatory Fluency with #3 GRC and Section 10), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) Business and Leadership; (B) Architecture and Technical; (C) Operations and Resilience; (D) Governance, Risk and Regulatory.

Candidate competency set (customize if research warrants):
1. Enterprise Security Strategy and Roadmapping
2. Business and Financial Acumen (value realization, budgeting, portfolio management)
3. Governance, Risk and Compliance (risk appetite, NIST RMF, privacy)
4. Security Architecture and Zero Trust (identity, network, data, endpoint)
5. Cloud and Platform Security (IaaS/PaaS/SaaS, IaC, CSPM, Kubernetes)
6. Product/AppSec and Secure SDLC (DevSecOps, SAST/DAST/SCA, threat modeling)
7. Threat Management and Detection Engineering (TI, ATT&CK-informed, purple teaming)
8. Incident Response, Crisis and Resilience (BCM/DR, tabletop, cyber insurance)
9. Data Security and Privacy (classification, DLP, encryption, PETs, PII/PHI)
10. Third-Party, Supply Chain, SBOM and Software Integrity
11. Emerging Tech and AI Security (LLM/AI assurance, model risk, AI governance and policy)
12. Culture, Change and Talent (org design, succession, hiring, enablement)
13. Stakeholder Influence and Communication (Board / ELT / regulators / customers)
14. Metrics, KRIs and Performance Management (outcomes over activity)
15. Resourcing and Operating Model (centralized / federated / product-aligned)
16. Global Regulatory Fluency (NIS2, DORA, GDPR, HIPAA/PCI, sectoral rules)
<!-- END -->

<!-- BLOCK: crosswalk_targets -->
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart CISO archetypes/traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner CISO effectiveness/leadership constructs (public notes) -> note + confidence + tag.
- Table D: Competency -> NIST NICE work roles/KSAs; ISO/IEC 27001/27002 control themes; COBIT 2019 governance objectives; CIS Controls v8; ENISA/CISA playbooks.
<!-- END -->

<!-- BLOCK: operating_model -->
Centralized vs. federated vs. product-aligned trade-offs, RACI, spans and layers. Budget and team benchmarks (ranges, cited), sourcing mix (FTE / managed services / automation).
<!-- END -->

<!-- BLOCK: sector_geo -->
What tightens or loosens in financial services, healthcare/life sciences, critical infrastructure/OT, and public sector. Regulatory modifiers: EU NIS2/DORA, GDPR, US sectoral rules and SEC disclosure, UK/NCSC, APAC highlights.
<!-- END -->

<!-- BLOCK: failure_modes -->
controls-first with no business value, dashboard theater, tool sprawl, unmanaged tech debt, weak identity program, over-indexing on compliance, under-investing in IR/exercises, unmanaged AI risk.
<!-- END -->
