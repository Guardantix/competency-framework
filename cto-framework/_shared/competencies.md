# competencies.md — CTO Competency Set (LOCKED CONTRACT)

**14 competencies in 4 domains.** Use these exact IDs and names everywhere. Overlaps from the candidate list are already merged here; do NOT re-create them. Each competency lists the M-IDs it should reference in Section 3 (3-5 each; pull definitions from kpi-registry.md / Section 7 only).

## Domain A — Technology Strategy and Vision
| ID | Competency | One-line definition | Reference KPIs (by M-ID) |
|---|---|---|---|
| **C-01** | Technology Vision, Strategy and Bets | Sets the multi-horizon technology direction: technology radar, North-star architecture, build-vs-buy-vs-partner posture, and where to place and where to kill bets. Folds in IP/differentiation as a strategic thread (weighted up for A-04). | M-25, M-26, M-18, M-15 |
| **C-02** | R&D, Innovation and Emerging-Technology Management | Runs the innovation portfolio: experimentation, horizon scanning, Technology Readiness Levels, and systems engineering where deep tech applies. | M-26, M-27, M-15, M-18 |
| **C-03** | Technology Economics and Build-vs-Buy | Owns the economics of technology: R&D budget, capex/opex and software capitalization, cloud unit economics (FinOps partnership), engineering efficiency, ROI of bets. (Cross-ref Section 9 benchmarks.) | M-14, M-15, M-16, M-17, M-18 |

## Domain B — Architecture and Engineering Excellence
| ID | Competency | One-line definition | Reference KPIs (by M-ID) |
|---|---|---|---|
| **C-04** | Enterprise and Software Architecture | TOGAF-informed plus modern practice: evolutionary architecture and fitness functions, ISO/IEC/IEEE 42010, standards, interoperability, technical-debt management. Disambiguate architecture senses per style.md §6. | M-17, M-19, M-10, M-09 |
| **C-05** | Product Engineering Leadership | Where technology is the product: CPO partnership, shipping, time-to-market, product quality and craft. | M-01, M-02, M-25, M-08, M-07 |
| **C-06** | Software Delivery Performance and Engineering Excellence | DORA (DevOps, Four Keys), DX Core 4, SPACE/DevEx, CI/CD, testing, throughput and quality. Apply the Goodhart caution. | M-01, M-02, M-03, M-04, M-06 |
| **C-07** | Data, AI/ML Engineering and Productization | Data platform, MLOps and model lifecycle, AI product strategy, model risk, generative/agentic adoption. Partner with CDO/CAIO; governance lives in C-13. | M-27, M-28, M-25, M-14 |

## Domain C — Delivery, Platform and Operations
| ID | Competency | One-line definition | Reference KPIs (by M-ID) |
|---|---|---|---|
| **C-08** | Platform and Infrastructure Engineering | Hybrid/multi-cloud, infrastructure as code, SRE/reliability, internal developer platforms, CNCF platform maturity. Disambiguate "platform" per style.md §6. | M-20, M-21, M-09, M-14 |
| **C-09** | Technical Quality, Reliability and Security-by-Design | SLOs and error budgets, resilience, secure SDLC (SSDF/SLSA/OpenSSF). Partner with the CISO; CTO owns security-by-design in product/SDLC. | M-09, M-04, M-10, M-11, M-12, M-13 |
| **C-10** | Sourcing, Vendor, Open Source and Ecosystem | Strategic sourcing, open-source strategy and OSPO, software-supply-chain integrity and SBOM, partner ecosystems, technology due diligence. | M-13, M-18, M-14 |

## Domain D — Organization, Governance and Influence
| ID | Competency | One-line definition | Reference KPIs (by M-ID) |
|---|---|---|---|
| **C-11** | Engineering Organization Design and Operating Model | Team Topologies, product operating model, Conway's Law, spans and layers, scaling, engineering culture. (Merges candidate Operating Model #17; full operating-model patterns in Section 9.) | M-22, M-20, M-07, M-25 |
| **C-12** | Engineering Talent, Culture and Leadership Bench | Hiring and leveling, SFIA-informed skills, staff-plus and management tracks, succession, retention, developer experience as a talent lever. | M-22, M-23, M-24, M-21, M-07 |
| **C-13** | Technology Governance, Risk and Responsible AI | Architecture/technology governance, technical risk, AI governance, regulatory awareness. (Merges candidate Regulatory #18; full sector/geo detail in Section 10.) Partner with CIO/CISO/CAIO. | M-28, M-29, M-12, M-13 |
| **C-14** | Stakeholder Influence and Executive Communication | CEO/Board/CPO/CFO/peer-C-suite/customers; translating technology into business value; roadmap and demand negotiation. Folds in External Technology Influence / Developer Relations (weighted up for A-02) and the IP/differentiation narrative. | M-30, M-31, M-32, M-26 |

## Merge ledger (do not re-create these as separate competencies)
- Candidate "Operating Model and Capability Maturity" (#17) -> merged into **C-11**; patterns/benchmarks in Section 9.
- Candidate "Global Regulatory and Compliance Awareness" (#18) -> merged into **C-13**; sector/geo detail in Section 10.
- Candidate "Intellectual Property and Technology Differentiation" (#13) -> threaded through **C-01** (strategy/moats) and **C-14** (narrative); weighted up for A-04.
- Candidate "External Technology Influence and Developer Relations" (#14) -> merged into **C-14**; weighted up for A-02.
- Technology Economics (C-03) cross-references FinOps (C-08) and Section 9 benchmarks rather than duplicating.

## Section 3 table template (every competency uses exactly this shape)
1. **Definition** (1-2 lines)
2. **Archetype weighting** (1 line: which of A-01..A-04 weight it heavily vs lightly; use archetypes.md defaults)
3. **Proficiency levels** Practitioner -> Advanced -> Expert -> World-Class (2-3 observable behaviors each)
4. **Evidence signals** (artifacts/outcomes)
5. **KPIs/OKRs** (the listed M-IDs only; tag leading vs lagging; do not redefine)
6. **Anti-patterns** (2-3 failure behaviors; one-line, full treatment in Section 12)
7. **Practice drills** (a 30-60 day micro-habit to advance one level)
8. **"Try this next week"** callout
