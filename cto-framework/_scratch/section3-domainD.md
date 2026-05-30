## Domain D: Organization, Governance and Influence

This domain covers how the CTO shapes the engineering organization, governs technology and risk, and earns influence across the board, peer C-suite, and the external technical world. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections, they cross-reference rather than duplicate: operating-model patterns and benchmarks live in Section 9, and sector and geographic regulatory detail lives in Section 10.

### C-11 Engineering Organization Design and Operating Model

**1. Definition.** Designs the engineering organization and its operating model: team boundaries and interaction modes (Team Topologies), the product operating model, Conway's Law as a deliberate design lever, spans and layers, and how structure scales with stage. Operating-model patterns and maturity benchmarks live in Section 9; this competency owns the design judgment, not the catalog.

**2. Archetype weighting.** Weighted High for A-01 (owns the engineering organization) and A-03 (internally facing, owns engineering operations). Medium for A-02 and A-04 (per archetypes.md). At the seed end of scope the CTO designs a single team by hand; at scaleup, deliberate topology and operating-model choices become the primary lever on throughput.

**3. Proficiency levels.**
- **Practitioner:** Organizes a small team around clear ownership; recognizes Conway's Law after the fact [S-17]. Can name the four Team Topologies team types and three interaction modes [S-15].
- **Advanced:** Designs stream-aligned teams with explicit ownership and bounded cognitive load; introduces an enabling or platform team when friction warrants [S-15]. Aligns team boundaries to desired architecture (inverse Conway maneuver) [S-17].
- **Expert:** Runs a coherent product operating model where empowered teams own outcomes, not output [S-16]; tunes spans, layers, and interaction modes as the org scales; sequences reorganizations to architecture seams rather than the reverse.
- **World-Class:** Treats organization design as a continuous discipline tied to strategy and architecture; the operating model demonstrably compounds delivery and developer experience across hundreds of engineers without a proportional rise in coordination cost.

**4. Evidence signals.** A documented team-topology map with ownership and interaction modes; a written operating-model definition (decision rights, funding, planning cadence); reorganizations that track architecture seams; falling cross-team dependency counts; stable or improving developer experience through growth.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to the delivery and experience metrics, read as a counterbalanced set).** M-07 Developer Experience Index (leading), M-20 Platform Adoption Rate (leading), M-25 Time-to-Market (lagging), M-22 Regretted Engineering Attrition (lagging). DXI and platform adoption lead; time-to-market and regretted attrition confirm whether the design actually compounds.

**6. Anti-patterns.** Reorganizing on the org chart while ignoring architecture seams (Conway's Law fights back); overloading stream-aligned teams past their cognitive-load ceiling; standing up a platform team with no adoption mandate or service posture. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, map every team to a Team Topologies type and interaction mode, then identify the one boundary causing the most cross-team handoffs and redesign it. Re-measure dependency count and DXI on the affected teams.

**8. Try this next week.** Pick your highest-friction feature stream, draw its current team and service boundaries beside the architecture it touches, and mark every place a handoff crosses both. Those overlaps are your first redesign targets.

Load-bearing S-IDs: [S-15], [S-17], [S-16], [S-41], [S-43].

### C-12 Engineering Talent, Culture and Leadership Bench

**1. Definition.** Builds and retains the engineering organization: hiring and leveling, an SFIA-informed view of critical skills, parallel staff-plus and management tracks, succession and leadership bench, retention, and developer experience used as a talent lever rather than only a delivery lever.

**2. Archetype weighting.** Weighted High for A-01 and A-03 (both own people and bench), Medium for A-02 and A-04 (per archetypes.md). At seed stage the CTO hires personally and the bench is shallow; at scaleup, leveling rigor, dual career tracks, and succession depth become the gating constraint on growth.

**3. Proficiency levels.**
- **Practitioner:** Hires competently against a role; uses a basic leveling rubric; relies on a single (usually management) advancement path.
- **Advanced:** Maps critical skills to demand using an SFIA-informed framework (147 skills, 7 responsibility levels in SFIA 9) [S-36]; runs distinct staff-plus and management tracks so senior individual contributors advance without managing [S-51][S-52]; treats developer experience as a retention driver [S-06].
- **Expert:** Maintains a living skills-coverage and succession map; named successors exist for critical roles; calibrated leveling holds across teams; regretted attrition is low and understood by cause.
- **World-Class:** The organization is a recognized talent magnet and exporter; bench depth lets the CTO take strategic bets without single-person key-risk; culture and DevEx are durable competitive advantages, not slogans.

**4. Evidence signals.** A calibrated leveling matrix and published staff-plus track; an SFIA-mapped critical-skills inventory with coverage gaps named; a succession plan with ready-now and ready-later successors; declining regretted attrition; shortening onboarding time-to-first-commit.

**5. KPIs/OKRs (M-IDs only).** M-22 Regretted Engineering Attrition (lagging), M-23 Talent Density and Critical-Skills Coverage (lagging), M-24 Succession / Bench Coverage (leading), M-21 Developer Onboarding Time-to-First-Commit (leading), M-07 Developer Experience Index (leading). Bench coverage, onboarding speed, and DXI lead; attrition and skills coverage are the lagging confirmation.

**6. Anti-patterns.** A management-only ladder that pushes the best engineers into roles they neither want nor are suited for; hero dependence with no successor for critical-path people; treating attrition as a market problem rather than a leadership and DevEx problem. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build a one-page succession map for your five most critical roles, mark which have no ready successor, and start one concrete development action per gap. Pair this with a single DXI-driven friction fix.

**8. Try this next week.** List the three people whose sudden departure would most disrupt delivery. For each, write who would step in tomorrow. Empty answers are your bench plan's first entries.

Load-bearing S-IDs: [S-36], [S-51], [S-52], [S-06], [S-37].

### C-13 Technology Governance, Risk and Responsible AI

**1. Definition.** Establishes architecture and technology governance, technical risk management, AI governance, and regulatory awareness across the SDLC. Per the merge ledger this folds in the regulatory and compliance thread; sector and geographic detail lives in Section 10. The CTO owns governance of product technology, security-by-design, and the engineering productization of AI, and partners with the CIO (corporate IT), CISO (broad security program), and CDO/CAIO (enterprise data and AI governance). At seed stage the CTO commonly absorbs all three.

**2. Archetype weighting.** Weighted High for A-02, A-03, and A-04 (governance, internal controls, and deep-tech risk respectively), Medium for A-01 (per archetypes.md). Regulatory exposure rises sharply for regulated-sector and EU-facing companies regardless of archetype.

**3. Proficiency levels.**
- **Practitioner:** Knows which regimes apply; runs lightweight architecture review; keeps an informal risk list.
- **Advanced:** Operates an architecture and technology governance forum with clear decision rights; adopts a recognized control backbone (NIST CSF 2.0, including the Govern function added in 2024 [S-23]); applies the NIST AI RMF functions Govern, Map, Measure, Manage to AI systems [S-26], with model cards and evals for generative AI per the GenAI Profile [S-27].
- **Expert:** Runs a risk-tiered AI governance program (ISO/IEC 42001 management-system discipline [S-28]); maps controls to applicable regulation (EU AI Act phased obligations from 2025 to 2027 [S-29]) in partnership with the CISO and CAIO; governance accelerates rather than blocks delivery.
- **World-Class:** Governance is largely automated and continuous (policy-as-code, evidence on demand); the organization can demonstrate control coverage to a regulator or acquirer with little scramble; responsible-AI practice is a differentiator in enterprise sales.

**4. Evidence signals.** A governance charter with decision rights and escalation paths; an AI system inventory with risk tiers, model cards, and documented evals; a control-coverage map against applicable regimes; named CIO/CISO/CAIO partnership boundaries; remediation SLAs met for critical vulnerabilities.

**5. KPIs/OKRs (M-IDs only).** M-28 AI Governance Coverage (leading), M-29 Regulatory and Compliance Readiness (leading), M-12 Critical Vulnerability Remediation Time (leading), M-13 Software Supply-Chain Integrity (leading). All four are leading indicators: governance is judged by readiness ahead of an event, not by counting breaches after one.

**6. Anti-patterns.** Governance theater (forums and documents with no decision rights or teeth); bolt-on AI governance that ignores the model lifecycle and produces no evals or model cards; treating regulation as a one-time legal sign-off rather than an engineered, continuous control set. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, build an AI system inventory, assign each a risk tier, and ensure every high-tier system has a model card and a documented evaluation. Confirm the CISO and CAIO partnership boundaries in writing.

**8. Try this next week.** List every AI or ML capability touching a customer or a regulated decision. For each, note whether a risk assessment and a model card exist. The blanks are your governance backlog, in priority order.

Load-bearing S-IDs: [S-26], [S-27], [S-28], [S-23], [S-29].

### C-14 Stakeholder Influence and Executive Communication

**1. Definition.** Earns influence across the CEO, board, CPO, CFO, peer C-suite, and customers by translating technology into business value, negotiating roadmap and demand, and carrying the technical narrative. Per the merge ledger this folds in External Technology Influence and Developer Relations (weighted up for A-02) and the intellectual-property and differentiation narrative (weighted up for A-04).

**2. Archetype weighting.** Weighted Very High for A-02 (the externally and forward-facing archetype owns the technical narrative and ecosystem) and High for A-01 and A-04. The external-influence and DevRel modifier weights Very High for A-02; the IP and differentiation narrative weights Very High for A-04 (per archetypes.md). A-03 sits Medium, since the role is internally facing.

**3. Proficiency levels.**
- **Practitioner:** Reports status clearly to the CEO and CPO; explains technical constraints without jargon; presents to the board on request.
- **Advanced:** Negotiates roadmap and demand against capacity with a defensible say-do ratio; frames technology choices in business terms for the CFO and board; represents the company credibly to customers and at the occasional external venue.
- **Expert:** Sets the technical narrative the board and market hear; runs a deliberate external-influence and developer-relations posture (community, standards participation, field engagement) [S-38]; articulates the IP and differentiation story that underwrites valuation [S-53].
- **World-Class:** Is a trusted technology voice to the board and the market; the company's technical brand attracts talent, partners, and customers; the differentiation and IP narrative is a recognized moat in fundraising, sales, and any diligence (board-governance expectations per [S-46]).

**4. Evidence signals.** A board-ready technology narrative tied to business outcomes; a tracked roadmap say-do ratio; a rising executive technology confidence pulse; measurable external reach (talks, contributions, standards roles, customer references); a written differentiation and IP story usable in diligence.

**5. KPIs/OKRs (M-IDs only).** M-30 Executive Technology Confidence Index (leading), M-31 Roadmap Commitment Reliability (leading), M-32 External Technology Influence / DevRel Reach (lagging), M-26 Innovation Portfolio Yield (lagging and leading). Confidence and commitment reliability lead; external reach and portfolio yield confirm influence converted into outcomes.

**6. Anti-patterns.** Speaking to the board in engineering detail rather than business outcomes; over-committing the roadmap to keep peers happy, then eroding the say-do ratio; chasing external visibility (conference circuit, social reach) while internal delivery confidence falls. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, rewrite your next board technology update as three business outcomes with the technology underneath, not the reverse, and pre-test it with the CFO. Separately, track roadmap commitments made versus delivered for one planning cycle.

**8. Try this next week.** Take your last all-hands or board technology slide and cut every metric that does not map to a business outcome a non-engineer cares about. What remains is your narrative; the rest is appendix.

Load-bearing S-IDs: [S-46], [S-38], [S-53], [S-16], [S-48].
