# The World-Class CAIO Competency Framework
## Part 1 of 3: Role, Framework and Crosswalks (Sections 1 to 5)

Version v1.0. Date 2026-06-01. This report is delivered in three parts that form one document. KPI identifiers (M-01 to M-24) cited in this part are defined in Part 2, Section 8. Competency identifiers C-01 to C-14 and archetype labels A-01 to A-04 are consistent across all three parts.

---

## 1) Cover and Snapshot

# The World-Class CAIO Competency Framework

**Version:** v1.0
**Date:** 2026-06-01

A structured self-assessment and development instrument for a sitting, interim, or fractional Chief AI Officer, built on 14 competencies (C-01 to C-14) in four domains, a 24-metric registry (M-01 to M-24), and a four-archetype model (A-01 to A-04). The CAIO role is young, contested, and moving on a timescale of months, so "world-class" here is grounded in observable outcomes and adjacent-role evidence rather than a deep bench of long track records, and volatile facts carry a reverification flag. There is no single settled meaning of "CAIO": every claim is anchored to an archetype and scope (Section 2), and "AI governance (enterprise)" is kept distinct from "model governance / MLOps" throughout.

### What "world-class" means for a CAIO (observable outcomes, not adjectives)

- **Value realized and scaled, not piloted.** A material share of AI use cases reach sustained production and beat their approved business cases, rather than stalling in pilot purgatory (C-02; M-01, M-02). Most enterprises do not clear this bar today: roughly 25% have moved 40% or more of their AI pilots into production (Deloitte, January 2026, n=3,235) [33], and about 19% of IT leaders report AI initiatives that met or exceeded business goals (Foundry, 2026) [36].
- **Adoption that compounds.** Targeted users actually use deployed AI in real workflows, and usage and trust rise over time rather than spiking at launch and decaying (C-03, C-13; M-05, M-06).
- **Governance and assurance maturity that is evidenced, not asserted.** A current AI inventory, risk tiering, impact assessments, and demonstrable control conformance to NIST AI RMF and ISO/IEC 42001 exist and can be shown to an auditor or regulator (C-08, C-09; M-13, M-14, M-17) [1] [4].
- **Harm avoided and resilience demonstrated.** AI incidents (harmful or non-compliant outputs, safety events, adversarial compromise) are rare, detected fast, and remediated, with model and agentic systems treated as evaluated, monitored systems (C-08, C-10, C-11; M-11, M-19).
- **Regulatory readiness held current.** In-scope systems meet their mapped obligations (EU AI Act provider/deployer duties, US state and sectoral regimes) as those obligations move (C-09; M-18) [14].
- **Board, CEO, and regulator trust earned and renewed.** The Board and CEO express confidence in both AI value delivery and AI governance, and the mandate is granted and renewed in the executive room (C-04; M-24) [27].
- **An operating model and talent base that scale the function.** A deliberate operating model (centralized / CoE / federated / hub-and-spoke) with clear decision rights, scarce talent retained, and organization-wide AI literacy in place (C-12, C-14; M-21, M-22) [29].

### Differentiators (great vs median, as observable outcomes)

Differentiators are stated as observable outcomes, not adjectives. The median CAIO is itself a young role and the population is thin and recent, so "median" here is a moving target and the bar is rising fast; AI value metrics are immature (Section 8), so several differentiators read as direction-of-travel rather than a settled benchmark.

1. **Scaling, not piloting.** Great CAIOs convert use cases into sustained production and beat approved cases (M-01, M-02); median programs accumulate pilots and unrealized ROI.
2. **Value attribution that survives scrutiny.** Great CAIOs can attribute net AI revenue or cost impact against a stated baseline (M-03, M-04); median programs cite activity and license counts.
3. **Adoption depth.** Great CAIOs embed AI in real workflows and grow active usage (M-05, M-06); median programs celebrate launches that users abandon.
4. **Engineered trust.** Great CAIOs evidence fairness, oversight, and contestability through assessments and monitoring (M-14, M-17); median programs assert principles they cannot demonstrate (ethics-washing).
5. **Governance with teeth.** Great CAIOs run a live AI inventory and enforced policy with real decision rights (M-13); median programs publish a policy with no inventory or enforcement (governance theater).
6. **Systems treated as systems.** Great CAIOs evaluate, monitor, and red-team generative and agentic AI (M-07, M-19); median programs ship probabilistic systems as if they were deterministic software.
7. **Inference economics owned.** Great CAIOs hold unit-cost and FinOps-for-AI discipline as scale rises (M-09); median programs are surprised by their inference bill.
8. **Regulatory fluency, current.** Great CAIOs map and meet EU AI Act and sectoral duties as they shift (M-18); median programs misclassify provider/deployer roles or miss effective dates.
9. **Security partnership that holds.** Great CAIOs co-own AI security with the CISO against prompt injection, poisoning, and tool/supply-chain attack (M-19, M-20) [11]; median programs under-invest until an agentic incident.
10. **Literacy as a lever and an obligation.** Great CAIOs build role-appropriate AI literacy across the workforce (M-21), satisfying the EU AI Act Article 4 duty as well as adoption; median programs train a central team only [14].
11. **A clear mandate, not a duplicate seat.** Great CAIOs hold distinct enterprise decision rights; median appointments duplicate the CDO or CTO without authority (a hollow mandate). "AI high performers" attributing 5% or more of EBIT to AI are only about 6% of firms (McKinsey, November 2025, n=1,993) [32], a useful proxy for how thin the top decile still is.

---

## 2) Role Definition, Archetypes, Scope and Boundary Map

This section is locked first and deliberately, because the role is contested: parallel work on a CAIO framework diverges into describing a CDO, a CTO, or a "head of AI" unless the definition, archetypes, and boundaries are fixed up front. Everything downstream references this section and does not re-argue it.

### 2.1 What a CAIO is

A CAIO is the senior-most executive accountable for an organization's enterprise-wide AI value, governance, and capability: the leader who turns AI ambition into realized, governed, and adopted outcomes across the business, owned with the business rather than for it. Concretely, the CAIO sets the enterprise AI strategy and build/buy/partner posture (C-01), runs the AI value portfolio out of pilot purgatory (C-02), holds credible command of generative and agentic systems and their architecture (C-05), stewards responsible AI and enterprise AI governance and regulatory readiness (C-08, C-09), owns AI and model risk (C-10), and builds the operating model, talent, literacy, and change capacity that make adoption stick (C-12, C-13, C-14), carrying that story to the Board and CEO (C-04). The mandate is enterprise-wide and carries explicit decision rights; without them the title is hollow.

The role is real and spreading, but the prevalence numbers are widely misquoted and must be cited with their sample and date. IBM's May 2026 CEO study (n=2,000) reports 76% of organizations with a CAIO, up from 26% in IBM's 2025 CAIO-specific study (n=600+ CAIOs, July 2025) [34]; the gap reflects different samples and definitions (CEOs reporting "someone accountable for AI" versus a discretely titled CAIO), not a single trend line, and neither figure should be used bare [Volatile - verified June 2026, reverify before use]. Separately, about 70% of Chief Data and Analytics Officers already own AI strategy and the operating model, and while most organizations have a head of AI, a majority still lack an explicit CAIO title (Gartner, May 2025) [47] [Volatile - verified June 2026, reverify before use], which is why the boundary and consolidation questions below are live rather than settled.

### 2.2 What this role is NOT

- **Not the CDO/CDAO.** Data quality, lineage, access, and the governed data foundation are a partnership dependency the CAIO relies on, not the spine of the role (C-07). Where the two seats are merged, that is the explicit A-04 archetype, not the default.
- **Not the CISO.** AI security and adversarial resilience are co-owned with the CISO and reference OWASP and MITRE ATLAS rather than re-deriving a security program (C-11) [11] [13].
- **Not the CTO or CIO.** Product engineering, the core technology stack, and IT infrastructure, operations, and service are adjacent remits; the CAIO leads AI across them, not them.
- **Not the General Counsel, CRO, or Chief Privacy Officer.** The CAIO must be fluent in AI law and risk and partner closely on it, but legal accountability, enterprise risk, and privacy ownership sit with those seats (C-09).
- **Not a "head of AI" without enterprise decision rights.** A coordinating evangelist with no authority over funding, policy, or go/no-go is a different, lesser thing; the distinction is the difference between a mandate and a title.

### 2.3 The four archetypes (A-01 to A-04)

The CAIO mandate varies more than almost any other C-role, so this framework reads every competency through four archetypes spanning a governance-to-build spectrum, plus the consolidated data-and-AI variant. The archetypes are this framework's own construct, grounded in adjacent-role evidence and public CAIO thought leadership and handled per the Crosswalk Integrity Protocol; they are not a proprietary instrument. Most sitting CAIOs are a blend; the labels name where a mandate's center of gravity sits.

| Archetype | Center of gravity | Chosen when | Weighting tilt |
|---|---|---|---|
| **A-01 Governance-and-Risk-Led** | Assurance, policy, compliance, trust: enterprise AI governance, AI inventory and risk tiering, regulatory readiness, responsible-AI assurance | Regulated sector, or the Board's first question is risk | Domain C [44] |
| **A-02 Value-and-Transformation-Led** | Adoption, revenue, productivity, new products: use-case portfolio, scaling beyond pilots, workforce adoption, the value narrative | The CEO's first question is growth or efficiency | Domains A and D [32] |
| **A-03 Build-and-Technical-Led** | Platform, models, engineering: the AI/ML and agentic platform, MLOps/LLMOps, model and tool supply chain, the build-vs-buy frontier | Technology-intensive firm or product company | Domain B [45] |
| **A-04 Consolidated Chief Data and AI Officer** | Data and AI consolidated in one seat, sharing an operating model and budget across the data foundation and the AI program | Data leadership already existed when AI scaled | Domains B and C, plus the data-to-AI strategy line [47] |

**Enterprise versus public-sector / federal.** The archetypes above describe the general-enterprise CAIO. The US federal CAIO is a distinct, mandated role: OMB Memorandum M-25-21 (3 April 2025) requires every covered agency to designate a Chief AI Officer within 60 days, stand up an AI Governance Board within 90 days, publish a public AI use-case inventory, and apply minimum practices to high-impact AI, and it establishes the interagency CAIO Council [23] [Volatile - verified June 2026, reverify before use]. The federal CAIO therefore sits closest to A-01 (governance-and-risk-led) by statute, with transparency and acquisition duties (M-25-22) that an enterprise CAIO meets only by policy choice [24]. Public-sector readers should treat the federal mandate as the floor and read the enterprise competencies through it.

### 2.4 Boundary and peer map

Reporting lines are unsettled and trending toward the CEO or board level as the mandate matures (Spencer Stuart, February 2024) [44], with many CAIOs still reporting to a CIO, CTO, or COO today; Heidrick & Struggles' 2026 reporting (February 2026) documents the spread of structures, compensation, and governance arrangements that this transition produces [46] [Volatile - verified June 2026, reverify before use]. The RACI sketch below is a default for the blended enterprise CAIO this framework addresses; localize it to your own decision rights.

| Decision / activity | CAIO | CIO | CTO | CDO/CDAO | CISO | CRO / GC / CPO | CHRO |
|---|---|---|---|---|---|---|---|
| Enterprise AI strategy and value portfolio | **A/R** | C | C | C | I | I | C |
| AI/ML and agentic platform, MLOps/LLMOps | **A** | C | R | C | C | I | I |
| Governed data foundation for AI | C | I | I | **A/R** | C | C | I |
| Enterprise AI governance, policy, AI inventory | **A/R** | C | C | C | C | C | I |
| AI law, regulatory readiness, IP/privacy | **R** | I | I | C | C | **A** | I |
| AI security and adversarial resilience | C | I | C | I | **A/R** | I | I |
| AI literacy, workforce enablement, role redesign | **R** | I | I | I | I | C | **A** |
| Board and CEO confidence in the AI program | **A/R** | C | C | C | C | C | C |

(A = accountable, R = responsible, C = consulted, I = informed; the CAIO is accountable for the AI program as a whole and shares responsibility on the partnership lines.) The load-bearing boundaries are three: data foundations are a CDO/CDAO partnership (C-07), AI security is a CISO partnership (C-11), and legal accountability stays with the General Counsel (C-09). The CAIO leads AI across the CIO's and CTO's estates without owning IT operations or core product engineering.

### 2.5 The two live debates (presented even-handedly)

- **CAIO versus CDAO consolidation.** One camp holds that AI is inseparable from the data it runs on, so the seats should consolidate into a Chief Data and AI Officer (the A-04 archetype); Gartner's finding that about 70% of CDAOs already own AI strategy supports this as the common path today (Gartner, May 2025) [47]. The other camp holds that AI value, governance, and change are distinct enough, and demanding enough, to warrant a dedicated seat, especially where the data organization is mature and absorbing AI would dilute it. The practical implication: the right answer is contingent on data-org maturity and Board appetite, and this framework treats consolidation as the explicit A-04 modifier rather than the default.
- **Permanent versus transitional role.** One camp holds the CAIO is a transitional fixture that dissolves as AI is embedded into every executive's remit, much as a "Chief Electricity Officer" would have been. The other holds that AI's pace, risk surface, and cross-cutting governance demands make a dedicated, enduring seat necessary, the way the CISO became permanent. The practical implication: whether or not the title endures, the competencies in this framework are durable and transfer to whoever owns AI; a reader should build the capabilities regardless of the title's long-run fate.

### 2.6 Scope this framework primarily addresses

This framework is calibrated to a **blended A-01 / A-02 enterprise CAIO** (governance-and-risk-led and value-and-transformation-led) in a global, general-enterprise, industry-agnostic setting, with **A-03 (build-led) and A-04 (consolidated CDAO) treated as weighting modifiers** and the enterprise-versus-public-sector split noted where it changes a competency. Every Section 4 competency carries a one-line archetype-weighting note using the A-01 to A-04 IDs. The two debates above are settled here only as scope decisions, not as positions, and are not re-argued downstream.

---

## 3) Executive Summary

This framework equips a sitting, interim, or fractional CAIO to self-assess across 14 competencies in four domains, score against a 24-metric registry whose maturity is treated honestly, and build a development plan. The role is young and its consensus is forming, not settled; the findings below orient the reader, and full treatment lives in the named sections.

### Key findings

- **The role is contested, so the definition is the deliverable.** Because parallel readers drift into describing a CDO or CTO, Section 2 locks the definition, the four archetypes (A-01 to A-04), and the boundary map first; the rest of the framework references it and does not re-litigate it.
- **"World-class" is grounded in proxies, not track records.** With a thin, recent CAIO population, top-decile is triangulated from observable outcomes (value scaled beyond pilots, adoption, assurance maturity, harm avoided, board and regulator trust) and adjacent-role evidence, not from a deep bench. "AI high performers" are only about 6% of firms (McKinsey, November 2025, n=1,993) [32], and only about 25% of organizations have moved 40% or more of pilots into production (Deloitte, January 2026, n=3,235) [33], so the bar separates a small minority.
- **Value escapes pilot purgatory only when scaling is engineered.** The recurring differentiator is conversion to sustained production and benefits realized against approved cases (C-02; M-01, M-02), not pilots launched; a lack of in-house expertise is the most-cited scaling barrier (about 40%; Foundry, 2026) [36].
- **Trust must be engineered and evidenced, not asserted.** Responsible AI, enterprise AI governance, model risk, and AI security (C-08 to C-11) convert into a live AI inventory, impact assessments, monitoring, and red-teaming that withstand audit; governance theater and ethics-washing are named failure modes. Adoption of formal AI governance is now mainstream (about 77% of organizations, roughly 90% among AI users; IAPP, April 2025, n=670+) [31].
- **Generative and agentic systems are evaluated, monitored systems.** Treating probabilistic, tool-using AI as deterministic software, with no evals, monitoring, or adversarial testing, is a core failure mode; agentic systems sharply raise both the operational and the security weight (C-05, C-06, C-10, C-11) [12].
- **Regulation is moving and must be held current.** The EU AI Act [14] phases in duties, including prohibited practices and AI literacy from February 2025 and GPAI obligations from August 2025. Under the enacted Digital Omnibus [15], Chapter III, Sections 1, 2 and 3 (except Article 6(5)) apply from 2 December 2027 for high-risk systems under Article 6(2) and Annex III. [Volatile - verified December 2026, reverify before use] See C-09 for the governance implications.
- **Data and security are partnerships, not the spine.** The CAIO depends on a governed data foundation (a CDO/CDAO partnership, C-07) and co-owns AI security (a CISO partnership, C-11); a CAIO who tries to own these outright either duplicates a peer seat or under-resources the AI value mandate.
- **The mandate is won and renewed in the executive room.** Board and CEO confidence (C-04; M-24) is the most archetype-neutral competency, and board attention to AI is rising fast: NACD reports more than 62% of directors scheduling full-board AI time and about 40% of companies charging a committee with AI oversight, up from roughly 11% a year earlier (NACD, 2025 board-practices survey) [27] [Volatile - verified June 2026, reverify before use].

### What changes by context

- **Scale.** Startup and mid-market CAIOs lead a small, often centralized function where build-vs-buy and a handful of high-value use cases dominate; Fortune 500 CAIOs weight federated governance, inventory and regulatory coverage at scale, inference economics (M-09), and board mechanics. Earlier stages favor leading adoption metrics; larger enterprises add lagging assurance and value metrics.
- **Operating model.** Centralized, AI center-of-excellence, federated/embedded, and hub-and-spoke models trade speed against control differently (C-14); MIT CISR finds AI is blurring IT and business-unit boundaries and forcing operating models to be rethought (MIT CISR, December 2025, n=152) [29]. Benchmarks and trade-offs live in Section 10.
- **Archetype.** Governance-led (A-01) weights Domain C; value-led (A-02) weights Domains A and D; build-led (A-03) weights Domain B; consolidated (A-04) weights the data-to-AI line. Every competency in Section 4 states its archetype tilt explicitly.
- **Enterprise versus public sector.** The federal CAIO is a mandated, governance-first role with statutory inventory, governance-board, and acquisition duties (OMB M-25-21 and M-25-22) [23] [24]; enterprise CAIOs meet equivalents by choice. Sector and geography modifiers (financial services, healthcare, insurance, HR/employment, public sector) are detailed in Section 11.

### Failure modes (one-line preview; full treatment in Section 13)

The recurring failure modes are: pilot purgatory and unrealized ROI; governance theater and ethics-washing; shadow AI and ungoverned tool sprawl; treating generative and agentic systems as deterministic software; the over-centralized bottleneck versus ungoverned federation; under-investing in AI security and third-party/model-supply-chain risk; and a hollow mandate that duplicates the CDO or CTO without decision rights.

### The single biggest source of uncertainty

The largest uncertainty in this framework is the **definition of "world-class" itself**: the CAIO population is thin and recent, AI value metrics are immature and easy to game (Section 8), and no search firm yet publishes a mature CAIO-specific competency instrument, so the top-decile standard rests on observable proxies and adjacent-role evidence rather than a settled bench of long track records. The crosswalks lean on the AI standards (which are documented) rather than on executive-search instruments (which are not yet CAIO-specific), and this is stated plainly rather than papered over; the closing Limitations and Confidence note records exactly what to reverify before board use.

---


## 4) CAIO Competency Framework

This framework defines 14 competencies organized across four capability domains: (A) AI Strategy, Value and Business Alignment; (B) AI Technology, Data and Delivery; (C) AI Governance, Risk, Ethics and Assurance; and (D) Leadership, Talent, Change and Operating Model. Every competency is read through the four archetypes established in Section 2 -- A-01 Governance-and-Risk-Led, A-02 Value-and-Transformation-Led, A-03 Build-and-Technical-Led, and A-04 Chief Data and AI Officer variant -- because the weighting of each competency shifts materially with mandate. KPI IDs referenced in this section (M-01 and so on) resolve to full formulas, ranges, and worked examples in Section 8; they are cited here by ID only.

---

### Domain A. AI Strategy, Value and Business Alignment

Domain A covers the CAIO as the executive who turns AI ambition into a sequenced, value-realizing portfolio the business owns, and who carries that story to the Board. The four competencies here are load-bearing regardless of archetype: they determine whether an AI program achieves durable adoption and documented return or remains a technically impressive sequence of demos.

---

#### C-01 AI Vision, Strategy and Business Alignment

**Definition.** Set an enterprise AI strategy tied to business value, a defensible build/buy/partner posture, and an executive narrative that survives the hype cycle, owned with the business rather than for it.

**Archetype weighting.** Very High for A-02 (the value/transformation mandate puts strategy and narrative at the center); High for A-01 and A-03 (governance-led and build-led still own the strategy frame, though they execute toward different outcomes); the consolidated A-04 weights the data-to-AI strategy line heavily alongside portfolio sequencing.

**Proficiency levels.**

*Practitioner.* Articulates a multi-year AI direction grounded in at least three identified business value drivers; develops a preliminary build/buy/partner framework; can explain the AI strategy in business, not technical, terms.

*Advanced.* Co-authors the AI strategy with the CEO and business-unit heads, embedding it in annual and three-year planning; maintains a living build/buy/partner posture informed by make-or-buy analysis; tracks strategy execution against milestones and adjusts when conditions shift.

*Expert.* Owns the AI strategy narrative at the Board level, translating capability investments into value outcomes; manages the strategy through AI hype cycles with intellectual honesty about maturity and timelines; integrates the data-to-AI strategy with the CDO/CDAO's data roadmap into one coherent posture; shapes the enterprise's AI ambition level and pacing.

*World-Class.* Demonstrated by realized strategy outcomes -- a portfolio of scaled use cases that together account for material business impact (see M-03), Board-adopted AI principles and risk appetite, and a track record of executing a multi-year AI thesis through at least one significant pivot or adversity [32] [34]. "World-class" in an emergent role is grounded in observable outcomes and adjacent-role evidence, not decades of CAIO track records.

**Evidence signals.** Approved enterprise AI strategy document with linkage to the corporate strategy; Board-adopted AI principles and risk appetite statement; build/buy/partner decision log with rationale; AI ambition-level assessment (self-rated or third-party) compared to sector peers; CEO and business-unit leader attestation of shared ownership; strategy review cadence documented.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-01 | AI use-case-to-production conversion rate | Leading | Emerging |
| M-02 | AI value realized vs approved business cases | Lagging | Emerging |
| M-03 | AI-attributable revenue or cost impact | Lagging | Proxy |
| M-04 | AI portfolio return / payback | Lagging | Proxy |

Note: M-03 and M-04 carry Proxy maturity because attribution methodologies are not yet standardized; Section 8 discusses isolation and counterfactual approaches.

**Anti-patterns.**
- Building the AI strategy in the AI team and presenting it to the business rather than co-authoring it, producing a technically elegant plan the business doesn't own or execute.
- Anchoring the strategy to a specific technology generation (a particular model family or vendor) rather than to the business outcomes it must produce, making the strategy obsolete faster than the hype cycle.
- Confusing AI ambition with AI strategy: a list of use cases is not a strategy; a defensible prioritization of use cases against value, feasibility, risk, and sequencing is.

**Practice drill (30-60 days).** Convene a two-hour working session with one senior business partner -- not the AI team -- and jointly draft a one-page "AI value thesis" for their business unit: three bets, the business outcome for each, the primary risk, and the build/buy/partner call. Repeat for two more business units. Consolidate into a unified draft enterprise thesis and test it with the CEO before it reaches the Board.

**Try this next week.** Ask the CEO or a business-unit head: "If you had to name the one AI bet we must not miss in the next two years, what is it, and how would you know we had won?" Use the gap between their answer and your current portfolio to reset the strategy conversation.

---

#### C-02 AI Value Realization and Portfolio Management

**Definition.** Select use cases by ROI, feasibility and risk, scale beyond pilots (escape pilot purgatory), and prove benefits against approved cases with outcome-driven value and cost transparency.

**Archetype weighting.** Very High for A-02 (value realization is the primary mandate metric); High for A-01 and A-04 (both must justify AI spend and demonstrate governance outcomes in value terms); Medium for A-03 (build-led mandates tilt toward platform leverage and capability velocity over portfolio-level ROI tracking, though inference economics remain salient regardless).

**Proficiency levels.**

*Practitioner.* Applies a consistent use-case prioritization matrix (value, feasibility, risk, data availability); tracks the pilot-to-production pipeline; recognizes the symptoms of pilot purgatory and can name the organizational barriers causing it.

*Advanced.* Operates a formal AI use-case portfolio with stage-gating, benefits tracking against approved cases, and transparent cost accounting (fully loaded, including inference costs); runs the exit-criteria conversation with business owners before pilots begin; intervenes to kill or merge stalled pilots.

*Expert.* Closes the loop between approved business case and realized benefit across a portfolio of 10+ production use cases; maintains a real-time view of AI value vs spend; runs portfolio reviews with CFO-level rigor; uses benefits-realization data to recalibrate future case approvals and de-risk new investments.

*World-Class.* Demonstrated by a benefits-realization rate (M-02) consistently above the enterprise's own threshold, a production-conversion rate (M-01) materially above the industry median [33], and a portfolio-level return narrative the Board and CFO treat as credible. Notably, as of January 2026, roughly only 25% of organizations have moved 40%+ of AI pilots into production [33] [Volatile - verified June 2026, reverify before use]; sustained performance above that baseline is a meaningful differentiator in an emergent role.

**Evidence signals.** AI use-case portfolio register (status, stage, value vs target, costs); benefits-realization reports linked to approved business cases; portfolio review minutes with CFO or Finance participation; decommissioned or killed-pilot log (evidence of discipline, not only launches); production deployment evidence for the claimed conversion rate.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-01 | AI use-case-to-production conversion rate | Leading | Emerging |
| M-02 | AI value realized vs approved business cases | Lagging | Emerging |
| M-03 | AI-attributable revenue or cost impact | Lagging | Proxy |
| M-04 | AI portfolio return / payback | Lagging | Proxy |

Note: the Emerging and Proxy ratings reflect the genuine absence of standardized attribution methodology; Section 8 provides formula guidance and worked examples.

**Anti-patterns.**
- Treating a high count of pilots or a growing pipeline as evidence of portfolio health; volume of pilots is a vanity metric if conversion to production is low.
- Approving business cases without locked exit criteria -- a pilot without defined success and failure thresholds cannot be killed with confidence, so it lingers.
- Reporting AI "value" using model-performance metrics (accuracy, latency) rather than business-outcome metrics (revenue impact, cost reduction, productivity uplift against a baseline); this obscures whether the AI is actually doing useful work.

**Practice drill (30-60 days).** Take your current pilot portfolio and apply a strict three-question test to each: (1) Is there an approved business case with a stated benefit target? (2) Are there defined exit criteria -- both success and failure? (3) Has any business stakeholder committed to resource the production deployment if the pilot succeeds? Flag every pilot that fails any question. Use the flagging exercise as the agenda for a portfolio review with the sponsoring business owner.

**Try this next week.** Pull the oldest three pilots in your portfolio. For each, determine whether a "no-go" decision today would be more honest than continued investment. If the answer is yes for any of them, call it.

---

#### C-03 AI Product Management and Experimentation

**Definition.** Frame problems, run eval-driven development with human-in-the-loop design, and integrate AI into real workflows so usage and value compound, not just demos.

**Archetype weighting.** High for A-02 and A-03 (value-led mandates require adoption mechanics and A-03 build-led mandates live in the product development process); Medium for A-01 (governance-led mandates still need product discipline to move AI from policy to embedded practice, but they typically exercise it through product and engineering partners rather than directly).

**Proficiency levels.**

*Practitioner.* Can frame a well-scoped AI product problem (user need, failure mode, success metric, human-in-the-loop touchpoints); understands the difference between a demo and a deployed workflow; works effectively with product managers and engineers to define acceptance criteria.

*Advanced.* Runs or sponsors eval-driven development cycles: defines evaluation suites before building, uses quantitative evals to gate deployment, and measures adoption and workflow integration after launch (see M-05, M-06); designs human-in-the-loop checkpoints matched to the consequence level of AI decisions.

*Expert.* Operates a repeatable AI product methodology -- problem framing, eval design, piloting, production deployment, and instrumented adoption measurement -- across multiple concurrent products; integrates user research, friction analytics, and AI-specific failure-mode analysis into product iteration; maintains an internal eval library that prevents regression across releases.

*World-Class.* Demonstrated by sustained workflow integration depth (M-06) and active-usage rates (M-05) that compound over time -- evidence that the AI products are embedded in how the organization works, not just available. In an emergent role this is best evidenced by a documented methodology, the eval infrastructure, and at least two or three fully instrumented deployments with measurable outcome trajectories.

**Evidence signals.** Eval-suite documentation for at least the three highest-risk AI products; workflow integration depth measurement (M-06) per product; active-usage cohort data (M-05) with retention curves; user-satisfaction signals (M-23); human-in-the-loop design documentation showing consequence-calibrated oversight; adoption retrospective for at least one major deployment.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-05 | AI adoption / active-usage rate | Leading | Emerging |
| M-06 | Workflow integration depth | Leading | Proxy |
| M-07 | Eval pass rate against acceptance thresholds | Leading | Emerging |
| M-08 | Time-to-production for AI use cases | Leading | Emerging |

Note: M-06 carries Proxy maturity because "workflow integration" does not yet have a standardized definition or measurement protocol across the field; teams often self-report. The eval quality dimension cross-references C-05.

**Anti-patterns.**
- Confusing demo fidelity with product readiness -- a compelling demo that bypasses integration into real workflows, real data, and real user behavior does not become a product without explicit adoption design.
- Deploying AI into workflows without a monitoring plan: generative and agentic systems produce novel failures that deterministic software does not, and their failure modes are not self-announcing.
- Running experiments that measure model performance (benchmark scores, eval pass rate) but not business process outcomes, creating a disconnection between what the team optimizes and what the business cares about.

**Practice drill (30-60 days).** For your next AI product or feature launch, write the eval suite and the adoption-measurement plan before writing the product spec. Run a "definition of done" session with the product, engineering, and business teams to lock the success criteria at the workflow-outcome level. At 30 days post-launch, hold a structured adoption review against those criteria.

**Try this next week.** Audit one currently deployed AI capability: pull the active-usage data (M-05). If you cannot get that number today, identifying why is this week's work.

---

#### C-04 Stakeholder Influence, Board and Executive Communication

**Definition.** Demystify AI for the Board, CEO, CHRO, General Counsel and CISO, manage hype and expectations, and earn the trust and decision rights the mandate needs. Board mechanics are detailed in Section 12.

**Archetype weighting.** High across all four archetypes; this is the single most archetype-neutral competency because every CAIO mandate -- whether governance-led, value-led, build-led, or consolidated CDAO -- is granted and renewed in the executive room. Every archetype must credibly represent AI to people whose primary expertise is not AI.

**Proficiency levels.**

*Practitioner.* Adapts AI explanations to non-technical audiences without dumbing down the substance; manages expectations proactively when projects slip or technology underdelivers; builds working relationships with at least two or three C-suite peers.

*Advanced.* Owns the AI narrative to the CEO and the leadership team with consistency -- the same story, updated quarterly, that connects investment to value and risk; manages Board-level AI questions through the relevant committee (technology, audit, risk) rather than reacting to them; has established a rhythm for executive stakeholder updates.

*Expert.* Shapes the Board's AI agenda proactively: proposes topics, formats, and scenario discussions before they are requested; is trusted by the General Counsel and CISO on AI risk and compliance questions; earns decision rights (budget authority, operating model latitude, talent investment) through demonstrated credibility; manages AI hype cycles by helping the Board calibrate between what is real, what is near-term, and what is speculative.

*World-Class.* Demonstrated by Board and CEO confidence in the AI program (M-24) evidenced by concrete decisions -- increased investment, Board-adopted risk appetite, CEO endorsement of the AI operating model -- and by the CAIO's inclusion in consequential strategy and risk decisions beyond the formal AI portfolio. In an emergent role this is grounded in documented outcomes: Board decks that produced decisions, C-suite relationship evidence, and regulatory engagement outcomes [27] [44].

**Evidence signals.** Board AI update deck series with evidence of decisions made; CEO briefing cadence and documented decision outputs; stakeholder satisfaction signals (Board and CEO confidence survey, M-24); documented decision rights and budget authorities; evidence of CAIO inclusion in non-AI strategy or risk forums; regulator or auditor engagement record where applicable.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-24 | Board and CEO confidence in the AI program | Lagging | Proxy |
| M-02 | AI value realized vs approved business cases | Lagging | Emerging |
| M-05 | AI adoption / active-usage rate | Leading | Emerging |
| M-23 | AI tool user satisfaction | Lagging | Proxy |

Note: M-24 is a Proxy metric; the most common operationalization is a periodic structured survey or debrief with the Board chair or technology/audit committee lead. Section 8 provides a worked example.

**Anti-patterns.**
- Translating AI for the Board by leading with technical architecture or model choices rather than business outcomes and risks; Board members do not need to understand transformer attention to make an investment decision.
- Managing AI hype by either feeding it (overselling capability and timeline) or suppressing it (reflexively dampening every AI initiative to protect against failure) rather than providing calibrated, evidence-based framing.
- Treating stakeholder influence as presentation polish rather than trust-building through consistent delivery; the Board learns to trust the CAIO through a series of accurate forecasts and honest updates, not through a single impressive deck.

**Practice drill (30-60 days).** Design and run a 45-minute "AI literacy and decision" session for one C-suite peer -- not the CEO -- who is skeptical or uncertain about AI. Use no slides for the first 20 minutes: listen to their actual concerns and the AI decisions they face. Summarize what you heard and what you are doing about it. Then repeat with the CEO. Use these sessions to calibrate your Board narrative, not to deliver it.

**Try this next week.** Review your last Board or executive AI update. For each slide, ask: what decision or action does this enable, and does the audience have what they need to make it? Remove or reframe anything that doesn't pass that test.

---

### Domain B. AI Technology, Data and Delivery

Domain B covers the CAIO as the senior-most AI technologist: model and agentic architecture, the MLOps/LLMOps engine, and the data foundation AI runs on (in partnership with the CDO/CDAO). These competencies determine whether the AI program can actually build and operate what the strategy commits to.

---

#### C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture

**Definition.** Hold credible command of ML, generative and agentic systems, RAG, model selection and evaluation (evals), and reference architectures, enough to make and defend technical bets without re-deriving them.

**Archetype weighting.** Very High for A-03 (the build/technical mandate puts deep technical credibility at the center of the CAIO's authority); High for A-04 (the consolidated CDAO variant must cover both the data and the AI technical stack); Medium for A-01 and A-02, who lead through trusted technical lieutenants but still need sufficient fluency to make credible architecture and vendor decisions and to call out technically unsound proposals.

**Proficiency levels.**

*Practitioner.* Understands the distinction between discriminative and generative models, supervised and unsupervised learning, and the RAG pattern; can explain the role of evals in generative AI development; can hold a substantive conversation with a senior ML engineer without translating everything to business terms first.

*Advanced.* Can evaluate architecture proposals critically -- identify where a RAG approach is appropriate versus fine-tuning versus prompting, the cost-quality-latency tradeoffs in model selection, and the specific failure modes of agentic systems (goal hijack, tool misuse, memory poisoning per [12]) [Volatile - verified June 2026, reverify before use]; designs or approves reference architectures; sets evaluation frameworks for new use-case classes.

*Expert.* Makes and defends foundation-model and platform bets with documented rationale; establishes the enterprise's eval methodology including safety, grounding, and quality thresholds (M-07); navigates the open-vs-closed model tradeoff at an enterprise level; understands the architectural implications of multi-agent orchestration, tool use, and long-context reasoning well enough to identify systemic risks before deployment.

*World-Class.* Demonstrated by a track record of sound technical bets that held up over multiple generations of model releases -- evidence of architectural judgment rather than trend-following; by an eval infrastructure that catches failures before they reach users (consistent M-07 performance); and by the technical team's willingness to bring hard architecture tradeoffs to the CAIO for a decision, not just a rubber stamp [45].

**Evidence signals.** Architecture decision records for major model and platform choices; eval suite documentation with pass/fail thresholds; foundation-model selection rationale (build/buy/API, open/closed); agentic architecture design documentation; evidence of technical peer review engagement (presenting at technical forums, receiving technical challenge from engineering leaders); M-07 trend data.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-07 | Eval pass rate against acceptance thresholds | Leading | Emerging |
| M-08 | Time-to-production for AI use cases | Leading | Emerging |
| M-10 | AI service availability and latency SLO attainment | Lagging | Established |

Note: M-10 carries the only Established maturity rating in Domain B because availability and latency SLOs inherit from mature reliability-engineering practice. M-07's Emerging rating reflects the absence of cross-industry standardization in eval methodology for generative and agentic systems.

**Anti-patterns.**
- Substituting vendor briefings for technical judgment -- selecting a model or architecture because a hyperscaler's sales team presented it compellingly, without an independent eval against the enterprise's specific use cases and data.
- Treating generative and agentic AI as deterministic software: skipping evals, not designing for failure modes, and assuming that a model that passed an acceptance test will behave identically in production under distribution shift.
- Chasing benchmark scores (public leaderboard performance) rather than evaluating against the actual tasks and failure-cost profile of the enterprise's own use cases.

**Practice drill (30-60 days).** For one current or upcoming AI product, design and run an end-to-end eval suite from scratch: define the task, write the test cases (including adversarial ones), set the pass threshold, run it against at least two candidate approaches, and write up the comparative result. Present the methodology -- not just the winner -- to the technical leadership team.

**Try this next week.** Pull the eval documentation for your highest-risk production AI system. If it does not exist or does not include safety and grounding tests, that gap is this week's conversation with the engineering lead.

---

#### C-06 AI Engineering, MLOps/LLMOps and Operations

**Definition.** Stand up the deployment, observability, reliability and cost discipline of AI in production (MLOps/LLMOps, evaluation pipelines, FinOps for AI including inference economics).

**Archetype weighting.** Very High for A-03 (the build/technical mandate is most directly accountable for the production AI estate); High for A-04 (the consolidated CDAO must own both the data pipeline and the AI deployment layer); Medium for A-01 and A-02. Inference-cost discipline (M-09) rises with scale regardless of archetype -- at material production volumes, inference economics become a Board-level cost item and a strategic input to the build/buy/partner decision.

**Proficiency levels.**

*Practitioner.* Understands the key stages of an MLOps pipeline (data, training, evaluation, deployment, monitoring); can read a model-monitoring dashboard and interpret drift signals; understands the FinOps for AI concept at the level of cost-per-task (M-09) and why per-query economics are a distinct problem from compute procurement.

*Advanced.* Sets the enterprise's MLOps/LLMOps standard: deployment gates, eval pipeline requirements, monitoring coverage and alert thresholds, and rollback procedures; tracks M-08 (time-to-production) as a system-health indicator and intervenes when the pipeline is bottlenecked; manages inference costs at the portfolio level, including the make-vs-buy signal when inference economics favor fine-tuning or on-premises inference over API pricing.

*Expert.* Operates a mature AI production estate: M-10 SLO attainment is tracked and reported; M-11 (AI incident rate) is measured and drives post-incident reviews; the FinOps for AI function is integrated with the CFO's technology cost-management program; the MLOps/LLMOps platform serves multiple teams without creating a centralization bottleneck; generative and agentic systems are treated as evaluated, monitored systems, not deterministic software (a Section 13 failure mode).

*World-Class.* Demonstrated by M-10 SLO attainment at or above stated targets across a material production estate; M-09 trajectories showing deliberate cost-performance optimization over multiple quarters; and a post-incident review record (M-11) that shows learning and control improvement rather than repetition of the same failure mode. Because this is an emergent role, "world-class" is grounded in documented operational outcomes, not decades of AIops precedent [32] [33].

**Evidence signals.** MLOps/LLMOps platform documentation and coverage (share of AI systems under managed deployment); M-09 inference cost trend per product; M-10 SLO attainment dashboard; M-11 incident log with post-incident review record; FinOps for AI integration evidence (cost allocated to business units, not pooled centrally); deployment rollback evidence (demonstrates the pipeline can recover, not just deploy).

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-08 | Time-to-production for AI use cases | Leading | Emerging |
| M-09 | Inference unit cost / cost-per-task | Leading | Emerging |
| M-10 | AI service availability and latency SLO attainment | Lagging | Established |
| M-11 | AI incident rate | Lagging | Emerging |

Note: M-11's Emerging maturity reflects the absence of an industry-standard definition of what constitutes an "AI incident" -- the CAIO should define this in the AI use policy (C-09) and lock the definition before tracking the metric, else the numerator is not comparable over time.

**Anti-patterns.**
- Deploying AI to production without monitoring: assuming that a model passing pre-deployment evals will continue to perform correctly under distribution shift, new prompting patterns, or evolving user behavior. Generative and agentic systems do not self-announce failure.
- Treating inference cost as an engineering implementation detail rather than a strategic input: at scale, cost-per-task directly constrains which use cases are commercially viable, and not managing it actively means discovering the economics problem late and at Board visibility.
- Building a bespoke MLOps pipeline for every team rather than establishing a shared platform -- the efficiency cost is multiplicative, and inconsistent deployment standards make enterprise-level monitoring impossible.

**Practice drill (30-60 days).** Pick the two highest-traffic production AI systems. For each, calculate the fully loaded inference cost per task (M-09) this month and six months ago. Present the trend and its implications for the product's unit economics to the CFO or a senior finance partner. The goal is not to have the answer -- it is to establish that inference economics are tracked at the business level, not just the infrastructure level.

**Try this next week.** Review the monitoring coverage across your production AI estate: for how many of your production AI systems do you have automated drift detection and alerting today? If the answer is "fewer than all of them," that gap is your highest-priority infrastructure risk.

---

#### C-07 Data Foundations and Readiness for AI

**Definition.** Secure the governed data foundation AI depends on (quality, lineage, access, unstructured-data readiness) as a CDO/CDAO partnership, referencing data-management standards rather than re-deriving a data program.

**Archetype weighting.** Very High for A-04 (the consolidated Chief Data and AI Officer owns both the data foundation and the AI program in one seat; the data-to-AI strategy is the spine of the mandate); High for A-03 (the build/technical mandate must work with -- and often shapes -- the data infrastructure the AI systems run on); Medium for A-01 and A-02, who treat data readiness as a partnership dependency rather than a direct accountability, checking M-12 as a blocking risk rather than managing the data program itself.

**Proficiency levels.**

*Practitioner.* Understands the key data-readiness dimensions for AI -- quality, lineage, access control, labeling, and unstructured-data availability -- and can articulate why each is a prerequisite for specific AI use-case classes; operates productively as a partner with the CDO or CDAO without duplicating their data-management program.

*Advanced.* Maintains a current M-12 (data readiness score) view across the AI use-case portfolio; escalates data-quality or lineage gaps that block planned use cases; contributes AI-specific requirements (unstructured data access, ground-truth labeling, synthetic data policies) into the CDO's data-governance roadmap; ensures AI use cases are assessed for data-residency and privacy implications before deployment.

*Expert.* Co-owns the data-to-AI strategy with the CDO/CDAO: a shared roadmap that sequences data-foundation investment ahead of AI use-case demand, rather than discovering data gaps at deployment time; establishes AI-specific data contracts (access agreements, labeling standards, synthetic-data governance, model-training data lineage); tracks M-12 as a portfolio-level leading indicator and uses it to phase the AI roadmap.

*World-Class.* Demonstrated by a sustained track record of AI use cases that did not fail or stall due to data quality, access, or lineage problems -- evidence that the data-to-AI dependency is managed as a system, not discovered case-by-case. In a consolidated A-04 mandate this also includes a documented data-and-AI operating model that others reference. Because this is a partnership competency for most archetypes, world-class is also evidenced by the CDO's and CFO's assessment of the CAIO's data stewardship [47].

**Evidence signals.** M-12 data readiness score per use-case cluster, with trend; data-to-AI joint roadmap (co-authored with CDO/CDAO); AI-specific data contracts or access agreements; documented data-quality incidents that blocked AI deployments (evidence of tracking, not perfection); ground-truth labeling and synthetic-data governance policies; CDO/CDAO partnership health signal (joint steering, shared metrics).

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| M-12 | Data readiness score for AI | Leading | Proxy |
| M-13 | AI inventory coverage | Leading | Emerging |
| M-14 | High-risk AI impact-assessment coverage | Leading | Emerging |

Note: M-12 carries Proxy maturity because no standardized "data readiness for AI" index exists across the industry; the CAIO should define the composite explicitly (dimensions, weights, measurement method) in the data-to-AI joint roadmap and hold it constant to enable trend analysis. M-13 and M-14 are listed here because an accurate AI inventory depends on knowing which data assets each AI system trains or infers on; the full definitions are in Section 8.

**Anti-patterns.**
- Treating data as a pre-condition the data team must resolve before AI work can begin, with no CAIO engagement -- this produces "data is never ready" gridlock; the CAIO must be a joint owner of the data-to-AI dependency, not a downstream consumer.
- Assuming that enterprise data assets are AI-ready by default because they exist in a data warehouse or data lake; unstructured data, training-data lineage, and label quality are distinct problems that require AI-specific investment [4].
- Re-deriving a full data-governance program inside the AI team in a context where a CDO or CDAO already owns data management; this creates duplication, political friction, and typically a worse outcome than partnership. Reference the data-management standard (ISO/IEC 42001 clause 8.4 on data for AI, by analogy) rather than re-solving the problem.

**Practice drill (30-60 days).** For your five highest-priority planned AI use cases, map each to its required data assets and assess each asset against four readiness dimensions: quality (is it accurate and complete enough for the intended AI task?), lineage (can the model's training or retrieval be traced back to the source?), access (does the AI team have the appropriate approved access, with privacy implications resolved?), and unstructured readiness (for text, image, or audio inputs, is the asset in a form the AI pipeline can consume?). Bring this mapping to the CDO/CDAO as the joint prioritization agenda.

**Try this next week.** Ask the CDO or CDAO: "Which of our planned AI use cases are you most worried about from a data-readiness standpoint, and why?" If they don't have an immediate answer, that is itself a signal that the joint dependency-mapping work has not been done.

---


### Domain C. AI Governance, Risk, Ethics and Assurance

Domain C is where the CAIO earns trust as a steward rather than an advocate. It covers four interlocking but distinct layers: responsible AI practice and ethics-board stewardship (C-08), enterprise AI governance, policy and regulatory fluency (C-09), model and AI risk management (C-10), and AI security and adversarial resilience as a CISO partnership (C-11). The disambiguation rule applies throughout: "AI governance" in this domain means the enterprise policy, inventory and assurance layer (C-09) -- not the model-lifecycle controls (C-10) and not the security perimeter (C-11). Domain C weighs most heavily for A-01 (Governance-and-Risk-Led); it is table stakes for every archetype as regulatory obligations accumulate and boards begin asking harder questions. Metric definitions and formulas are in Section 8; the full regulation catalogue is in Section 11 (cross-reference, do not duplicate here); operating-model benchmarks are in Section 10.

#### C-08 Responsible AI, Ethics and Trust

**Definition.** Operationalizes fairness, transparency, explainability, human oversight and contestability -- aligning with OECD AI Principles [8] and UNESCO Recommendation on the Ethics of AI [9] -- so trust is engineered into AI systems through governance machinery, not asserted through marketing.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where responsible AI is the mandate's center of gravity; High for A-02 (Value-and-Transformation-Led), A-03 (Build-and-Technical-Led), and A-04 (CDAO variant), where ethics-washing is the specific named failure mode (Section 13).

| Level | Observable behaviors |
|---|---|
| Practitioner | Applies an existing responsible-AI checklist to a use case; surfaces a fairness or explainability issue in a model-review gate; documents who approved a high-risk deployment. |
| Advanced | Charters and runs an AI ethics board or review committee with real decision rights and a clear escalation path; maps OECD/UNESCO principles [8][9] to the organization's AI development lifecycle; introduces bias testing and explainability requirements into the build process. |
| Expert | Designs contestability and human-override mechanisms into deployed AI systems; produces impact assessments that surface harm across population subgroups; the ethics review is a genuine gate, not a rubber stamp; builds the institutional record that a regulator or Board can read. |
| World-Class | Responsible-AI practice is embedded in engineering culture, not a compliance overlay; the organization's AI systems are auditable and reproducible; third-party auditors find no material gap; the CAIO is cited as a sector reference for trustworthy-AI practice; adjacent C-suite (CLO, CISO, CHRO) treat the ethics function as a credible partner, not a friction point. |

**Evidence signals.** An AI ethics board charter and its decision log; bias-testing results across deployment-lifecycle gates; impact-assessment reports for high-risk systems; explainability documentation (the "why this output" record); a human-override and contestability workflow; third-party audit outcomes; published transparency reports or public AI use-case inventories.

**KPIs/OKRs.**
- M-11 AI incident rate (count of harmful or non-compliant outputs per period) -- lagging; Emerging maturity. The primary audit signal.
- M-14 High-risk AI impact-assessment coverage (% of high-risk systems with a completed, current assessment) -- leading; Emerging maturity. Keeps the pipeline visible.
- M-17 Control conformance to AI framework (% of NIST AI RMF / ISO 42001 controls implemented and evidenced [1][4]) -- lagging; Emerging maturity. Shows the governance architecture is real.

**Anti-patterns.** Publishing a principles document that reaches no engineer (ethics-washing); treating the AI ethics board as a post-hoc communications function rather than a pre-deployment gate; outsourcing fairness decisions to the model vendor without reviewing the outputs.

**Practice drill.** For 30 to 45 days, attend one AI model-review or deployment-approval meeting per week as an observer; assess whether responsible-AI criteria were applied, documented, and enforced -- not just mentioned.

**Try this next week.** Pick one deployed AI system that touches a high-stakes decision (hiring, lending, clinical, benefits) and ask: who could contest an output from this system, and how? If the answer is unclear, you have found your first design gap.

---

#### C-09 AI Governance, Policy and Regulatory Fluency

**Definition.** Runs enterprise AI governance -- the NIST AI RMF Govern function [1], ISO/IEC 42001 AIMS [4], the AI use policy, the AI inventory and registry, and decision-rights allocation across the business -- while maintaining operational fluency in the legal landscape the enterprise operates under: EU AI Act provider and deployer obligations [14], US state and sectoral regimes, IP and privacy overlaps. The full regulation catalogue lives in Section 11 and is cross-referenced, not duplicated, here.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where this is the primary mandate; High for A-04 (CDAO variant), whose consolidated remit spans the data and AI policy layers; Medium for A-02 and A-03, who must still meet obligations but lead from value or build and rely on C-09 expertise.

| Level | Observable behaviors |
|---|---|
| Practitioner | Maintains an AI inventory for an owned function; applies the organization's AI use policy to a project; maps a use case to a regulatory tier. |
| Advanced | Operates the enterprise AI registry as a living record; assigns risk tiers under NIST AI RMF [1] and ISO/IEC 42001 [4] consistently; translates EU AI Act deployer obligations [14] and US sectoral requirements into internal controls; maintains a regulatory horizon calendar. |
| Expert | Designs and runs the full enterprise AI governance architecture (policy, registry, decision rights, review cadence); achieves ISO/IEC 42001 AIMS certification or a Board-accepted equivalent; maintains demonstrable regulatory readiness before obligations become enforcement; negotiates AI IP and data-processing terms with legal fluency. |
| World-Class | The enterprise AI governance program is a strategic differentiator and a regulator-trusted reference; the CAIO anticipates regulatory evolution -- EU AI Act Digital Omnibus timeline changes [15], new state regimes like Colorado SB 26-189 [18] -- and moves the enterprise ahead of them; public-sector peers and industry bodies cite the organization's governance architecture as a benchmark. |

**Evidence signals.** The enterprise AI inventory and tiering record; the AI use policy and its version history; NIST AI RMF Govern-function outputs or ISO/IEC 42001 certification [1][4]; impact-assessment coverage for high-risk AI; regulatory readiness assessments and audit outcomes; Board and audit-committee AI-governance briefings; contract terms for AI data processing and IP.

**KPIs/OKRs.**
- M-13 AI inventory coverage (% of AI systems in use registered in the enterprise registry) -- leading; Emerging maturity. The foundational governance signal; you cannot govern what you cannot see.
- M-14 High-risk AI impact-assessment coverage (% of high-risk AI systems with a completed, current assessment) -- leading; Emerging maturity. Cross-referenced with C-08.
- M-17 Control conformance to AI framework (% of applicable NIST AI RMF / ISO 42001 controls implemented and evidenced [1][4]) -- lagging; Emerging maturity. Shows the architecture is live, not documented.
- M-18 Regulatory readiness coverage (% of in-scope AI systems meeting their mapped regulatory obligations) -- lagging; Emerging maturity. The enforcement-readiness signal. Flag each system against EU AI Act article/tier and the relevant US sectoral regime.

**Anti-patterns.** An AI inventory that lasts the audit cycle and then stagnates; treating regulatory fluency as a legal team function the CAIO does not need to own; writing a governance framework to a standard without achieving implementation depth -- the document passes, the practice does not.

**Practice drill.** Over 30 days, pull the enterprise AI inventory and personally classify five uncategorized systems against the EU AI Act risk tiers [14] and one US sectoral obligation; surface the gaps in writing to the governance committee.

**Try this next week.** Ask: if our regulator requested our AI inventory and supporting documentation today, could we produce it within 48 hours? Identify the one gap that makes the answer "no."

---

#### C-10 AI Risk and Model Risk Management

**Definition.** Tiers AI risk, validates and monitors models, and manages drift and evaluation failure. Apply model-risk management to the model type and context: use the interagency guidance for models within its banking scope [48], and adapt evaluation and oversight for generative and agentic systems, drawing on the voluntary NIST generative AI profile where relevant [2] and the public AI TRiSM framing [35]. This is the model-governance / MLOps layer, distinct from enterprise governance (C-09) and security (C-11).

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where model risk management rigor is a Board expectation; High for A-04 (CDAO variant), whose consolidated remit includes the model-monitoring layer; Medium for A-02 and A-03, where model risk is real but owned through the MLOps partnership with C-06.

| Level | Observable behaviors |
|---|---|
| Practitioner | Classifies a model into a risk tier; tracks model performance against a defined threshold; flags a drift event and escalates it with context. |
| Advanced | Maintains a model inventory with validation status and monitoring coverage; runs pre-deployment validation against documented acceptance criteria; applies NIST AI RMF Map/Measure functions [1] and ISO/IEC 23894 risk-management guidance [5] to new deployments; detects and remediates drift within a target window. |
| Expert | Designs tiering, validation, monitoring, and incident response for each model type. Can produce an inventory with applicability decisions, validation and monitoring records, and named owners for exceptions. Separates the scope of bank supervisory guidance [48] from voluntary generative AI practices [2] and can explain both to the board risk committee or an independent reviewer. |
| World-Class | Model risk management is an embedded, automated discipline -- drift detection triggers remediation without manual escalation; the organization publishes model-risk governance practices that regulators and peers reference; the CAIO and CRO co-own a unified AI risk taxonomy that the Board uses for enterprise risk reporting. |

**Evidence signals.** The model inventory with tiering and validation status; validation reports and their sign-off trail; model-monitoring dashboards (drift, accuracy degradation, anomaly rates); incident logs for model failures; a documented remediation-and-retraining cadence; AI risk reporting into the Board's risk committee; alignment artifacts with NIST AI RMF or ISO/IEC 23894 [1][5].

**KPIs/OKRs.**
- M-15 Model risk coverage (% of in-scope models that are validated and under active monitoring) -- leading; Emerging maturity. The foundational model-risk signal.
- M-16 Drift detection and remediation rate (% of monitored models where drift is detected and remediated within the target time) -- leading; Emerging maturity. Operational discipline, not just detection.
- M-11 AI incident rate (count of AI incidents per usage period) -- lagging; Emerging maturity. The outcome signal for the model-risk program; rising incidents with stable coverage means the validation gate has gaps.

**Anti-patterns.** Treating model validation as a one-time pre-launch activity rather than a continuous monitoring function; assuming the revised interagency guidance directly covers generative or agentic systems, or interpreting that scope exclusion as a reason not to govern them; measuring only model accuracy in isolation while fairness and adversarial robustness go unmonitored.

**Practice drill.** For 45 to 60 days, review one monitored model's performance dashboard each week; assess whether the drift signal, threshold, and remediation trigger are calibrated to the actual business consequence of a bad output -- not just a statistical threshold.

**Try this next week.** Pick your highest-business-impact AI model and ask: what is the detection-to-remediation time when it drifts? If the answer is "we would find out from the business," the monitoring is not production-grade.

---

#### C-11 AI Security and Adversarial Resilience

**Definition.** Defends AI systems against prompt injection, data poisoning, and model and tool supply-chain attack -- using OWASP Top 10 for LLM Applications [11], OWASP Top 10 for Agentic AI Applications [12], and MITRE ATLAS adversarial AI tactics [13] as the primary threat frameworks -- as a CISO partnership, not a re-derived security program. The CAIO/CISO boundary is set in Section 2: the CISO owns the enterprise security posture; the CAIO ensures AI-specific threat modeling is embedded in that posture and that AI development teams understand the AI attack surface.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led) and A-03 (Build-and-Technical-Led), where the AI attack surface is central to the mandate; High for A-04 (CDAO variant); Medium for A-02 (Value-and-Transformation-Led). Agentic systems sharply raise the security weight regardless of archetype -- an autonomous agent with tool access and memory presents a qualitatively different attack surface than a batch prediction model.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies prompt injection and data-poisoning risks in a project review; escalates an AI-specific security gap to the CISO team; reads a MITRE ATLAS case study [13] and maps it to an internal system. |
| Advanced | Incorporates AI threat modeling into the AI development lifecycle gate; applies OWASP LLM and agentic top-ten risks [11][12] to deployment decisions; co-owns the AI-specific red-team exercise with the CISO; tracks open AI security findings to remediation. |
| Expert | Designs the AI security testing program -- adversarial probing, red-teaming, supply-chain review for foundation models and third-party AI APIs -- jointly with the CISO; establishes AI-specific incident-response playbooks; governs the foundation-model and tool supply chain for security assurance requirements; models the security implication of moving from batch prediction to autonomous agents [12][13]. |
| World-Class | The CAIO-CISO partnership produces an AI threat model that is current, evidence-based, and integrated into the enterprise security program; AI red-team findings drive model architecture decisions and supply-chain contract terms; the organization's AI security posture is a Board-reported control, not a footnote; the CAIO is a recognized voice on agentic-AI security at sector or industry level. |

**Evidence signals.** AI-specific threat model documents; red-team and adversarial-testing reports for LLM and agentic deployments; AI security test coverage metrics (% of AI systems with current adversarial testing); supply-chain security assurance documentation for foundation models and third-party AI APIs; AI-specific incident-response playbooks and tabletop exercise records; joint CAIO-CISO governance artefacts; Board-level AI security reporting. [Volatile - verified June 2026, reverify before use: OWASP LLM and agentic top-ten lists are updated; MITRE ATLAS technique catalogue evolves; reverify current threat landscape.]

**KPIs/OKRs.**
- M-19 AI security test coverage (% of AI systems with current red-team / adversarial testing against the AI threat model) -- leading; Emerging maturity. The pipeline health signal.
- M-20 AI security incident response time (mean time to detect and respond to AI-specific security incidents: prompt injection, data poisoning, model exfiltration) -- lagging; Proxy maturity. The operational outcome.
- M-11 AI incident rate (count of AI incidents per period, security-origin subset) -- lagging; Emerging maturity. Cross-referenced with C-08 and C-10 for the full incident picture.

**Anti-patterns.** Treating AI security as identical to application security without adapting controls to probabilistic, prompt-driven systems; leaving foundation-model and API supply-chain security entirely to the vendor's trust-and-safety team; running a red-team exercise on batch models but not on agentic deployments where the attack surface is materially larger.

**Practice drill.** Over 30 to 45 days, sit in on one CISO-led threat-modeling or red-team session per month; bring the OWASP LLM or agentic top-ten list [11][12] and ask whether the AI-specific attack vectors are on the scope.

**Try this next week.** Map your three most critical AI systems -- especially any autonomous agents -- to the OWASP agentic top-ten risk categories [12]; note which risks have a current control and which do not. Share the gap list with your CISO.

---

### Domain D. Leadership, Talent, Change and Operating Model

Domain D is the CAIO's organizational mandate: building the scarce AI talent base and organization-wide literacy that make adoption possible (C-12), leading the human side of AI transformation -- culture, workforce anxiety, and the adoption disciplines that turn deployed AI into durable change (C-13), and choosing and running the AI operating model while governing the foundation-model, platform, and third-party supply chain (C-14). These three competencies are deeply interdependent: the right operating model (C-14) shapes who gets hired and how literacy scales (C-12), and both fail without the change leadership that earns the workforce (C-13). Domain D weights steadily across all four archetypes but shifts emphasis: A-02 (Value-and-Transformation-Led) weights change leadership most; A-03 (Build-and-Technical-Led) weights engineering talent and supply-chain governance most; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most. Operating-model benchmarks live in Section 10 (cross-reference, do not duplicate here); metric definitions are in Section 8.

#### C-12 AI Talent, Literacy and Workforce Enablement

**Definition.** Wins scarce AI talent -- ML engineers, AI product managers, safety/ethics specialists, and the generalist AI-fluent workforce -- while building organization-wide AI literacy at scale, including fulfilling the EU AI Act Article 4 obligation to provide appropriate AI literacy training to those who operate or oversee AI systems [14]. Role redesign, upskilling pathways, and responsible AI practice are the mechanisms; the talent market context is set in Section 9.

**Archetype weighting.** High across all four archetypes; A-02 (Value-and-Transformation-Led) weights organization-wide literacy and adoption-enabling training most; A-03 (Build-and-Technical-Led) weights deep technical talent -- ML engineers, AI platform engineers, evaluation specialists -- most; A-04 (CDAO variant) weights data-and-AI talent as a consolidated pipeline.

| Level | Observable behaviors |
|---|---|
| Practitioner | Delivers a role-appropriate AI literacy module to a team; contributes to one AI job description with realistic, current requirements; tracks a small AI-talent pipeline. |
| Advanced | Designs and runs a tiered AI literacy program -- end-user, practitioner, and builder tracks -- with completion tracking and EU AI Act Article 4 coverage [14]; builds and maintains a talent pipeline for critical AI roles; partners with the CHRO on AI-role design and compensation benchmarking for a market where supply is tight. |
| Expert | Drives organization-wide AI literacy coverage with measurable behavior change (not just training completions); designs career pathways that retain scarce AI talent without requiring constant salary escalation; enables the workforce to use AI safely and well in redesigned roles; the Article 4 obligation is met with documented evidence [14], not a checkbox. |
| World-Class | AI literacy is a demonstrated competitive advantage -- the enterprise can adopt new AI capabilities faster than peers because the workforce is genuinely ready; critical AI talent is retained through career development, not just compensation; the CAIO's workforce-enablement model is cited by peers and analysts as a reference [34]; workforce trust in AI tools is reflected in satisfaction and adoption metrics. |

**Evidence signals.** AI literacy training completion by role track with EU AI Act Article 4 coverage documentation [14]; literacy assessment outcomes and behavior-change measures (not just completion rates); AI talent fill and retention data; role-redesign documentation and CHRO partnership artifacts; employee AI-tool satisfaction and adoption rates; talent benchmark analysis against the external market.

**KPIs/OKRs.**
- M-21 AI literacy coverage (% of in-scope workforce completing role-appropriate AI literacy training -- supports EU AI Act Article 4 [14]) -- leading; Emerging maturity. The reach signal; pair with a quality or behavior-change measure to avoid gaming.
- M-22 AI talent fill and retention rate (combined fill rate of priority AI roles and retention of critical AI talent) -- lagging; Proxy maturity. The talent-supply signal; Proxy because AI-specific roles are still evolving in definition.
- M-23 AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. Connects literacy to adoption confidence; cross-referenced with C-13.

**Anti-patterns.** Counting training completions as a proxy for AI literacy without measuring whether the behavior changed; designing AI-literacy programs as one-size-fits-all when an ML engineer and a finance manager need fundamentally different content; treating EU AI Act Article 4 [14] as a compliance checkbox rather than an opportunity to build genuine capability.

**Practice drill.** Over 30 days, attend one AI literacy session as a participant (not a presenter); assess whether the content is accurate, role-relevant, and actionable for the audience in the room -- and where it falls short.

**Try this next week.** Ask five employees in non-technical roles what they understand about how the AI tools they use make decisions. The answers will tell you whether your literacy program is changing behavior or just filling a completion report.

---

#### C-13 Change Leadership and AI Adoption

**Definition.** Leads the human side of AI -- managing workforce fear and the automation and job-redesign conversation honestly, building the cultural readiness and psychological safety that allow experimentation, and applying the operating disciplines (reinforcement, measurement, feedback loops) that turn deployed AI into durable adoption. Product-side adoption design lives in C-03; this competency owns the organizational change capacity.

**Archetype weighting.** Very High for A-02 (Value-and-Transformation-Led), where adoption is where the mandate is won or lost; High for A-01 (Governance-and-Risk-Led) and A-04 (CDAO variant), where trust and legitimacy enable governance to function; Medium for A-03 (Build-and-Technical-Led), where the focus is on engineering culture and less on enterprise-wide adoption.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies the adoption blockers for a specific AI deployment (fear, skill gap, incentive mismatch, unclear workflow); runs a structured listening session with the affected team; communicates AI capabilities and limitations honestly. |
| Advanced | Designs a change program for an AI deployment that addresses the workforce-fear and automation-conversation explicitly, not euphemistically; measures adoption beyond launch-day usage (active, recurring use); builds feedback loops so AI tools improve from user input rather than user workarounds. |
| Expert | Creates the organizational conditions for AI experimentation and productive failure -- psychological safety, clear escalation, no blame for flagging a bad AI output; manages the automation conversation at scale with candor about role redesign; the change capacity the CAIO builds allows the enterprise to adopt successive AI waves without repeated crisis. |
| World-Class | AI adoption is culturally embedded -- the workforce actively surface improvement opportunities rather than waiting for the CAIO to push; workforce trust in AI tools is a Board-reported strategic asset, not an HR metric [32][33]; the CAIO's approach to the automation and displacement conversation is cited as a model of transparent, human-centered leadership. |

**Evidence signals.** AI adoption and active-usage metrics beyond launch; user-satisfaction and trust survey results; documented workforce listening and feedback sessions; change-program design documents including the automation-conversation playbook; psychological-safety assessments for AI-adjacent teams; usage patterns showing sustained, deepening engagement rather than declining post-launch; CEO and Board confidence in the AI adoption trajectory.

**KPIs/OKRs.**
- M-05 AI adoption / active-usage rate (% of target users actively using a deployed AI capability over a defined period) -- leading; Emerging maturity. The primary adoption signal; track cohort curves, not point-in-time snapshots.
- M-23 AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. The trust signal; cross-referenced with C-12.
- M-21 AI literacy coverage (% of in-scope workforce completing role-appropriate literacy training [14]) -- leading; Emerging maturity. Cross-referenced with C-12; literacy is the prerequisite for adoption.

**Anti-patterns.** Measuring adoption by launch-day activation while active usage declines within 30 days; running the automation conversation as a communications exercise rather than a genuine dialogue (announcing job safety without redesigning roles); treating psychological safety as a soft topic and failing to build the structural conditions -- clear escalation, no blame for surfacing errors -- that make it real.

**Practice drill.** For 30 days, hold one structured listening session per week with a team actively using an AI tool; ask specifically: what worries you about this tool, what would make it more trustworthy, and what would happen to your work if it disappeared tomorrow?

**Try this next week.** Find the AI deployment in your portfolio with the highest day-one activation rate and check its active-usage rate 60 days later. If the gap is large, your adoption program starts after launch, not before it.

---

#### C-14 AI Operating Model, Vendor and Supply-Chain Management

**Definition.** Chooses and runs the AI operating model -- centralized AI CoE, federated, hub-and-spoke, or hybrid -- with clear RACI and a funding model that can survive budget pressure, while governing the foundation-model, platform and third-party AI supply chain: open vs. closed model tradeoffs, lock-in exposure, contractual AI-specific terms (data processing, IP, acceptable use, model access). The design-pattern trade-offs and benchmarks live in Section 10 and are cross-referenced, not duplicated, here.

**Archetype weighting.** High across all four archetypes; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most -- the data governance and AI delivery functions share the same structure and funding; A-03 (Build-and-Technical-Led) weights the model and platform supply chain most, given the build-vs-buy frontier is a primary leadership decision; A-01 and A-02 both weight operating-model design as the structural enabler of governance and adoption respectively.

| Level | Observable behaviors |
|---|---|
| Practitioner | Documents the current AI operating model (who decides, who builds, who funds) for a function; identifies a vendor lock-in risk in an existing AI contract; escalates a supply-chain dependency concern. |
| Advanced | Evaluates centralized vs. federated vs. hub-and-spoke design against the enterprise's maturity, risk tolerance and speed requirements [29]; designs the RACI for the AI function with clear boundaries to engineering, data, product and the CISO; reviews AI vendor contracts for data-processing, IP and model-access terms; benchmarks the operating model against documented peer practice [46]. |
| Expert | Runs the chosen AI operating model with a transparent funding model the CFO and business-unit leaders trust; manages the foundation-model supply chain -- evaluating open vs. closed tradeoffs with a documented rationale, managing API concentration risk, and holding vendors to contractual AI-specific obligations; operates the model across a change of architecture (e.g. moving from managed API to self-hosted foundation model) without service disruption. |
| World-Class | The AI operating model is a strategic advantage -- enabling the enterprise to adopt new capabilities faster than peers, absorbing AI market volatility (model deprecations, pricing changes, new open models) without crisis; the CAIO's vendor governance program is a benchmark for supply-chain risk management [29]; the Board receives an annual AI operating-model review that covers structural design, funding, and supply-chain concentration, not just project status. |

**Evidence signals.** The AI operating model design document with RACI and funding model; governance-committee records showing decision-rights clarity; AI vendor contract terms (data processing, IP, acceptable use, model access) and review records; foundation-model and API dependency mapping (concentration risk); a supply-chain assurance record covering open and closed model options; annual Board or audit-committee operating-model review; benchmarking against peer operating-model practice [46][29][47].

**KPIs/OKRs.**
- M-09 Inference unit cost / cost-per-task (fully loaded cost of AI per unit of business work, including foundation-model API costs) -- leading; Emerging maturity. The FinOps for AI signal; tracks operating-model cost efficiency and surfaces vendor-pricing exposure.
- M-04 AI portfolio return / payback (risk-adjusted return or payback period of the active AI investment book) -- lagging; Proxy maturity. Shows whether the operating model is delivering portfolio-level returns, not just individual-use-case wins.
- M-13 AI inventory coverage (% of AI systems registered in the enterprise registry) -- leading; Emerging maturity. Cross-referenced with C-09; the operating model cannot govern what it cannot see.
- M-01 AI use-case-to-production conversion rate (% of initiated use cases reaching sustained production) -- leading; Emerging maturity. The throughput signal; a low rate often points to an operating-model bottleneck, not just a technical one.

**Anti-patterns.** Choosing a federated operating model because it requires less central authority, then discovering that neither governance nor capability scales; treating the foundation-model and API supply chain as a technology procurement decision rather than a strategic dependency requiring Board-level visibility; building an operating model for the AI environment of 2024 without designing in the flexibility to absorb the model-market volatility of 2025 and beyond.

**Practice drill.** Over 45 to 60 days, map every foundation-model and third-party AI API the enterprise uses, its business criticality, and the contractual protections (notice period on deprecation, data-processing terms, pricing-change clauses); identify the three highest concentration risks and bring them to the next governance review.

**Try this next week.** Ask your CFO and two business-unit leaders this question: if you had to explain our AI operating model to the Board today -- who decides, who builds, who funds, and who governs risk -- could you? If the answers differ materially, you have a clarity gap.

---


## 5) Crosswalk Tables

These tables map the 14 competencies (C-01 to C-14) to four external reference families. Because the Chief AI Officer is an emergent role, the families are weighted unusually: Table A (AI standards and regulation) is the anchor and carries the evidentiary weight, while Tables B, C and D (executive-search and analyst writing) are deliberately thinner and read as supporting context. They let a CAIO, a CHRO, a General Counsel and a board connect this framework to the standards their organization must already meet and to the leadership instruments it may license.

Integrity protocol (Protocol 0.4, adapted for an emergent role): we map ONLY to publicly documented structure (NIST AI RMF functions, ISO/IEC 42001 clauses and Annex A controls, EU AI Act roles and tiers, OWASP and MITRE ATLAS categories, named Korn Ferry factors, published search-firm and Gartner constructs) and reproduce no proprietary competency definitions, full control lists, scoring rubrics, survey datasets, or verbatim model text. Each mapped cell carries a one-line note, a Confidence rating (High, Med, Low), and a provenance tag: `[Public-documented]` where the cited source publicly describes that structure, or `[Inferred]` for a reasoned alignment (including adjacent-role proxies, whose proxy nature is stated in the note) beyond explicit public text. Confidence and tag are independent. For this role we default to Medium or Low confidence and reserve High for mappings to explicit published structure; where a family's relevant structure is not publicly verifiable, the cell reads "no public basis" rather than an invented label.

### Table A: Competency to AI standards and regulation (the anchor; most rigorous)

This is the anchor crosswalk and is built first and most rigorously: every target is an openly published structure. Cells name the relevant construct: NIST AI RMF functions (Govern, Map, Measure, Manage) [1]; ISO/IEC 42001 AI-management-system clauses and Annex A controls [4]; EU AI Act obligations, provider/deployer roles and risk tiers [14]; the OECD AI Principles [8]; and, for the security competency (C-11), OWASP Top 10 for LLM and agentic applications [11][12] and MITRE ATLAS [13]. We name the function, clause family, role or category, not every control object, to stay within fair use. Regulatory dates move on a timescale of months, so the EU AI Act mapping is structural (roles and tiers) rather than date-specific; confirm the current application calendar against Section 11 before relying on a date.

| Competency | AI standard / regulation construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 AI Vision, Strategy and Business Alignment | NIST AI RMF Govern and Map functions [1]; ISO/IEC 42001 leadership and AI-policy clauses [4]; OECD AI Principle of investing in an AI ecosystem [8] | Enterprise AI strategy and posture sit in Govern/Map and the AIMS leadership clauses. | High | [Public-documented] |
| C-02 AI Value Realization and Portfolio Management | NIST AI RMF Measure and Manage functions [1]; ISO/IEC 42001 performance-evaluation and improvement clauses [4] | Value realization and portfolio prioritization map to Measure/Manage and AIMS performance evaluation. | Med | [Public-documented] |
| C-03 AI Product Management and Experimentation | NIST AI RMF Map and Measure functions [1]; ISO/IEC 42001 Annex A controls for AI system impact and data [4] | Problem framing and eval-driven development map to Map (context) and Measure (evaluation). | Med | [Public-documented] |
| C-04 Stakeholder Influence, Board and Executive Communication | NIST AI RMF Govern (accountability, roles, transparency) [1]; OECD AI Principle of transparency and explainability [8] | Board and executive communication maps to Govern's accountability/transparency outcomes; per-competency link is reasoned. | Med | [Inferred] function named, per-competency link inferred |
| C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture | NIST AI RMF Map and Measure functions [1]; ISO/IEC 42001 Annex A controls for AI system lifecycle and resources [4] | Technical fluency, architecture and evals map to Map (system context) and Measure (evaluation). | Med | [Public-documented] |
| C-06 AI Engineering, MLOps/LLMOps and Operations | NIST AI RMF Manage and Measure functions [1]; ISO/IEC 42001 Annex A operation, monitoring and lifecycle controls [4] | MLOps/LLMOps, observability and cost discipline map to Manage and the AIMS operation controls. | High | [Public-documented] |
| C-07 Data Foundations and Readiness for AI | NIST AI RMF Map function (data and provenance) [1]; ISO/IEC 42001 Annex A data-management and data-quality controls [4] | Data foundations and readiness map to Map's data/provenance categories and the AIMS data controls; a CDO/CDAO partnership. | Med | [Public-documented] |
| C-08 Responsible AI, Ethics and Trust | OECD AI Principles (human-centred values, fairness, transparency, accountability) [8]; NIST AI RMF Govern function (TEVV culture, human oversight) [1] | Responsible AI, ethics and human oversight map directly to the OECD values-based principles and Govern. | High | [Public-documented] |
| C-09 AI Governance, Policy and Regulatory Fluency | NIST AI RMF Govern function [1]; ISO/IEC 42001 AI management system (full clause set) [4]; EU AI Act provider/deployer obligations and risk tiers [14] | Enterprise AI governance, policy and regulatory fluency map to Govern, the AIMS clauses, and the AI Act's role and tier obligations. | High | [Public-documented] |
| C-10 AI Risk and Model Risk Management | NIST AI RMF Measure and Manage functions [1]; ISO/IEC 42001 Annex A controls for impact assessment, verification and validation [4]; EU AI Act high-risk risk-management duties [14] | AI and model risk management (tiering, validation, drift, monitoring) map to Measure/Manage and the AI Act's high-risk risk-management system. | High | [Public-documented] |
| C-11 AI Security and Adversarial Resilience | OWASP Top 10 for LLM Applications and for Agentic AI [11][12]; MITRE ATLAS adversarial-AI tactics and techniques [13]; NIST AI RMF Manage function (security and resilience) [1] | AI security and adversarial resilience map to the OWASP LLM/agentic risk lists and ATLAS; a CISO partnership. | High | [Public-documented] |
| C-12 AI Talent, Literacy and Workforce Enablement | EU AI Act Article 4 AI-literacy obligation [14]; NIST AI RMF Govern function (workforce, roles, training) [1] | AI talent, literacy and workforce enablement map to the AI Act Article 4 literacy duty and Govern's workforce categories. | High | [Public-documented] |
| C-13 Change Leadership and AI Adoption | NIST AI RMF Govern function (culture, accountability) [1]; OECD AI Principle of human-centred values and well-being [8] | Change leadership and adoption map to Govern's organizational-culture outcomes and the OECD human-centred principle; per-competency link is reasoned. | Med | [Inferred] function named, per-competency link inferred |
| C-14 AI Operating Model, Vendor and Supply-Chain Management | ISO/IEC 42001 Annex A controls for third-party and supplier AI resources [4]; NIST AI RMF Manage function (third-party risk) [1]; EU AI Act value-chain and provider/deployer duties [14] | AI operating model, vendor and supply-chain management map to the AIMS supplier controls, Manage's third-party risk, and the AI Act value-chain duties. | Med | [Public-documented] |

*Load-bearing citations:* [1], [4], [14], [8], [11].

### Table B: Competency to Korn Ferry Leadership Architect (public structure)

Korn Ferry publicly describes the Leadership Architect as 38 competencies in 12 clusters and 4 factors (Thought, Results, People, Self), plus career stallers and stoppers [43]. We map at the public factor level only: the four factor names are public, but the cluster labels and the proprietary competency definitions are gated and not reproduced. The instrument is general leadership architecture, not a CAIO model, so the AI specificity of each competency is our reading, not stated in a public document; mapped cells are therefore [Inferred] for AI fit even though the factor structure itself is public. Where the public structure does not support a competency-specific mapping, the cell reads "no public basis".

| Competency | Korn Ferry factor (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 AI Vision, Strategy and Business Alignment | Thought factor | AI strategy and conceptual judgment sit in the Thought factor. | Med | [Inferred] vendor names factors only; AI fit inferred |
| C-02 AI Value Realization and Portfolio Management | Results factor | Value realization and portfolio outcomes align to Results. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| C-03 AI Product Management and Experimentation | Thought, Results | Product framing plus conversion of pilots to outcomes spans both factors. | Low | [Inferred] split across two factors, AI fit inferred |
| C-04 Stakeholder Influence, Board and Executive Communication | People factor | Executive influence and trust-building map to the People factor. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture | Thought factor | Technical and architectural judgment sits in the Thought factor. | Low | [Inferred] general factor; AI/agentic specificity not in public structure |
| C-06 AI Engineering, MLOps/LLMOps and Operations | Results factor | Resilient, cost-efficient AI operations align to Results. | Low | [Inferred] factor fit, no public CAIO crosswalk |
| C-07 Data Foundations and Readiness for AI | no public basis | Data-foundation readiness is not addressed by the public factor structure at a CAIO-specific level. | n/a | no public basis |
| C-08 Responsible AI, Ethics and Trust | Self, People | Responsible-AI ethics and trust-building span the Self (values, integrity) and People factors. | Low | [Inferred] split across two factors, AI ethics not in public structure |
| C-09 AI Governance, Policy and Regulatory Fluency | Results, Self | Governance accountability and personal integrity span Results and Self. | Low | [Inferred] split across two factors, AI fit inferred |
| C-10 AI Risk and Model Risk Management | no public basis | AI/model risk management has no CAIO-specific anchor in the public factor structure. | n/a | no public basis |
| C-11 AI Security and Adversarial Resilience | no public basis | AI security and adversarial resilience are not addressed by the public factor structure. | n/a | no public basis |
| C-12 AI Talent, Literacy and Workforce Enablement | People factor | Winning talent and building literacy map to the People factor. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| C-13 Change Leadership and AI Adoption | People, Self | Leading the human side of change spans People (others) and Self (composure under change). | Med | [Inferred] split across two factors |
| C-14 AI Operating Model, Vendor and Supply-Chain Management | Results, People | Standing up and running the operating model spans Results and People. | Low | [Inferred] split across two factors, AI fit inferred |

*Load-bearing citations:* [43].

### Table C: Competency to Spencer Stuart / Russell Reynolds / Heidrick public CAIO and adjacent-role writing

These houses publish narrative thought leadership, not codified competency models: Spencer Stuart's "The Rise of the Chief Artificial Intelligence Officer" on reporting lines, required attributes and early adoption [44]; the Russell Reynolds systems view on leading through AI transformation and AI-leadership pathways [45]; and the Heidrick & Struggles report on how organizations structure, govern and reward AI leadership [46]. We map to explicit public text where it reaches a competency (`[Public-documented]`) and otherwise to a reasoned reading, including adjacent-role (CDAO / CDO / CTO) proxies whose proxy nature is stated in the note (`[Inferred]`). These are emergent-role proxies, not a rubric; where no public writing reaches a competency the cell reads "no public basis".

| Competency | Search-firm public construct | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 AI Vision, Strategy and Business Alignment | CAIO mandate and AI strategy ownership | Central to the public CAIO framing on mandate, reporting lines and required attributes. | Med | [Public-documented] [44] |
| C-02 AI Value Realization and Portfolio Management | Value-and-transformation leadership | AI value creation and transformation feature in the systems-view writing. | Low | [Inferred] recurs in role commentary, not a discrete codified theme |
| C-03 AI Product Management and Experimentation | no public basis | AI product management and experimentation are not a distinct public search-firm CAIO theme. | n/a | no public basis |
| C-04 Stakeholder Influence, Board and Executive Communication | CAIO reporting lines and executive credibility | Reporting line, executive presence and board credibility are explicit in the public CAIO writing. | Med | [Public-documented] [44] |
| C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture | Technical-credibility attribute of the AI leader | Required technical credibility is part of the public attribute framing; AI/agentic depth is read in. | Low | [Inferred] attribute named, technical depth inferred |
| C-06 AI Engineering, MLOps/LLMOps and Operations | no public basis | AI engineering and MLOps operations are below the board-level public commentary. | n/a | no public basis |
| C-07 Data Foundations and Readiness for AI | Chief Data and AI Officer / CDAO consolidation (adjacent-role proxy) | Data readiness is read through public CDAO/Chief Data and AI Officer structuring; an adjacent-role proxy, not CAIO-specific text. | Low | [Inferred] adjacent-role (CDAO) proxy, rationale stated |
| C-08 Responsible AI, Ethics and Trust | Responsible-AI and trust expectation of the AI leader | Trust and responsible-AI stewardship recur in the public AI-leadership writing. | Low | [Inferred] implied in role writing, not a discrete theme |
| C-09 AI Governance, Policy and Regulatory Fluency | AI governance and operating-model structuring | How organizations structure and govern AI leadership is explicit in the public reporting. | Med | [Public-documented] [46] |
| C-10 AI Risk and Model Risk Management | no public basis | AI/model risk management is not a discrete public search-firm theme. | n/a | no public basis |
| C-11 AI Security and Adversarial Resilience | no public basis | AI security and adversarial resilience are not addressed in the public search-firm writing. | n/a | no public basis |
| C-12 AI Talent, Literacy and Workforce Enablement | Scarce AI talent and AI-leadership pathways | Winning scarce AI talent and AI-leadership career pathways are explicit in the public writing. | Med | [Public-documented] [45] |
| C-13 Change Leadership and AI Adoption | Leading through AI transformation | The human side of AI transformation is central to the public systems-view writing. | Med | [Public-documented] [45] |
| C-14 AI Operating Model, Vendor and Supply-Chain Management | AI operating model, structure and reward | How AI leadership is structured, governed and rewarded (operating models) is explicit in the public reporting. | Med | [Public-documented] [46] |

*Load-bearing citations:* [44], [46], [45].

### Table D: Competency to Gartner public AI constructs

Two Gartner constructs are public in framing: AI TRiSM (Trust, Risk and Security Management), publicly described as four capability layers (explainability/ModelOps, AI application security, privacy, and governance) [35]; and Gartner's public research and press on AI leadership and the CDAO's ownership of AI strategy and the operating model [47]. We map to the named public layers and constructs only and reproduce no Gartner figures, forecasts (e.g. the AI TRiSM adoption forecast, which would need a separate [UNVERIFIED] tag) or gated research. The CDAO-strategy construct is an adjacent-role proxy for several CAIO competencies; its proxy nature is stated in the note.

| Competency | Gartner construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| C-01 AI Vision, Strategy and Business Alignment | CDAO ownership of AI strategy and operating model (adjacent-role proxy) | AI strategy ownership maps to the public CDAO-strategy finding, used as a CAIO proxy. | Med | [Inferred] adjacent-role (CDAO) proxy, public construct |
| C-02 AI Value Realization and Portfolio Management | CDAO ownership of the AI operating model (adjacent-role proxy) | Value and portfolio ownership maps to the public operating-model finding; an adjacent-role proxy. | Low | [Inferred] adjacent-role (CDAO) proxy, link inferred |
| C-03 AI Product Management and Experimentation | no public basis | No named public Gartner AI construct maps cleanly to product management and experimentation. | n/a | no public basis |
| C-04 Stakeholder Influence, Board and Executive Communication | no public basis | Board and executive communication is not a discrete named public Gartner AI construct. | n/a | no public basis |
| C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture | AI TRiSM: explainability / ModelOps layer | Technical fluency and model evaluation align to the public ModelOps/explainability layer. | Med | [Inferred] layer named, per-competency link inferred |
| C-06 AI Engineering, MLOps/LLMOps and Operations | AI TRiSM: ModelOps layer | MLOps/LLMOps operations align to the public ModelOps capability layer. | Med | [Public-documented] [35] |
| C-07 Data Foundations and Readiness for AI | no public basis | Data foundations are not a distinct named layer of the public AI TRiSM construct. | n/a | no public basis |
| C-08 Responsible AI, Ethics and Trust | AI TRiSM: explainability layer | Responsible-AI explainability maps to the public explainability capability layer. | Med | [Public-documented] [35] |
| C-09 AI Governance, Policy and Regulatory Fluency | AI TRiSM: governance layer | Enterprise AI governance aligns to the governance dimension of the public TRiSM framing. | Med | [Public-documented] [35] |
| C-10 AI Risk and Model Risk Management | AI TRiSM: ModelOps / risk layer | AI and model risk management align to the public ModelOps and risk layers of TRiSM. | Med | [Public-documented] [35] |
| C-11 AI Security and Adversarial Resilience | AI TRiSM: AI application security layer | AI security maps to the public AI-application-security capability layer. | High | [Public-documented] [35] |
| C-12 AI Talent, Literacy and Workforce Enablement | no public basis | AI talent and literacy are not a named layer of the public AI TRiSM construct. | n/a | no public basis |
| C-13 Change Leadership and AI Adoption | no public basis | Change leadership and adoption are not a discrete named public Gartner AI construct. | n/a | no public basis |
| C-14 AI Operating Model, Vendor and Supply-Chain Management | CDAO ownership of the AI operating model (adjacent-role proxy) | The AI operating model maps to the public CDAO operating-model finding; an adjacent-role proxy. | Med | [Inferred] adjacent-role (CDAO) proxy, public construct |

*Load-bearing citations:* [35], [47].

Why the tables are weighted this way: the CAIO is a young, contested role, and none of the executive-search houses or analysts yet publishes a mature, CAIO-specific competency instrument the way Korn Ferry has long published a general Leadership Architect, so Tables B, C and D are necessarily thinner, lean on narrative evidence and adjacent-role proxies, and carry more `[Inferred]` and "no public basis" cells than a CIO or CISO crosswalk would. Table A is the load-bearing crosswalk: NIST AI RMF, ISO/IEC 42001, the EU AI Act, the OECD AI Principles, and (for the security competency) OWASP and MITRE ATLAS are all openly published, so its cells are anchors a CAIO can defend in public and an auditor can check. Treat a "no public basis" cell as an honest gap proper to an emerging role, not a deficiency in the model.
