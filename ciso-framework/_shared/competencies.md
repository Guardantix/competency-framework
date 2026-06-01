# _shared/competencies.md — Locked Competency Contract

14 competencies in 4 domains. These names and IDs are FINAL. Do not rename, renumber, add, or merge. Section 3 develops each into a full table. Overlaps are already resolved below; honor the "content ownership" boundaries so sections do not duplicate each other.

How the 16 candidate competencies were resolved into 14:
- Candidate #15 "Resourcing and Operating Model" is merged into **C-04** (Culture, Talent and Operating Model). Detailed patterns/benchmarks live in **Section 9**, which C-04 cross-references.
- Candidate #16 "Global Regulatory Fluency" is merged into **C-13** (Governance, Risk, Compliance and Regulatory Fluency). Detailed sector/geography modifiers live in **Section 10**, which C-13 cross-references.
- Candidate #14 "Metrics, KRIs and Performance Management" is kept distinct as **C-14**.

The "Primary KPI refs" line for each competency lists the registry IDs (`_shared/kpi-registry.md`) Section 3 should reference (by ID only, never redefined).

---

## Domain A — Business and Leadership
*How the CISO sets security strategy tied to business strategy and risk appetite, runs security as a value-and-risk portfolio, earns board and executive trust, and builds the culture, operating model, and talent to execute.*

### C-01 Enterprise Security Strategy and Roadmapping
Definition: Set a multi-year security strategy tied to business strategy and risk appetite, sequenced into a fundable, measurable roadmap.
Primary KPI refs: M-07, M-24, M-25, M-28. Weighting: 

### C-02 Business and Financial Acumen
Definition: Run security as a value-and-risk portfolio: budgeting, unit economics, value realization, and risk-based investment trade-offs in business terms.
Primary KPI refs: M-24, M-27, M-28. Weighting: 

### C-03 Stakeholder Influence and Board Communication
Definition: Earn trust and drive decisions with the Board, ELT, regulators, and customers through clear risk narratives and influence.
Primary KPI refs: M-24, M-25, M-26. Weighting: 

### C-04 Culture, Talent and Operating Model
Definition: Build security culture, design the org and operating model (centralized / federated / product-aligned), and grow/retain talent and succession. Operating-model detail cross-references Section 9.
Primary KPI refs: M-10, M-11, M-29. Weighting: 

## Domain B — Architecture and Technical
*How the CISO architects identity-centric, segmented, defensible systems, secures cloud and platforms, embeds security in the SDLC, protects and governs data, and assures emerging technology and AI.*

### C-05 Security Architecture and Zero Trust
Definition: Architect identity-centric, segmented, defensible systems across identity, network, data, and endpoint, on a zero-trust trajectory.
Primary KPI refs: M-04, M-05, M-06, M-07, M-08, M-09. Weighting: 

### C-06 Cloud and Platform Security
Definition: Secure IaaS/PaaS/SaaS and platforms: IaC, CSPM/CNAPP, Kubernetes, secrets, and shared-responsibility execution at scale.
Primary KPI refs: M-06, M-15, M-16. Weighting: 

### C-07 Product, Application Security and Secure SDLC
Definition: Embed security in the SDLC: DevSecOps, SAST/DAST/SCA, threat modeling, and developer enablement (shift-left and guardrails).
Primary KPI refs: M-04, M-05, M-14, M-16. Weighting: 

### C-08 Data Security and Privacy Engineering
Definition: Classify, protect, and govern data: classification, DLP, encryption/key management, PETs, and PII/PHI handling. Privacy-law obligations cross-reference C-13 / Section 10.
Primary KPI refs: M-08, M-20, M-21. Weighting: 

### C-09 Emerging Technology and AI Security
Definition: Assure AI/LLM and emerging tech: model and data-pipeline risk, AI assurance/red-teaming, and AI governance/policy. AI regulation detail cross-references C-13 / Section 10.
Primary KPI refs: M-04, M-09, M-22, M-23. Weighting: 

## Domain C — Operations and Resilience
*How the CISO engineers detection, runs incident response and cyber resilience, and manages third-party and supply-chain risk so the program holds up under real-world attack.*

### C-10 Threat Management and Detection Engineering
Definition: Threat intelligence, ATT&CK-informed detection engineering, hunting, and purple teaming to find and close detection gaps.
Primary KPI refs: M-01, M-02, M-10, M-17. Weighting: 

### C-11 Incident Response, Crisis and Cyber Resilience
Definition: IR, crisis management, BCM/DR, tabletop exercises, recovery assurance, and cyber-insurance readiness.
Primary KPI refs: M-01, M-02, M-03, M-18, M-19. Weighting: 

### C-12 Third-Party and Supply Chain Security
Definition: Third-party risk management, SBOM, software integrity/provenance, and concentration/critical-supplier risk.
Primary KPI refs: M-12, M-13, M-14. Weighting: 

## Domain D — Governance, Risk and Regulatory
*How the CISO governs risk against appetite, runs control and assurance frameworks, stays fluent in the global regulatory landscape, and proves value through outcome-driven metrics.*

### C-13 Governance, Risk, Compliance and Regulatory Fluency
Definition: Risk appetite/tolerance, NIST RMF and control frameworks, risk quantification (FAIR), assurance/audit, privacy program, and fluency in NIS2/DORA/GDPR/SEC/HIPAA/PCI and sectoral rules. Sector/geo detail cross-references Section 10.
Primary KPI refs: M-04, M-07, M-09, M-23, M-24, M-25, M-26, M-28. Weighting: 

### C-14 Metrics, KRIs and Performance Management
Definition: Outcome-driven metrics (over activity), KRIs/KPIs, protection-level thinking, and a performance-management cadence that proves value.
Primary KPI refs: M-24, M-25, M-26. Weighting: 

---

## Content-ownership boundaries (prevents cross-section duplication)
- **Operating model:** full treatment = Section 9 (Agent F). C-04 competency table (Agent A) only summarizes and cross-references "see Section 9."
- **Regulatory detail / sector-geo:** full treatment = Section 10 (Agent F). C-13 competency table (Agent B) and C-08/C-09 only cross-reference "see Section 10."
- **Failure modes:** one-line preview = Executive Summary, Section 2 (Agent C); full 8-item treatment = Section 12 (Agent F). Competency-level "Anti-patterns" in Section 3 are 2-3 behaviors SPECIFIC to that competency and must not restate the Section 12 systemic list.
- **KPI definitions:** defined once in Section 7 (Agent E) from `kpi-registry.md`. All other sections reference KPIs by ID only (e.g., `M-12`) and never redefine them.

## Section 3 assignment (load-balanced 7/7)
- **Agent A** owns Domain A + Domain C: **C-01, C-02, C-03, C-04, C-10, C-11, C-12**.
- **Agent B** owns Domain B + Domain D: **C-05, C-06, C-07, C-08, C-09, C-13, C-14**.
