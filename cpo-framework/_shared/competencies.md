# competencies.md — Locked Competency Set (DO NOT rename, renumber, or add)

14 competencies, grouped into four capability domains. Every sub-agent uses exactly these IDs and names. The four overlaps the prompt flagged are resolved here so no downstream agent re-creates them (see "Overlap resolutions" at the bottom).

"CPO" below always means Chief Product Officer (see `style.md`).

## Domain A — Product Strategy and Business Leadership
| ID | Name | One-line definition |
|----|------|---------------------|
| C-01 | Product Vision and Strategy | Sets a customer-centric, insight-driven vision and a coherent where-to-play / how-to-win product strategy, including portfolio bets and a defensible path to product-market fit. |
| C-02 | Market, Customer and Competitive Insight | Senses market shifts and reads customers through Jobs-to-be-Done, segmentation, voice-of-customer, and competitive/category analysis to ground strategy in evidence. |
| C-03 | Product Economics, Pricing and Monetization | Owns the product business case: pricing and packaging design, unit economics, P&L and margin awareness, and monetization-model choice. (Growth execution is C-10; defined once, see Overlap resolutions.) |
| C-04 | Portfolio and Lifecycle Governance | Allocates investment across the portfolio, governs build / buy / partner choices, and makes disciplined end-of-life and sunset decisions. |

## Domain B — Discovery, Design and Customer Insight
| ID | Name | One-line definition |
|----|------|---------------------|
| C-05 | Product Discovery and Validation | Runs continuous discovery (opportunity solution trees, assumption and risk testing, experimentation) and dual-track discovery alongside delivery to de-risk bets before build. |
| C-06 | UX, Design and Product Craft | Partners with design and research to set the bar for quality, usability, accessibility, and design systems; defines what "good" means for the product. |
| C-07 | AI and Data Product Strategy | Shapes AI-enabled products and data/model strategy, and governs responsible-AI and AI-product risk, partnering with CTO / CAIO / CDO. (Regulatory detail cross-references C-14 and Section 10.) |

## Domain C — Delivery, Growth and Operating Model
| ID | Name | One-line definition |
|----|------|---------------------|
| C-08 | Outcome-Based Roadmapping and Prioritization | Frames roadmaps as outcome intent rather than feature promises, and prioritizes with explicit methods (RICE, Kano, OKRs) including sequencing and tradeoffs. |
| C-09 | Product Analytics, Metrics and Experimentation | Builds North Star and input-metric trees, instrumentation, and rigorous A/B testing; brings data literacy and judgment to product decisions. |
| C-10 | Growth, Lifecycle and Commercial Alignment | Manages the acquisition / activation / retention / referral / expansion lifecycle and aligns product-led vs sales-led motions with product marketing, launch, and sales enablement. (Pricing strategy is C-03.) |
| C-11 | Product Delivery, Operating Model and Technology Partnership | Stands up empowered product teams and product trios, dual-track delivery, and product operations; partners with engineering on platform, build/buy, and technical-debt/reliability tradeoffs. (Operating-model patterns and benchmarks live in Section 9.) |

## Domain D — Governance, Trust and People
| ID | Name | One-line definition |
|----|------|---------------------|
| C-12 | Product Organization, Talent and Coaching | Designs the product org and team topology, hires and levels, coaches Product Managers, plans succession, and builds product culture. (Benchmarks and topology patterns live in Section 9.) |
| C-13 | Stakeholder Influence and Executive Communication | Earns trust with CEO / Board / CFO / CRO / CTO / customers through narrative, storytelling, and disciplined demand and expectation management. |
| C-14 | Product Governance, Trust and Regulatory Fluency | Builds privacy-by-design, safety, accessibility, and avoidance of dark patterns and addictive design into the product, and maintains fluency in the regulatory map (EU AI Act, GDPR, EU DSA/DMA, EAA, children's-safety codes, consumer-protection and dark-pattern rules, data residency). (Sector/geography modifiers live in Section 10; failure modes in Section 12.) |

## Overlap resolutions (merges already applied; downstream agents must NOT re-create)
1. **Delivery / Operating Model vs Org/Talent vs Section 9.** Candidate "Product Delivery and Operating Model" and candidate "Technology and Architecture Fluency" are merged into **C-11**. Candidate "Product Organization, Talent and Coaching" stays distinct as **C-12** (people and coaching, not mechanics). Operating-model patterns, topologies, RACI, and benchmarks are owned by **Section 9** and only cross-referenced from C-11 and C-12.
2. **Economics/Pricing vs Growth/Monetization vs Section 11.** Pricing, packaging, unit economics, and monetization-model design live once in **C-03**. Lifecycle growth execution (AARRR, activation, retention, churn/reactivation, PLG vs sales-led) and commercial alignment (product marketing, launch, sales enablement) live in **C-10**. The two cross-reference; monetization is not redefined in C-10.
3. **Governance/Trust vs Regulatory Fluency vs Section 10.** Candidate "Product Governance, Trust and Responsible Design" and candidate "Global Regulatory and Compliance Fluency" are merged into **C-14**. Sector and geography regulatory modifiers are owned by **Section 10**; full failure-mode treatment by **Section 12**.
4. **Portfolio/Lifecycle Governance.** Candidate "Portfolio and Lifecycle Governance" stays as **C-04** (investment governance, build/buy/partner, sunset). Build/buy/partner mechanics referenced by C-11 and Section 9 cross-reference C-04 rather than redefining.

## Domain-to-agent map (for orchestrator reference)
- Agent A writes Section 3 tables for **C-01 through C-07** (Domains A + B).
- Agent B writes Section 3 tables for **C-08 through C-14** (Domains C + D).
