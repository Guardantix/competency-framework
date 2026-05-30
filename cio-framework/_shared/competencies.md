# _shared/competencies.md — Locked Competency Contract

The final competency set: **14 competencies in 4 domains.** These IDs and names are fixed. Every sub-agent uses them exactly, including Section 3 (tables), Section 4 (crosswalks), Section 5 (rubric), and Section 6 (question bank). Do not rename, renumber, merge, or add competencies.

The "Primary KPI refs" line for each competency lists the registry IDs (`_shared/kpi-registry.md`) that Section 3 should reference (3 to 5 per competency, by ID only, never redefined). Section 3 may add a relevant ID if it already exists in the registry; it must not invent metric IDs.

Mandate note: weighting shifts between run-the-business (RtB) and transform-the-business (TtB) are flagged per competency for Section 3 to develop.

---

## Domain A — Business Leadership and Value
*The CIO as an enterprise leader who sets technology direction, runs IT as a business, drives digital growth, and commands the executive room.*

### C-01 Enterprise Technology Strategy and Roadmapping
Definition: Translate enterprise strategy into a coherent, sequenced technology vision, roadmap, and set of bets that are owned with the business, not for it.
Primary KPI refs: M-01, M-08, M-07, M-03. Weighting: balanced; tilts TtB for bets and digital strategy.
Absorbs candidate #1.

### C-02 IT Financial Management and Value Realization
Definition: Run technology as an investment portfolio with transparent cost-to-value, using TBM and FinOps to connect spend to business outcomes and to prove benefits against approved cases.
Primary KPI refs: M-01, M-02, M-03, M-05, M-06. Weighting: M-01/M-02/M-06 tilt RtB (cost discipline); M-03 tilts TtB (value).
Merges candidate #2 (IT Financial Management) with candidate #15 (Performance and Business-Value Metrics). Outcome-driven metrics and value/cost transparency live here. Cross-reference Section 9 for budget benchmarks.

### C-03 Digital Transformation and Innovation
Definition: Build and govern an innovation and digital-business portfolio (new models, experimentation, emerging-tech and AI adoption) that converts pilots into realized revenue or cost outcomes.
Primary KPI refs: M-07, M-08, M-09, M-03. Weighting: strongly TtB.
Absorbs candidate #3.

### C-04 Stakeholder Influence and Executive Communication
Definition: Earn trust and shape decisions across Board, CEO, CFO, business-unit leaders, and customers through narrative, demand management, and credible delivery, turning IT from order-taker to partner.
Primary KPI refs: M-31, M-03, M-08, M-21, M-24. Weighting: balanced; foundational to both. (M-31 business-partner satisfaction is the direct signal; the rest are supporting proxies.)
Absorbs candidate #13. Board engagement mechanics are detailed in Section 11 (cross-reference, do not duplicate).

## Domain B — Technology and Architecture
*The CIO as chief technologist: architecture, platforms, the application estate, and the data/AI foundation.*

### C-05 Enterprise and Solution Architecture
Definition: Set architecture standards, interoperability, and platform strategy (TOGAF-informed) and govern technical debt so the estate stays coherent, secure, and changeable.
Primary KPI refs: M-10, M-11, M-12, M-08. Weighting: balanced; M-11 tilts RtB, platform strategy tilts TtB.
Absorbs candidate #4.

### C-06 Infrastructure, Cloud and Platform Engineering
Definition: Deliver resilient, cost-efficient hybrid and multi-cloud infrastructure with infrastructure-as-code, site-reliability practice, and internal platform engineering.
Primary KPI refs: M-05, M-06, M-12, M-20. Weighting: tilts RtB (reliability, cost), platform engineering enables TtB.
Absorbs candidate #5.

### C-07 Application Portfolio Management and Modernization
Definition: Rationalize and modernize the application and core-systems estate (ERP, legacy, SaaS) to cut cost and risk while raising business fit.
Primary KPI refs: M-10, M-11, M-01, M-12. Weighting: balanced; modernization tilts TtB.
Absorbs candidate #6.

### C-08 Data, Analytics and AI Enablement
Definition: Build the governed data foundation and analytics/AI capability (data management, AI strategy, model and AI risk) in partnership with the CDO/CAIO, so the enterprise can act on data responsibly.
Primary KPI refs: M-13, M-14, M-08, M-07. Weighting: strongly TtB; governance component is balanced.
Absorbs candidate #7. AI regulatory obligations are cross-referenced to C-13 and Section 10.

## Domain C — Delivery, Operations and Sourcing
*The CIO as the engine of throughput, reliability, and sourced capability.*

### C-09 Delivery Operating Model and Engineering Culture
Definition: Shape how IT is organized and delivers, the shift from project-and-plan-build-run toward product-and-platform, agile and DevOps practice, and the engineering culture that lifts throughput and quality.
Primary KPI refs: M-15, M-16, M-17, M-18, M-19. Weighting: balanced; throughput tilts TtB, stability balanced.
Merges candidate #10 (Delivery Operating Model and Engineering Culture) with candidate #16 (Operating Model and Capability Maturity): operating-model patterns, RACI, spans and layers, and maturity belong here at competency level. Detailed pattern trade-offs and benchmarks live in Section 9 (cross-reference, do not duplicate). Uses DORA (DevOps, Four Keys) per the disambiguation rule.

### C-10 IT Service Management and Operational Excellence
Definition: Run services reliably at a defined experience level (ITIL/ITSM incident, problem, change) with strong availability, fast recovery, and experience-level as well as service-level agreements.
Primary KPI refs: M-20, M-21, M-22, M-23. Weighting: strongly RtB.
Absorbs candidate #9.

### C-11 Sourcing, Vendor and Ecosystem Management
Definition: Architect and govern the sourcing mix (FTE, managed services, automation) and partner ecosystem to realize contracted value and manage concentration and lock-in risk.
Primary KPI refs: M-24, M-25, M-01, M-06. Weighting: balanced; cost discipline tilts RtB, ecosystem partnering tilts TtB.
Absorbs candidate #11.

## Domain D — Governance, Risk and People
*The CIO as steward of risk, compliance, decision rights, and the technology workforce.*

### C-12 Cybersecurity, Technology Risk and Resilience
Definition: Govern technology and cyber risk in partnership with the CISO (peer or report), own business-continuity and disaster recovery, and build operational resilience. Referenced via NIST CSF 2.0 and ISO/IEC 27001:2022, not re-derived.
Primary KPI refs: M-27, M-28, M-26, M-20. Weighting: strongly RtB; resilience is board-level both.
Absorbs candidate #8. EU DORA (Digital Operational Resilience Act) obligations cross-reference C-13 and Section 10.

### C-13 Governance, Compliance and Regulatory Fluency
Definition: Set IT governance, decision rights, and investment/portfolio prioritization (COBIT and ISO/IEC 38500 informed) and stay fluent in the regulations the CIO must operate under.
Primary KPI refs: M-26, M-03, M-04, M-14. Weighting: balanced; compliance tilts RtB.
Merges candidate #14 (IT Governance and Decision Rights) with candidate #17 (Global Regulatory and Compliance Fluency). Specific regulations (EU AI Act, GDPR, EU DORA, NIS2, SEC, accessibility, residency) get full sector/geo treatment in Section 10 (cross-reference, do not duplicate the regulation catalogue here).

### C-14 Talent, Culture and Org Design
Definition: Build the workforce, skills, leadership bench, and culture (SFIA-informed skills strategy, succession, hiring, engagement) and design the organization to deliver the operating model.
Primary KPI refs: M-29, M-30, M-19, M-24. Weighting: balanced; foundational to both.
Absorbs candidate #12 (org design lives here; structural operating-model patterns live in C-09 and Section 9).

---

## Domain-to-agent assignment for Section 3 (clean split, zero shared competencies)
- **Agent A:** Domain A (C-01..C-04) + Domain B (C-05..C-08). Eight competency tables.
- **Agent B:** Domain C (C-09..C-11) + Domain D (C-12..C-14). Six competency tables.

## Overlap-resolution summary (already merged; downstream agents must NOT re-create these)
- Operating Model (old #16) is inside C-09; detailed benchmarks in Section 9.
- Performance/Value Metrics (old #15) is inside C-02.
- Regulatory (old #17) is inside C-13; regulation catalogue in Section 10.
- Org Design (old #12 part) is inside C-14; structural patterns in C-09/Section 9.
