# _shared/competencies.md — Locked Competency Contract

The final CTO competency set: **14 competencies in 4 domains.** These IDs and names are fixed. Use them exactly everywhere, including Section 3 (tables), Section 4 (crosswalks), Section 5 (rubric), and Section 6 (question bank). Do not rename, renumber, merge, or add competencies. Overlaps from the candidate list are already merged here; do NOT re-create them.

The "Primary KPI refs" line for each competency lists the registry IDs (`_shared/kpi-registry.md`) Section 3 should reference (3 to 5 per competency, by ID only, never redefined). Each competency also carries its archetype weighting (which of A-01..A-04 weight it heavily vs lightly), using the defaults in `_shared/archetypes.md`.

---

## Domain A — Technology Strategy and Vision
*How the CTO sets technology direction, runs the innovation portfolio, and owns the economics of technology. Calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 (R&D / deep-tech) applied as a weighting modifier.*

### C-01 Technology Vision, Strategy and Bets
Definition: Sets the multi-horizon technology direction: technology radar, North-star architecture, build-vs-buy-vs-partner posture, and where to place and where to kill bets. Folds in IP/differentiation as a strategic thread (weighted up for A-04).
Primary KPI refs: M-25, M-26, M-18, M-15. Weighting: Very High for A-02; High for A-01 and A-04; Medium for A-03.

### C-02 R&D, Innovation and Emerging-Technology Management
Definition: Runs the innovation portfolio: experimentation, horizon scanning, Technology Readiness Levels, and systems engineering where deep tech applies.
Primary KPI refs: M-26, M-27, M-15, M-18. Weighting: Very High for A-04; High for A-02; Medium for A-01; Low for A-03.

### C-03 Technology Economics and Build-vs-Buy
Definition: Owns the economics of technology: R&D budget, capex/opex and software capitalization, cloud unit economics (FinOps partnership), engineering efficiency, ROI of bets. Cross-references Section 9 benchmarks.
Primary KPI refs: M-14, M-15, M-16, M-17, M-18. Weighting: High for A-01 and A-03; Medium for A-02 and A-04.

## Domain B — Architecture and Engineering Excellence
*How the CTO sets architectural direction, leads the engineering of the product, drives delivery performance, and productizes data and AI.*

### C-04 Enterprise and Software Architecture
Definition: TOGAF-informed plus modern practice: evolutionary architecture and fitness functions, ISO/IEC/IEEE 42010, standards, interoperability, technical-debt management. Disambiguate architecture senses per style.md section 6.
Primary KPI refs: M-17, M-19, M-10, M-09. Weighting: High for A-01, A-03, and A-04; Medium for A-02.

### C-05 Product Engineering Leadership
Definition: Where technology is the product: CPO partnership, shipping, time-to-market, product quality and craft.
Primary KPI refs: M-01, M-02, M-25, M-08, M-07. Weighting: Very High for A-01; Medium for A-02 and A-03; Low for A-04.

### C-06 Software Delivery Performance and Engineering Excellence
Definition: DORA (DevOps, Four Keys), DX Core 4, SPACE/DevEx, CI/CD, testing, throughput and quality. Apply the Goodhart caution.
Primary KPI refs: M-01, M-02, M-03, M-04, M-06. Weighting: Very High for A-01; High for A-03; Medium for A-04; Low for A-02.

### C-07 Data, AI/ML Engineering and Productization
Definition: Data platform, MLOps and model lifecycle, AI product strategy, model risk, generative/agentic adoption. Partner with CDO/CAIO; governance lives in C-13.
Primary KPI refs: M-27, M-28, M-25, M-14. Weighting: High for A-01, A-02, and A-04; Medium for A-03.

## Domain C — Delivery, Platform and Operations
*The substrate, reliability, security-by-design, and sourcing that turn engineering intent into reliable, defensible production capability.*

### C-08 Platform and Infrastructure Engineering
Definition: Hybrid/multi-cloud, infrastructure as code, SRE/reliability, internal developer platforms, CNCF platform maturity. Disambiguate platform sense per style.md section 6.
Primary KPI refs: M-20, M-21, M-09, M-14. Weighting: Very High for A-03; Medium for A-01 and A-04; lightest for A-02.

### C-09 Technical Quality, Reliability and Security-by-Design
Definition: SLOs and error budgets, resilience, secure SDLC (SSDF/SLSA/OpenSSF). Partner with the CISO; CTO owns security-by-design in product/SDLC.
Primary KPI refs: M-09, M-04, M-10, M-11, M-12, M-13. Weighting: Very High for A-03; High for A-01 and A-04; lightest for A-02.

### C-10 Sourcing, Vendor, Open Source and Ecosystem
Definition: Strategic sourcing, open-source strategy and OSPO, software-supply-chain integrity and SBOM, partner ecosystems, technology due diligence.
Primary KPI refs: M-13, M-18, M-14. Weighting: High for A-02 and A-03; Medium for A-01 and A-04.

## Domain D — Organization, Governance and Influence
*How the CTO shapes the engineering organization, governs technology and risk, and earns influence across the board, peer C-suite, and the external technical world.*

### C-11 Engineering Organization Design and Operating Model
Definition: Team Topologies, product operating model, Conway's Law, spans and layers, scaling, engineering culture. Merges candidate Operating Model #17; full operating-model patterns in Section 9.
Primary KPI refs: M-22, M-20, M-07, M-25. Weighting: High for A-01 and A-03; Medium for A-02 and A-04.

### C-12 Engineering Talent, Culture and Leadership Bench
Definition: Hiring and leveling, SFIA-informed skills, staff-plus and management tracks, succession, retention, developer experience as a talent lever.
Primary KPI refs: M-22, M-23, M-24, M-21, M-07. Weighting: High for A-01 and A-03; Medium for A-02 and A-04.

### C-13 Technology Governance, Risk and Responsible AI
Definition: Architecture/technology governance, technical risk, AI governance, regulatory awareness. Merges candidate Regulatory #18; full sector/geo detail in Section 10. Partner with CIO/CISO/CAIO.
Primary KPI refs: M-28, M-29, M-12, M-13. Weighting: High for A-02, A-03, and A-04; Medium for A-01.

### C-14 Stakeholder Influence and Executive Communication
Definition: CEO/Board/CPO/CFO/peer-C-suite/customers; translating technology into business value; roadmap and demand negotiation. Folds in External Technology Influence / Developer Relations (weighted up for A-02) and the IP/differentiation narrative.
Primary KPI refs: M-30, M-31, M-32, M-26. Weighting: Very High for A-02; High for A-01 and A-04; Medium for A-03.

---

## Merge ledger (do not re-create these as separate competencies)
- Candidate "Operating Model and Capability Maturity" (#17) -> merged into **C-11**; patterns/benchmarks in Section 9.
- Candidate "Global Regulatory and Compliance Awareness" (#18) -> merged into **C-13**; sector/geo detail in Section 10.
- Candidate "Intellectual Property and Technology Differentiation" (#13) -> threaded through **C-01** (strategy/moats) and **C-14** (narrative); weighted up for A-04.
- Candidate "External Technology Influence and Developer Relations" (#14) -> merged into **C-14**; weighted up for A-02.
- Technology Economics (C-03) cross-references FinOps (C-08) and Section 9 benchmarks rather than duplicating.

## Domain-to-agent assignment for Section 3 (clean split, zero shared competencies)
- **Agent A:** Domain A (C-01..C-03) + Domain B (C-04..C-07). Seven competency tables.
- **Agent B:** Domain C (C-08..C-10) + Domain D (C-11..C-14). Seven competency tables.

## Section 3 table template (every competency uses exactly this eight-part shape)
Definition; archetype weighting (A-01..A-04); proficiency levels (Practitioner, Advanced, Expert, World-Class) with observable behaviors; evidence signals; KPIs/OKRs (M-IDs only, leading vs lagging); anti-patterns (one-line, full treatment in Section 12); a 30 to 60 day practice drill; a "Try this next week" callout.
