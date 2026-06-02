## Section 1. Cover and Snapshot

# The World-Class CAIO Competency Framework

**Version:** v1.0
**Date:** 2026-06-01

A structured self-assessment and development instrument for a sitting, interim, or fractional Chief AI Officer, built on 14 competencies (C-01 to C-14) in four domains, a 24-metric registry (M-01 to M-24), and a four-archetype model (A-01 to A-04). The CAIO role is young, contested, and moving on a timescale of months, so "world-class" here is grounded in observable outcomes and adjacent-role evidence rather than a deep bench of long track records, and volatile facts carry a reverification flag. There is no single settled meaning of "CAIO": every claim is anchored to an archetype and scope (Section 2), and "AI governance (enterprise)" is kept distinct from "model governance / MLOps" throughout.

### What "world-class" means for a CAIO (observable outcomes, not adjectives)

- **Value realized and scaled, not piloted.** A material share of AI use cases reach sustained production and beat their approved business cases, rather than stalling in pilot purgatory (C-02; M-01, M-02). Most enterprises do not clear this bar today: roughly 25% have moved 40% or more of their AI pilots into production (Deloitte, January 2026, n=3,235) [deloitte-state-of-genai], and about 19% of IT leaders report AI initiatives that met or exceeded business goals (Foundry, 2026) [foundry-state-of-cio].
- **Adoption that compounds.** Targeted users actually use deployed AI in real workflows, and usage and trust rise over time rather than spiking at launch and decaying (C-03, C-13; M-05, M-06).
- **Governance and assurance maturity that is evidenced, not asserted.** A current AI inventory, risk tiering, impact assessments, and demonstrable control conformance to NIST AI RMF and ISO/IEC 42001 exist and can be shown to an auditor or regulator (C-08, C-09; M-13, M-14, M-17) [nist-ai-rmf] [iso-42001].
- **Harm avoided and resilience demonstrated.** AI incidents (harmful or non-compliant outputs, safety events, adversarial compromise) are rare, detected fast, and remediated, with model and agentic systems treated as evaluated, monitored systems (C-08, C-10, C-11; M-11, M-19).
- **Regulatory readiness held current.** In-scope systems meet their mapped obligations (EU AI Act provider/deployer duties, US state and sectoral regimes) as those obligations move (C-09; M-18) [eu-ai-act].
- **Board, CEO, and regulator trust earned and renewed.** The Board and CEO express confidence in both AI value delivery and AI governance, and the mandate is granted and renewed in the executive room (C-04; M-24) [nacd-ai-oversight].
- **An operating model and talent base that scale the function.** A deliberate operating model (centralized / CoE / federated / hub-and-spoke) with clear decision rights, scarce talent retained, and organization-wide AI literacy in place (C-12, C-14; M-21, M-22) [mit-cisr-operating-models].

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
9. **Security partnership that holds.** Great CAIOs co-own AI security with the CISO against prompt injection, poisoning, and tool/supply-chain attack (M-19, M-20) [owasp-llm-top10]; median programs under-invest until an agentic incident.
10. **Literacy as a lever and an obligation.** Great CAIOs build role-appropriate AI literacy across the workforce (M-21), satisfying the EU AI Act Article 4 duty as well as adoption; median programs train a central team only [eu-ai-act].
11. **A clear mandate, not a duplicate seat.** Great CAIOs hold distinct enterprise decision rights; median appointments duplicate the CDO or CTO without authority (a hollow mandate). "AI high performers" attributing 5% or more of EBIT to AI are only about 6% of firms (McKinsey, November 2025, n=1,993) [mckinsey-state-of-ai], a useful proxy for how thin the top decile still is.

---

## Section 2. Role Definition, Archetypes, Scope and Boundary Map

This section is locked first and deliberately, because the role is contested: parallel work on a CAIO framework diverges into describing a CDO, a CTO, or a "head of AI" unless the definition, archetypes, and boundaries are fixed up front. Everything downstream references this section and does not re-argue it.

### 2.1 What a CAIO is

A CAIO is the senior-most executive accountable for an organization's enterprise-wide AI value, governance, and capability: the leader who turns AI ambition into realized, governed, and adopted outcomes across the business, owned with the business rather than for it. Concretely, the CAIO sets the enterprise AI strategy and build/buy/partner posture (C-01), runs the AI value portfolio out of pilot purgatory (C-02), holds credible command of generative and agentic systems and their architecture (C-05), stewards responsible AI and enterprise AI governance and regulatory readiness (C-08, C-09), owns AI and model risk (C-10), and builds the operating model, talent, literacy, and change capacity that make adoption stick (C-12, C-13, C-14), carrying that story to the Board and CEO (C-04). The mandate is enterprise-wide and carries explicit decision rights; without them the title is hollow.

The role is real and spreading, but the prevalence numbers are widely misquoted and must be cited with their sample and date. IBM's May 2026 CEO study (n=2,000) reports 76% of organizations with a CAIO, up from 26% in IBM's 2025 CAIO-specific study (n=600+ CAIOs, July 2025) [ibm-ibv-caio]; the gap reflects different samples and definitions (CEOs reporting "someone accountable for AI" versus a discretely titled CAIO), not a single trend line, and neither figure should be used bare [Volatile - verified June 2026, reverify before use]. Separately, about 70% of Chief Data and Analytics Officers already own AI strategy and the operating model, and while most organizations have a head of AI, a majority still lack an explicit CAIO title (Gartner, May 2025) [gartner-cdao-ai-strategy] [Volatile - verified June 2026, reverify before use], which is why the boundary and consolidation questions below are live rather than settled.

### 2.2 What this role is NOT

- **Not the CDO/CDAO.** Data quality, lineage, access, and the governed data foundation are a partnership dependency the CAIO relies on, not the spine of the role (C-07). Where the two seats are merged, that is the explicit A-04 archetype, not the default.
- **Not the CISO.** AI security and adversarial resilience are co-owned with the CISO and reference OWASP and MITRE ATLAS rather than re-deriving a security program (C-11) [owasp-llm-top10] [mitre-atlas].
- **Not the CTO or CIO.** Product engineering, the core technology stack, and IT infrastructure, operations, and service are adjacent remits; the CAIO leads AI across them, not them.
- **Not the General Counsel, CRO, or Chief Privacy Officer.** The CAIO must be fluent in AI law and risk and partner closely on it, but legal accountability, enterprise risk, and privacy ownership sit with those seats (C-09).
- **Not a "head of AI" without enterprise decision rights.** A coordinating evangelist with no authority over funding, policy, or go/no-go is a different, lesser thing; the distinction is the difference between a mandate and a title.

### 2.3 The four archetypes (A-01 to A-04)

The CAIO mandate varies more than almost any other C-role, so this framework reads every competency through four archetypes spanning a governance-to-build spectrum, plus the consolidated data-and-AI variant. The archetypes are this framework's own construct, grounded in adjacent-role evidence and public CAIO thought leadership and handled per the Crosswalk Integrity Protocol; they are not a proprietary instrument. Most sitting CAIOs are a blend; the labels name where a mandate's center of gravity sits.

| Archetype | Center of gravity | Chosen when | Weighting tilt |
|---|---|---|---|
| **A-01 Governance-and-Risk-Led** | Assurance, policy, compliance, trust: enterprise AI governance, AI inventory and risk tiering, regulatory readiness, responsible-AI assurance | Regulated sector, or the Board's first question is risk | Domain C [spencer-stuart-caio] |
| **A-02 Value-and-Transformation-Led** | Adoption, revenue, productivity, new products: use-case portfolio, scaling beyond pilots, workforce adoption, the value narrative | The CEO's first question is growth or efficiency | Domains A and D [mckinsey-state-of-ai] |
| **A-03 Build-and-Technical-Led** | Platform, models, engineering: the AI/ML and agentic platform, MLOps/LLMOps, model and tool supply chain, the build-vs-buy frontier | Technology-intensive firm or product company | Domain B [russell-reynolds-ai-leadership] |
| **A-04 Consolidated Chief Data and AI Officer** | Data and AI consolidated in one seat, sharing an operating model and budget across the data foundation and the AI program | Data leadership already existed when AI scaled | Domains B and C, plus the data-to-AI strategy line [gartner-cdao-ai-strategy] |

**Enterprise versus public-sector / federal.** The archetypes above describe the general-enterprise CAIO. The US federal CAIO is a distinct, mandated role: OMB Memorandum M-25-21 (3 April 2025) requires every covered agency to designate a Chief AI Officer within 60 days, stand up an AI Governance Board within 90 days, publish a public AI use-case inventory, and apply minimum practices to high-impact AI, and it establishes the interagency CAIO Council [omb-m-25-21] [Volatile - verified June 2026, reverify before use]. The federal CAIO therefore sits closest to A-01 (governance-and-risk-led) by statute, with transparency and acquisition duties (M-25-22) that an enterprise CAIO meets only by policy choice [omb-m-25-22]. Public-sector readers should treat the federal mandate as the floor and read the enterprise competencies through it.

### 2.4 Boundary and peer map

Reporting lines are unsettled and trending toward the CEO or board level as the mandate matures (Spencer Stuart, February 2024) [spencer-stuart-caio], with many CAIOs still reporting to a CIO, CTO, or COO today; Heidrick & Struggles' 2026 reporting (February 2026) documents the spread of structures, compensation, and governance arrangements that this transition produces [heidrick-ai-officers] [Volatile - verified June 2026, reverify before use]. The RACI sketch below is a default for the blended enterprise CAIO this framework addresses; localize it to your own decision rights.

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

- **CAIO versus CDAO consolidation.** One camp holds that AI is inseparable from the data it runs on, so the seats should consolidate into a Chief Data and AI Officer (the A-04 archetype); Gartner's finding that about 70% of CDAOs already own AI strategy supports this as the common path today (Gartner, May 2025) [gartner-cdao-ai-strategy]. The other camp holds that AI value, governance, and change are distinct enough, and demanding enough, to warrant a dedicated seat, especially where the data organization is mature and absorbing AI would dilute it. The practical implication: the right answer is contingent on data-org maturity and Board appetite, and this framework treats consolidation as the explicit A-04 modifier rather than the default.
- **Permanent versus transitional role.** One camp holds the CAIO is a transitional fixture that dissolves as AI is embedded into every executive's remit, much as a "Chief Electricity Officer" would have been. The other holds that AI's pace, risk surface, and cross-cutting governance demands make a dedicated, enduring seat necessary, the way the CISO became permanent. The practical implication: whether or not the title endures, the competencies in this framework are durable and transfer to whoever owns AI; a reader should build the capabilities regardless of the title's long-run fate.

### 2.6 Scope this framework primarily addresses

This framework is calibrated to a **blended A-01 / A-02 enterprise CAIO** (governance-and-risk-led and value-and-transformation-led) in a global, general-enterprise, industry-agnostic setting, with **A-03 (build-led) and A-04 (consolidated CDAO) treated as weighting modifiers** and the enterprise-versus-public-sector split noted where it changes a competency. Every Section 4 competency carries a one-line archetype-weighting note using the A-01 to A-04 IDs. The two debates above are settled here only as scope decisions, not as positions, and are not re-argued downstream.

---

## Section 3. Executive Summary

This framework equips a sitting, interim, or fractional CAIO to self-assess across 14 competencies in four domains, score against a 24-metric registry whose maturity is treated honestly, and build a development plan. The role is young and its consensus is forming, not settled; the findings below orient the reader, and full treatment lives in the named sections.

### Key findings

- **The role is contested, so the definition is the deliverable.** Because parallel readers drift into describing a CDO or CTO, Section 2 locks the definition, the four archetypes (A-01 to A-04), and the boundary map first; the rest of the framework references it and does not re-litigate it.
- **"World-class" is grounded in proxies, not track records.** With a thin, recent CAIO population, top-decile is triangulated from observable outcomes (value scaled beyond pilots, adoption, assurance maturity, harm avoided, board and regulator trust) and adjacent-role evidence, not from a deep bench. "AI high performers" are only about 6% of firms (McKinsey, November 2025, n=1,993) [mckinsey-state-of-ai], and only about 25% of organizations have moved 40% or more of pilots into production (Deloitte, January 2026, n=3,235) [deloitte-state-of-genai], so the bar separates a small minority.
- **Value escapes pilot purgatory only when scaling is engineered.** The recurring differentiator is conversion to sustained production and benefits realized against approved cases (C-02; M-01, M-02), not pilots launched; a lack of in-house expertise is the most-cited scaling barrier (about 40%; Foundry, 2026) [foundry-state-of-cio].
- **Trust must be engineered and evidenced, not asserted.** Responsible AI, enterprise AI governance, model risk, and AI security (C-08 to C-11) convert into a live AI inventory, impact assessments, monitoring, and red-teaming that withstand audit; governance theater and ethics-washing are named failure modes. Adoption of formal AI governance is now mainstream (about 77% of organizations, roughly 90% among AI users; IAPP, April 2025, n=670+) [iapp-ai-governance-report].
- **Generative and agentic systems are evaluated, monitored systems.** Treating probabilistic, tool-using AI as deterministic software, with no evals, monitoring, or adversarial testing, is a core failure mode; agentic systems sharply raise both the operational and the security weight (C-05, C-06, C-10, C-11) [owasp-agentic-top10].
- **Regulation is moving and must be held current.** EU AI Act obligations phase in (prohibited practices and AI literacy from February 2025, GPAI from August 2025, Annex III high-risk from 2 August 2026 under the base Regulation), while the Digital Omnibus proposal would defer the high-risk date but is not yet adopted or published in the Official Journal as of 1 June 2026, so the 2 August 2026 date remains legally binding until then (C-09) [eu-ai-act] [eu-ai-act-digital-omnibus] [Volatile - verified June 2026, reverify before use].
- **Data and security are partnerships, not the spine.** The CAIO depends on a governed data foundation (a CDO/CDAO partnership, C-07) and co-owns AI security (a CISO partnership, C-11); a CAIO who tries to own these outright either duplicates a peer seat or under-resources the AI value mandate.
- **The mandate is won and renewed in the executive room.** Board and CEO confidence (C-04; M-24) is the most archetype-neutral competency, and board attention to AI is rising fast: NACD reports more than 62% of directors scheduling full-board AI time and about 40% of companies charging a committee with AI oversight, up from roughly 11% a year earlier (NACD, 2025 board-practices survey) [nacd-ai-oversight] [Volatile - verified June 2026, reverify before use].

### What changes by context

- **Scale.** Startup and mid-market CAIOs lead a small, often centralized function where build-vs-buy and a handful of high-value use cases dominate; Fortune 500 CAIOs weight federated governance, inventory and regulatory coverage at scale, inference economics (M-09), and board mechanics. Earlier stages favor leading adoption metrics; larger enterprises add lagging assurance and value metrics.
- **Operating model.** Centralized, AI center-of-excellence, federated/embedded, and hub-and-spoke models trade speed against control differently (C-14); MIT CISR finds AI is blurring IT and business-unit boundaries and forcing operating models to be rethought (MIT CISR, December 2025, n=152) [mit-cisr-operating-models]. Benchmarks and trade-offs live in Section 10.
- **Archetype.** Governance-led (A-01) weights Domain C; value-led (A-02) weights Domains A and D; build-led (A-03) weights Domain B; consolidated (A-04) weights the data-to-AI line. Every competency in Section 4 states its archetype tilt explicitly.
- **Enterprise versus public sector.** The federal CAIO is a mandated, governance-first role with statutory inventory, governance-board, and acquisition duties (OMB M-25-21 and M-25-22) [omb-m-25-21] [omb-m-25-22]; enterprise CAIOs meet equivalents by choice. Sector and geography modifiers (financial services, healthcare, insurance, HR/employment, public sector) are detailed in Section 11.

### Failure modes (one-line preview; full treatment in Section 13)

The recurring failure modes are: pilot purgatory and unrealized ROI; governance theater and ethics-washing; shadow AI and ungoverned tool sprawl; treating generative and agentic systems as deterministic software; the over-centralized bottleneck versus ungoverned federation; under-investing in AI security and third-party/model-supply-chain risk; and a hollow mandate that duplicates the CDO or CTO without decision rights.

### The single biggest source of uncertainty

The largest uncertainty in this framework is the **definition of "world-class" itself**: the CAIO population is thin and recent, AI value metrics are immature and easy to game (Section 8), and no search firm yet publishes a mature CAIO-specific competency instrument, so the top-decile standard rests on observable proxies and adjacent-role evidence rather than a settled bench of long track records. The crosswalks lean on the AI standards (which are documented) rather than on executive-search instruments (which are not yet CAIO-specific), and this is stated plainly rather than papered over; the closing Limitations and Confidence note records exactly what to reverify before board use.

---
