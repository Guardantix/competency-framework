## 1) Cover and Snapshot

**World-Class CISO Competency Framework**
**Version:** v1.0
**Date:** 2026-05-29

This framework defines what a world-class Chief Information Security Officer (CISO) looks like, expressed as 14 observable competencies (C-01 through C-14) across four domains, with crosswalks to recognized public frameworks and an outcome-driven metric set for self-assessment.

**What "world-class CISO" means (definition):**
- Runs security as an enterprise risk-and-value function tied to business strategy and stated risk appetite, not as a technical control shop.
- Holds durable, two-way trust with the Board, executive leadership team (ELT), regulators, and customers, and converts risk into decisions.
- Sets a multi-year strategy and sequences it into a fundable, measurable roadmap that survives leadership and budget cycles.
- Builds defensible, identity-centric architecture and resilient operations that detect, contain, and recover quickly under real conditions.
- Leads through people: an accountable culture, an operating model fit to the enterprise, and a talent and succession bench that outlasts any one leader.
- Governs with fluency across the regulatory landscape (for example NIS2, DORA, GDPR, SEC disclosure, HIPAA, PCI) and proves control effectiveness through assurance.
- Demonstrates value with outcome-driven metrics and key risk indicators (KRIs), not activity counts.

**Differentiators (what great looks like versus the median):**
- Engages roughly three times more non-information-technology than information-technology stakeholders, a behavior associated with top-performing CISOs [S34].
- Reserves recurring time for professional development (about 69% of top performers do so), sustaining the breadth the role now demands [S34].
- Frames metrics as outcomes linked to business protection levels rather than tool-level activity [S34].
- Treats artificial intelligence (AI) as a board-level driver of change and a governed risk class, reflecting that 94% of leaders name AI the most significant driver of change [S29].
- Manages third-party and supply-chain concentration as a first-order exposure, given third-party involvement in roughly 30% of breaches in 2025 [S30].
- Reduces the human-element attack surface through measurable culture programs, given the human element factors into about 60% of breaches [S30].
- Closes the identity gap by driving phishing-resistant authentication, as stolen credentials account for roughly 22% of breaches as initial access [S30].
- Builds a skills-resilient organization, prioritizing AI and other critical skills amid a workforce study reporting that roughly 59% of organizations cite critical or significant skills needs [S31].
- Demonstrates measurable risk reduction and program maturity over time, not point-in-time compliance.
- Shows recovery assurance through tested recovery objectives, not assumed resilience.
- Quantifies loss exposure in business terms (for example annualized loss expectancy) to defend investment trade-offs.
- Sustains succession and bench depth so program maturity does not regress when key people leave.

---

## 2) Executive Summary

This framework equips a sitting CISO to self-assess against a world-class bar and to brief the CEO, Board, and Chief Human Resources Officer (CHRO) on the gaps that matter. It is competency-based (C-01 through C-14), evidence-anchored to public standards and benchmarks, and instrumented with a locked metric registry (M-01 through M-29).

> **Assumptions (working scope):** The user did not specify industry, company size, or operating model. This framework therefore assumes a **global, general-enterprise scope**; it is **industry-agnostic**; and it is **adaptable from mid-market to Fortune 500** and **across centralized, federated, and product-aligned operating models**. Where scale or operating model changes the answer, the relevant section flags the modifier rather than assuming a single model. Sector- and geography-specific obligations are developed in Section 10; operating-model patterns in Section 9.

**Key findings:**
- The CISO role has converged toward enterprise risk leadership. The differentiators between great and median are now observable in board outcomes, risk reduction, and talent and program maturity, not in technical depth alone [S34][S29].
- AI is the dominant force reshaping the agenda: 94% of leaders name it the most significant driver of change, and cyber-enabled fraud is rising as a top executive concern [S29]. This elevates C-09 (Emerging Technology and AI Security) and C-13 (Governance, Risk, Compliance and Regulatory Fluency).
- The threat reality is human- and trust-centered: third-party involvement in roughly 30% of breaches, the human element in about 60%, and stolen credentials in about 22% as initial access [S30], reinforcing C-12, C-04, and C-05.
- The workforce constraint has shifted from headcount to skills: roughly 59% of organizations report critical or significant skills needs, with AI the most-cited needed skill [S31], making C-04 (Culture, Talent and Operating Model) a strategic, not administrative, competency.
- Phishing and social engineering remain dominant initial-access vectors and ransomware the most disruptive incident type per 2025 threat-landscape analysis [S25], keeping C-10 and C-11 central to resilience.
- Value must be proven with outcome-driven metrics and protection-level thinking; top performers engage far more broadly across the business and protect their own development time [S34].
- Regulatory pressure is structural and global (NIS2, DORA, GDPR, SEC disclosure, HIPAA, PCI), so governance fluency (C-13) and disclosure-grade metrics (C-14) are board-level requirements, not back-office tasks.

**What changes across scale and operating model:**
- **Mid-market:** the CISO is hands-on and resource-constrained; competencies compress, prioritization and outcome metrics matter more than breadth, and external partners fill capability gaps.
- **Fortune 500:** the CISO leads through leaders; influence (C-03), operating-model design (C-04), and portfolio governance (C-02, C-14) dominate; technical competencies are delivered through teams.
- **Centralized model:** clear accountability and consistent control, with the risk of becoming a bottleneck distant from product reality.
- **Federated model:** speed and business proximity, with the risk of inconsistent control and fragmented assurance; demands strong standards, metrics, and governance.
- **Product-aligned model:** security embedded with engineering and product lines; strong on shift-left and developer enablement (C-07), but requires deliberate enterprise-level aggregation of risk and reporting.

**Failure modes (one-line preview):** Recurring patterns that derail otherwise capable CISOs (for example compliance-as-security, metrics theater, tool sprawl without outcomes, and isolation from the business) are previewed here only; the full set, with totals, is developed in Section 12.

---

## 4) Crosswalk Tables

**Crosswalk Integrity Protocol applied.** Each row is tagged with **Confidence** (High/Medium/Low) and a **Provenance** tag, either **[Public-documented]** (the cited source itself states the link or the construct is the same named concept) or **[Inferred]** (a thematic mapping made by this framework). These are orthogonal: an obvious mapping can be High confidence yet still [Inferred] because the source publishes no CISO-competency crosswalk. Where a framework does not publicly cover a competency, the row is marked Low or "gap" rather than forced.

### Table A: Competency to Korn Ferry Leadership Architect (public structure) [S32]

Mapped at the Factor level (Thought, Results, People, Self). The 38 proprietary competency definitions are not reproduced. ([S32] is the sole public source for this crosswalk.) **Blanket rationale:** Korn Ferry publishes the 4-Factor public structure but no public CISO-competency mapping; rows below are inferred by thematic correspondence and are High confidence where the factor fit is unambiguous.

| ID | Korn Ferry Factor | Confidence | Provenance |
|----|-------------------|------------|------------|
| C-01 | Thought (strategic) | High | [Inferred] |
| C-02 | Results / Thought | High | [Inferred] |
| C-03 | People | High | [Inferred] |
| C-04 | People / Self | High | [Inferred] |
| C-05 | Thought (technical) | Medium | [Inferred] |
| C-06 | Thought (technical) | Medium | [Inferred] |
| C-07 | Thought / Results | Medium | [Inferred] |
| C-08 | Thought / Results | Medium | [Inferred] |
| C-09 | Thought (strategic) | Medium | [Inferred] |
| C-10 | Results | Medium | [Inferred] |
| C-11 | Results / Self (composure) | High | [Inferred] |
| C-12 | Results / People | Medium | [Inferred] |
| C-13 | Thought / Results | High | [Inferred] |
| C-14 | Results | High | [Inferred] |

**Load-bearing citations:** [S32] Korn Ferry Leadership Architect public structure (4 Factors, 12 Clusters, 38 Competencies), 2026 access (sole public source for this crosswalk).

### Table B: Competency to Spencer Stuart public CISO themes [S33]

Mapped to Spencer Stuart's publicly documented themes (strategy, communication, collaboration, influence, board interaction, convergence of information-risk and security leadership). The Builder/Scaler/Turnaround archetypes are not used. **Blanket rationale:** Spencer Stuart publishes role themes, not a competency crosswalk; rows are inferred by thematic correspondence.

| ID | Spencer Stuart theme | Confidence | Provenance |
|----|----------------------|------------|------------|
| C-01 | Strategy | High | [Inferred] |
| C-02 | Strategy / convergence of risk and security | High | [Inferred] |
| C-03 | Communication / board interaction / influence | High | [Inferred] |
| C-04 | Collaboration / leadership | High | [Inferred] |
| C-05 | Convergence of risk and security | Medium | [Inferred] |
| C-06 | Convergence of risk and security | Low | [Inferred] |
| C-07 | Collaboration (with engineering) | Medium | [Inferred] |
| C-08 | Convergence of risk and security | Medium | [Inferred] |
| C-09 | Strategy (emerging risk) | Medium | [Inferred] |
| C-10 | Convergence of risk and security | Low | [Inferred] |
| C-11 | Board interaction / crisis leadership | High | [Inferred] |
| C-12 | Collaboration / convergence of risk and security | Medium | [Inferred] |
| C-13 | Convergence of risk and security / board interaction | High | [Inferred] |
| C-14 | Communication / board interaction | High | [Inferred] |

**Load-bearing citations:** [S33] Spencer Stuart public CISO-role write-ups on board readiness and the convergence of information-risk and security leadership, 2026 access (sole public source for this crosswalk).

### Table C: Competency to Gartner public constructs [S34]

Mapped to Outcome-Driven Metrics (ODM), Protection-Level Agreements (PLAs), and published top-performer CISO-effectiveness behaviors. **Blanket rationale:** Gartner publishes the ODM/PLA constructs and effectiveness behaviors; the per-competency assignment is inferred by thematic correspondence.

| ID | Gartner construct | Confidence | Provenance |
|----|-------------------|------------|------------|
| C-01 | ODM / PLA (strategy to outcomes) | High | [Inferred] |
| C-02 | ODM (spend-to-outcome) | High | [Inferred] |
| C-03 | Top-performer stakeholder behaviors (engage ~3x non-IT) | High | [Public-documented] |
| C-04 | Top-performer behaviors (reserve development time, ~69%) | Medium | [Inferred] |
| C-05 | PLA (protection levels) | Medium | [Inferred] |
| C-06 | PLA (protection levels) | Medium | [Inferred] |
| C-07 | ODM / PLA | Medium | [Inferred] |
| C-08 | PLA (data protection levels) | Medium | [Inferred] |
| C-09 | ODM (emerging risk to outcome) | Low | [Inferred] |
| C-10 | ODM (detection outcomes) | Medium | [Inferred] |
| C-11 | PLA / ODM (resilience outcomes) | High | [Inferred] |
| C-12 | ODM / PLA (third-party outcomes) | Medium | [Inferred] |
| C-13 | ODM / PLA (risk-to-outcome) | High | [Inferred] |
| C-14 | ODM and PLA (the core construct) | High | [Public-documented] |

**Load-bearing citations:** [S34] Gartner ODM/PLA glossary and 2023 CISO-effectiveness press release (69% reserve development time; ~3x non-IT stakeholder engagement), 2026 access (sole public source for this crosswalk).

### Table D: Competency to standards and authority frameworks

Mapped to NIST NICE [S9], ISO/IEC 27001/27002 themes [S10][S11], COBIT 2019 [S13], CIS Controls v8.1 [S14], and ENISA/CISA playbooks [S25][S23][S24]. Each competency is mapped to its 2-4 most relevant frameworks; thin-coverage cells are marked "gap." Acronyms: National Initiative for Cybersecurity Education (NICE); Control Objectives for Information and Related Technologies (COBIT); Center for Internet Security (CIS); European Union Agency for Cybersecurity (ENISA); Cybersecurity and Infrastructure Security Agency (CISA); information security management system (ISMS); Zero Trust Maturity Model (ZTMM); knowledge and skill statements (KSAs); incident response (IR).

| ID | Primary framework anchors | Confidence | Provenance |
|----|---------------------------|------------|------------|
| C-01 | COBIT EDM/APO [S13]; ISO 27001 ISMS [S10] | High | [Inferred] |
| C-02 | COBIT APO (portfolio/budget) [S13] | Medium | [Inferred] |
| C-03 | COBIT EDM (stakeholder) [S13]; NICE oversight roles [S9] | Medium | [Inferred] |
| C-04 | NICE workforce roles/KSAs [S9]; ISO 27002 People theme [S11] | High | [Public-documented] |
| C-05 | ISO 27002 Technological [S11]; CIS Controls [S14]; CISA ZTMM [S23] | High | [Public-documented] |
| C-06 | CIS Controls [S14]; ISO 27002 Technological [S11] | High | [Inferred] |
| C-07 | CIS Control 16 (App Software Security) [S14]; ISO 27002 [S11] | High | [Public-documented] |
| C-08 | ISO 27002 (data/crypto) [S11]; CIS Control 3 (Data Protection) [S14] | High | [Public-documented] |
| C-09 | gap (thin in [S9]-[S14]/[S23]-[S25]; see [S8]/[S12] in Section 10) | Low | [Inferred] |
| C-10 | CIS Controls 8/13 [S14]; ENISA Threat Landscape [S25] | High | [Public-documented] |
| C-11 | CIS Control 17 (IR Management) [S14]; CISA CPGs [S24] | High | [Public-documented] |
| C-12 | CIS Control 15 (Service Provider Mgmt) [S14]; ISO 27002 supplier [S11] | High | [Public-documented] |
| C-13 | ISO 27001 ISMS [S10]; COBIT MEA [S13]; CISA CPGs [S24] | High | [Public-documented] |
| C-14 | COBIT MEA (monitor/evaluate) [S13]; CISA CPGs [S24] | Medium | [Inferred] |

**Load-bearing citations:** [S14] CIS Controls v8.1, 2024; [S11] ISO/IEC 27002:2022 (93 controls, 4 themes); [S13] ISACA COBIT 2019 (40 objectives, 5 domains); [S9] NIST NICE SP 800-181 Rev. 1, 2020; [S24] CISA Cross-Sector Cybersecurity Performance Goals, 2022.
