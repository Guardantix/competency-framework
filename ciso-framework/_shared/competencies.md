# competencies.md — Locked Competency Set (READ-ONLY to sub-agents)

14 competencies in 4 domains. These names and IDs are FINAL. Do not rename, renumber, add, or
merge. Section 3 develops each into a full table. Overlaps are already resolved below; honor the
"content ownership" boundaries so sections do not duplicate each other.

How the 16 candidate competencies were resolved into 14:
- Candidate #15 "Resourcing and Operating Model" is merged into **C-04** (Culture, Talent and
  Operating Model). Detailed patterns/benchmarks live in **Section 9**, which C-04 cross-references.
- Candidate #16 "Global Regulatory Fluency" is merged into **C-13** (Governance, Risk, Compliance
  and Regulatory Fluency). Detailed sector/geography modifiers live in **Section 10**, which C-13
  cross-references.
- Candidate #14 "Metrics, KRIs and Performance Management" is kept distinct as **C-14**.

---

## Domain A — Business and Leadership
- **C-01 Enterprise Security Strategy and Roadmapping** — Set a multi-year security strategy tied
  to business strategy and risk appetite, sequenced into a fundable, measurable roadmap.
- **C-02 Business and Financial Acumen** — Run security as a value-and-risk portfolio: budgeting,
  unit economics, value realization, and risk-based investment trade-offs in business terms.
- **C-03 Stakeholder Influence and Board Communication** — Earn trust and drive decisions with
  the Board, ELT, regulators, and customers through clear risk narratives and influence.
- **C-04 Culture, Talent and Operating Model** — Build security culture, design the org and
  operating model (centralized / federated / product-aligned), and grow/retain talent and
  succession. (Operating-model detail: cross-reference Section 9; do not duplicate it here.)

## Domain B — Architecture and Technical
- **C-05 Security Architecture and Zero Trust** — Architect identity-centric, segmented,
  defensible systems across identity, network, data, and endpoint, on a zero-trust trajectory.
- **C-06 Cloud and Platform Security** — Secure IaaS/PaaS/SaaS and platforms: IaC, CSPM/CNAPP,
  Kubernetes, secrets, and shared-responsibility execution at scale.
- **C-07 Product, Application Security and Secure SDLC** — Embed security in the SDLC: DevSecOps,
  SAST/DAST/SCA, threat modeling, and developer enablement (shift-left and guardrails).
- **C-08 Data Security and Privacy Engineering** — Classify, protect, and govern data:
  classification, DLP, encryption/key management, PETs, and PII/PHI handling. (Privacy-law
  obligations: cross-reference C-13 / Section 10.)
- **C-09 Emerging Technology and AI Security** — Assure AI/LLM and emerging tech: model and
  data-pipeline risk, AI assurance/red-teaming, and AI governance/policy. (AI regulation detail:
  cross-reference C-13 / Section 10.)

## Domain C — Operations and Resilience
- **C-10 Threat Management and Detection Engineering** — Threat intelligence, ATT&CK-informed
  detection engineering, hunting, and purple teaming to find and close detection gaps.
- **C-11 Incident Response, Crisis and Cyber Resilience** — IR, crisis management, BCM/DR,
  tabletop exercises, recovery assurance, and cyber-insurance readiness.
- **C-12 Third-Party and Supply Chain Security** — Third-party risk management, SBOM, software
  integrity/provenance, and concentration/critical-supplier risk.

## Domain D — Governance, Risk and Regulatory
- **C-13 Governance, Risk, Compliance and Regulatory Fluency** — Risk appetite/tolerance, NIST
  RMF and control frameworks, risk quantification (FAIR), assurance/audit, privacy program, and
  fluency in NIS2/DORA/GDPR/SEC/HIPAA/PCI and sectoral rules. (Sector/geo detail: cross-reference
  Section 10; do not duplicate it in the C-13 table.)
- **C-14 Metrics, KRIs and Performance Management** — Outcome-driven metrics (over activity),
  KRIs/KPIs, protection-level thinking, and a performance-management cadence that proves value.

---

## Content-ownership boundaries (prevents cross-section duplication)
- **Operating model:** full treatment = Section 9 (Agent F). C-04 competency table (Agent A) only
  summarizes and cross-references "see Section 9."
- **Regulatory detail / sector-geo:** full treatment = Section 10 (Agent F). C-13 competency
  table (Agent B) and C-08/C-09 only cross-reference "see Section 10."
- **Failure modes:** one-line preview = Executive Summary, Section 2 (Agent C); full 8-item
  treatment = Section 12 (Agent F). Competency-level "Anti-patterns" in Section 3 are 2-3
  behaviors SPECIFIC to that competency and must not restate the Section 12 systemic list.
- **KPI definitions:** defined once in Section 7 (Agent E) from `kpi-registry.md`. All other
  sections reference KPIs by ID only (e.g., `M-12`) and never redefine them.

## Section 3 assignment (load-balanced 7/7; rebalanced from the prompt's A+B / C+D split)
- **Agent A** owns Domain A + Domain C: **C-01, C-02, C-03, C-04, C-10, C-11, C-12**.
- **Agent B** owns Domain B + Domain D: **C-05, C-06, C-07, C-08, C-09, C-13, C-14**.
