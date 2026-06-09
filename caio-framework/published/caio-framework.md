# The World-Class CAIO Competency Framework
v1.0 · 2026-06-01

> This framework is delivered as three parts that form one document. Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across all three parts.

<details><summary>Provenance</summary>

- `caio-framework-part1-role-framework-and-crosswalks.md` `dd5474b71356`
- `caio-framework-part2-assessment-and-metrics.md` `a5fb45b153b0`
- `caio-framework-part3-plans-toolkits-references.md` `06beb09cae3d`

</details>

**Contents**

- [Part 1 of 3 — Role, Framework and Crosswalks](#part-1-of-3--role-framework-and-crosswalks)
  - [1) Cover and Snapshot](#1-cover-and-snapshot)
  - [2) Role Definition, Archetypes, Scope and Boundary Map](#2-role-definition-archetypes-scope-and-boundary-map)
  - [3) Executive Summary](#3-executive-summary)
  - [4) CAIO Competency Framework](#4-caio-competency-framework)
  - [5) Crosswalk Tables](#5-crosswalk-tables)
- [Part 2 of 3 — Assessment and Metrics](#part-2-of-3--assessment-and-metrics)
  - [6) Assessment Rubric and Self-Diagnostics](#6-assessment-rubric-and-self-diagnostics)
  - [7) Interview and Reflection Question Bank](#7-interview-and-reflection-question-bank)
  - [8) KPI/OKR and Formulas Library](#8-kpiokr-and-formulas-library)
- [Part 3 of 3 — Plans, Toolkits and References](#part-3-of-3--plans-toolkits-and-references)
  - [9) 90/180-Day Capability Plan and Credential Pathway](#9-90180-day-capability-plan-and-credential-pathway)
  - [10) Operating Model Patterns and Benchmarks](#10-operating-model-patterns-and-benchmarks)
  - [11) Sector and Geography Modifiers](#11-sector-and-geography-modifiers)
  - [12) Board and Executive Engagement Toolkit](#12-board-and-executive-engagement-toolkit)
  - [13) Failure Modes and Anti-Patterns](#13-failure-modes-and-anti-patterns)
  - [14) Glossary and Abbreviations](#14-glossary-and-abbreviations)
  - [15) References](#15-references)

## Part 1 of 3 — Role, Framework and Crosswalks

*Sections 1–5*

### 1) Cover and Snapshot

#### The World-Class CAIO Competency Framework

**Version:** v1.0
**Date:** 2026-06-01

A structured self-assessment and development instrument for a sitting, interim, or fractional Chief AI Officer, built on 14 competencies (C-01 to C-14) in four domains, a 24-metric registry (M-01 to M-24), and a four-archetype model (A-01 to A-04). The CAIO role is young, contested, and moving on a timescale of months, so "world-class" here is grounded in observable outcomes and adjacent-role evidence rather than a deep bench of long track records, and volatile facts carry a reverification flag. There is no single settled meaning of "CAIO": every claim is anchored to an archetype and scope (Section 2), and "AI governance (enterprise)" is kept distinct from "model governance / MLOps" throughout.

#### What "world-class" means for a CAIO (observable outcomes, not adjectives)

- **Value realized and scaled, not piloted.** A material share of AI use cases reach sustained production and beat their approved business cases, rather than stalling in pilot purgatory ([C-02](#c-02-ai-value-realization-and-portfolio-management); [M-01](#8-kpiokr-and-formulas-library), [M-02](#8-kpiokr-and-formulas-library)). Most enterprises do not clear this bar today: roughly 25% have moved 40% or more of their AI pilots into production (Deloitte, January 2026, n=3,235) [[33]](#15-references), and about 19% of IT leaders report AI initiatives that met or exceeded business goals (Foundry, 2026) [[36]](#15-references).
- **Adoption that compounds.** Targeted users actually use deployed AI in real workflows, and usage and trust rise over time rather than spiking at launch and decaying ([C-03](#c-03-ai-product-management-and-experimentation), [C-13](#c-13-change-leadership-and-ai-adoption); [M-05](#8-kpiokr-and-formulas-library), [M-06](#8-kpiokr-and-formulas-library)).
- **Governance and assurance maturity that is evidenced, not asserted.** A current AI inventory, risk tiering, impact assessments, and demonstrable control conformance to NIST AI RMF and ISO/IEC 42001 exist and can be shown to an auditor or regulator ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency); [M-13](#8-kpiokr-and-formulas-library), [M-14](#8-kpiokr-and-formulas-library), [M-17](#8-kpiokr-and-formulas-library)) [[1]](#15-references) [[4]](#15-references).
- **Harm avoided and resilience demonstrated.** AI incidents (harmful or non-compliant outputs, safety events, adversarial compromise) are rare, detected fast, and remediated, with model and agentic systems treated as evaluated, monitored systems ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-10](#c-10-ai-risk-and-model-risk-management), [C-11](#c-11-ai-security-and-adversarial-resilience); [M-11](#8-kpiokr-and-formulas-library), [M-19](#8-kpiokr-and-formulas-library)).
- **Regulatory readiness held current.** In-scope systems meet their mapped obligations (EU AI Act provider/deployer duties, US state and sectoral regimes) as those obligations move ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency); [M-18](#8-kpiokr-and-formulas-library)) [[14]](#15-references).
- **Board, CEO, and regulator trust earned and renewed.** The Board and CEO express confidence in both AI value delivery and AI governance, and the mandate is granted and renewed in the executive room ([C-04](#c-04-stakeholder-influence-board-and-executive-communication); [M-24](#8-kpiokr-and-formulas-library)) [[27]](#15-references).
- **An operating model and talent base that scale the function.** A deliberate operating model (centralized / CoE / federated / hub-and-spoke) with clear decision rights, scarce talent retained, and organization-wide AI literacy in place ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement), [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management); [M-21](#8-kpiokr-and-formulas-library), [M-22](#8-kpiokr-and-formulas-library)) [[29]](#15-references).

#### Differentiators (great vs median, as observable outcomes)

Differentiators are stated as observable outcomes, not adjectives. The median CAIO is itself a young role and the population is thin and recent, so "median" here is a moving target and the bar is rising fast; AI value metrics are immature (Section 8), so several differentiators read as direction-of-travel rather than a settled benchmark.

1. **Scaling, not piloting.** Great CAIOs convert use cases into sustained production and beat approved cases ([M-01](#8-kpiokr-and-formulas-library), [M-02](#8-kpiokr-and-formulas-library)); median programs accumulate pilots and unrealized ROI.
2. **Value attribution that survives scrutiny.** Great CAIOs can attribute net AI revenue or cost impact against a stated baseline ([M-03](#8-kpiokr-and-formulas-library), [M-04](#8-kpiokr-and-formulas-library)); median programs cite activity and license counts.
3. **Adoption depth.** Great CAIOs embed AI in real workflows and grow active usage ([M-05](#8-kpiokr-and-formulas-library), [M-06](#8-kpiokr-and-formulas-library)); median programs celebrate launches that users abandon.
4. **Engineered trust.** Great CAIOs evidence fairness, oversight, and contestability through assessments and monitoring ([M-14](#8-kpiokr-and-formulas-library), [M-17](#8-kpiokr-and-formulas-library)); median programs assert principles they cannot demonstrate (ethics-washing).
5. **Governance with teeth.** Great CAIOs run a live AI inventory and enforced policy with real decision rights ([M-13](#8-kpiokr-and-formulas-library)); median programs publish a policy with no inventory or enforcement (governance theater).
6. **Systems treated as systems.** Great CAIOs evaluate, monitor, and red-team generative and agentic AI ([M-07](#8-kpiokr-and-formulas-library), [M-19](#8-kpiokr-and-formulas-library)); median programs ship probabilistic systems as if they were deterministic software.
7. **Inference economics owned.** Great CAIOs hold unit-cost and FinOps-for-AI discipline as scale rises ([M-09](#8-kpiokr-and-formulas-library)); median programs are surprised by their inference bill.
8. **Regulatory fluency, current.** Great CAIOs map and meet EU AI Act and sectoral duties as they shift ([M-18](#8-kpiokr-and-formulas-library)); median programs misclassify provider/deployer roles or miss effective dates.
9. **Security partnership that holds.** Great CAIOs co-own AI security with the CISO against prompt injection, poisoning, and tool/supply-chain attack ([M-19](#8-kpiokr-and-formulas-library), [M-20](#8-kpiokr-and-formulas-library)) [[11]](#15-references); median programs under-invest until an agentic incident.
10. **Literacy as a lever and an obligation.** Great CAIOs build role-appropriate AI literacy across the workforce ([M-21](#8-kpiokr-and-formulas-library)), satisfying the EU AI Act Article 4 duty as well as adoption; median programs train a central team only [[14]](#15-references).
11. **A clear mandate, not a duplicate seat.** Great CAIOs hold distinct enterprise decision rights; median appointments duplicate the CDO or CTO without authority (a hollow mandate). "AI high performers" attributing 5% or more of EBIT to AI are only about 6% of firms (McKinsey, November 2025, n=1,993) [[32]](#15-references), a useful proxy for how thin the top decile still is.

---

### 2) Role Definition, Archetypes, Scope and Boundary Map

This section is locked first and deliberately, because the role is contested: parallel work on a CAIO framework diverges into describing a CDO, a CTO, or a "head of AI" unless the definition, archetypes, and boundaries are fixed up front. Everything downstream references this section and does not re-argue it.

#### 2.1 What a CAIO is

A CAIO is the senior-most executive accountable for an organization's enterprise-wide AI value, governance, and capability: the leader who turns AI ambition into realized, governed, and adopted outcomes across the business, owned with the business rather than for it. Concretely, the CAIO sets the enterprise AI strategy and build/buy/partner posture ([C-01](#c-01-ai-vision-strategy-and-business-alignment)), runs the AI value portfolio out of pilot purgatory ([C-02](#c-02-ai-value-realization-and-portfolio-management)), holds credible command of generative and agentic systems and their architecture ([C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture)), stewards responsible AI and enterprise AI governance and regulatory readiness ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency)), owns AI and model risk ([C-10](#c-10-ai-risk-and-model-risk-management)), and builds the operating model, talent, literacy, and change capacity that make adoption stick ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement), [C-13](#c-13-change-leadership-and-ai-adoption), [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)), carrying that story to the Board and CEO ([C-04](#c-04-stakeholder-influence-board-and-executive-communication)). The mandate is enterprise-wide and carries explicit decision rights; without them the title is hollow.

The role is real and spreading, but the prevalence numbers are widely misquoted and must be cited with their sample and date. IBM's May 2026 CEO study (n=2,000) reports 76% of organizations with a CAIO, up from 26% in IBM's 2025 CAIO-specific study (n=600+ CAIOs, July 2025) [[34]](#15-references); the gap reflects different samples and definitions (CEOs reporting "someone accountable for AI" versus a discretely titled CAIO), not a single trend line, and neither figure should be used bare [Volatile - verified June 2026, reverify before use]. Separately, about 70% of Chief Data and Analytics Officers already own AI strategy and the operating model, and while most organizations have a head of AI, a majority still lack an explicit CAIO title (Gartner, May 2025) [[47]](#15-references) [Volatile - verified June 2026, reverify before use], which is why the boundary and consolidation questions below are live rather than settled.

#### 2.2 What this role is NOT

- **Not the CDO/CDAO.** Data quality, lineage, access, and the governed data foundation are a partnership dependency the CAIO relies on, not the spine of the role ([C-07](#c-07-data-foundations-and-readiness-for-ai)). Where the two seats are merged, that is the explicit A-04 archetype, not the default.
- **Not the CISO.** AI security and adversarial resilience are co-owned with the CISO and reference OWASP and MITRE ATLAS rather than re-deriving a security program ([C-11](#c-11-ai-security-and-adversarial-resilience)) [[11]](#15-references) [[13]](#15-references).
- **Not the CTO or CIO.** Product engineering, the core technology stack, and IT infrastructure, operations, and service are adjacent remits; the CAIO leads AI across them, not them.
- **Not the General Counsel, CRO, or Chief Privacy Officer.** The CAIO must be fluent in AI law and risk and partner closely on it, but legal accountability, enterprise risk, and privacy ownership sit with those seats ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)).
- **Not a "head of AI" without enterprise decision rights.** A coordinating evangelist with no authority over funding, policy, or go/no-go is a different, lesser thing; the distinction is the difference between a mandate and a title.

#### 2.3 The four archetypes (A-01 to A-04)

The CAIO mandate varies more than almost any other C-role, so this framework reads every competency through four archetypes spanning a governance-to-build spectrum, plus the consolidated data-and-AI variant. The archetypes are this framework's own construct, grounded in adjacent-role evidence and public CAIO thought leadership and handled per the Crosswalk Integrity Protocol; they are not a proprietary instrument. Most sitting CAIOs are a blend; the labels name where a mandate's center of gravity sits.

| Archetype | Center of gravity | Chosen when | Weighting tilt |
|---|---|---|---|
| **A-01 Governance-and-Risk-Led** | Assurance, policy, compliance, trust: enterprise AI governance, AI inventory and risk tiering, regulatory readiness, responsible-AI assurance | Regulated sector, or the Board's first question is risk | Domain C [[44]](#15-references) |
| **A-02 Value-and-Transformation-Led** | Adoption, revenue, productivity, new products: use-case portfolio, scaling beyond pilots, workforce adoption, the value narrative | The CEO's first question is growth or efficiency | Domains A and D [[32]](#15-references) |
| **A-03 Build-and-Technical-Led** | Platform, models, engineering: the AI/ML and agentic platform, MLOps/LLMOps, model and tool supply chain, the build-vs-buy frontier | Technology-intensive firm or product company | Domain B [[45]](#15-references) |
| **A-04 Consolidated Chief Data and AI Officer** | Data and AI consolidated in one seat, sharing an operating model and budget across the data foundation and the AI program | Data leadership already existed when AI scaled | Domains B and C, plus the data-to-AI strategy line [[47]](#15-references) |

**Enterprise versus public-sector / federal.** The archetypes above describe the general-enterprise CAIO. The US federal CAIO is a distinct, mandated role: OMB Memorandum [M-25](#8-kpiokr-and-formulas-library)-21 (3 April 2025) requires every covered agency to designate a Chief AI Officer within 60 days, stand up an AI Governance Board within 90 days, publish a public AI use-case inventory, and apply minimum practices to high-impact AI, and it establishes the interagency CAIO Council [[23]](#15-references) [Volatile - verified June 2026, reverify before use]. The federal CAIO therefore sits closest to A-01 (governance-and-risk-led) by statute, with transparency and acquisition duties ([M-25](#8-kpiokr-and-formulas-library)-22) that an enterprise CAIO meets only by policy choice [[24]](#15-references). Public-sector readers should treat the federal mandate as the floor and read the enterprise competencies through it.

#### 2.4 Boundary and peer map

Reporting lines are unsettled and trending toward the CEO or board level as the mandate matures (Spencer Stuart, February 2024) [[44]](#15-references), with many CAIOs still reporting to a CIO, CTO, or COO today; Heidrick & Struggles' 2026 reporting (February 2026) documents the spread of structures, compensation, and governance arrangements that this transition produces [[46]](#15-references) [Volatile - verified June 2026, reverify before use]. The RACI sketch below is a default for the blended enterprise CAIO this framework addresses; localize it to your own decision rights.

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

(A = accountable, R = responsible, C = consulted, I = informed; the CAIO is accountable for the AI program as a whole and shares responsibility on the partnership lines.) The load-bearing boundaries are three: data foundations are a CDO/CDAO partnership ([C-07](#c-07-data-foundations-and-readiness-for-ai)), AI security is a CISO partnership ([C-11](#c-11-ai-security-and-adversarial-resilience)), and legal accountability stays with the General Counsel ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)). The CAIO leads AI across the CIO's and CTO's estates without owning IT operations or core product engineering.

#### 2.5 The two live debates (presented even-handedly)

- **CAIO versus CDAO consolidation.** One camp holds that AI is inseparable from the data it runs on, so the seats should consolidate into a Chief Data and AI Officer (the A-04 archetype); Gartner's finding that about 70% of CDAOs already own AI strategy supports this as the common path today (Gartner, May 2025) [[47]](#15-references). The other camp holds that AI value, governance, and change are distinct enough, and demanding enough, to warrant a dedicated seat, especially where the data organization is mature and absorbing AI would dilute it. The practical implication: the right answer is contingent on data-org maturity and Board appetite, and this framework treats consolidation as the explicit A-04 modifier rather than the default.
- **Permanent versus transitional role.** One camp holds the CAIO is a transitional fixture that dissolves as AI is embedded into every executive's remit, much as a "Chief Electricity Officer" would have been. The other holds that AI's pace, risk surface, and cross-cutting governance demands make a dedicated, enduring seat necessary, the way the CISO became permanent. The practical implication: whether or not the title endures, the competencies in this framework are durable and transfer to whoever owns AI; a reader should build the capabilities regardless of the title's long-run fate.

#### 2.6 Scope this framework primarily addresses

This framework is calibrated to a **blended A-01 / A-02 enterprise CAIO** (governance-and-risk-led and value-and-transformation-led) in a global, general-enterprise, industry-agnostic setting, with **A-03 (build-led) and A-04 (consolidated CDAO) treated as weighting modifiers** and the enterprise-versus-public-sector split noted where it changes a competency. Every Section 4 competency carries a one-line archetype-weighting note using the A-01 to A-04 IDs. The two debates above are settled here only as scope decisions, not as positions, and are not re-argued downstream.

---

### 3) Executive Summary

This framework equips a sitting, interim, or fractional CAIO to self-assess across 14 competencies in four domains, score against a 24-metric registry whose maturity is treated honestly, and build a development plan. The role is young and its consensus is forming, not settled; the findings below orient the reader, and full treatment lives in the named sections.

#### Key findings

- **The role is contested, so the definition is the deliverable.** Because parallel readers drift into describing a CDO or CTO, Section 2 locks the definition, the four archetypes (A-01 to A-04), and the boundary map first; the rest of the framework references it and does not re-litigate it.
- **"World-class" is grounded in proxies, not track records.** With a thin, recent CAIO population, top-decile is triangulated from observable outcomes (value scaled beyond pilots, adoption, assurance maturity, harm avoided, board and regulator trust) and adjacent-role evidence, not from a deep bench. "AI high performers" are only about 6% of firms (McKinsey, November 2025, n=1,993) [[32]](#15-references), and only about 25% of organizations have moved 40% or more of pilots into production (Deloitte, January 2026, n=3,235) [[33]](#15-references), so the bar separates a small minority.
- **Value escapes pilot purgatory only when scaling is engineered.** The recurring differentiator is conversion to sustained production and benefits realized against approved cases ([C-02](#c-02-ai-value-realization-and-portfolio-management); [M-01](#8-kpiokr-and-formulas-library), [M-02](#8-kpiokr-and-formulas-library)), not pilots launched; a lack of in-house expertise is the most-cited scaling barrier (about 40%; Foundry, 2026) [[36]](#15-references).
- **Trust must be engineered and evidenced, not asserted.** Responsible AI, enterprise AI governance, model risk, and AI security (C-08 to C-11) convert into a live AI inventory, impact assessments, monitoring, and red-teaming that withstand audit; governance theater and ethics-washing are named failure modes. Adoption of formal AI governance is now mainstream (about 77% of organizations, roughly 90% among AI users; IAPP, April 2025, n=670+) [[31]](#15-references).
- **Generative and agentic systems are evaluated, monitored systems.** Treating probabilistic, tool-using AI as deterministic software, with no evals, monitoring, or adversarial testing, is a core failure mode; agentic systems sharply raise both the operational and the security weight ([C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture), [C-06](#c-06-ai-engineering-mlopsllmops-and-operations), [C-10](#c-10-ai-risk-and-model-risk-management), [C-11](#c-11-ai-security-and-adversarial-resilience)) [[12]](#15-references).
- **Regulation is moving and must be held current.** EU AI Act obligations phase in (prohibited practices and AI literacy from February 2025, GPAI from August 2025, Annex III high-risk from 2 August 2026 under the base Regulation), while the Digital Omnibus proposal would defer the high-risk date but is not yet adopted or published in the Official Journal as of 1 June 2026, so the 2 August 2026 date remains legally binding until then ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) [[14]](#15-references) [[15]](#15-references) [Volatile - verified June 2026, reverify before use].
- **Data and security are partnerships, not the spine.** The CAIO depends on a governed data foundation (a CDO/CDAO partnership, [C-07](#c-07-data-foundations-and-readiness-for-ai)) and co-owns AI security (a CISO partnership, [C-11](#c-11-ai-security-and-adversarial-resilience)); a CAIO who tries to own these outright either duplicates a peer seat or under-resources the AI value mandate.
- **The mandate is won and renewed in the executive room.** Board and CEO confidence ([C-04](#c-04-stakeholder-influence-board-and-executive-communication); [M-24](#8-kpiokr-and-formulas-library)) is the most archetype-neutral competency, and board attention to AI is rising fast: NACD reports more than 62% of directors scheduling full-board AI time and about 40% of companies charging a committee with AI oversight, up from roughly 11% a year earlier (NACD, 2025 board-practices survey) [[27]](#15-references) [Volatile - verified June 2026, reverify before use].

#### What changes by context

- **Scale.** Startup and mid-market CAIOs lead a small, often centralized function where build-vs-buy and a handful of high-value use cases dominate; Fortune 500 CAIOs weight federated governance, inventory and regulatory coverage at scale, inference economics ([M-09](#8-kpiokr-and-formulas-library)), and board mechanics. Earlier stages favor leading adoption metrics; larger enterprises add lagging assurance and value metrics.
- **Operating model.** Centralized, AI center-of-excellence, federated/embedded, and hub-and-spoke models trade speed against control differently ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)); MIT CISR finds AI is blurring IT and business-unit boundaries and forcing operating models to be rethought (MIT CISR, December 2025, n=152) [[29]](#15-references). Benchmarks and trade-offs live in Section 10.
- **Archetype.** Governance-led (A-01) weights Domain C; value-led (A-02) weights Domains A and D; build-led (A-03) weights Domain B; consolidated (A-04) weights the data-to-AI line. Every competency in Section 4 states its archetype tilt explicitly.
- **Enterprise versus public sector.** The federal CAIO is a mandated, governance-first role with statutory inventory, governance-board, and acquisition duties (OMB [M-25](#8-kpiokr-and-formulas-library)-21 and [M-25](#8-kpiokr-and-formulas-library)-22) [[23]](#15-references) [[24]](#15-references); enterprise CAIOs meet equivalents by choice. Sector and geography modifiers (financial services, healthcare, insurance, HR/employment, public sector) are detailed in Section 11.

#### Failure modes (one-line preview; full treatment in Section 13)

The recurring failure modes are: pilot purgatory and unrealized ROI; governance theater and ethics-washing; shadow AI and ungoverned tool sprawl; treating generative and agentic systems as deterministic software; the over-centralized bottleneck versus ungoverned federation; under-investing in AI security and third-party/model-supply-chain risk; and a hollow mandate that duplicates the CDO or CTO without decision rights.

#### The single biggest source of uncertainty

The largest uncertainty in this framework is the **definition of "world-class" itself**: the CAIO population is thin and recent, AI value metrics are immature and easy to game (Section 8), and no search firm yet publishes a mature CAIO-specific competency instrument, so the top-decile standard rests on observable proxies and adjacent-role evidence rather than a settled bench of long track records. The crosswalks lean on the AI standards (which are documented) rather than on executive-search instruments (which are not yet CAIO-specific), and this is stated plainly rather than papered over; the closing Limitations and Confidence note records exactly what to reverify before board use.

---


### 4) CAIO Competency Framework

This framework defines 14 competencies organized across four capability domains: (A) AI Strategy, Value and Business Alignment; (B) AI Technology, Data and Delivery; (C) AI Governance, Risk, Ethics and Assurance; and (D) Leadership, Talent, Change and Operating Model. Every competency is read through the four archetypes established in Section 2 -- A-01 Governance-and-Risk-Led, A-02 Value-and-Transformation-Led, A-03 Build-and-Technical-Led, and A-04 Chief Data and AI Officer variant -- because the weighting of each competency shifts materially with mandate. KPI IDs referenced in this section ([M-01](#8-kpiokr-and-formulas-library) and so on) resolve to full formulas, ranges, and worked examples in Section 8; they are cited here by ID only.

---

#### Domain A. AI Strategy, Value and Business Alignment

Domain A covers the CAIO as the executive who turns AI ambition into a sequenced, value-realizing portfolio the business owns, and who carries that story to the Board. The four competencies here are load-bearing regardless of archetype: they determine whether an AI program achieves durable adoption and documented return or remains a technically impressive sequence of demos.

---

##### C-01 AI Vision, Strategy and Business Alignment

**Definition.** Set an enterprise AI strategy tied to business value, a defensible build/buy/partner posture, and an executive narrative that survives the hype cycle, owned with the business rather than for it.

**Archetype weighting.** Very High for A-02 (the value/transformation mandate puts strategy and narrative at the center); High for A-01 and A-03 (governance-led and build-led still own the strategy frame, though they execute toward different outcomes); the consolidated A-04 weights the data-to-AI strategy line heavily alongside portfolio sequencing.

**Proficiency levels.**

*Practitioner.* Articulates a multi-year AI direction grounded in at least three identified business value drivers; develops a preliminary build/buy/partner framework; can explain the AI strategy in business, not technical, terms.

*Advanced.* Co-authors the AI strategy with the CEO and business-unit heads, embedding it in annual and three-year planning; maintains a living build/buy/partner posture informed by make-or-buy analysis; tracks strategy execution against milestones and adjusts when conditions shift.

*Expert.* Owns the AI strategy narrative at the Board level, translating capability investments into value outcomes; manages the strategy through AI hype cycles with intellectual honesty about maturity and timelines; integrates the data-to-AI strategy with the CDO/CDAO's data roadmap into one coherent posture; shapes the enterprise's AI ambition level and pacing.

*World-Class.* Demonstrated by realized strategy outcomes -- a portfolio of scaled use cases that together account for material business impact (see [M-03](#8-kpiokr-and-formulas-library)), Board-adopted AI principles and risk appetite, and a track record of executing a multi-year AI thesis through at least one significant pivot or adversity [[32]](#15-references) [[34]](#15-references). "World-class" in an emergent role is grounded in observable outcomes and adjacent-role evidence, not decades of CAIO track records.

**Evidence signals.** Approved enterprise AI strategy document with linkage to the corporate strategy; Board-adopted AI principles and risk appetite statement; build/buy/partner decision log with rationale; AI ambition-level assessment (self-rated or third-party) compared to sector peers; CEO and business-unit leader attestation of shared ownership; strategy review cadence documented.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-01](#8-kpiokr-and-formulas-library) | AI use-case-to-production conversion rate | Leading | Emerging |
| [M-02](#8-kpiokr-and-formulas-library) | AI value realized vs approved business cases | Lagging | Emerging |
| [M-03](#8-kpiokr-and-formulas-library) | AI-attributable revenue or cost impact | Lagging | Proxy |
| [M-04](#8-kpiokr-and-formulas-library) | AI portfolio return / payback | Lagging | Proxy |

Note: [M-03](#8-kpiokr-and-formulas-library) and [M-04](#8-kpiokr-and-formulas-library) carry Proxy maturity because attribution methodologies are not yet standardized; Section 8 discusses isolation and counterfactual approaches.

**Anti-patterns.**
- Building the AI strategy in the AI team and presenting it to the business rather than co-authoring it, producing a technically elegant plan the business doesn't own or execute.
- Anchoring the strategy to a specific technology generation (a particular model family or vendor) rather than to the business outcomes it must produce, making the strategy obsolete faster than the hype cycle.
- Confusing AI ambition with AI strategy: a list of use cases is not a strategy; a defensible prioritization of use cases against value, feasibility, risk, and sequencing is.

**Practice drill (30-60 days).** Convene a two-hour working session with one senior business partner -- not the AI team -- and jointly draft a one-page "AI value thesis" for their business unit: three bets, the business outcome for each, the primary risk, and the build/buy/partner call. Repeat for two more business units. Consolidate into a unified draft enterprise thesis and test it with the CEO before it reaches the Board.

**Try this next week.** Ask the CEO or a business-unit head: "If you had to name the one AI bet we must not miss in the next two years, what is it, and how would you know we had won?" Use the gap between their answer and your current portfolio to reset the strategy conversation.

---

##### C-02 AI Value Realization and Portfolio Management

**Definition.** Select use cases by ROI, feasibility and risk, scale beyond pilots (escape pilot purgatory), and prove benefits against approved cases with outcome-driven value and cost transparency.

**Archetype weighting.** Very High for A-02 (value realization is the primary mandate metric); High for A-01 and A-04 (both must justify AI spend and demonstrate governance outcomes in value terms); Medium for A-03 (build-led mandates tilt toward platform leverage and capability velocity over portfolio-level ROI tracking, though inference economics remain salient regardless).

**Proficiency levels.**

*Practitioner.* Applies a consistent use-case prioritization matrix (value, feasibility, risk, data availability); tracks the pilot-to-production pipeline; recognizes the symptoms of pilot purgatory and can name the organizational barriers causing it.

*Advanced.* Operates a formal AI use-case portfolio with stage-gating, benefits tracking against approved cases, and transparent cost accounting (fully loaded, including inference costs); runs the exit-criteria conversation with business owners before pilots begin; intervenes to kill or merge stalled pilots.

*Expert.* Closes the loop between approved business case and realized benefit across a portfolio of 10+ production use cases; maintains a real-time view of AI value vs spend; runs portfolio reviews with CFO-level rigor; uses benefits-realization data to recalibrate future case approvals and de-risk new investments.

*World-Class.* Demonstrated by a benefits-realization rate ([M-02](#8-kpiokr-and-formulas-library)) consistently above the enterprise's own threshold, a production-conversion rate ([M-01](#8-kpiokr-and-formulas-library)) materially above the industry median [[33]](#15-references), and a portfolio-level return narrative the Board and CFO treat as credible. Notably, as of January 2026, roughly only 25% of organizations have moved 40%+ of AI pilots into production [[33]](#15-references) [Volatile - verified June 2026, reverify before use]; sustained performance above that baseline is a meaningful differentiator in an emergent role.

**Evidence signals.** AI use-case portfolio register (status, stage, value vs target, costs); benefits-realization reports linked to approved business cases; portfolio review minutes with CFO or Finance participation; decommissioned or killed-pilot log (evidence of discipline, not only launches); production deployment evidence for the claimed conversion rate.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-01](#8-kpiokr-and-formulas-library) | AI use-case-to-production conversion rate | Leading | Emerging |
| [M-02](#8-kpiokr-and-formulas-library) | AI value realized vs approved business cases | Lagging | Emerging |
| [M-03](#8-kpiokr-and-formulas-library) | AI-attributable revenue or cost impact | Lagging | Proxy |
| [M-04](#8-kpiokr-and-formulas-library) | AI portfolio return / payback | Lagging | Proxy |

Note: the Emerging and Proxy ratings reflect the genuine absence of standardized attribution methodology; Section 8 provides formula guidance and worked examples.

**Anti-patterns.**
- Treating a high count of pilots or a growing pipeline as evidence of portfolio health; volume of pilots is a vanity metric if conversion to production is low.
- Approving business cases without locked exit criteria -- a pilot without defined success and failure thresholds cannot be killed with confidence, so it lingers.
- Reporting AI "value" using model-performance metrics (accuracy, latency) rather than business-outcome metrics (revenue impact, cost reduction, productivity uplift against a baseline); this obscures whether the AI is actually doing useful work.

**Practice drill (30-60 days).** Take your current pilot portfolio and apply a strict three-question test to each: (1) Is there an approved business case with a stated benefit target? (2) Are there defined exit criteria -- both success and failure? (3) Has any business stakeholder committed to resource the production deployment if the pilot succeeds? Flag every pilot that fails any question. Use the flagging exercise as the agenda for a portfolio review with the sponsoring business owner.

**Try this next week.** Pull the oldest three pilots in your portfolio. For each, determine whether a "no-go" decision today would be more honest than continued investment. If the answer is yes for any of them, call it.

---

##### C-03 AI Product Management and Experimentation

**Definition.** Frame problems, run eval-driven development with human-in-the-loop design, and integrate AI into real workflows so usage and value compound, not just demos.

**Archetype weighting.** High for A-02 and A-03 (value-led mandates require adoption mechanics and A-03 build-led mandates live in the product development process); Medium for A-01 (governance-led mandates still need product discipline to move AI from policy to embedded practice, but they typically exercise it through product and engineering partners rather than directly).

**Proficiency levels.**

*Practitioner.* Can frame a well-scoped AI product problem (user need, failure mode, success metric, human-in-the-loop touchpoints); understands the difference between a demo and a deployed workflow; works effectively with product managers and engineers to define acceptance criteria.

*Advanced.* Runs or sponsors eval-driven development cycles: defines evaluation suites before building, uses quantitative evals to gate deployment, and measures adoption and workflow integration after launch (see [M-05](#8-kpiokr-and-formulas-library), [M-06](#8-kpiokr-and-formulas-library)); designs human-in-the-loop checkpoints matched to the consequence level of AI decisions.

*Expert.* Operates a repeatable AI product methodology -- problem framing, eval design, piloting, production deployment, and instrumented adoption measurement -- across multiple concurrent products; integrates user research, friction analytics, and AI-specific failure-mode analysis into product iteration; maintains an internal eval library that prevents regression across releases.

*World-Class.* Demonstrated by sustained workflow integration depth ([M-06](#8-kpiokr-and-formulas-library)) and active-usage rates ([M-05](#8-kpiokr-and-formulas-library)) that compound over time -- evidence that the AI products are embedded in how the organization works, not just available. In an emergent role this is best evidenced by a documented methodology, the eval infrastructure, and at least two or three fully instrumented deployments with measurable outcome trajectories.

**Evidence signals.** Eval-suite documentation for at least the three highest-risk AI products; workflow integration depth measurement ([M-06](#8-kpiokr-and-formulas-library)) per product; active-usage cohort data ([M-05](#8-kpiokr-and-formulas-library)) with retention curves; user-satisfaction signals ([M-23](#8-kpiokr-and-formulas-library)); human-in-the-loop design documentation showing consequence-calibrated oversight; adoption retrospective for at least one major deployment.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-05](#8-kpiokr-and-formulas-library) | AI adoption / active-usage rate | Leading | Emerging |
| [M-06](#8-kpiokr-and-formulas-library) | Workflow integration depth | Leading | Proxy |
| [M-07](#8-kpiokr-and-formulas-library) | Eval pass rate against acceptance thresholds | Leading | Emerging |
| [M-08](#8-kpiokr-and-formulas-library) | Time-to-production for AI use cases | Leading | Emerging |

Note: [M-06](#8-kpiokr-and-formulas-library) carries Proxy maturity because "workflow integration" does not yet have a standardized definition or measurement protocol across the field; teams often self-report. The eval quality dimension cross-references [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture).

**Anti-patterns.**
- Confusing demo fidelity with product readiness -- a compelling demo that bypasses integration into real workflows, real data, and real user behavior does not become a product without explicit adoption design.
- Deploying AI into workflows without a monitoring plan: generative and agentic systems produce novel failures that deterministic software does not, and their failure modes are not self-announcing.
- Running experiments that measure model performance (benchmark scores, eval pass rate) but not business process outcomes, creating a disconnection between what the team optimizes and what the business cares about.

**Practice drill (30-60 days).** For your next AI product or feature launch, write the eval suite and the adoption-measurement plan before writing the product spec. Run a "definition of done" session with the product, engineering, and business teams to lock the success criteria at the workflow-outcome level. At 30 days post-launch, hold a structured adoption review against those criteria.

**Try this next week.** Audit one currently deployed AI capability: pull the active-usage data ([M-05](#8-kpiokr-and-formulas-library)). If you cannot get that number today, identifying why is this week's work.

---

##### C-04 Stakeholder Influence, Board and Executive Communication

**Definition.** Demystify AI for the Board, CEO, CHRO, General Counsel and CISO, manage hype and expectations, and earn the trust and decision rights the mandate needs. Board mechanics are detailed in Section 12.

**Archetype weighting.** High across all four archetypes; this is the single most archetype-neutral competency because every CAIO mandate -- whether governance-led, value-led, build-led, or consolidated CDAO -- is granted and renewed in the executive room. Every archetype must credibly represent AI to people whose primary expertise is not AI.

**Proficiency levels.**

*Practitioner.* Adapts AI explanations to non-technical audiences without dumbing down the substance; manages expectations proactively when projects slip or technology underdelivers; builds working relationships with at least two or three C-suite peers.

*Advanced.* Owns the AI narrative to the CEO and the leadership team with consistency -- the same story, updated quarterly, that connects investment to value and risk; manages Board-level AI questions through the relevant committee (technology, audit, risk) rather than reacting to them; has established a rhythm for executive stakeholder updates.

*Expert.* Shapes the Board's AI agenda proactively: proposes topics, formats, and scenario discussions before they are requested; is trusted by the General Counsel and CISO on AI risk and compliance questions; earns decision rights (budget authority, operating model latitude, talent investment) through demonstrated credibility; manages AI hype cycles by helping the Board calibrate between what is real, what is near-term, and what is speculative.

*World-Class.* Demonstrated by Board and CEO confidence in the AI program ([M-24](#8-kpiokr-and-formulas-library)) evidenced by concrete decisions -- increased investment, Board-adopted risk appetite, CEO endorsement of the AI operating model -- and by the CAIO's inclusion in consequential strategy and risk decisions beyond the formal AI portfolio. In an emergent role this is grounded in documented outcomes: Board decks that produced decisions, C-suite relationship evidence, and regulatory engagement outcomes [[27]](#15-references) [[44]](#15-references).

**Evidence signals.** Board AI update deck series with evidence of decisions made; CEO briefing cadence and documented decision outputs; stakeholder satisfaction signals (Board and CEO confidence survey, [M-24](#8-kpiokr-and-formulas-library)); documented decision rights and budget authorities; evidence of CAIO inclusion in non-AI strategy or risk forums; regulator or auditor engagement record where applicable.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-24](#8-kpiokr-and-formulas-library) | Board and CEO confidence in the AI program | Lagging | Proxy |
| [M-02](#8-kpiokr-and-formulas-library) | AI value realized vs approved business cases | Lagging | Emerging |
| [M-05](#8-kpiokr-and-formulas-library) | AI adoption / active-usage rate | Leading | Emerging |
| [M-23](#8-kpiokr-and-formulas-library) | AI tool user satisfaction | Lagging | Proxy |

Note: [M-24](#8-kpiokr-and-formulas-library) is a Proxy metric; the most common operationalization is a periodic structured survey or debrief with the Board chair or technology/audit committee lead. Section 8 provides a worked example.

**Anti-patterns.**
- Translating AI for the Board by leading with technical architecture or model choices rather than business outcomes and risks; Board members do not need to understand transformer attention to make an investment decision.
- Managing AI hype by either feeding it (overselling capability and timeline) or suppressing it (reflexively dampening every AI initiative to protect against failure) rather than providing calibrated, evidence-based framing.
- Treating stakeholder influence as presentation polish rather than trust-building through consistent delivery; the Board learns to trust the CAIO through a series of accurate forecasts and honest updates, not through a single impressive deck.

**Practice drill (30-60 days).** Design and run a 45-minute "AI literacy and decision" session for one C-suite peer -- not the CEO -- who is skeptical or uncertain about AI. Use no slides for the first 20 minutes: listen to their actual concerns and the AI decisions they face. Summarize what you heard and what you are doing about it. Then repeat with the CEO. Use these sessions to calibrate your Board narrative, not to deliver it.

**Try this next week.** Review your last Board or executive AI update. For each slide, ask: what decision or action does this enable, and does the audience have what they need to make it? Remove or reframe anything that doesn't pass that test.

---

#### Domain B. AI Technology, Data and Delivery

Domain B covers the CAIO as the senior-most AI technologist: model and agentic architecture, the MLOps/LLMOps engine, and the data foundation AI runs on (in partnership with the CDO/CDAO). These competencies determine whether the AI program can actually build and operate what the strategy commits to.

---

##### C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture

**Definition.** Hold credible command of ML, generative and agentic systems, RAG, model selection and evaluation (evals), and reference architectures, enough to make and defend technical bets without re-deriving them.

**Archetype weighting.** Very High for A-03 (the build/technical mandate puts deep technical credibility at the center of the CAIO's authority); High for A-04 (the consolidated CDAO variant must cover both the data and the AI technical stack); Medium for A-01 and A-02, who lead through trusted technical lieutenants but still need sufficient fluency to make credible architecture and vendor decisions and to call out technically unsound proposals.

**Proficiency levels.**

*Practitioner.* Understands the distinction between discriminative and generative models, supervised and unsupervised learning, and the RAG pattern; can explain the role of evals in generative AI development; can hold a substantive conversation with a senior ML engineer without translating everything to business terms first.

*Advanced.* Can evaluate architecture proposals critically -- identify where a RAG approach is appropriate versus fine-tuning versus prompting, the cost-quality-latency tradeoffs in model selection, and the specific failure modes of agentic systems (goal hijack, tool misuse, memory poisoning per [[12]](#15-references)) [Volatile - verified June 2026, reverify before use]; designs or approves reference architectures; sets evaluation frameworks for new use-case classes.

*Expert.* Makes and defends foundation-model and platform bets with documented rationale; establishes the enterprise's eval methodology including safety, grounding, and quality thresholds ([M-07](#8-kpiokr-and-formulas-library)); navigates the open-vs-closed model tradeoff at an enterprise level; understands the architectural implications of multi-agent orchestration, tool use, and long-context reasoning well enough to identify systemic risks before deployment.

*World-Class.* Demonstrated by a track record of sound technical bets that held up over multiple generations of model releases -- evidence of architectural judgment rather than trend-following; by an eval infrastructure that catches failures before they reach users (consistent [M-07](#8-kpiokr-and-formulas-library) performance); and by the technical team's willingness to bring hard architecture tradeoffs to the CAIO for a decision, not just a rubber stamp [[45]](#15-references).

**Evidence signals.** Architecture decision records for major model and platform choices; eval suite documentation with pass/fail thresholds; foundation-model selection rationale (build/buy/API, open/closed); agentic architecture design documentation; evidence of technical peer review engagement (presenting at technical forums, receiving technical challenge from engineering leaders); [M-07](#8-kpiokr-and-formulas-library) trend data.

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-07](#8-kpiokr-and-formulas-library) | Eval pass rate against acceptance thresholds | Leading | Emerging |
| [M-08](#8-kpiokr-and-formulas-library) | Time-to-production for AI use cases | Leading | Emerging |
| [M-10](#8-kpiokr-and-formulas-library) | AI service availability and latency SLO attainment | Lagging | Established |

Note: [M-10](#8-kpiokr-and-formulas-library) carries the only Established maturity rating in Domain B because availability and latency SLOs inherit from mature reliability-engineering practice. [M-07](#8-kpiokr-and-formulas-library)'s Emerging rating reflects the absence of cross-industry standardization in eval methodology for generative and agentic systems.

**Anti-patterns.**
- Substituting vendor briefings for technical judgment -- selecting a model or architecture because a hyperscaler's sales team presented it compellingly, without an independent eval against the enterprise's specific use cases and data.
- Treating generative and agentic AI as deterministic software: skipping evals, not designing for failure modes, and assuming that a model that passed an acceptance test will behave identically in production under distribution shift.
- Chasing benchmark scores (public leaderboard performance) rather than evaluating against the actual tasks and failure-cost profile of the enterprise's own use cases.

**Practice drill (30-60 days).** For one current or upcoming AI product, design and run an end-to-end eval suite from scratch: define the task, write the test cases (including adversarial ones), set the pass threshold, run it against at least two candidate approaches, and write up the comparative result. Present the methodology -- not just the winner -- to the technical leadership team.

**Try this next week.** Pull the eval documentation for your highest-risk production AI system. If it does not exist or does not include safety and grounding tests, that gap is this week's conversation with the engineering lead.

---

##### C-06 AI Engineering, MLOps/LLMOps and Operations

**Definition.** Stand up the deployment, observability, reliability and cost discipline of AI in production (MLOps/LLMOps, evaluation pipelines, FinOps for AI including inference economics).

**Archetype weighting.** Very High for A-03 (the build/technical mandate is most directly accountable for the production AI estate); High for A-04 (the consolidated CDAO must own both the data pipeline and the AI deployment layer); Medium for A-01 and A-02. Inference-cost discipline ([M-09](#8-kpiokr-and-formulas-library)) rises with scale regardless of archetype -- at material production volumes, inference economics become a Board-level cost item and a strategic input to the build/buy/partner decision.

**Proficiency levels.**

*Practitioner.* Understands the key stages of an MLOps pipeline (data, training, evaluation, deployment, monitoring); can read a model-monitoring dashboard and interpret drift signals; understands the FinOps for AI concept at the level of cost-per-task ([M-09](#8-kpiokr-and-formulas-library)) and why per-query economics are a distinct problem from compute procurement.

*Advanced.* Sets the enterprise's MLOps/LLMOps standard: deployment gates, eval pipeline requirements, monitoring coverage and alert thresholds, and rollback procedures; tracks [M-08](#8-kpiokr-and-formulas-library) (time-to-production) as a system-health indicator and intervenes when the pipeline is bottlenecked; manages inference costs at the portfolio level, including the make-vs-buy signal when inference economics favor fine-tuning or on-premises inference over API pricing.

*Expert.* Operates a mature AI production estate: [M-10](#8-kpiokr-and-formulas-library) SLO attainment is tracked and reported; [M-11](#8-kpiokr-and-formulas-library) (AI incident rate) is measured and drives post-incident reviews; the FinOps for AI function is integrated with the CFO's technology cost-management program; the MLOps/LLMOps platform serves multiple teams without creating a centralization bottleneck; generative and agentic systems are treated as evaluated, monitored systems, not deterministic software (a Section 13 failure mode).

*World-Class.* Demonstrated by [M-10](#8-kpiokr-and-formulas-library) SLO attainment at or above stated targets across a material production estate; [M-09](#8-kpiokr-and-formulas-library) trajectories showing deliberate cost-performance optimization over multiple quarters; and a post-incident review record ([M-11](#8-kpiokr-and-formulas-library)) that shows learning and control improvement rather than repetition of the same failure mode. Because this is an emergent role, "world-class" is grounded in documented operational outcomes, not decades of AIops precedent [[32]](#15-references) [[33]](#15-references).

**Evidence signals.** MLOps/LLMOps platform documentation and coverage (share of AI systems under managed deployment); [M-09](#8-kpiokr-and-formulas-library) inference cost trend per product; [M-10](#8-kpiokr-and-formulas-library) SLO attainment dashboard; [M-11](#8-kpiokr-and-formulas-library) incident log with post-incident review record; FinOps for AI integration evidence (cost allocated to business units, not pooled centrally); deployment rollback evidence (demonstrates the pipeline can recover, not just deploy).

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-08](#8-kpiokr-and-formulas-library) | Time-to-production for AI use cases | Leading | Emerging |
| [M-09](#8-kpiokr-and-formulas-library) | Inference unit cost / cost-per-task | Leading | Emerging |
| [M-10](#8-kpiokr-and-formulas-library) | AI service availability and latency SLO attainment | Lagging | Established |
| [M-11](#8-kpiokr-and-formulas-library) | AI incident rate | Lagging | Emerging |

Note: [M-11](#8-kpiokr-and-formulas-library)'s Emerging maturity reflects the absence of an industry-standard definition of what constitutes an "AI incident" -- the CAIO should define this in the AI use policy ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) and lock the definition before tracking the metric, else the numerator is not comparable over time.

**Anti-patterns.**
- Deploying AI to production without monitoring: assuming that a model passing pre-deployment evals will continue to perform correctly under distribution shift, new prompting patterns, or evolving user behavior. Generative and agentic systems do not self-announce failure.
- Treating inference cost as an engineering implementation detail rather than a strategic input: at scale, cost-per-task directly constrains which use cases are commercially viable, and not managing it actively means discovering the economics problem late and at Board visibility.
- Building a bespoke MLOps pipeline for every team rather than establishing a shared platform -- the efficiency cost is multiplicative, and inconsistent deployment standards make enterprise-level monitoring impossible.

**Practice drill (30-60 days).** Pick the two highest-traffic production AI systems. For each, calculate the fully loaded inference cost per task ([M-09](#8-kpiokr-and-formulas-library)) this month and six months ago. Present the trend and its implications for the product's unit economics to the CFO or a senior finance partner. The goal is not to have the answer -- it is to establish that inference economics are tracked at the business level, not just the infrastructure level.

**Try this next week.** Review the monitoring coverage across your production AI estate: for how many of your production AI systems do you have automated drift detection and alerting today? If the answer is "fewer than all of them," that gap is your highest-priority infrastructure risk.

---

##### C-07 Data Foundations and Readiness for AI

**Definition.** Secure the governed data foundation AI depends on (quality, lineage, access, unstructured-data readiness) as a CDO/CDAO partnership, referencing data-management standards rather than re-deriving a data program.

**Archetype weighting.** Very High for A-04 (the consolidated Chief Data and AI Officer owns both the data foundation and the AI program in one seat; the data-to-AI strategy is the spine of the mandate); High for A-03 (the build/technical mandate must work with -- and often shapes -- the data infrastructure the AI systems run on); Medium for A-01 and A-02, who treat data readiness as a partnership dependency rather than a direct accountability, checking [M-12](#8-kpiokr-and-formulas-library) as a blocking risk rather than managing the data program itself.

**Proficiency levels.**

*Practitioner.* Understands the key data-readiness dimensions for AI -- quality, lineage, access control, labeling, and unstructured-data availability -- and can articulate why each is a prerequisite for specific AI use-case classes; operates productively as a partner with the CDO or CDAO without duplicating their data-management program.

*Advanced.* Maintains a current [M-12](#8-kpiokr-and-formulas-library) (data readiness score) view across the AI use-case portfolio; escalates data-quality or lineage gaps that block planned use cases; contributes AI-specific requirements (unstructured data access, ground-truth labeling, synthetic data policies) into the CDO's data-governance roadmap; ensures AI use cases are assessed for data-residency and privacy implications before deployment.

*Expert.* Co-owns the data-to-AI strategy with the CDO/CDAO: a shared roadmap that sequences data-foundation investment ahead of AI use-case demand, rather than discovering data gaps at deployment time; establishes AI-specific data contracts (access agreements, labeling standards, synthetic-data governance, model-training data lineage); tracks [M-12](#8-kpiokr-and-formulas-library) as a portfolio-level leading indicator and uses it to phase the AI roadmap.

*World-Class.* Demonstrated by a sustained track record of AI use cases that did not fail or stall due to data quality, access, or lineage problems -- evidence that the data-to-AI dependency is managed as a system, not discovered case-by-case. In a consolidated A-04 mandate this also includes a documented data-and-AI operating model that others reference. Because this is a partnership competency for most archetypes, world-class is also evidenced by the CDO's and CFO's assessment of the CAIO's data stewardship [[47]](#15-references).

**Evidence signals.** [M-12](#8-kpiokr-and-formulas-library) data readiness score per use-case cluster, with trend; data-to-AI joint roadmap (co-authored with CDO/CDAO); AI-specific data contracts or access agreements; documented data-quality incidents that blocked AI deployments (evidence of tracking, not perfection); ground-truth labeling and synthetic-data governance policies; CDO/CDAO partnership health signal (joint steering, shared metrics).

**KPIs/OKRs.**

| M-ID | Metric | Leading/Lagging | Maturity |
|------|--------|-----------------|----------|
| [M-12](#8-kpiokr-and-formulas-library) | Data readiness score for AI | Leading | Proxy |
| [M-13](#8-kpiokr-and-formulas-library) | AI inventory coverage | Leading | Emerging |
| [M-14](#8-kpiokr-and-formulas-library) | High-risk AI impact-assessment coverage | Leading | Emerging |

Note: [M-12](#8-kpiokr-and-formulas-library) carries Proxy maturity because no standardized "data readiness for AI" index exists across the industry; the CAIO should define the composite explicitly (dimensions, weights, measurement method) in the data-to-AI joint roadmap and hold it constant to enable trend analysis. [M-13](#8-kpiokr-and-formulas-library) and [M-14](#8-kpiokr-and-formulas-library) are listed here because an accurate AI inventory depends on knowing which data assets each AI system trains or infers on; the full definitions are in Section 8.

**Anti-patterns.**
- Treating data as a pre-condition the data team must resolve before AI work can begin, with no CAIO engagement -- this produces "data is never ready" gridlock; the CAIO must be a joint owner of the data-to-AI dependency, not a downstream consumer.
- Assuming that enterprise data assets are AI-ready by default because they exist in a data warehouse or data lake; unstructured data, training-data lineage, and label quality are distinct problems that require AI-specific investment [[4]](#15-references).
- Re-deriving a full data-governance program inside the AI team in a context where a CDO or CDAO already owns data management; this creates duplication, political friction, and typically a worse outcome than partnership. Reference the data-management standard (ISO/IEC 42001 clause 8.4 on data for AI, by analogy) rather than re-solving the problem.

**Practice drill (30-60 days).** For your five highest-priority planned AI use cases, map each to its required data assets and assess each asset against four readiness dimensions: quality (is it accurate and complete enough for the intended AI task?), lineage (can the model's training or retrieval be traced back to the source?), access (does the AI team have the appropriate approved access, with privacy implications resolved?), and unstructured readiness (for text, image, or audio inputs, is the asset in a form the AI pipeline can consume?). Bring this mapping to the CDO/CDAO as the joint prioritization agenda.

**Try this next week.** Ask the CDO or CDAO: "Which of our planned AI use cases are you most worried about from a data-readiness standpoint, and why?" If they don't have an immediate answer, that is itself a signal that the joint dependency-mapping work has not been done.

---


#### Domain C. AI Governance, Risk, Ethics and Assurance

Domain C is where the CAIO earns trust as a steward rather than an advocate. It covers four interlocking but distinct layers: responsible AI practice and ethics-board stewardship ([C-08](#c-08-responsible-ai-ethics-and-trust)), enterprise AI governance, policy and regulatory fluency ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)), model and AI risk management ([C-10](#c-10-ai-risk-and-model-risk-management)), and AI security and adversarial resilience as a CISO partnership ([C-11](#c-11-ai-security-and-adversarial-resilience)). The disambiguation rule applies throughout: "AI governance" in this domain means the enterprise policy, inventory and assurance layer ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) -- not the model-lifecycle controls ([C-10](#c-10-ai-risk-and-model-risk-management)) and not the security perimeter ([C-11](#c-11-ai-security-and-adversarial-resilience)). Domain C weighs most heavily for A-01 (Governance-and-Risk-Led); it is table stakes for every archetype as regulatory obligations accumulate and boards begin asking harder questions. Metric definitions and formulas are in Section 8; the full regulation catalogue is in Section 11 (cross-reference, do not duplicate here); operating-model benchmarks are in Section 10.

##### C-08 Responsible AI, Ethics and Trust

**Definition.** Operationalizes fairness, transparency, explainability, human oversight and contestability -- aligning with OECD AI Principles [[8]](#15-references) and UNESCO Recommendation on the Ethics of AI [[9]](#15-references) -- so trust is engineered into AI systems through governance machinery, not asserted through marketing.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where responsible AI is the mandate's center of gravity; High for A-02 (Value-and-Transformation-Led), A-03 (Build-and-Technical-Led), and A-04 (CDAO variant), where ethics-washing is the specific named failure mode (Section 13).

| Level | Observable behaviors |
|---|---|
| Practitioner | Applies an existing responsible-AI checklist to a use case; surfaces a fairness or explainability issue in a model-review gate; documents who approved a high-risk deployment. |
| Advanced | Charters and runs an AI ethics board or review committee with real decision rights and a clear escalation path; maps OECD/UNESCO principles [[8]](#15-references)[[9]](#15-references) to the organization's AI development lifecycle; introduces bias testing and explainability requirements into the build process. |
| Expert | Designs contestability and human-override mechanisms into deployed AI systems; produces impact assessments that surface harm across population subgroups; the ethics review is a genuine gate, not a rubber stamp; builds the institutional record that a regulator or Board can read. |
| World-Class | Responsible-AI practice is embedded in engineering culture, not a compliance overlay; the organization's AI systems are auditable and reproducible; third-party auditors find no material gap; the CAIO is cited as a sector reference for trustworthy-AI practice; adjacent C-suite (CLO, CISO, CHRO) treat the ethics function as a credible partner, not a friction point. |

**Evidence signals.** An AI ethics board charter and its decision log; bias-testing results across deployment-lifecycle gates; impact-assessment reports for high-risk systems; explainability documentation (the "why this output" record); a human-override and contestability workflow; third-party audit outcomes; published transparency reports or public AI use-case inventories.

**KPIs/OKRs.**
- [M-11](#8-kpiokr-and-formulas-library) AI incident rate (count of harmful or non-compliant outputs per period) -- lagging; Emerging maturity. The primary audit signal.
- [M-14](#8-kpiokr-and-formulas-library) High-risk AI impact-assessment coverage (% of high-risk systems with a completed, current assessment) -- leading; Emerging maturity. Keeps the pipeline visible.
- [M-17](#8-kpiokr-and-formulas-library) Control conformance to AI framework (% of NIST AI RMF / ISO 42001 controls implemented and evidenced [[1]](#15-references)[[4]](#15-references)) -- lagging; Emerging maturity. Shows the governance architecture is real.

**Anti-patterns.** Publishing a principles document that reaches no engineer (ethics-washing); treating the AI ethics board as a post-hoc communications function rather than a pre-deployment gate; outsourcing fairness decisions to the model vendor without reviewing the outputs.

**Practice drill.** For 30 to 45 days, attend one AI model-review or deployment-approval meeting per week as an observer; assess whether responsible-AI criteria were applied, documented, and enforced -- not just mentioned.

**Try this next week.** Pick one deployed AI system that touches a high-stakes decision (hiring, lending, clinical, benefits) and ask: who could contest an output from this system, and how? If the answer is unclear, you have found your first design gap.

---

##### C-09 AI Governance, Policy and Regulatory Fluency

**Definition.** Runs enterprise AI governance -- the NIST AI RMF Govern function [[1]](#15-references), ISO/IEC 42001 AIMS [[4]](#15-references), the AI use policy, the AI inventory and registry, and decision-rights allocation across the business -- while maintaining operational fluency in the legal landscape the enterprise operates under: EU AI Act provider and deployer obligations [[14]](#15-references), US state and sectoral regimes, IP and privacy overlaps. The full regulation catalogue lives in Section 11 and is cross-referenced, not duplicated, here.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where this is the primary mandate; High for A-04 (CDAO variant), whose consolidated remit spans the data and AI policy layers; Medium for A-02 and A-03, who must still meet obligations but lead from value or build and rely on [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) expertise.

| Level | Observable behaviors |
|---|---|
| Practitioner | Maintains an AI inventory for an owned function; applies the organization's AI use policy to a project; maps a use case to a regulatory tier. |
| Advanced | Operates the enterprise AI registry as a living record; assigns risk tiers under NIST AI RMF [[1]](#15-references) and ISO/IEC 42001 [[4]](#15-references) consistently; translates EU AI Act deployer obligations [[14]](#15-references) and US sectoral requirements into internal controls; maintains a regulatory horizon calendar. |
| Expert | Designs and runs the full enterprise AI governance architecture (policy, registry, decision rights, review cadence); achieves ISO/IEC 42001 AIMS certification or a Board-accepted equivalent; maintains demonstrable regulatory readiness before obligations become enforcement; negotiates AI IP and data-processing terms with legal fluency. |
| World-Class | The enterprise AI governance program is a strategic differentiator and a regulator-trusted reference; the CAIO anticipates regulatory evolution -- EU AI Act Digital Omnibus timeline changes [[15]](#15-references), new state regimes like Colorado SB 26-189 [[18]](#15-references) -- and moves the enterprise ahead of them; public-sector peers and industry bodies cite the organization's governance architecture as a benchmark. |

**Evidence signals.** The enterprise AI inventory and tiering record; the AI use policy and its version history; NIST AI RMF Govern-function outputs or ISO/IEC 42001 certification [[1]](#15-references)[[4]](#15-references); impact-assessment coverage for high-risk AI; regulatory readiness assessments and audit outcomes; Board and audit-committee AI-governance briefings; contract terms for AI data processing and IP.

**KPIs/OKRs.**
- [M-13](#8-kpiokr-and-formulas-library) AI inventory coverage (% of AI systems in use registered in the enterprise registry) -- leading; Emerging maturity. The foundational governance signal; you cannot govern what you cannot see.
- [M-14](#8-kpiokr-and-formulas-library) High-risk AI impact-assessment coverage (% of high-risk AI systems with a completed, current assessment) -- leading; Emerging maturity. Cross-referenced with [C-08](#c-08-responsible-ai-ethics-and-trust).
- [M-17](#8-kpiokr-and-formulas-library) Control conformance to AI framework (% of applicable NIST AI RMF / ISO 42001 controls implemented and evidenced [[1]](#15-references)[[4]](#15-references)) -- lagging; Emerging maturity. Shows the architecture is live, not documented.
- [M-18](#8-kpiokr-and-formulas-library) Regulatory readiness coverage (% of in-scope AI systems meeting their mapped regulatory obligations) -- lagging; Emerging maturity. The enforcement-readiness signal. Flag each system against EU AI Act article/tier and the relevant US sectoral regime.

**Anti-patterns.** An AI inventory that lasts the audit cycle and then stagnates; treating regulatory fluency as a legal team function the CAIO does not need to own; writing a governance framework to a standard without achieving implementation depth -- the document passes, the practice does not.

**Practice drill.** Over 30 days, pull the enterprise AI inventory and personally classify five uncategorized systems against the EU AI Act risk tiers [[14]](#15-references) and one US sectoral obligation; surface the gaps in writing to the governance committee.

**Try this next week.** Ask: if our regulator requested our AI inventory and supporting documentation today, could we produce it within 48 hours? Identify the one gap that makes the answer "no."

---

##### C-10 AI Risk and Model Risk Management

**Definition.** Tiers AI risk, validates and monitors models, manages drift and evaluation failure, and applies model risk management discipline -- aligned to the AI TRiSM framework [[35]](#15-references) and, in regulated sectors, SR 11-7 by analogy -- to generative and agentic systems whose outputs are probabilistic and context-dependent. This is the model-governance / MLOps layer: distinct from enterprise governance ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) and distinct from security ([C-11](#c-11-ai-security-and-adversarial-resilience)).

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led), where model risk management rigor is a Board expectation; High for A-04 (CDAO variant), whose consolidated remit includes the model-monitoring layer; Medium for A-02 and A-03, where model risk is real but owned through the MLOps partnership with [C-06](#c-06-ai-engineering-mlopsllmops-and-operations).

| Level | Observable behaviors |
|---|---|
| Practitioner | Classifies a model into a risk tier; tracks model performance against a defined threshold; flags a drift event and escalates it with context. |
| Advanced | Maintains a model inventory with validation status and monitoring coverage; runs pre-deployment validation against documented acceptance criteria; applies NIST AI RMF Map/Measure functions [[1]](#15-references) and ISO/IEC 23894 risk-management guidance [[5]](#15-references) to new deployments; detects and remediates drift within a target window. |
| Expert | Designs the model-risk management program end to end -- tiering, validation gates, monitoring cadence, incident response -- for both predictive and generative/agentic models; extends SR 11-7 principles [[1]](#15-references) by analogy to LLM and agentic systems; the risk program satisfies the Board's risk committee and an external auditor. |
| World-Class | Model risk management is an embedded, automated discipline -- drift detection triggers remediation without manual escalation; the organization publishes model-risk governance practices that regulators and peers reference; the CAIO and CRO co-own a unified AI risk taxonomy that the Board uses for enterprise risk reporting. |

**Evidence signals.** The model inventory with tiering and validation status; validation reports and their sign-off trail; model-monitoring dashboards (drift, accuracy degradation, anomaly rates); incident logs for model failures; a documented remediation-and-retraining cadence; AI risk reporting into the Board's risk committee; alignment artifacts with NIST AI RMF or ISO/IEC 23894 [[1]](#15-references)[[5]](#15-references).

**KPIs/OKRs.**
- [M-15](#8-kpiokr-and-formulas-library) Model risk coverage (% of in-scope models that are validated and under active monitoring) -- leading; Emerging maturity. The foundational model-risk signal.
- [M-16](#8-kpiokr-and-formulas-library) Drift detection and remediation rate (% of monitored models where drift is detected and remediated within the target time) -- leading; Emerging maturity. Operational discipline, not just detection.
- [M-11](#8-kpiokr-and-formulas-library) AI incident rate (count of AI incidents per usage period) -- lagging; Emerging maturity. The outcome signal for the model-risk program; rising incidents with stable coverage means the validation gate has gaps.

**Anti-patterns.** Treating model validation as a one-time pre-launch activity rather than a continuous monitoring function; applying SR 11-7 verbatim to generative models without adapting the framework to probabilistic outputs and context sensitivity; measuring only model accuracy in isolation while fairness and adversarial robustness go unmonitored.

**Practice drill.** For 45 to 60 days, review one monitored model's performance dashboard each week; assess whether the drift signal, threshold, and remediation trigger are calibrated to the actual business consequence of a bad output -- not just a statistical threshold.

**Try this next week.** Pick your highest-business-impact AI model and ask: what is the detection-to-remediation time when it drifts? If the answer is "we would find out from the business," the monitoring is not production-grade.

---

##### C-11 AI Security and Adversarial Resilience

**Definition.** Defends AI systems against prompt injection, data poisoning, and model and tool supply-chain attack -- using OWASP Top 10 for LLM Applications [[11]](#15-references), OWASP Top 10 for Agentic AI Applications [[12]](#15-references), and MITRE ATLAS adversarial AI tactics [[13]](#15-references) as the primary threat frameworks -- as a CISO partnership, not a re-derived security program. The CAIO/CISO boundary is set in Section 2: the CISO owns the enterprise security posture; the CAIO ensures AI-specific threat modeling is embedded in that posture and that AI development teams understand the AI attack surface.

**Archetype weighting.** Very High for A-01 (Governance-and-Risk-Led) and A-03 (Build-and-Technical-Led), where the AI attack surface is central to the mandate; High for A-04 (CDAO variant); Medium for A-02 (Value-and-Transformation-Led). Agentic systems sharply raise the security weight regardless of archetype -- an autonomous agent with tool access and memory presents a qualitatively different attack surface than a batch prediction model.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies prompt injection and data-poisoning risks in a project review; escalates an AI-specific security gap to the CISO team; reads a MITRE ATLAS case study [[13]](#15-references) and maps it to an internal system. |
| Advanced | Incorporates AI threat modeling into the AI development lifecycle gate; applies OWASP LLM and agentic top-ten risks [[11]](#15-references)[[12]](#15-references) to deployment decisions; co-owns the AI-specific red-team exercise with the CISO; tracks open AI security findings to remediation. |
| Expert | Designs the AI security testing program -- adversarial probing, red-teaming, supply-chain review for foundation models and third-party AI APIs -- jointly with the CISO; establishes AI-specific incident-response playbooks; governs the foundation-model and tool supply chain for security assurance requirements; models the security implication of moving from batch prediction to autonomous agents [[12]](#15-references)[[13]](#15-references). |
| World-Class | The CAIO-CISO partnership produces an AI threat model that is current, evidence-based, and integrated into the enterprise security program; AI red-team findings drive model architecture decisions and supply-chain contract terms; the organization's AI security posture is a Board-reported control, not a footnote; the CAIO is a recognized voice on agentic-AI security at sector or industry level. |

**Evidence signals.** AI-specific threat model documents; red-team and adversarial-testing reports for LLM and agentic deployments; AI security test coverage metrics (% of AI systems with current adversarial testing); supply-chain security assurance documentation for foundation models and third-party AI APIs; AI-specific incident-response playbooks and tabletop exercise records; joint CAIO-CISO governance artefacts; Board-level AI security reporting. [Volatile - verified June 2026, reverify before use: OWASP LLM and agentic top-ten lists are updated; MITRE ATLAS technique catalogue evolves; reverify current threat landscape.]

**KPIs/OKRs.**
- [M-19](#8-kpiokr-and-formulas-library) AI security test coverage (% of AI systems with current red-team / adversarial testing against the AI threat model) -- leading; Emerging maturity. The pipeline health signal.
- [M-20](#8-kpiokr-and-formulas-library) AI security incident response time (mean time to detect and respond to AI-specific security incidents: prompt injection, data poisoning, model exfiltration) -- lagging; Proxy maturity. The operational outcome.
- [M-11](#8-kpiokr-and-formulas-library) AI incident rate (count of AI incidents per period, security-origin subset) -- lagging; Emerging maturity. Cross-referenced with [C-08](#c-08-responsible-ai-ethics-and-trust) and [C-10](#c-10-ai-risk-and-model-risk-management) for the full incident picture.

**Anti-patterns.** Treating AI security as identical to application security without adapting controls to probabilistic, prompt-driven systems; leaving foundation-model and API supply-chain security entirely to the vendor's trust-and-safety team; running a red-team exercise on batch models but not on agentic deployments where the attack surface is materially larger.

**Practice drill.** Over 30 to 45 days, sit in on one CISO-led threat-modeling or red-team session per month; bring the OWASP LLM or agentic top-ten list [[11]](#15-references)[[12]](#15-references) and ask whether the AI-specific attack vectors are on the scope.

**Try this next week.** Map your three most critical AI systems -- especially any autonomous agents -- to the OWASP agentic top-ten risk categories [[12]](#15-references); note which risks have a current control and which do not. Share the gap list with your CISO.

---

#### Domain D. Leadership, Talent, Change and Operating Model

Domain D is the CAIO's organizational mandate: building the scarce AI talent base and organization-wide literacy that make adoption possible ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement)), leading the human side of AI transformation -- culture, workforce anxiety, and the adoption disciplines that turn deployed AI into durable change ([C-13](#c-13-change-leadership-and-ai-adoption)), and choosing and running the AI operating model while governing the foundation-model, platform, and third-party supply chain ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)). These three competencies are deeply interdependent: the right operating model ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)) shapes who gets hired and how literacy scales ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement)), and both fail without the change leadership that earns the workforce ([C-13](#c-13-change-leadership-and-ai-adoption)). Domain D weights steadily across all four archetypes but shifts emphasis: A-02 (Value-and-Transformation-Led) weights change leadership most; A-03 (Build-and-Technical-Led) weights engineering talent and supply-chain governance most; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most. Operating-model benchmarks live in Section 10 (cross-reference, do not duplicate here); metric definitions are in Section 8.

##### C-12 AI Talent, Literacy and Workforce Enablement

**Definition.** Wins scarce AI talent -- ML engineers, AI product managers, safety/ethics specialists, and the generalist AI-fluent workforce -- while building organization-wide AI literacy at scale, including fulfilling the EU AI Act Article 4 obligation to provide appropriate AI literacy training to those who operate or oversee AI systems [[14]](#15-references). Role redesign, upskilling pathways, and responsible AI practice are the mechanisms; the talent market context is set in Section 9.

**Archetype weighting.** High across all four archetypes; A-02 (Value-and-Transformation-Led) weights organization-wide literacy and adoption-enabling training most; A-03 (Build-and-Technical-Led) weights deep technical talent -- ML engineers, AI platform engineers, evaluation specialists -- most; A-04 (CDAO variant) weights data-and-AI talent as a consolidated pipeline.

| Level | Observable behaviors |
|---|---|
| Practitioner | Delivers a role-appropriate AI literacy module to a team; contributes to one AI job description with realistic, current requirements; tracks a small AI-talent pipeline. |
| Advanced | Designs and runs a tiered AI literacy program -- end-user, practitioner, and builder tracks -- with completion tracking and EU AI Act Article 4 coverage [[14]](#15-references); builds and maintains a talent pipeline for critical AI roles; partners with the CHRO on AI-role design and compensation benchmarking for a market where supply is tight. |
| Expert | Drives organization-wide AI literacy coverage with measurable behavior change (not just training completions); designs career pathways that retain scarce AI talent without requiring constant salary escalation; enables the workforce to use AI safely and well in redesigned roles; the Article 4 obligation is met with documented evidence [[14]](#15-references), not a checkbox. |
| World-Class | AI literacy is a demonstrated competitive advantage -- the enterprise can adopt new AI capabilities faster than peers because the workforce is genuinely ready; critical AI talent is retained through career development, not just compensation; the CAIO's workforce-enablement model is cited by peers and analysts as a reference [[34]](#15-references); workforce trust in AI tools is reflected in satisfaction and adoption metrics. |

**Evidence signals.** AI literacy training completion by role track with EU AI Act Article 4 coverage documentation [[14]](#15-references); literacy assessment outcomes and behavior-change measures (not just completion rates); AI talent fill and retention data; role-redesign documentation and CHRO partnership artifacts; employee AI-tool satisfaction and adoption rates; talent benchmark analysis against the external market.

**KPIs/OKRs.**
- [M-21](#8-kpiokr-and-formulas-library) AI literacy coverage (% of in-scope workforce completing role-appropriate AI literacy training -- supports EU AI Act Article 4 [[14]](#15-references)) -- leading; Emerging maturity. The reach signal; pair with a quality or behavior-change measure to avoid gaming.
- [M-22](#8-kpiokr-and-formulas-library) AI talent fill and retention rate (combined fill rate of priority AI roles and retention of critical AI talent) -- lagging; Proxy maturity. The talent-supply signal; Proxy because AI-specific roles are still evolving in definition.
- [M-23](#8-kpiokr-and-formulas-library) AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. Connects literacy to adoption confidence; cross-referenced with [C-13](#c-13-change-leadership-and-ai-adoption).

**Anti-patterns.** Counting training completions as a proxy for AI literacy without measuring whether the behavior changed; designing AI-literacy programs as one-size-fits-all when an ML engineer and a finance manager need fundamentally different content; treating EU AI Act Article 4 [[14]](#15-references) as a compliance checkbox rather than an opportunity to build genuine capability.

**Practice drill.** Over 30 days, attend one AI literacy session as a participant (not a presenter); assess whether the content is accurate, role-relevant, and actionable for the audience in the room -- and where it falls short.

**Try this next week.** Ask five employees in non-technical roles what they understand about how the AI tools they use make decisions. The answers will tell you whether your literacy program is changing behavior or just filling a completion report.

---

##### C-13 Change Leadership and AI Adoption

**Definition.** Leads the human side of AI -- managing workforce fear and the automation and job-redesign conversation honestly, building the cultural readiness and psychological safety that allow experimentation, and applying the operating disciplines (reinforcement, measurement, feedback loops) that turn deployed AI into durable adoption. Product-side adoption design lives in [C-03](#c-03-ai-product-management-and-experimentation); this competency owns the organizational change capacity.

**Archetype weighting.** Very High for A-02 (Value-and-Transformation-Led), where adoption is where the mandate is won or lost; High for A-01 (Governance-and-Risk-Led) and A-04 (CDAO variant), where trust and legitimacy enable governance to function; Medium for A-03 (Build-and-Technical-Led), where the focus is on engineering culture and less on enterprise-wide adoption.

| Level | Observable behaviors |
|---|---|
| Practitioner | Identifies the adoption blockers for a specific AI deployment (fear, skill gap, incentive mismatch, unclear workflow); runs a structured listening session with the affected team; communicates AI capabilities and limitations honestly. |
| Advanced | Designs a change program for an AI deployment that addresses the workforce-fear and automation-conversation explicitly, not euphemistically; measures adoption beyond launch-day usage (active, recurring use); builds feedback loops so AI tools improve from user input rather than user workarounds. |
| Expert | Creates the organizational conditions for AI experimentation and productive failure -- psychological safety, clear escalation, no blame for flagging a bad AI output; manages the automation conversation at scale with candor about role redesign; the change capacity the CAIO builds allows the enterprise to adopt successive AI waves without repeated crisis. |
| World-Class | AI adoption is culturally embedded -- the workforce actively surface improvement opportunities rather than waiting for the CAIO to push; workforce trust in AI tools is a Board-reported strategic asset, not an HR metric [[32]](#15-references)[[33]](#15-references); the CAIO's approach to the automation and displacement conversation is cited as a model of transparent, human-centered leadership. |

**Evidence signals.** AI adoption and active-usage metrics beyond launch; user-satisfaction and trust survey results; documented workforce listening and feedback sessions; change-program design documents including the automation-conversation playbook; psychological-safety assessments for AI-adjacent teams; usage patterns showing sustained, deepening engagement rather than declining post-launch; CEO and Board confidence in the AI adoption trajectory.

**KPIs/OKRs.**
- [M-05](#8-kpiokr-and-formulas-library) AI adoption / active-usage rate (% of target users actively using a deployed AI capability over a defined period) -- leading; Emerging maturity. The primary adoption signal; track cohort curves, not point-in-time snapshots.
- [M-23](#8-kpiokr-and-formulas-library) AI tool user satisfaction (user-reported satisfaction or trust with deployed AI tools, survey index) -- lagging; Proxy maturity. The trust signal; cross-referenced with [C-12](#c-12-ai-talent-literacy-and-workforce-enablement).
- [M-21](#8-kpiokr-and-formulas-library) AI literacy coverage (% of in-scope workforce completing role-appropriate literacy training [[14]](#15-references)) -- leading; Emerging maturity. Cross-referenced with [C-12](#c-12-ai-talent-literacy-and-workforce-enablement); literacy is the prerequisite for adoption.

**Anti-patterns.** Measuring adoption by launch-day activation while active usage declines within 30 days; running the automation conversation as a communications exercise rather than a genuine dialogue (announcing job safety without redesigning roles); treating psychological safety as a soft topic and failing to build the structural conditions -- clear escalation, no blame for surfacing errors -- that make it real.

**Practice drill.** For 30 days, hold one structured listening session per week with a team actively using an AI tool; ask specifically: what worries you about this tool, what would make it more trustworthy, and what would happen to your work if it disappeared tomorrow?

**Try this next week.** Find the AI deployment in your portfolio with the highest day-one activation rate and check its active-usage rate 60 days later. If the gap is large, your adoption program starts after launch, not before it.

---

##### C-14 AI Operating Model, Vendor and Supply-Chain Management

**Definition.** Chooses and runs the AI operating model -- centralized AI CoE, federated, hub-and-spoke, or hybrid -- with clear RACI and a funding model that can survive budget pressure, while governing the foundation-model, platform and third-party AI supply chain: open vs. closed model tradeoffs, lock-in exposure, contractual AI-specific terms (data processing, IP, acceptable use, model access). The design-pattern trade-offs and benchmarks live in Section 10 and are cross-referenced, not duplicated, here.

**Archetype weighting.** High across all four archetypes; A-04 (CDAO variant) weights the consolidated data-and-AI operating model most -- the data governance and AI delivery functions share the same structure and funding; A-03 (Build-and-Technical-Led) weights the model and platform supply chain most, given the build-vs-buy frontier is a primary leadership decision; A-01 and A-02 both weight operating-model design as the structural enabler of governance and adoption respectively.

| Level | Observable behaviors |
|---|---|
| Practitioner | Documents the current AI operating model (who decides, who builds, who funds) for a function; identifies a vendor lock-in risk in an existing AI contract; escalates a supply-chain dependency concern. |
| Advanced | Evaluates centralized vs. federated vs. hub-and-spoke design against the enterprise's maturity, risk tolerance and speed requirements [[29]](#15-references); designs the RACI for the AI function with clear boundaries to engineering, data, product and the CISO; reviews AI vendor contracts for data-processing, IP and model-access terms; benchmarks the operating model against documented peer practice [[46]](#15-references). |
| Expert | Runs the chosen AI operating model with a transparent funding model the CFO and business-unit leaders trust; manages the foundation-model supply chain -- evaluating open vs. closed tradeoffs with a documented rationale, managing API concentration risk, and holding vendors to contractual AI-specific obligations; operates the model across a change of architecture (e.g. moving from managed API to self-hosted foundation model) without service disruption. |
| World-Class | The AI operating model is a strategic advantage -- enabling the enterprise to adopt new capabilities faster than peers, absorbing AI market volatility (model deprecations, pricing changes, new open models) without crisis; the CAIO's vendor governance program is a benchmark for supply-chain risk management [[29]](#15-references); the Board receives an annual AI operating-model review that covers structural design, funding, and supply-chain concentration, not just project status. |

**Evidence signals.** The AI operating model design document with RACI and funding model; governance-committee records showing decision-rights clarity; AI vendor contract terms (data processing, IP, acceptable use, model access) and review records; foundation-model and API dependency mapping (concentration risk); a supply-chain assurance record covering open and closed model options; annual Board or audit-committee operating-model review; benchmarking against peer operating-model practice [[46]](#15-references)[[29]](#15-references)[[47]](#15-references).

**KPIs/OKRs.**
- [M-09](#8-kpiokr-and-formulas-library) Inference unit cost / cost-per-task (fully loaded cost of AI per unit of business work, including foundation-model API costs) -- leading; Emerging maturity. The FinOps for AI signal; tracks operating-model cost efficiency and surfaces vendor-pricing exposure.
- [M-04](#8-kpiokr-and-formulas-library) AI portfolio return / payback (risk-adjusted return or payback period of the active AI investment book) -- lagging; Proxy maturity. Shows whether the operating model is delivering portfolio-level returns, not just individual-use-case wins.
- [M-13](#8-kpiokr-and-formulas-library) AI inventory coverage (% of AI systems registered in the enterprise registry) -- leading; Emerging maturity. Cross-referenced with [C-09](#c-09-ai-governance-policy-and-regulatory-fluency); the operating model cannot govern what it cannot see.
- [M-01](#8-kpiokr-and-formulas-library) AI use-case-to-production conversion rate (% of initiated use cases reaching sustained production) -- leading; Emerging maturity. The throughput signal; a low rate often points to an operating-model bottleneck, not just a technical one.

**Anti-patterns.** Choosing a federated operating model because it requires less central authority, then discovering that neither governance nor capability scales; treating the foundation-model and API supply chain as a technology procurement decision rather than a strategic dependency requiring Board-level visibility; building an operating model for the AI environment of 2024 without designing in the flexibility to absorb the model-market volatility of 2025 and beyond.

**Practice drill.** Over 45 to 60 days, map every foundation-model and third-party AI API the enterprise uses, its business criticality, and the contractual protections (notice period on deprecation, data-processing terms, pricing-change clauses); identify the three highest concentration risks and bring them to the next governance review.

**Try this next week.** Ask your CFO and two business-unit leaders this question: if you had to explain our AI operating model to the Board today -- who decides, who builds, who funds, and who governs risk -- could you? If the answers differ materially, you have a clarity gap.

---


### 5) Crosswalk Tables

These tables map the 14 competencies (C-01 to C-14) to four external reference families. Because the Chief AI Officer is an emergent role, the families are weighted unusually: Table A (AI standards and regulation) is the anchor and carries the evidentiary weight, while Tables B, C and D (executive-search and analyst writing) are deliberately thinner and read as supporting context. They let a CAIO, a CHRO, a General Counsel and a board connect this framework to the standards their organization must already meet and to the leadership instruments it may license.

Integrity protocol (Protocol 0.4, adapted for an emergent role): we map ONLY to publicly documented structure (NIST AI RMF functions, ISO/IEC 42001 clauses and Annex A controls, EU AI Act roles and tiers, OWASP and MITRE ATLAS categories, named Korn Ferry factors, published search-firm and Gartner constructs) and reproduce no proprietary competency definitions, full control lists, scoring rubrics, survey datasets, or verbatim model text. Each mapped cell carries a one-line note, a Confidence rating (High, Med, Low), and a provenance tag: `[Public-documented]` where the cited source publicly describes that structure, or `[Inferred]` for a reasoned alignment (including adjacent-role proxies, whose proxy nature is stated in the note) beyond explicit public text. Confidence and tag are independent. For this role we default to Medium or Low confidence and reserve High for mappings to explicit published structure; where a family's relevant structure is not publicly verifiable, the cell reads "no public basis" rather than an invented label.

#### Table A: Competency to AI standards and regulation (the anchor; most rigorous)

This is the anchor crosswalk and is built first and most rigorously: every target is an openly published structure. Cells name the relevant construct: NIST AI RMF functions (Govern, Map, Measure, Manage) [[1]](#15-references); ISO/IEC 42001 AI-management-system clauses and Annex A controls [[4]](#15-references); EU AI Act obligations, provider/deployer roles and risk tiers [[14]](#15-references); the OECD AI Principles [[8]](#15-references); and, for the security competency ([C-11](#c-11-ai-security-and-adversarial-resilience)), OWASP Top 10 for LLM and agentic applications [[11]](#15-references)[[12]](#15-references) and MITRE ATLAS [[13]](#15-references). We name the function, clause family, role or category, not every control object, to stay within fair use. Regulatory dates move on a timescale of months, so the EU AI Act mapping is structural (roles and tiers) rather than date-specific; confirm the current application calendar against Section 11 before relying on a date.

| Competency | AI standard / regulation construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | NIST AI RMF Govern and Map functions [[1]](#15-references); ISO/IEC 42001 leadership and AI-policy clauses [[4]](#15-references); OECD AI Principle of investing in an AI ecosystem [[8]](#15-references) | Enterprise AI strategy and posture sit in Govern/Map and the AIMS leadership clauses. | High | [Public-documented] |
| [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | NIST AI RMF Measure and Manage functions [[1]](#15-references); ISO/IEC 42001 performance-evaluation and improvement clauses [[4]](#15-references) | Value realization and portfolio prioritization map to Measure/Manage and AIMS performance evaluation. | Med | [Public-documented] |
| [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | NIST AI RMF Map and Measure functions [[1]](#15-references); ISO/IEC 42001 Annex A controls for AI system impact and data [[4]](#15-references) | Problem framing and eval-driven development map to Map (context) and Measure (evaluation). | Med | [Public-documented] |
| [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | NIST AI RMF Govern (accountability, roles, transparency) [[1]](#15-references); OECD AI Principle of transparency and explainability [[8]](#15-references) | Board and executive communication maps to Govern's accountability/transparency outcomes; per-competency link is reasoned. | Med | [Inferred] function named, per-competency link inferred |
| [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency and Architecture | NIST AI RMF Map and Measure functions [[1]](#15-references); ISO/IEC 42001 Annex A controls for AI system lifecycle and resources [[4]](#15-references) | Technical fluency, architecture and evals map to Map (system context) and Measure (evaluation). | Med | [Public-documented] |
| [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | NIST AI RMF Manage and Measure functions [[1]](#15-references); ISO/IEC 42001 Annex A operation, monitoring and lifecycle controls [[4]](#15-references) | MLOps/LLMOps, observability and cost discipline map to Manage and the AIMS operation controls. | High | [Public-documented] |
| [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | NIST AI RMF Map function (data and provenance) [[1]](#15-references); ISO/IEC 42001 Annex A data-management and data-quality controls [[4]](#15-references) | Data foundations and readiness map to Map's data/provenance categories and the AIMS data controls; a CDO/CDAO partnership. | Med | [Public-documented] |
| [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | OECD AI Principles (human-centred values, fairness, transparency, accountability) [[8]](#15-references); NIST AI RMF Govern function (TEVV culture, human oversight) [[1]](#15-references) | Responsible AI, ethics and human oversight map directly to the OECD values-based principles and Govern. | High | [Public-documented] |
| [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | NIST AI RMF Govern function [[1]](#15-references); ISO/IEC 42001 AI management system (full clause set) [[4]](#15-references); EU AI Act provider/deployer obligations and risk tiers [[14]](#15-references) | Enterprise AI governance, policy and regulatory fluency map to Govern, the AIMS clauses, and the AI Act's role and tier obligations. | High | [Public-documented] |
| [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | NIST AI RMF Measure and Manage functions [[1]](#15-references); ISO/IEC 42001 Annex A controls for impact assessment, verification and validation [[4]](#15-references); EU AI Act high-risk risk-management duties [[14]](#15-references) | AI and model risk management (tiering, validation, drift, monitoring) map to Measure/Manage and the AI Act's high-risk risk-management system. | High | [Public-documented] |
| [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | OWASP Top 10 for LLM Applications and for Agentic AI [[11]](#15-references)[[12]](#15-references); MITRE ATLAS adversarial-AI tactics and techniques [[13]](#15-references); NIST AI RMF Manage function (security and resilience) [[1]](#15-references) | AI security and adversarial resilience map to the OWASP LLM/agentic risk lists and ATLAS; a CISO partnership. | High | [Public-documented] |
| [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | EU AI Act Article 4 AI-literacy obligation [[14]](#15-references); NIST AI RMF Govern function (workforce, roles, training) [[1]](#15-references) | AI talent, literacy and workforce enablement map to the AI Act Article 4 literacy duty and Govern's workforce categories. | High | [Public-documented] |
| [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | NIST AI RMF Govern function (culture, accountability) [[1]](#15-references); OECD AI Principle of human-centred values and well-being [[8]](#15-references) | Change leadership and adoption map to Govern's organizational-culture outcomes and the OECD human-centred principle; per-competency link is reasoned. | Med | [Inferred] function named, per-competency link inferred |
| [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | ISO/IEC 42001 Annex A controls for third-party and supplier AI resources [[4]](#15-references); NIST AI RMF Manage function (third-party risk) [[1]](#15-references); EU AI Act value-chain and provider/deployer duties [[14]](#15-references) | AI operating model, vendor and supply-chain management map to the AIMS supplier controls, Manage's third-party risk, and the AI Act value-chain duties. | Med | [Public-documented] |

*Load-bearing citations:* [[1]](#15-references), [[4]](#15-references), [[14]](#15-references), [[8]](#15-references), [[11]](#15-references).

#### Table B: Competency to Korn Ferry Leadership Architect (public structure)

Korn Ferry publicly describes the Leadership Architect as 38 competencies in 12 clusters and 4 factors (Thought, Results, People, Self), plus career stallers and stoppers [[43]](#15-references). We map at the public factor level only: the four factor names are public, but the cluster labels and the proprietary competency definitions are gated and not reproduced. The instrument is general leadership architecture, not a CAIO model, so the AI specificity of each competency is our reading, not stated in a public document; mapped cells are therefore [Inferred] for AI fit even though the factor structure itself is public. Where the public structure does not support a competency-specific mapping, the cell reads "no public basis".

| Competency | Korn Ferry factor (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | Thought factor | AI strategy and conceptual judgment sit in the Thought factor. | Med | [Inferred] vendor names factors only; AI fit inferred |
| [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | Results factor | Value realization and portfolio outcomes align to Results. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | Thought, Results | Product framing plus conversion of pilots to outcomes spans both factors. | Low | [Inferred] split across two factors, AI fit inferred |
| [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | People factor | Executive influence and trust-building map to the People factor. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency and Architecture | Thought factor | Technical and architectural judgment sits in the Thought factor. | Low | [Inferred] general factor; AI/agentic specificity not in public structure |
| [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | Results factor | Resilient, cost-efficient AI operations align to Results. | Low | [Inferred] factor fit, no public CAIO crosswalk |
| [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | no public basis | Data-foundation readiness is not addressed by the public factor structure at a CAIO-specific level. | n/a | no public basis |
| [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | Self, People | Responsible-AI ethics and trust-building span the Self (values, integrity) and People factors. | Low | [Inferred] split across two factors, AI ethics not in public structure |
| [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | Results, Self | Governance accountability and personal integrity span Results and Self. | Low | [Inferred] split across two factors, AI fit inferred |
| [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | no public basis | AI/model risk management has no CAIO-specific anchor in the public factor structure. | n/a | no public basis |
| [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | no public basis | AI security and adversarial resilience are not addressed by the public factor structure. | n/a | no public basis |
| [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | People factor | Winning talent and building literacy map to the People factor. | Med | [Inferred] factor fit, no public CAIO crosswalk |
| [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | People, Self | Leading the human side of change spans People (others) and Self (composure under change). | Med | [Inferred] split across two factors |
| [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | Results, People | Standing up and running the operating model spans Results and People. | Low | [Inferred] split across two factors, AI fit inferred |

*Load-bearing citations:* [[43]](#15-references).

#### Table C: Competency to Spencer Stuart / Russell Reynolds / Heidrick public CAIO and adjacent-role writing

These houses publish narrative thought leadership, not codified competency models: Spencer Stuart's "The Rise of the Chief Artificial Intelligence Officer" on reporting lines, required attributes and early adoption [[44]](#15-references); the Russell Reynolds systems view on leading through AI transformation and AI-leadership pathways [[45]](#15-references); and the Heidrick & Struggles report on how organizations structure, govern and reward AI leadership [[46]](#15-references). We map to explicit public text where it reaches a competency (`[Public-documented]`) and otherwise to a reasoned reading, including adjacent-role (CDAO / CDO / CTO) proxies whose proxy nature is stated in the note (`[Inferred]`). These are emergent-role proxies, not a rubric; where no public writing reaches a competency the cell reads "no public basis".

| Competency | Search-firm public construct | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | CAIO mandate and AI strategy ownership | Central to the public CAIO framing on mandate, reporting lines and required attributes. | Med | [Public-documented] [[44]](#15-references) |
| [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | Value-and-transformation leadership | AI value creation and transformation feature in the systems-view writing. | Low | [Inferred] recurs in role commentary, not a discrete codified theme |
| [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | no public basis | AI product management and experimentation are not a distinct public search-firm CAIO theme. | n/a | no public basis |
| [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | CAIO reporting lines and executive credibility | Reporting line, executive presence and board credibility are explicit in the public CAIO writing. | Med | [Public-documented] [[44]](#15-references) |
| [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency and Architecture | Technical-credibility attribute of the AI leader | Required technical credibility is part of the public attribute framing; AI/agentic depth is read in. | Low | [Inferred] attribute named, technical depth inferred |
| [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | no public basis | AI engineering and MLOps operations are below the board-level public commentary. | n/a | no public basis |
| [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | Chief Data and AI Officer / CDAO consolidation (adjacent-role proxy) | Data readiness is read through public CDAO/Chief Data and AI Officer structuring; an adjacent-role proxy, not CAIO-specific text. | Low | [Inferred] adjacent-role (CDAO) proxy, rationale stated |
| [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | Responsible-AI and trust expectation of the AI leader | Trust and responsible-AI stewardship recur in the public AI-leadership writing. | Low | [Inferred] implied in role writing, not a discrete theme |
| [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | AI governance and operating-model structuring | How organizations structure and govern AI leadership is explicit in the public reporting. | Med | [Public-documented] [[46]](#15-references) |
| [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | no public basis | AI/model risk management is not a discrete public search-firm theme. | n/a | no public basis |
| [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | no public basis | AI security and adversarial resilience are not addressed in the public search-firm writing. | n/a | no public basis |
| [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | Scarce AI talent and AI-leadership pathways | Winning scarce AI talent and AI-leadership career pathways are explicit in the public writing. | Med | [Public-documented] [[45]](#15-references) |
| [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | Leading through AI transformation | The human side of AI transformation is central to the public systems-view writing. | Med | [Public-documented] [[45]](#15-references) |
| [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | AI operating model, structure and reward | How AI leadership is structured, governed and rewarded (operating models) is explicit in the public reporting. | Med | [Public-documented] [[46]](#15-references) |

*Load-bearing citations:* [[44]](#15-references), [[46]](#15-references), [[45]](#15-references).

#### Table D: Competency to Gartner public AI constructs

Two Gartner constructs are public in framing: AI TRiSM (Trust, Risk and Security Management), publicly described as four capability layers (explainability/ModelOps, AI application security, privacy, and governance) [[35]](#15-references); and Gartner's public research and press on AI leadership and the CDAO's ownership of AI strategy and the operating model [[47]](#15-references). We map to the named public layers and constructs only and reproduce no Gartner figures, forecasts (e.g. the AI TRiSM adoption forecast, which would need a separate [UNVERIFIED] tag) or gated research. The CDAO-strategy construct is an adjacent-role proxy for several CAIO competencies; its proxy nature is stated in the note.

| Competency | Gartner construct (public) | Note | Confidence | Tag |
|---|---|---|---|---|
| [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | CDAO ownership of AI strategy and operating model (adjacent-role proxy) | AI strategy ownership maps to the public CDAO-strategy finding, used as a CAIO proxy. | Med | [Inferred] adjacent-role (CDAO) proxy, public construct |
| [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | CDAO ownership of the AI operating model (adjacent-role proxy) | Value and portfolio ownership maps to the public operating-model finding; an adjacent-role proxy. | Low | [Inferred] adjacent-role (CDAO) proxy, link inferred |
| [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | no public basis | No named public Gartner AI construct maps cleanly to product management and experimentation. | n/a | no public basis |
| [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | no public basis | Board and executive communication is not a discrete named public Gartner AI construct. | n/a | no public basis |
| [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency and Architecture | AI TRiSM: explainability / ModelOps layer | Technical fluency and model evaluation align to the public ModelOps/explainability layer. | Med | [Inferred] layer named, per-competency link inferred |
| [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | AI TRiSM: ModelOps layer | MLOps/LLMOps operations align to the public ModelOps capability layer. | Med | [Public-documented] [[35]](#15-references) |
| [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | no public basis | Data foundations are not a distinct named layer of the public AI TRiSM construct. | n/a | no public basis |
| [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | AI TRiSM: explainability layer | Responsible-AI explainability maps to the public explainability capability layer. | Med | [Public-documented] [[35]](#15-references) |
| [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | AI TRiSM: governance layer | Enterprise AI governance aligns to the governance dimension of the public TRiSM framing. | Med | [Public-documented] [[35]](#15-references) |
| [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | AI TRiSM: ModelOps / risk layer | AI and model risk management align to the public ModelOps and risk layers of TRiSM. | Med | [Public-documented] [[35]](#15-references) |
| [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | AI TRiSM: AI application security layer | AI security maps to the public AI-application-security capability layer. | High | [Public-documented] [[35]](#15-references) |
| [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | no public basis | AI talent and literacy are not a named layer of the public AI TRiSM construct. | n/a | no public basis |
| [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | no public basis | Change leadership and adoption are not a discrete named public Gartner AI construct. | n/a | no public basis |
| [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | CDAO ownership of the AI operating model (adjacent-role proxy) | The AI operating model maps to the public CDAO operating-model finding; an adjacent-role proxy. | Med | [Inferred] adjacent-role (CDAO) proxy, public construct |

*Load-bearing citations:* [[35]](#15-references), [[47]](#15-references).

Why the tables are weighted this way: the CAIO is a young, contested role, and none of the executive-search houses or analysts yet publishes a mature, CAIO-specific competency instrument the way Korn Ferry has long published a general Leadership Architect, so Tables B, C and D are necessarily thinner, lean on narrative evidence and adjacent-role proxies, and carry more `[Inferred]` and "no public basis" cells than a CIO or CISO crosswalk would. Table A is the load-bearing crosswalk: NIST AI RMF, ISO/IEC 42001, the EU AI Act, the OECD AI Principles, and (for the security competency) OWASP and MITRE ATLAS are all openly published, so its cells are anchors a CAIO can defend in public and an auditor can check. Treat a "no public basis" cell as an honest gap proper to an emerging role, not a deficiency in the model.

## Part 2 of 3 — Assessment and Metrics

*Sections 6–8*

### 6) Assessment Rubric and Self-Diagnostics

#### 6.1 The 0-4 Proficiency Scale

The rubric uses a five-point scale (0-4) with behavioral anchors. Evaluate yourself against observable outcomes and artifacts, not intentions or plans. Scores are diagnostic, not punitive; honest gaps are the rewarded outcome.

| Level | Label | Behavioral anchor |
|---|---|---|
| **0** | Absent | No demonstrated practice; the competency has not been applied in your current or recent role. |
| **1** | Aware | You understand the domain and can articulate the framework, standards, or approach, but have not yet produced sustained organizational outcomes. |
| **2** | Practitioner | You have applied the competency with real organizational impact in at least one context; outcomes are partially evidenced and repeatable with support. |
| **3** | Advanced | You lead the competency with consistent evidenced outcomes across multiple use cases or cycles; you coach others and the practice holds without your direct involvement. |
| **4** | Expert / World-Class | You produce top-decile outcomes evidenced by board, regulator, or auditor feedback; you advance the field through governance design, operating model innovation, or published practice; the practice is institutionalized. |

Because the CAIO role is young, "World-Class (4)" is anchored in demonstrated outcomes and adjacent-role evidence rather than a settled long-tenured track record. A 4 in this framework signals that you produce the kinds of outcomes AI high performers attribute to the role -- not that a canonical benchmark exists.

#### 6.2 Weighted Scoring Guidance

Score each of the 14 competencies (C-01 to C-14), then compute a weighted composite. Suggested baseline weights for a **blended A-01/A-02** CAIO are shown below. **Weights shift by archetype**: an A-01 (governance-and-risk-led) CAIO should upweight Domain C (C-08 to C-11) and downweight Domain B (C-05 to C-07); an A-03 (build-and-technical-led) should upweight Domain B and downweight Domain C governance; an A-04 (consolidated CDAO) should upweight [C-07](#c-07-data-foundations-and-readiness-for-ai) (data foundations) and [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) (operating model). Adjust before scoring; re-run the composite when the mandate shifts.

> **NOTE:** Archetype-adjusted weights are the CAIO's responsibility to set before the diagnostic, not after. Changing weights post-score to improve the composite is the governance-theater anti-pattern applied to self-assessment.

| Competency | Domain | Baseline weight (blended A-01/A-02) | A-01 adjust | A-03 adjust |
|---|---|---|---|---|
| [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | A | 9% | -1% | -1% |
| [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | A | 8% | -1% | -1% |
| [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | A | 6% | -1% | +1% |
| [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | A | 8% | +1% | -1% |
| [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency | B | 6% | -2% | +3% |
| [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | B | 6% | -2% | +3% |
| [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | B | 5% | -1% | +1% |
| [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | C | 8% | +2% | -1% |
| [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | C | 9% | +3% | -2% |
| [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | C | 8% | +2% | -1% |
| [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | C | 6% | +1% | +1% |
| [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | D | 7% | -1% | 0% |
| [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | D | 7% | -1% | -2% |
| [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | D | 7% | 0% | -1% |

Composite = sum of (score × weight) across all 14 competencies. A composite of 3.0 or above indicates readiness for a board-level CAIO mandate in most enterprise contexts. Below 2.5, identify the three lowest-scored competencies in your highest-weight domain and prioritize them in the 90-day plan (Section 9).

#### 6.3 Heatmap Template

Copy this table into your own document, replace each cell with your score (0-4), and add a fill color (red = 0-1, amber = 2, green = 3-4) for rapid pattern recognition. Share with your CEO, CHRO, or Board sponsor only after adding the archetype-weight adjustment note -- a raw score table without context is easily misread.

| Domain | Competency | Score (0-4) | Priority gap? |
|---|---|---|---|
| **A -- Strategy, Value, Alignment** | [C-01](#c-01-ai-vision-strategy-and-business-alignment) AI Vision, Strategy and Business Alignment | | |
| | [C-02](#c-02-ai-value-realization-and-portfolio-management) AI Value Realization and Portfolio Management | | |
| | [C-03](#c-03-ai-product-management-and-experimentation) AI Product Management and Experimentation | | |
| | [C-04](#c-04-stakeholder-influence-board-and-executive-communication) Stakeholder Influence, Board and Executive Communication | | |
| **B -- Technology, Data, Delivery** | [C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture) AI, ML and Generative/Agentic Technical Fluency | | |
| | [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) AI Engineering, MLOps/LLMOps and Operations | | |
| | [C-07](#c-07-data-foundations-and-readiness-for-ai) Data Foundations and Readiness for AI | | |
| **C -- Governance, Risk, Ethics, Assurance** | [C-08](#c-08-responsible-ai-ethics-and-trust) Responsible AI, Ethics and Trust | | |
| | [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) AI Governance, Policy and Regulatory Fluency | | |
| | [C-10](#c-10-ai-risk-and-model-risk-management) AI Risk and Model Risk Management | | |
| | [C-11](#c-11-ai-security-and-adversarial-resilience) AI Security and Adversarial Resilience | | |
| **D -- Leadership, Talent, Change, Operating Model** | [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) AI Talent, Literacy and Workforce Enablement | | |
| | [C-13](#c-13-change-leadership-and-ai-adoption) Change Leadership and AI Adoption | | |
| | [C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) AI Operating Model, Vendor and Supply-Chain Management | | |

#### 6.4 Gap-to-Goal Plan Template

For each competency where your score is below your target level, complete one row. The 90/180-day plan in Section 9 operationalizes the highest-priority rows.

| Competency | Current score | Target score | Gap in 12 months | Key development action | Evidence artifact to produce | M-IDs to move |
|---|---|---|---|---|---|---|
| (e.g., [C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) | 2 | 4 | +2 | Implement AI inventory and ISO/IEC 42001 AIMS gap assessment | Published AI registry, governance charter | [M-13](#8-kpiokr-and-formulas-library), [M-14](#8-kpiokr-and-formulas-library), [M-17](#8-kpiokr-and-formulas-library) |

#### 6.5 Artifacts to Review

When assessing yourself or a CAIO candidate, request and review the following artifacts. Absence of an artifact is itself a signal.

- **AI strategy and roadmap.** A multi-year document with sequenced bets, a build/buy/partner posture, and a clear value thesis tied to business objectives. ([C-01](#c-01-ai-vision-strategy-and-business-alignment))
- **AI use-case portfolio and business cases.** A managed list of approved use cases with approved business cases, benefits-realization tracking against them, and a production-vs-pilot count. ([C-02](#c-02-ai-value-realization-and-portfolio-management); [M-01](#8-kpiokr-and-formulas-library), [M-02](#8-kpiokr-and-formulas-library))
- **AI inventory / registry.** A current registry of AI systems in use across the enterprise, with owner, risk tier, and regulatory classification. ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency); [M-13](#8-kpiokr-and-formulas-library))
- **AI use policy and governance charter.** A published, enforced AI use policy and governance charter with documented decision rights and accountabilities. ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency))
- **Impact assessments and model documentation.** Completed impact or conformity assessments for high-risk systems; model cards or datasheets for in-scope models. ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency), [C-10](#c-10-ai-risk-and-model-risk-management); [M-14](#8-kpiokr-and-formulas-library))
- **Model monitoring and incident logs.** Evidence that models are actively monitored for drift, performance degradation, and harmful output; a log of AI incidents and their resolution. ([C-10](#c-10-ai-risk-and-model-risk-management), [C-11](#c-11-ai-security-and-adversarial-resilience); [M-11](#8-kpiokr-and-formulas-library), [M-15](#8-kpiokr-and-formulas-library), [M-16](#8-kpiokr-and-formulas-library))
- **Value and adoption reports.** Periodic management reports tying AI adoption rates, workflow integration, and value realized to approved business cases. ([C-02](#c-02-ai-value-realization-and-portfolio-management), [C-03](#c-03-ai-product-management-and-experimentation), [C-13](#c-13-change-leadership-and-ai-adoption); [M-02](#8-kpiokr-and-formulas-library), [M-05](#8-kpiokr-and-formulas-library), [M-06](#8-kpiokr-and-formulas-library))
- **Vendor and model risk assessments.** Third-party and foundation-model supply-chain risk assessments, with contractual provisions and exit plans. ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management))
- **Board and CEO decks.** Recent board or technology-committee AI updates -- look for value, risk, and governance covered in balance, not just progress narratives. ([C-04](#c-04-stakeholder-influence-board-and-executive-communication); [M-24](#8-kpiokr-and-formulas-library))
- **Talent and literacy plans.** A documented AI talent strategy (fill rates, retention, sourcing mix) and an AI literacy program with coverage metrics. ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement); [M-21](#8-kpiokr-and-formulas-library), [M-22](#8-kpiokr-and-formulas-library))

---

### 7) Interview and Reflection Question Bank

The questions below are for structured interviews (hiring, peer review, or board-sponsored assessment) and for private reflection as you develop in role. Each competency's set includes behavioral prompts (what did you actually do), situational prompts (what would you do), and case-based prompts (analyze this scenario). Within each set, the guidance on what a great answer includes and what constitutes a red flag is written for an interviewer; a candidate using these for self-reflection should read the red flags as honest checks on their own instincts.

For evidence, request the artifacts listed in Section 6.5 and map the candidate's answers to them: a great narrative without a supporting artifact is weaker than a moderately articulate answer that can be cross-checked against a real document.

---

#### C-01 AI Vision, Strategy and Business Alignment

**Questions**

1. **(Behavioral)** Walk me through the enterprise AI strategy you most recently authored or co-authored. How did you set the build/buy/partner posture, and how did you demonstrate that the strategy was owned with the business rather than written for it?
2. **(Behavioral)** Describe a time when you had to hold an AI strategy through a significant hype cycle -- a new model capability, a vendor announcement, or a technology wave. How did you decide what to absorb, defer, or ignore, and what happened?
3. **(Situational)** The Board is pushing you to adopt a specific large-language-model platform the CEO saw demonstrated at a conference. Your assessment is that it does not fit the enterprise's current data readiness or risk posture. How do you handle this?
4. **(Situational)** A competitor has announced a dramatic AI transformation. The CEO wants to accelerate the roadmap. How do you assess whether to revise the strategy versus hold the existing sequencing?
5. **(Case)** You have joined an organization with three competing AI initiatives, each owned by a different business unit, no enterprise strategy, and no agreed build/buy/partner posture. What do you do first, and what does a good outcome look like at 90 days?
6. **(Reflection)** What is the hardest trade-off in your current or most recent AI strategy, and who in the business owns the downside if that trade-off goes wrong?

**What a great answer includes.** A concrete strategy artifact with sequenced bets and a stated value thesis, not a capability wish list. Named business stakeholders who co-own the strategy. An explicit build/buy/partner rationale, including what the organization will not do. Evidence of hype-cycle discipline -- what was evaluated and declined. Clear distinction between the AI strategy and the IT or data strategy.

**Red flags.** Strategy described as a technology roadmap with no business ownership. "We adopted [Model X] because it's the market leader" with no fit assessment. A strategy that started with model or platform choice rather than business problem. Inability to name a competency or value bet that was explicitly scoped out. Conflating the CAIO's role with the CTO's product-engineering roadmap or the CIO's infrastructure plan.

**Portfolio of evidence to request.** AI strategy document (dated, versioned); board or CEO deck presenting the strategy; any ROI or feasibility scoring framework used to sequence the portfolio.

---

#### C-02 AI Value Realization and Portfolio Management

**Questions**

1. **(Behavioral)** Tell me about a specific AI use case that you took from pilot to sustained production. What made the difference between scaling and stalling? What was your role versus the business's role?
2. **(Behavioral)** Describe how you have managed a portfolio of AI use cases across risk, ROI, and feasibility. What did your prioritization framework look like, and how did you handle cases that looked good on paper but failed in practice?
3. **(Situational)** You inherit a portfolio of 20 AI pilots, none of which have a current business case or benefits-realization plan. The CEO wants to know which ones are worth continuing. How do you approach this in the first 60 days?
4. **(Situational)** A flagship AI initiative has hit production and usage is flat. The sponsor is satisfied because the model is performing well technically. How do you diagnose whether this is a value-realization problem and what do you do?
5. **(Case)** The CFO challenges you on AI ROI: "We've invested significantly and I can't see it in the numbers." Walk me through how you would construct and defend an AI value case, including the honest limits of attribution.
6. **(Reflection)** What is the most common reason AI use cases fail to scale in organizations you have worked in or observed, and what structural change addresses it?

**What a great answer includes.** Named use cases with production status and business outcomes against the approved case ([M-01](#8-kpiokr-and-formulas-library), [M-02](#8-kpiokr-and-formulas-library)). A portfolio view that includes exits and kills, not just wins. Honest treatment of attribution limits -- what can and cannot be causally linked to AI ([M-03](#8-kpiokr-and-formulas-library)). A process for benefits realization owned by the business sponsor, not only by the AI team. Recognition that "pilot purgatory" [[33]](#15-references) is a structural problem, not a project-management one.

**Red flags.** No examples of AI in sustained production. Benefits stated as impressions or activity metrics (licenses, prompts run) rather than business outcomes. A portfolio described only in terms of models or technology, with no ownership or business-case framing. Claiming precise AI ROI figures without acknowledging attribution difficulty. Treating scaling as solely a technical problem rather than a business-change and adoption problem.

**Portfolio of evidence to request.** AI use-case portfolio document or registry; business cases with pre/post benefits tracking; adoption or usage reports for deployed cases.

---

#### C-03 AI Product Management and Experimentation

**Questions**

1. **(Behavioral)** Describe a product or feature that used AI to embed intelligence into a real business workflow -- not a demo or a standalone tool. How was the problem framed before any model was selected, and how did you design the human-in-the-loop elements?
2. **(Behavioral)** Walk me through your evaluation practice: how do you structure evals for a generative or agentic AI system, and how do you know when a system is ready to deploy versus when it needs more work?
3. **(Situational)** A business unit has built and deployed a generative AI feature with no formal evaluation or oversight. Usage is growing. How do you handle this -- technically and organizationally?
4. **(Situational)** You have an AI-assisted product that users are adopting enthusiastically, but you are seeing signs of over-reliance and skill atrophy. How do you address this in the product design?
5. **(Case)** A healthcare business unit wants to deploy an AI diagnostic assistant to support clinical triage. Walk me through how you would frame the problem, design the human-in-the-loop architecture, and determine a go/no-go criteria.
6. **(Reflection)** Where does the CAIO's responsibility for AI product design end and the product team's begin? How do you maintain discipline on evals and safety without becoming a bottleneck?

**What a great answer includes.** Problem-first framing: business problem stated before model or vendor considered. Concrete eval design: what thresholds were set, who reviewed failures, and how thresholds were set against business risk ([M-07](#8-kpiokr-and-formulas-library)). Human-in-the-loop design that is deliberate -- not a checkbox -- with contestability built in. Adoption metrics tracked alongside quality metrics ([M-05](#8-kpiokr-and-formulas-library)). Evidence that the candidate distinguishes AI product management from conventional product management without understating the differences.

**Red flags.** Starting the story with model selection rather than problem definition. Evals described as "we tested it and it felt right." No human-in-the-loop design for consequential systems. Treating generative AI as deterministic software -- no mention of hallucination, drift, or output variability as product concerns. Conflating the CAIO's role with the CPO's or CTO's product engineering responsibility.

**Portfolio of evidence to request.** Eval frameworks or scorecards; launch criteria documents; adoption and quality dashboards for deployed AI products.

---

#### C-04 Stakeholder Influence, Board and Executive Communication

**Questions**

1. **(Behavioral)** Describe the last time you briefed a Board or technology committee on AI. What did you cover, how did you handle questions about risk and governance, and what was the outcome in terms of decisions or mandate?
2. **(Behavioral)** Tell me about a time you had to manage a senior executive's AI expectations -- either hype (believing AI would do more than it could) or skepticism (dismissing AI value). What did you do and what changed?
3. **(Situational)** The General Counsel and CISO are concerned that a high-profile AI initiative violates the spirit of emerging regulation. The CEO wants to proceed. How do you navigate this conversation?
4. **(Situational)** You need to secure a significant increase in AI investment from the CFO and the CEO. Your value evidence is solid but incomplete, and AI value attribution is genuinely hard. How do you frame the ask?
5. **(Case)** The Board asks you to explain the enterprise's AI risk posture in plain language in 10 minutes at the next meeting. Walk me through what you would cover and how you would handle a Director who asks whether the company is compliant with the EU AI Act.
6. **(Reflection)** How do you calibrate how much technical depth to offer in an executive setting, and how do you decide when to simplify versus when simplification becomes misleading?

**What a great answer includes.** Concrete board or executive examples with named outcomes -- a decision taken, a mandate granted, a concern resolved. Explicit demystification technique: the candidate translates technical reality into business language without distorting it. Honest acknowledgment of AI limitations in the executive narrative. Fluency in the risk and governance language the Board uses, not just the technology language ([M-24](#8-kpiokr-and-formulas-library)). Awareness of the Board's evolving AI oversight responsibility [[27]](#15-references).

**Red flags.** Board communications described entirely in technology terms with no business outcome. Managing executives by telling them what they want to hear on hype. No evidence of having navigated a senior-level disagreement about AI. Claiming the Board is "not technical enough" as an explanation rather than a coaching problem. Conflating the CAIO's board-engagement role with the CTO's product demos or the CIO's infrastructure updates.

**Portfolio of evidence to request.** Sample board or technology-committee AI deck; any written executive briefings on AI risk or governance; evidence of board-requested follow-up or decision outcomes.

---

#### C-05 AI, ML and Generative/Agentic Technical Fluency and Architecture

**Questions**

1. **(Behavioral)** Walk me through a technical bet you made -- a model architecture choice, a RAG design decision, an agentic system design -- where your judgment as the senior AI leader was the deciding factor. What did you evaluate, and what happened?
2. **(Behavioral)** Describe a case where you evaluated a vendor's or a team's model selection and found their reasoning insufficient. What was missing, and how did you course-correct without undermining the team?
3. **(Situational)** Your ML engineering team is proposing to build a multi-agent orchestration system for a high-stakes business process. They are confident in the architecture. What questions do you ask before approving, and what would cause you to pause or decline?
4. **(Situational)** A foundation-model provider announces a new model that claims a step change in performance on your key use case. How do you evaluate whether to migrate and how do you manage the transition risk?
5. **(Case)** A regulated business unit wants to deploy a RAG-based legal research assistant. Walk me through the architecture choices, the evaluation framework, and the governance controls you would require.
6. **(Reflection)** How do you maintain technical credibility in generative and agentic AI when the field moves faster than any individual can track, and where do you draw the line between staying current and chasing novelty?

**What a great answer includes.** Credible command of RAG, agent architecture, model selection, and evaluation design -- not just vocabulary but decision-making rationale ([M-07](#8-kpiokr-and-formulas-library), [M-08](#8-kpiokr-and-formulas-library)). Awareness of the distinction between deterministic and probabilistic systems and its implications for governance. Explicit eval design, including failure-mode analysis and threshold-setting. A clear boundary between the CAIO's architectural judgment and the engineering team's execution. Recognition that agentic systems raise new control and security challenges beyond traditional ML [[12]](#15-references).

**Red flags.** Technical fluency that is entirely vendor-narrated -- the candidate explains the field through a single vendor's framing. No mention of evaluation design, hallucination risk, or output variability in AI systems described as "production-ready." Inability to explain RAG, agentic tool use, or a key architectural trade-off without defaulting to a sales analogy. Conflating the CAIO's technical-judgment role with a hands-on engineering or data science responsibility.

**Portfolio of evidence to request.** Any architecture decision records the candidate authored or approved; eval frameworks or quality thresholds for deployed models; reference architecture documents.

---

#### C-06 AI Engineering, MLOps/LLMOps and Operations

**Questions**

1. **(Behavioral)** Describe the MLOps or LLMOps pipeline you have been most closely accountable for. What did it cover (deployment, monitoring, drift detection, rollback), where were the gaps, and how did you address them?
2. **(Behavioral)** Tell me about a production AI failure -- a model that degraded, drifted, or produced harmful outputs at scale. How did you detect it, how was it resolved, and what changed in the operations practice afterward?
3. **(Situational)** Your inference costs are growing significantly faster than your AI-attributable business value. The CFO is asking for a plan. How do you diagnose and address this?
4. **(Situational)** The engineering team wants to use a new open-source model for a production use case that currently runs on a proprietary API. Walk me through how you evaluate the trade-offs and what governs the decision.
5. **(Case)** An agentic AI system has started taking actions in production systems that were not anticipated in the design. No harm has occurred yet. How do you respond, and what does the post-incident review look like?
6. **(Reflection)** How should AI engineering and operations practices differ from conventional software DevOps, and where do organizations most commonly underinvest?

**What a great answer includes.** Concrete operational practice: monitoring, alerting, drift detection, and rollback actually in place ([M-10](#8-kpiokr-and-formulas-library), [M-11](#8-kpiokr-and-formulas-library), [M-15](#8-kpiokr-and-formulas-library)). FinOps discipline: unit cost per task tracked and owned ([M-09](#8-kpiokr-and-formulas-library)). Agentic system controls -- the candidate treats agents as systems that require containment and human oversight, not as clever automation. Incident management practice with post-incident review and policy update. Recognition that MLOps for generative and agentic systems differs materially from classical MLOps.

**Red flags.** MLOps described as CI/CD for models with no monitoring, drift, or evaluation layer. No mention of inference cost or cost-per-task as a management concern. Agentic systems described without any discussion of agent containment, tool-use limits, or human escalation. Production AI failures described as technical anomalies rather than governance or monitoring failures. Treating LLMOps as simply "scaled-up MLOps" without acknowledging prompt engineering, evaluation, and output-safety differences.

**Portfolio of evidence to request.** MLOps/LLMOps architecture or runbook; model monitoring dashboards; AI incident log; FinOps-for-AI cost reports.

---

#### C-07 Data Foundations and Readiness for AI

**Questions**

1. **(Behavioral)** Describe how you have partnered with a CDO, CDAO, or data leadership to secure the data foundation that an AI program needed. Where were the gaps, and how did you negotiate priorities without owning the data program?
2. **(Behavioral)** Tell me about a use case that failed or was significantly delayed because of data quality, lineage, or access issues. How did you diagnose this and what changed?
3. **(Situational)** A business unit wants to use unstructured data -- contracts, support tickets, customer emails -- as the knowledge base for a generative AI tool. What data-readiness questions do you ask before approving the use case?
4. **(Situational)** The CDO and the CAIO function disagree on whose team should own AI-specific data labeling and curation. How do you resolve this?
5. **(Case)** You are inheriting an AI program where multiple models are in production but there is no AI-specific data governance, no data lineage for training data, and no consent or licensing tracking for third-party datasets. Where do you start?
6. **(Reflection)** How do you distinguish between a data problem that is genuinely the CDO's responsibility and one that belongs to the AI program to solve, and how do you avoid creating a dependency that stalls AI delivery?

**What a great answer includes.** Clear boundary-setting: the candidate knows what data governance the CAIO owns versus what belongs to the CDO/CDAO partner. Data readiness assessment in use-case selection -- not all uses cases require the same data quality level ([M-12](#8-kpiokr-and-formulas-library)). Concrete treatment of unstructured data readiness, which generative AI raises as a new class of problem. Lineage and consent tracking for training data -- especially third-party and synthetic data. Recognition that data governance is a dependency, not a parallel track to AI delivery.

**Red flags.** Treating data foundations as the CAIO's to run rather than to partner on -- conflating the CAIO role with the CDO/CDAO. No mention of data lineage, quality, or access as use-case selection criteria. Unstructured-data readiness described as simply "loading it into a vector database." No process for tracking data consent, licensing, or provenance for training sets. A history of building AI pipelines that bypassed the data governance function.

**Portfolio of evidence to request.** AI-specific data readiness assessments; data lineage documentation for top use cases; evidence of CDO/CDAO partnership agreements or joint roadmap.

---

#### C-08 Responsible AI, Ethics and Trust

**Questions**

1. **(Behavioral)** Walk me through a time you operationalized a responsible-AI principle -- fairness, transparency, explainability, or contestability -- in a specific system, not just in a policy document. What did you actually build or change?
2. **(Behavioral)** Describe the AI ethics review process you have run or built. Who participated, what did it actually block or modify, and how did you avoid it becoming a checkbox?
3. **(Situational)** A business unit argues that requiring explainability for their AI credit-scoring model will reduce accuracy and put the company at a competitive disadvantage. How do you respond?
4. **(Situational)** Your responsible-AI audit reveals that a deployed customer-facing model has a measurable disparity in outcomes across a protected group. The business sponsor wants to manage it quietly. How do you handle this?
5. **(Case)** The OECD AI Principles [[8]](#15-references) include human agency and oversight, safety and security, fairness and non-discrimination, transparency and explainability, and accountability. For a high-volume automated HR screening system, walk me through how you operationalize each principle.
6. **(Reflection)** How do you distinguish between genuine responsible-AI practice and ethics-washing, and what does ethics-washing look like from the outside?

**What a great answer includes.** Concrete operationalization: an artifact (a bias audit result, an explainability requirement in a design spec, a human-in-the-loop escalation path) not just a stated principle ([M-14](#8-kpiokr-and-formulas-library), [M-17](#8-kpiokr-and-formulas-library)). An ethics-review process with real teeth -- examples of systems that were modified or blocked. Fluency in OECD AI Principles [[8]](#15-references) and UNESCO AI ethics [[9]](#15-references) as framing for enterprise practice, not as logos to cite. Clear treatment of fairness as a measurable, monitored property, not a disposition. Recognition that the ethics board is a governance mechanism, not a reputation mechanism.

**Red flags.** Responsible AI described entirely in terms of a policy or a set of principles with no operational artifacts to show. Ethics described as "we use AI to help people" with no fairness, explainability, or oversight mechanism. An ethics-review process that has never blocked or significantly modified a system. Asserting that a system "does not discriminate" without a completed bias audit. Conflating responsible AI (the trust-engineering competency) with legal compliance ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) or model monitoring ([C-10](#c-10-ai-risk-and-model-risk-management)).

**Portfolio of evidence to request.** Bias audit results for deployed systems; impact assessments referencing fairness and explainability requirements; ethics-review governance charter; evidence of a system modified or blocked by ethics review.

---

#### C-09 AI Governance, Policy and Regulatory Fluency

**Questions**

1. **(Behavioral)** Walk me through the AI governance (enterprise) framework you have built or operated -- the AI inventory, the risk tiering, the policy, the governance bodies, and the decision rights. What did it look like before and after your involvement?
2. **(Behavioral)** Describe the most complex AI regulatory situation you have navigated. Which regime applied, what was your role versus the GC or CRO, and what was the outcome?
3. **(Situational)** Your organization deploys a foundation-model-based product in the EU. Walk me through how you classify the system under the EU AI Act [[14]](#15-references), determine provider versus deployer obligations, and verify readiness by the applicable date.
4. **(Situational)** An internal audit finds that a significant share of AI systems in use are not in the enterprise AI inventory. How do you respond, and what does remediation look like?
5. **(Case)** A new regulation (say, a state AI bill similar to Colorado SB 26-189 [[18]](#15-references)) passes with a 12-month effective date. Walk me through how you stand up a regulatory readiness program -- assessment, gap analysis, remediation, and ongoing compliance -- within the time frame.
6. **(Reflection)** How do you distinguish governance theater (policies without enforcement or inventory) from genuine AI governance (enterprise), and what does the difference look like to an auditor or regulator?

**What a great answer includes.** A current, maintained AI inventory that the candidate can describe in concrete terms ([M-13](#8-kpiokr-and-formulas-library)). A risk-tiering methodology with criteria and examples. A governance structure with named decision rights -- not a committee without authority. Regulatory fluency that is current and jurisdiction-specific: the candidate knows EU AI Act risk tiers, provider versus deployer obligations, and the relevant US federal and state regimes ([M-18](#8-kpiokr-and-formulas-library)) [[14]](#15-references) [[15]](#15-references) [[23]](#15-references). Honest acknowledgment of volatile regulatory dates and the need to reverify.

**Red flags.** AI governance described as a policy document and a committee, with no inventory, no tiering, and no enforcement. Regulatory fluency limited to one jurisdiction or one law, with no awareness of the patchwork. Confusing the EU AI Act's provider and deployer obligations. Claiming regulatory compliance without evidence of an impact assessment or conformity assessment for high-risk systems. Treating AI governance (enterprise) as synonymous with model governance / MLOps -- conflating the two.

**Portfolio of evidence to request.** AI inventory / registry; risk-tiering framework; AI use policy and governance charter; regulatory readiness assessment ([M-18](#8-kpiokr-and-formulas-library)); any audit or regulator correspondence.

---

#### C-10 AI Risk and Model Risk Management

**Questions**

1. **(Behavioral)** Describe how you have applied model risk management practices -- validation, monitoring, drift detection, and model retirement -- to AI systems beyond classical ML. How did you adapt the practice for generative or agentic systems?
2. **(Behavioral)** Tell me about a model that failed under your watch or a predecessor's. What risk controls were in place, what failed, and what did the post-incident remediation look like?
3. **(Situational)** A business unit wants to deploy a generative AI system in a high-risk process with no prior validation, no monitoring plan, and no rollback procedure. How do you handle the governance conversation?
4. **(Situational)** The CRO argues that AI risk should be handled entirely within the enterprise risk framework and there is no need for a separate AI risk practice. How do you make the case for AI TRiSM [[35]](#15-references) or an AI-specific model risk layer?
5. **(Case)** A regulated financial services subsidiary is deploying an AI credit-underwriting model. Walk me through the model risk management lifecycle you require: initial validation, ongoing monitoring, drift triggers, and retirement criteria.
6. **(Reflection)** How do you tier AI risk across a diverse portfolio of use cases, and where is the line between a system that requires formal model risk management and one that requires lighter-touch oversight?

**What a great answer includes.** Model risk management practice articulated as a lifecycle -- not just pre-deployment validation but ongoing monitoring, drift thresholds, and retirement criteria ([M-15](#8-kpiokr-and-formulas-library), [M-16](#8-kpiokr-and-formulas-library)). Adaptation of practice for generative and agentic systems: the candidate knows that classical statistical drift detection does not fully apply to LLM outputs and explains the difference. AI TRiSM [[35]](#15-references) or an equivalent framework cited with its components understood, not just its name. A tiering methodology that connects to the governance framework in [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) ([M-11](#8-kpiokr-and-formulas-library)). Honest acknowledgment of where AI risk practice is still forming, especially for agentic systems.

**Red flags.** Model risk management described as "testing before deployment" with no monitoring layer. No distinction between risk management for classical ML and for generative/agentic systems. Treating an AI incident log as a sufficient substitute for a model risk framework. Relying entirely on the enterprise risk function with no AI-specific technical layer. Claiming the SR 11-7 model risk guidance applies directly to LLMs without articulating the adaptation required.

**Portfolio of evidence to request.** Model risk management framework or policy; validation reports for in-scope models; monitoring dashboards; drift thresholds and remediation records ([M-16](#8-kpiokr-and-formulas-library)); AI incident log ([M-11](#8-kpiokr-and-formulas-library)).

---

#### C-11 AI Security and Adversarial Resilience

**Questions**

1. **(Behavioral)** Describe how you have partnered with the CISO to address AI-specific security risks -- prompt injection, data poisoning, model exfiltration, or tool and supply-chain attack. What was your role versus the CISO's, and what was the concrete outcome?
2. **(Behavioral)** Has any system you were responsible for been tested against an AI threat model -- OWASP Top 10 for LLM Applications [[11]](#15-references) or MITRE ATLAS [[13]](#15-references)? Walk me through what was found and how it was remediated.
3. **(Situational)** You are deploying a multi-agent system that has access to real business data and can execute transactions. What adversarial risks concern you most, and what controls do you require before production?
4. **(Situational)** A vendor assures you that their foundation-model API is "secure by design" and red-teaming is not needed. How do you respond?
5. **(Case)** Your agentic AI orchestration layer processes customer data and calls multiple third-party AI services. Walk me through the AI-specific threat model -- what attacks are possible, which are most likely in your sector, and what controls address each [[12]](#15-references).
6. **(Reflection)** Where is the line between AI security (the CAIO's partnership competency) and enterprise security (the CISO's core domain), and how do you hold that boundary in practice without creating coverage gaps?

**What a great answer includes.** A CISO partnership that is real and evidenced -- not a stated intent. Concrete threat model: the candidate can name prompt injection, data poisoning, model and tool supply-chain attack, and excessive agency (agentic systems) as distinct risk categories [[11]](#15-references) [[12]](#15-references) [[13]](#15-references). Red-teaming practice that covers AI-specific attack surfaces, not only conventional pen testing ([M-19](#8-kpiokr-and-formulas-library), [M-20](#8-kpiokr-and-formulas-library)). Supply-chain risk for foundation models: the candidate asks about model provenance, fine-tuning data, and API dependency risk. Explicit boundary with the CISO: the CAIO co-owns the AI threat model and red-team design; the CISO owns the security operations and response.

**Red flags.** AI security described as the CISO's problem with no CAIO involvement. No mention of prompt injection or agentic security risks for a candidate responsible for generative or agentic systems. "Secure by design" accepted from a vendor without independent testing. Supply-chain risk unaddressed for foundation-model API dependencies. Conflating AI security (the adversarial-AI layer) with data privacy (a CRO/CPO domain) or conventional application security.

**Portfolio of evidence to request.** AI threat model or red-team brief; AI security test coverage metrics ([M-19](#8-kpiokr-and-formulas-library)); CISO partnership charter or RACI; vendor and supply-chain risk assessments for AI components.

---

#### C-12 AI Talent, Literacy and Workforce Enablement

**Questions**

1. **(Behavioral)** Describe the AI talent strategy you have built or operated -- how did you compete for scarce AI talent, what was the sourcing mix (internal development, external hire, university, systems integrators), and what retention levers actually worked?
2. **(Behavioral)** Walk me through an AI literacy program you have designed and deployed organization-wide -- not just for the central AI team. What did role-appropriate mean in practice, and how did you measure coverage and impact?
3. **(Situational)** You are accountable for EU AI Act Article 4 [[14]](#15-references) -- the obligation to ensure AI literacy for staff who deploy or use AI systems. What does your compliance plan look like, and how do you verify coverage?
4. **(Situational)** A high-performing AI scientist announces they are leaving for a competitor. The team is small and this individual holds critical model knowledge. How do you respond, and what does this reveal about your talent risk posture?
5. **(Case)** A 10,000-person organization wants to build meaningful AI literacy across all roles -- from executives to frontline workers -- within 18 months. Walk me through how you would design, resource, and measure this program.
6. **(Reflection)** Where is the CAIO's responsibility for AI talent development and literacy distinct from the CHRO's, and how do you hold that boundary without duplicating effort or creating gaps?

**What a great answer includes.** AI talent strategy with a named sourcing mix and retention evidence ([M-22](#8-kpiokr-and-formulas-library)). AI literacy program that is role-differentiated: executives, practitioners, and frontline workers need different content and different depth. EU AI Act Article 4 literacy obligation cited and operationalized, not treated as a future aspiration ([M-21](#8-kpiokr-and-formulas-library)) [[14]](#15-references). Talent risk as a managed concern: single-point-of-failure roles identified, knowledge documented, succession considered. A CHRO partnership that is real -- the CAIO does not run HR; the CAIO co-designs the AI talent and literacy program.

**Red flags.** AI talent described as "we hire data scientists" with no strategy for sourcing, development, or retention. An AI literacy program that covers only the central AI team. No awareness of the EU AI Act Article 4 obligation, or treating it as a compliance checkbox rather than a workforce investment. An individual contributor leaving described as a surprise rather than a managed risk. Conflating the CAIO's workforce-enablement role with the CHRO's talent management responsibility.

**Portfolio of evidence to request.** AI talent strategy document; AI literacy program design and coverage metrics ([M-21](#8-kpiokr-and-formulas-library)); organizational AI competency assessment results; talent risk register.

---

#### C-13 Change Leadership and AI Adoption

**Questions**

1. **(Behavioral)** Describe the most significant organizational change you have led as part of an AI program -- not a technology deployment but the human and organizational change. What resistance did you encounter, how did you respond, and what is the measure of adoption today?
2. **(Behavioral)** Tell me about a time you had to manage workforce anxiety about AI and automation at scale -- not just in communications but in practice. What did you do, what worked, and what did you learn?
3. **(Situational)** A major AI initiative is technically successful and in production, but usage is flat and business sponsors are disengaged. Adoption has stalled. Diagnose what is happening and describe the first three interventions.
4. **(Situational)** The CEO announces a company-wide generative AI rollout on a tight timeline. Your assessment is that the organization lacks the change readiness, the governance, and the literacy to make this safe and effective. How do you push back and what do you propose instead?
5. **(Case)** A manufacturing company is introducing AI-assisted quality inspection that will significantly change the role of frontline inspection workers. Walk me through the change-leadership plan -- from workforce communication through role redesign to adoption measurement.
6. **(Reflection)** How do you distinguish between AI adoption that has genuinely changed a business process and adoption theater (high usage metrics with no change in work practice or outcome), and what does each look like in the data?

**What a great answer includes.** Change leadership practice that goes beyond communications: the candidate has designed role-change plans, run listening sessions, modified adoption based on resistance signals, and measured behavioral change, not just tool usage ([M-05](#8-kpiokr-and-formulas-library), [M-23](#8-kpiokr-and-formulas-library)). Explicit treatment of workforce fear and the automation conversation as management problems, not communication problems. A distinction between the adoption rate ([M-05](#8-kpiokr-and-formulas-library)) and the workflow integration depth ([M-06](#8-kpiokr-and-formulas-library)) -- the candidate knows that usage does not equal embedding. Recognition that AI adoption failure is as often a change-management failure as a technology one. Clear boundary with [C-03](#c-03-ai-product-management-and-experimentation) (product design) and [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) (literacy program).

**Red flags.** Change leadership described as a launch event and an all-hands message. Adoption measured only by logins or prompts with no behavioral change evidence. Workforce anxiety described as "we told them AI is a tool, not a replacement" without real engagement or role-redesign work. A technically successful deployment celebrated without adoption follow-through. Conflating the CAIO's change-leadership responsibility with the CHRO's organizational development role.

**Portfolio of evidence to request.** Change-management plans for major AI initiatives; adoption dashboards ([M-05](#8-kpiokr-and-formulas-library)) and workflow integration metrics ([M-06](#8-kpiokr-and-formulas-library)); post-deployment workforce surveys; role-redesign documentation.

---

#### C-14 AI Operating Model, Vendor and Supply-Chain Management

**Questions**

1. **(Behavioral)** Walk me through the AI operating model you have designed or run -- centralized function, center of excellence, federated, or hub-and-spoke. Why that model for that organization, and what did the RACI look like against the CIO, CTO, CDO, and CISO?
2. **(Behavioral)** Describe the most significant foundation-model or AI vendor decision you have owned or co-owned. What was the selection framework, what was the lock-in risk, and what did the contract require on performance, audit rights, and exit?
3. **(Situational)** A business unit has gone directly to a foundation-model API provider and signed a contract, bypassing the CAIO's office and the CISO. The model is now in limited use. How do you handle this?
4. **(Situational)** The organization is deeply dependent on a single closed foundation-model provider. The provider announces a significant price increase and a change to the acceptable-use terms that affects your highest-value use case. How do you respond?
5. **(Case)** You are designing the AI operating model for a 15,000-person enterprise with a strong existing CIO and CDO function and a newly established CAIO office. Walk me through the operating-model design: what is centralized, what is federated, how are funding and accountability structured, and how do you avoid creating an AI bottleneck?
6. **(Reflection)** How do you evaluate the open-versus-closed model choice for a specific use case, and what are the factors that make open-source foundation models a better or worse choice than proprietary APIs?

**What a great answer includes.** Concrete operating-model design with a stated rationale and a RACI that has real teeth ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management) primary KPI refs: [M-09](#8-kpiokr-and-formulas-library), [M-04](#8-kpiokr-and-formulas-library), [M-13](#8-kpiokr-and-formulas-library), [M-01](#8-kpiokr-and-formulas-library)). Foundation-model selection with an explicit lock-in, exit, and audit-rights framework. Shadow-AI response that is both immediate (risk containment) and systemic (operating-model and governance fix). Open-versus-closed model analysis that includes provenance, licensing, fine-tuning rights, data-residency, inference cost, and vendor concentration risk ([M-09](#8-kpiokr-and-formulas-library)). Recognition that the AI operating model is a living design that evolves as the program matures [[29]](#15-references).

**Red flags.** AI operating model described as "we built a centralized team" with no RACI, no federated enablement, and no boundary with the CIO or CTO. Vendor selection driven by benchmark performance alone with no lock-in, exit, or audit-rights analysis. Shadow-AI incidents treated as isolated failures rather than operating-model signals. Open-source model choice framed only in terms of cost with no treatment of support, security, and governance requirements. Conflating the AI operating model ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)) with the AI governance structure ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)) -- these are related but distinct.

**Portfolio of evidence to request.** AI operating-model design document; RACI against peer C-suite functions; top vendor or foundation-model contracts (redacted) with key provisions; AI supply-chain risk assessment; shadow-AI incident record and remediation.

---


### 8) KPI/OKR and Formulas Library

This section is the single source of truth for the framework's 24 metrics (M-01 to M-24). Every competency table in Section 4 references these metrics by ID; they are defined once, here, and nowhere else.

Read this library with three cautions in mind. First, **AI value metrics are immature.** Most of the metrics below carry an Emerging or Proxy maturity tag, not Established; the discipline of measuring AI value is years behind the discipline of measuring, say, financial performance or service reliability. Second, **many are vendor-defined and easy to game.** A tool vendor's "adoption" can mean a single login; a "productivity" claim can rest on a benchmark the vendor also designed. Treat any externally supplied figure as a starting point to be re-derived against your own definition, not a result to report. Third, and most important, **adoption alone distorts the picture.** A high active-usage rate ([M-05](#8-kpiokr-and-formulas-library)) with no realized value ([M-02](#8-kpiokr-and-formulas-library), [M-03](#8-kpiokr-and-formulas-library)) is activity theater; realized value with an unmonitored incident rate ([M-11](#8-kpiokr-and-formulas-library)) or thin impact-assessment coverage ([M-14](#8-kpiokr-and-formulas-library)) is value bought on credit. Always pair an adoption metric with at least one value metric and one risk or assurance metric, and report the three together so the Board sees usage, return, and exposure in one frame.

A note on ranges. Where a credible public benchmark exists, it is cited with its sample and date and, where the underlying figure can move within 6 to 12 months, flagged `[Volatile - verified June 2026, reverify before use]`. Where no credible public benchmark exists yet, that is stated plainly. No range is invented to fill a gap; "no public benchmark" is the honest and more useful answer.

##### M-01 AI use-case-to-production conversion rate

- **Definition:** Share of initiated AI use cases that reach sustained production. This is the anti-pilot-purgatory metric: the single clearest signal of whether the AI program escapes the demo-and-die loop.
- **Formula:** (AI use cases in sustained production at period end) / (AI use cases initiated, cumulative or in the cohort) x 100. Define "sustained production" precisely (for example, live and serving real users for at least 90 consecutive days) and count a use case once.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** AI use-case portfolio or intake register, cross-referenced with the AI inventory ([M-13](#8-kpiokr-and-formulas-library)) to confirm a use case is genuinely in production, not parked in pilot.
- **Typical range:** No single clean conversion-rate benchmark is published, because organizations count "production" differently. The nearest credible anchor is Deloitte's finding that only about 25% of organizations had moved 40% or more of their AI pilots into production (n=3,235, 24 countries, January 2026) [[33]](#15-references) [Volatile - verified June 2026, reverify before use] - a proxy for how rare strong conversion is, not a conversion rate itself. Set your own target against your own baseline and trend it.

##### M-02 AI value realized vs approved business cases

- **Definition:** Realized AI benefits as a share of the benefits promised in approved business cases. The benefits-realization discipline applied to the AI book.
- **Formula:** (Realized AI benefits in period, measured against baseline) / (Benefits committed in the approved business cases for the same scope) x 100. Use the same units (currency, time saved, volume) on both sides and the same baseline the business case assumed.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** Approved business cases and the finance or value-realization function's tracking of actuals; reconcile to [M-03](#8-kpiokr-and-formulas-library) where benefits are monetary.
- **Typical range:** No credible cross-industry benchmark for AI benefits-realization ratio exists yet. Directionally, Foundry's State of the CIO 2026 found only about 19% of IT leaders said their AI initiatives had met or exceeded business goals (n=662 IT leaders plus 249 line-of-business, 2026) [[36]](#15-references) [Volatile - verified June 2026, reverify before use], which underscores how far realized value tends to fall short of promised value. Treat that as context, not a target.

##### M-03 AI-attributable revenue or cost impact

- **Definition:** Revenue uplift or cost reduction attributable to AI, net of run cost, against a stated baseline.
- **Formula:** (Incremental revenue attributable to AI) + (Cost reduction attributable to AI) - (Fully loaded AI run cost) , all against an explicit counterfactual baseline. Attribution is the hard part: prefer controlled comparisons (A/B, holdout, or pre/post with a control group) over self-reported uplift.
- **Unit:** currency.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. Attribution to AI is rarely clean; treat the figure as a defensible estimate with its method stated, not a precise number.
- **Data source:** Finance systems, the value-realization function, and the experiment or holdout design that supports the attribution claim.
- **Typical range:** No credible public benchmark; AI-attributable financial impact is too dependent on scope, baseline, and attribution method to benchmark across organizations. McKinsey's "AI high performers" - the roughly 6% of respondents attributing 5% or more of EBIT to AI with significant value (n=1,993, 105 nations, November 2025) [[32]](#15-references) [Volatile - verified June 2026, reverify before use] - is the nearest top-decile proxy, but it is an EBIT-attribution prevalence, not a currency range you can lift.

##### M-04 AI portfolio return / payback

- **Definition:** Risk-adjusted return or payback period of the active AI investment book.
- **Formula:** Portfolio return = (Net AI benefits realized, [M-03](#8-kpiokr-and-formulas-library) summed across the book) / (Total AI investment for the same scope); or payback (months) = (Cumulative AI investment) / (Average monthly net benefit). Risk-adjust by weighting or discounting use cases by delivery and model-risk confidence.
- **Unit:** ratio (return) or months (payback).
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** The AI portfolio or investment register plus [M-03](#8-kpiokr-and-formulas-library) actuals; the finance function for cost of capital and discounting.
- **Typical range:** No credible public benchmark for an AI-portfolio return or payback range exists; it inherits all the attribution difficulty of [M-03](#8-kpiokr-and-formulas-library) and adds portfolio construction on top. IBM's 2025 CAIO study reported that organizations running a centralized AI operating model saw up to 36% higher ROI (n=600+ CAIOs, July 2025) [[34]](#15-references) [Volatile - verified June 2026, reverify before use] - a relative operating-model signal, not an absolute return range. Report your own with the method shown.

##### M-05 AI adoption / active-usage rate

- **Definition:** Share of target users actively using a deployed AI capability over a defined period.
- **Formula:** (Distinct target users with a qualifying active use in the period) / (Total target users in scope) x 100. Define "active use" against value, not vanity: a meaningful task completed, not a login or a single prompt. State the period (for example, monthly active among the target population).
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** Application telemetry and identity/entitlement data for the deployed capability; the workforce or business-unit roster for the denominator.
- **Typical range:** No clean public active-usage benchmark exists, because "active" is defined inconsistently and is the most-gamed AI metric. For workforce access (a precursor, not adoption), Deloitte found sanctioned-AI access rose from under about 40% to roughly 60% of the workforce in a year (n=3,235, January 2026) [[33]](#15-references) [Volatile - verified June 2026, reverify before use]. Pair this metric with [M-02](#8-kpiokr-and-formulas-library) or [M-03](#8-kpiokr-and-formulas-library) so high usage with no value is visible.

##### M-06 Workflow integration depth

- **Definition:** Share of targeted business workflows with AI embedded in production, not pilot.
- **Formula:** (Targeted workflows with AI embedded in production) / (Total targeted workflows in the integration roadmap) x 100. "Embedded" means AI is a load-bearing step in the live workflow, not an optional side tool.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Proxy.
- **Data source:** The workflow or process inventory and the AI integration roadmap, cross-referenced with the AI inventory ([M-13](#8-kpiokr-and-formulas-library)).
- **Typical range:** No credible public benchmark; workflow taxonomies are organization-specific, so a cross-industry integration-depth figure would be meaningless. Define the target workflow set, then trend the depth against it.

##### M-07 Eval pass rate against acceptance thresholds

- **Definition:** Share of model or agent evaluations meeting the pre-set quality, safety, and grounding thresholds.
- **Formula:** (Evaluations meeting all acceptance thresholds) / (Total evaluations run in the period) x 100. The thresholds (accuracy, grounding/faithfulness, safety, toxicity, refusal behavior) must be set before the eval, version-controlled, and tied to the use case's risk tier.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The evaluation harness and eval result store (offline eval suites, red-team results, and online guardrail telemetry).
- **Typical range:** No credible public benchmark; pass rate is defined entirely by your own thresholds and eval set, so an external number is not comparable. A falling pass rate against fixed thresholds is the signal that matters, not the absolute level.

##### M-08 Time-to-production for AI use cases

- **Definition:** Elapsed time from approved AI use case to sustained production deployment.
- **Formula:** Median (or mean) of (date reaching sustained production) - (date of use-case approval) across the cohort. Report the median to resist outlier distortion, and state the "sustained production" definition used (align it to [M-01](#8-kpiokr-and-formulas-library)).
- **Unit:** days.
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The use-case intake register (approval dates) and the deployment or release record (production dates).
- **Typical range:** No credible public benchmark; cycle time depends heavily on use-case complexity, risk tier, and data readiness, so a cross-industry days figure would mislead. Baseline your own cohort and drive the median down over successive cohorts.

##### M-09 Inference unit cost / cost-per-task

- **Definition:** Fully loaded cost of AI per unit of business work (per task, per query, per resolved case). FinOps for AI.
- **Formula:** (Fully loaded AI cost in period: model/API/inference compute + serving infrastructure + retrieval and data + human-in-the-loop review allocated to the workload) / (Units of business work completed in the period). State the unit (per resolved ticket, per generated document, per 1,000 queries) explicitly.
- **Unit:** currency per task.
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** Cloud and model-provider billing, an AI cost-allocation or FinOps tagging scheme, and the workload's throughput counter.
- **Typical range:** No credible public benchmark; unit cost varies by model, token volume, retrieval pattern, and human-review load across orders of magnitude, so a portable range does not exist. Track the trend per workload (cost-per-task should fall as you optimize), not a target absolute.

##### M-10 AI service availability and latency SLO attainment

- **Definition:** Share of the period in which AI services met their availability and latency service-level objectives.
- **Formula:** For each SLO, (time the service met the objective) / (total measured time) x 100; report attainment per SLO and as a roll-up. Define the availability SLO (for example, successful-response rate) and the latency SLO (for example, p95 response time under a target) before measuring.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Established. This is a mature SRE practice applied to AI services; the measurement method is well understood even where the AI workload is new.
- **Data source:** Service observability and SLO tooling (availability monitors, latency histograms, error budgets).
- **Typical range:** Availability and latency SLO targets are set per service against business need rather than a universal benchmark; common availability targets sit in the high-nines, but the right target is a design decision, not an external figure. Set the SLO, then measure attainment against it.

##### M-11 AI incident rate

- **Definition:** Count of AI incidents (harmful or non-compliant outputs, model failures, safety events) per unit of usage or period.
- **Formula:** (Count of qualifying AI incidents in period) / (exposure denominator: per 1,000 sessions, per million inferences, or per month). Maintain a documented incident taxonomy and severity scale so the count is consistent over time.
- **Unit:** count per period (or per usage unit).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The AI incident register, guardrail and content-safety logs, user-reported harms, and the model-monitoring stack.
- **Typical range:** No credible public benchmark; incident definitions and detection maturity differ so widely that cross-organization counts are not comparable, and a low reported rate often means weak detection rather than a safe system. Trend your own rate against a stable taxonomy, and read a sudden drop as a detection question first.

##### M-12 Data readiness score for AI

- **Definition:** Composite readiness of data for targeted AI use cases (quality, lineage, access, labeling, unstructured-data readiness).
- **Formula:** Weighted composite index: score each dimension (completeness/quality, lineage, access and entitlement, labeling, unstructured-data readiness) on a 0 to 100 scale for the in-scope data domains, then take the weighted average. Document the weights and the per-dimension rubric so the score is repeatable.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Leading.
- **Maturity:** Proxy. It is a constructed composite, not a measured outcome; its value is in trending and in exposing the weakest dimension, not in the headline number.
- **Data source:** Data-quality and catalog/lineage tooling, access-governance records, and the data-readiness assessment for each targeted use case (a CDO/CDAO partnership input).
- **Typical range:** No credible public benchmark; the index is bespoke to your rubric and weights, so an external comparison is not meaningful. Use it to drive the weakest dimension up, not to compare against peers.

##### M-13 AI inventory coverage

- **Definition:** Share of AI systems in use that are registered in the enterprise AI inventory or registry.
- **Formula:** (AI systems registered in the inventory) / (AI systems actually in use, including discovered shadow AI) x 100. The denominator must include systems found through discovery, not only those self-declared, or coverage is overstated.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI inventory/registry plus discovery signals (procurement and SaaS records, network and DLP telemetry, model-gateway logs) that surface unregistered AI.
- **Typical range:** No credible public benchmark for inventory coverage as a percentage. The public-sector mandate to maintain AI use-case inventories under OMB [M-25](#8-kpiokr-and-formulas-library)-21 [[23]](#15-references) (3 April 2025) makes 100% the regulatory aspiration for covered US federal agencies, and a complete inventory is the practical precondition for [M-14](#8-kpiokr-and-formulas-library), [M-17](#8-kpiokr-and-formulas-library), and [M-18](#8-kpiokr-and-formulas-library). Target full coverage of in-scope systems and trend the gap.

##### M-14 High-risk AI impact-assessment coverage

- **Definition:** Share of high-risk AI systems with a completed and current impact assessment.
- **Formula:** (High-risk AI systems with a completed, in-date impact assessment) / (Total high-risk AI systems in the inventory) x 100. "Current" requires a freshness rule (for example, reassessed within 12 months or on material change); count an expired assessment as not covered.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI inventory ([M-13](#8-kpiokr-and-formulas-library)) for the high-risk population (risk-tiered per your scheme and EU AI Act criteria) and the governance function's impact-assessment records.
- **Typical range:** No credible public benchmark as a coverage percentage. The target is effectively 100% for the high-risk population: the EU AI Act [[14]](#15-references) [Volatile - verified June 2026, reverify before use] requires fundamental-rights and conformity assessment for high-risk systems, so partial coverage is a compliance gap, not a tuning choice. Drive coverage to complete and keep assessments in date.

##### M-15 Model risk coverage

- **Definition:** Share of in-scope models that are validated and under active monitoring.
- **Formula:** (In-scope models that are both independently validated and under active monitoring) / (Total in-scope models) x 100. Require both conditions: a validated model with no live monitoring, or a monitored model never validated, does not count.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The model inventory, the model-validation register, and the monitoring platform; in regulated contexts, the model-risk-management function (SR 11-7 by analogy).
- **Typical range:** No credible public benchmark as a percentage. In regulated financial-services model-risk practice the expectation is effectively full coverage of in-scope models; outside regulated contexts, set the in-scope definition deliberately and drive coverage up. No public AI-specific coverage range exists.

##### M-16 Drift detection and remediation rate

- **Definition:** Share of monitored models where performance drift is detected and remediated within target time.
- **Formula:** (Drift events detected and remediated within the target window) / (Total drift events detected) x 100. Define the drift signal (data drift, prediction drift, or quality regression against eval), the detection threshold, and the remediation target time in advance.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The model-monitoring and drift-detection platform and the remediation or incident-tracking workflow.
- **Typical range:** No credible public benchmark; drift thresholds and remediation targets are model- and use-case-specific, so an external rate is not comparable. Set the target window, then measure how reliably you meet it.

##### M-17 Control conformance to AI framework

- **Definition:** Share of applicable NIST AI RMF or ISO/IEC 42001 controls implemented and evidenced.
- **Formula:** (Applicable controls implemented with evidence) / (Total applicable controls in the chosen framework baseline) x 100. "Evidenced" is the bar: a control asserted but not evidenced does not count. Fix the applicable-control baseline before measuring.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The control-mapping workbook and GRC tooling against NIST AI RMF [[1]](#15-references) (Govern, Map, Measure, Manage) or ISO/IEC 42001 [[4]](#15-references) Annex A controls, with linked evidence.
- **Typical range:** No credible public conformance-percentage benchmark; conformance is measured against the baseline you scope, and organizations scope differently. Trend conformance toward complete coverage of the applicable baseline and keep the evidence current.

##### M-18 Regulatory readiness coverage

- **Definition:** Share of in-scope AI systems meeting their mapped regulatory obligations (for example, EU AI Act provider/deployer duties).
- **Formula:** (In-scope AI systems meeting all mapped regulatory obligations) / (Total in-scope AI systems with mapped obligations) x 100. Each system must first be mapped to its obligations (by jurisdiction, by provider-or-deployer role, by risk tier) for the denominator to be meaningful.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Emerging.
- **Data source:** The regulatory-obligation mapping (Section 11 catalogue) against the AI inventory ([M-13](#8-kpiokr-and-formulas-library)), maintained by the governance and legal functions.
- **Typical range:** No credible public benchmark. The obligation set itself is in flux: under the EU AI Act [[14]](#15-references), standalone Annex III high-risk obligations apply from 2 August 2026 under the base Regulation, while the Digital Omnibus proposal [[15]](#15-references) would defer them to 2 December 2027 but, as of 1 June 2026, is not yet adopted or published in the Official Journal, so the 2 August 2026 date remains legally binding until then [Volatile - verified June 2026, reverify before use]. Target full coverage and reverify the dates before relying on them.

##### M-19 AI security test coverage

- **Definition:** Share of AI systems with current red-team or adversarial testing against the AI threat model.
- **Formula:** (AI systems with an in-date red-team / adversarial test against the AI threat model) / (Total AI systems in scope for security testing) x 100. "Current" needs a freshness rule and a defined threat model (prompt injection, data poisoning, model and tool supply-chain abuse, excessive agency).
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The AI security testing and red-team records, scoped against OWASP for LLM and agentic applications [[11]](#15-references) [[12]](#15-references) and MITRE ATLAS [[13]](#15-references) as the threat-technique reference (a CISO partnership input).
- **Typical range:** No credible public coverage benchmark. The threat reference is itself a moving target - OWASP revises its Top 10 lists and MITRE ATLAS adds techniques every release [[13]](#15-references) [Volatile - verified June 2026, reverify before use], so do not anchor coverage to a fixed technique count. Target current testing of all in-scope systems and re-scope as the threat model evolves.

##### M-20 AI security incident response time

- **Definition:** Mean time to detect and respond to AI-specific security incidents (prompt injection, data poisoning, model exfiltration).
- **Formula:** Mean of (time to detect) and mean of (time to respond/contain) across qualifying AI-security incidents in the period; report MTTD and MTTR separately. Use the AI-security incident taxonomy to decide what qualifies.
- **Unit:** hours.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. AI-specific security-incident telemetry is early; many organizations cannot yet cleanly separate AI-security incidents from general security incidents, so treat the figure as directional.
- **Data source:** The security operations and incident-response platform, filtered to AI-specific incident classes, in partnership with the CISO function.
- **Typical range:** No credible public benchmark for AI-specific security incident response time; general security MTTD/MTTR benchmarks exist but do not transfer to AI-specific classes, and inventing an AI figure from them would be false precision. Baseline your own and drive it down.

##### M-21 AI literacy coverage

- **Definition:** Share of the in-scope workforce that has completed role-appropriate AI literacy training (supports EU AI Act Article 4).
- **Formula:** (In-scope staff who completed role-appropriate AI literacy training) / (Total in-scope staff) x 100. "Role-appropriate" matters: a single generic module does not satisfy the obligation for staff operating high-risk AI. Define the in-scope population by AI exposure.
- **Unit:** percent (%).
- **Leading/Lagging:** Leading.
- **Maturity:** Emerging.
- **Data source:** The learning-management system and HR roster, segmented by role and AI exposure.
- **Typical range:** No credible public benchmark as a coverage percentage. EU AI Act Article 4 [[14]](#15-references) [Volatile - verified June 2026, reverify before use] has obliged providers and deployers to ensure a sufficient level of AI literacy among relevant staff since 2 February 2025, which makes full coverage of the in-scope population the compliance target rather than an optimization. Trend coverage to complete.

##### M-22 AI talent fill and retention rate

- **Definition:** Combined fill rate of priority AI roles and retention of critical AI talent over the period.
- **Formula:** Report two components: fill rate = (priority AI roles filled) / (priority AI roles open or planned) x 100; retention = 1 - [(regretted departures of critical AI talent) / (average critical AI headcount)] x 100. Keep them as a pair; a high fill rate with poor retention is a leaky bucket.
- **Unit:** percent (%).
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** The applicant-tracking and HRIS systems, with the critical-AI-role list maintained by the AI function and HR.
- **Typical range:** No credible public AI-specific fill-and-retention benchmark. Foundry's State of the CIO 2026 found about 40% of leaders cite a lack of in-house expertise as a top barrier to scaling AI (n=662 IT leaders plus 249 line-of-business, 2026) [[36]](#15-references) [Volatile - verified June 2026, reverify before use] - evidence the talent gap is acute, not a fill-rate range. Set targets against your own workforce plan.

##### M-23 AI tool user satisfaction

- **Definition:** User-reported satisfaction or trust with deployed AI tools (survey index).
- **Formula:** A survey index, for example mean satisfaction on a normalized 0 to 100 scale, or a net-satisfaction score = (% satisfied) - (% dissatisfied). State the instrument, the scale, and the response rate; a low response rate makes the index unreliable.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy.
- **Data source:** Periodic user-experience or trust surveys of the deployed-tool population, ideally tied to the same population as [M-05](#8-kpiokr-and-formulas-library).
- **Typical range:** No credible cross-industry benchmark; the index depends on the instrument and scale chosen, so external numbers are not comparable. Pair satisfaction with active usage ([M-05](#8-kpiokr-and-formulas-library)) and value ([M-02](#8-kpiokr-and-formulas-library)) - high satisfaction with low usage, or high usage with low trust, are both signals worth surfacing.

##### M-24 Board and CEO confidence in the AI program

- **Definition:** Board or CEO-reported confidence in AI governance and value delivery (a maturity signal, surveyed periodically).
- **Formula:** A periodic structured survey of the Board and CEO scored on a normalized 0 to 100 scale across a fixed set of dimensions (value delivery, governance and risk posture, talent and operating model, regulatory readiness). Keep the dimensions and respondents stable so the trend is meaningful.
- **Unit:** index 0 to 100.
- **Leading/Lagging:** Lagging.
- **Maturity:** Proxy. It is a perception measure, not an outcome; it is valuable precisely because the mandate is granted and renewed on perceived confidence, but it can be inflated by good storytelling, so read it alongside the value and risk metrics.
- **Data source:** A short periodic survey of the Board and CEO, run by the corporate secretary or the CAIO's office.
- **Typical range:** No credible public benchmark for a board-confidence index. As context for why this is worth tracking, NACD's 2025 board-practices data reported more than 62% of directors scheduling full-board AI agenda time and about 40% of companies charging a committee with AI oversight, up from roughly 11% a year earlier (October 2024 commission; 2025 survey) [[27]](#15-references) [Volatile - verified June 2026, reverify before use] - boards are engaging, which is what makes their confidence a measurable and consequential signal. Trend your own index.

#### Worked examples

The following five worked calculations show the formulas applied with explicit numbers, units, and stated assumptions. The figures are illustrative inputs chosen to demonstrate the calculation, not benchmarks.

**Worked example 1 - [M-01](#8-kpiokr-and-formulas-library) AI use-case-to-production conversion rate (anti-pilot-purgatory).**
Assumptions: over the trailing 18 months, the AI intake register recorded 40 initiated use cases. "Sustained production" is defined as live and serving real users for at least 90 consecutive days. At period end, 9 use cases met that bar; 6 more were live but under 90 days (not yet counted), and the rest had stalled in pilot or been stopped.
Calculation: 9 / 40 x 100 = 22.5%.
Reading: a 22.5% conversion rate means roughly three in four initiated use cases never reach sustained production - the pilot-purgatory signal. Reported alone it is incomplete; pair it with [M-02](#8-kpiokr-and-formulas-library) (did the 9 deliver their promised value?) and [M-11](#8-kpiokr-and-formulas-library) (are they generating incidents in production?).

**Worked example 2 - [M-02](#8-kpiokr-and-formulas-library) AI value realized vs approved business cases (benefits realization).**
Assumptions: three AI use cases reached production with approved business cases promising, in total, 12,000 hours of annual time saved. Measured against a pre-deployment baseline over the first full year, they delivered 8,400 hours saved (use case A delivered 5,000 of a promised 6,000; B delivered 3,400 of 4,000; C delivered 0 of 2,000, having been quietly abandoned after launch).
Calculation: 8,400 / 12,000 x 100 = 70%.
Reading: 70% benefits realization is a credible, honest figure - and the abandoned use case C (0 of 2,000) is the story behind it. Reporting the portfolio ratio with the per-case breakdown prevents the average from hiding a failure.

**Worked example 3 - [M-05](#8-kpiokr-and-formulas-library) AI adoption / active-usage rate.**
Assumptions: an AI assistant is deployed to a target population of 2,500 knowledge workers. "Active use" is defined deliberately against value as completing at least four meaningful assisted tasks in the month, not merely logging in. In the measured month, 1,500 distinct target users met that bar. (A naive login-based count would have shown 2,100 users "active.")
Calculation: 1,500 / 2,500 x 100 = 60% active-usage rate (against 84% on the gameable login definition).
Reading: the definition is the metric. The 24-point gap between the value-based (60%) and login-based (84%) figures is exactly the distortion the preamble warns about; report the value-based rate and state the definition.

**Worked example 4 - [M-09](#8-kpiokr-and-formulas-library) inference unit cost / cost-per-task (FinOps for AI).**
Assumptions: an AI workflow resolves customer support tickets. In one month it resolved 50,000 tickets end to end. Fully loaded monthly cost: model/API inference $30,000 + serving infrastructure $6,000 + retrieval and data $3,000 + allocated human-in-the-loop review $11,000 = $50,000.
Calculation: $50,000 / 50,000 tickets = $1.00 per resolved ticket.
Reading: $1.00 per resolved ticket is only meaningful against the cost of the alternative (for example, a fully loaded human-handled ticket) and as a trend. Note that human-in-the-loop review is 22% of the loaded cost here ($11,000 of $50,000); inference cost alone ($0.60/ticket) would understate the true unit economics. Track the fully loaded figure.

**Worked example 5 - [M-14](#8-kpiokr-and-formulas-library) high-risk AI impact-assessment coverage.**
Assumptions: the AI inventory ([M-13](#8-kpiokr-and-formulas-library)) lists 18 systems classified high-risk under the organization's risk-tiering scheme. "Current" requires an impact assessment completed or refreshed within the last 12 months or since the last material change. At period end, 12 high-risk systems had an in-date assessment, 3 had assessments that had expired past 12 months, and 3 had never been assessed.
Calculation: 12 / 18 x 100 = 66.7% coverage (expired and never-assessed both count as not covered).
Reading: 66.7% is a compliance gap, not a tuning target - the EU AI Act expects assessment of high-risk systems [[14]](#15-references), so the 6 uncovered systems (3 expired plus 3 never assessed) are the remediation backlog. Counting expired assessments as covered would have shown a misleading 83.3%.

## Part 3 of 3 — Plans, Toolkits and References

*Sections 9–15*

### 9) 90/180-Day Capability Plan and Credential Pathway

A new CAIO entering an organization cannot run a full competency programme on day one. The plan below is structured as a staged sprint toward a defensible baseline, not a schedule for perfection. Adapt the timing to the mandate's archetype: an A-01 (governance-and-risk-led) CAIO will front-load the AI inventory and risk-tiering steps; an A-02 (value-and-transformation-led) CAIO will front-load the use-case portfolio and adoption baseline; an A-03 (build-and-technical-led) CAIO will front-load the platform-architecture and MLOps/LLMOps state-of-play; an A-04 (consolidated CDAO) will front-load the data-foundation readiness assessment alongside the AI inventory.

#### Days 1-30: Quick Wins and Situation Awareness

**Stakeholder map and operating rhythm.** In the first two weeks, identify every peer with an AI dependency or accountability: the CIO (IT infrastructure, services), CTO (product engineering, platform), CDO or CDAO (data foundations, [C-07](#c-07-data-foundations-and-readiness-for-ai) partnership), CISO (AI security, [C-11](#c-11-ai-security-and-adversarial-resilience) partnership), CRO and General Counsel (regulatory and legal risk, [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) accountability), and CHRO (workforce and literacy, [C-12](#c-12-ai-talent-literacy-and-workforce-enablement) partnership). Map their current AI agendas -- what they own, what they are worried about, and where they expect the CAIO to be an asset rather than a new coordination cost.

**Board and CEO cadence.** Establish the reporting rhythm before the first deliverable is due. Agree with the CEO on a brief monthly AI-program update (one page; what changed, what is at risk, what decision is needed) and with the Board or its AI or technology committee on a quarterly review agenda structured around value, risk, and governance maturity. Section 12 provides the agenda templates; do not improvise the format -- a consistent structure builds credibility faster than a dense first-deck.

**AI inventory baseline.** Begin cataloguing AI systems in use, initiated, or under procurement. The inventory need not be complete at 30 days -- completeness is an [M-13](#8-kpiokr-and-formulas-library) metric you will track over time -- but you need a working instrument and a triage methodology before you can risk-tier anything. A starter registry: system name and owner, use case, data used, output type, human-oversight level, and a provisional risk tier (high / medium / low by analogy to EU AI Act categories, [C-09](#c-09-ai-governance-policy-and-regulatory-fluency); [M-13](#8-kpiokr-and-formulas-library), [M-14](#8-kpiokr-and-formulas-library)).

**Policy baseline.** Identify which, if any, AI-use policy exists and whether it is enforced. Shadow AI and ungoverned tool sprawl (Section 13) take hold in the gap between policy publication and enforcement; documenting the gap at day 30 is more useful than drafting a new policy you cannot yet enforce.

**Quick wins to signal credibility.** Pick one or two already-in-flight AI initiatives that are stalled or at risk. Unblock one through a decision (funding, priority, resourcing) that only a CAIO can make. Publish the AI inventory framework and risk-tiering criteria so teams know the rules of engagement. These moves demonstrate authority and value faster than a strategy document.

#### Days 31-60: Foundational Enablers

**AI portfolio and risk-tiering calibration.** With a 30-day inventory draft in hand, apply your risk-tiering methodology and produce an AI portfolio view: what is in production, what is in pilot, what is in exploration, and what the risk tier of each is. Identify the pilot-purgatory cases -- use cases with positive pilots but no path to production -- and schedule structured go/no-go decisions ([C-02](#c-02-ai-value-realization-and-portfolio-management); [M-01](#8-kpiokr-and-formulas-library)). Share the portfolio view with the CEO and the relevant domain heads; it becomes the recurring artefact you update quarterly.

**Governance and policy infrastructure.** Draft or revise the enterprise AI use policy ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency)), including the AI acceptable-use rules, the inventory and registration requirement, the go/no-go gate criteria, and the escalation path for high-risk decisions. Convene or nominate the AI governance body (standing AI Governance Board or equivalent) with clear decision rights, not just an advisory forum. Establish the RACI for AI decisions against the peer map from days 1-30 and surface it to the CEO.

**Data-foundation readiness.** Conduct a focused data-readiness assessment ([C-07](#c-07-data-foundations-and-readiness-for-ai), [M-12](#8-kpiokr-and-formulas-library)) in partnership with the CDO or CDAO: which of the portfolio's high-priority use cases are blocked or degraded by data quality, lineage, or access gaps? This is an input to your 90-day prioritization, not an independent programme; the CAIO diagnoses and escalates, the CDO/CDAO owns remediation.

**AI security baseline.** Co-develop with the CISO an AI threat model covering the active AI systems: prompt injection, data poisoning, model and tool supply-chain risk ([C-11](#c-11-ai-security-and-adversarial-resilience); [M-19](#8-kpiokr-and-formulas-library), [M-20](#8-kpiokr-and-formulas-library)) [[11]](#15-references) [[12]](#15-references). Agree on red-team cadence and coverage targets ([M-19](#8-kpiokr-and-formulas-library)). The CAIO's role is to demand and track this, not to run the security programme.

**Operating-rhythm lock-in.** By day 60, the board/CEO cadence should be running, the AI inventory should have its first complete-enough version for risk tiering, and the governance body should have held its first meeting with a real agenda item.

#### Days 61-90 and Through 180: Systemic Changes

The following actions should be sequenced based on archetype priority, but all should be in motion or complete by the 180-day mark.

1. **Publish an enterprise AI strategy ([C-01](#c-01-ai-vision-strategy-and-business-alignment)).** A two-to-three-page strategy that names the value thesis, the build/buy/partner posture, the risk appetite, and the three to five priority use-case bets for the next 12 months. This is the document the Board needs to hold the CAIO accountable; without it, governance is reactive.
2. **Institutionalize the AI value-realization process ([C-02](#c-02-ai-value-realization-and-portfolio-management)).** Every AI initiative above a materiality threshold has an approved business case with [M-02](#8-kpiokr-and-formulas-library) benefits-realization milestones and a go/no-go production gate. The portfolio view from day 60 becomes the standing governance artefact refreshed quarterly.
3. **Establish eval-driven development standards ([C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture), [C-06](#c-06-ai-engineering-mlopsllmops-and-operations)).** Define the minimum evaluation and monitoring standards for AI systems in production: what evals are required, what monitoring is in place, and what the incident and drift response process is ([M-07](#8-kpiokr-and-formulas-library), [M-10](#8-kpiokr-and-formulas-library), [M-11](#8-kpiokr-and-formulas-library), [M-16](#8-kpiokr-and-formulas-library)). Generative and agentic systems are evaluated, monitored systems, not deterministic software.
4. **Launch AI literacy programme ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement), [M-21](#8-kpiokr-and-formulas-library)).** A role-differentiated literacy programme targeting at minimum the executives, the governance team, and the highest-risk deployment teams. This is both an adoption lever ([C-13](#c-13-change-leadership-and-ai-adoption)) and a regulatory obligation where EU AI Act Article 4 applies [[14]](#15-references).
5. **Establish responsible-AI and impact-assessment practice ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency), [M-14](#8-kpiokr-and-formulas-library)).** Define which systems require an AI impact assessment, assign responsible parties, and complete the first wave for all current high-risk systems. Connect impact assessments to the risk tier and the governance body's agenda.
6. **Regulatory compliance baseline ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency), [M-17](#8-kpiokr-and-formulas-library), [M-18](#8-kpiokr-and-formulas-library)).** Map the organization's EU AI Act provider/deployer classification, identify the Annex III high-risk systems and their August 2026 obligations (base Regulation; monitor Digital Omnibus adoption status) [[14]](#15-references) [[15]](#15-references), and agree on a sector-specific regulatory calendar. Include OMB [M-25](#8-kpiokr-and-formulas-library)-21 duties if in the federal sector [[23]](#15-references) [Volatile - verified June 2026, reverify before use].
7. **Operating-model design and RACI ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)).** Formalize the operating model (centralized / CoE / federated / hub-and-spoke; see Section 10 for trade-offs) with a written RACI and a funding model. Clarity on who funds what AI investment prevents the CAIO from becoming a coordination cost with no budget.
8. **Sourcing strategy and model supply-chain governance ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management), [M-09](#8-kpiokr-and-formulas-library)).** Establish a policy for foundation-model selection, open-versus-closed posture, third-party AI risk review, and contract standards for AI vendors. Inference economics ([M-09](#8-kpiokr-and-formulas-library)) should be in the first FinOps-for-AI review.
9. **Talent plan and retention of critical AI roles ([C-12](#c-12-ai-talent-literacy-and-workforce-enablement), [M-22](#8-kpiokr-and-formulas-library)).** Agree with the CHRO on a priority AI-role map, compensation-competitiveness review, and near-term fill plan. AI talent markets are tight; a six-month reactive search for a critical role is a programme risk.
10. **First CAIO report to the Board ([C-04](#c-04-stakeholder-influence-board-and-executive-communication), [M-24](#8-kpiokr-and-formulas-library)).** Use the quarterly template from Section 12. Present the AI portfolio, value delivered versus business cases, risk-tier summary and any high-risk escalations, regulatory readiness status, and the literacy coverage metric. This anchors board confidence and the narrative of a governed, value-delivering AI programme.

---

#### Credential and Capability Pathway

For an emergent role, demonstrated delivery outcomes -- use cases in production, a governed AI programme, board confidence earned, regulatory readiness held current -- outweigh any single credential. No credential substitutes for a track record of scaling AI value and governing risk in a real enterprise. That said, credentials signal domain knowledge, provide structured learning, and are increasingly asked for by boards and nomination committees.

| Credential | Body | Prerequisites | Competency domains it signals | Remarks |
|---|---|---|---|---|
| IAPP AIGP (Artificial Intelligence Governance Professional) | IAPP | None | Domain C ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency)): enterprise AI governance (enterprise sense), responsible AI, regulatory fluency | Governance-first; body of knowledge v2.1, February 2026; updated periodically [[37]](#15-references) [Volatile - verified June 2026, reverify before use] |
| ISO/IEC 42001 Lead Implementer | PECB | None formal | Domain C ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency), [C-10](#c-10-ai-risk-and-model-risk-management)): AIMS implementation, governance policy, risk controls mapped to ISO 42001 Annex A | Strongest signal for the AIMS-implementation layer of AI governance; no formal prior certification required [[40]](#15-references) [Volatile - verified June 2026, reverify before use] |
| ISACA AAISM (Advanced in AI Security Management) | ISACA | Active CISM or CISSP required | Domain C ([C-11](#c-11-ai-security-and-adversarial-resilience)): AI security governance and risk, adversarial risk management | Requires CISM or CISSP; signals AI security governance competence for a CISO-partnership role [[38]](#15-references) [Volatile - verified June 2026, reverify before use] |
| ISACA AAIA (Advanced in AI Audit) | ISACA | CISA or equivalent audit/accounting designation required | Domain C ([C-09](#c-09-ai-governance-policy-and-regulatory-fluency), [C-10](#c-10-ai-risk-and-model-risk-management)): governance audit, AI risk audit, AI operations audit | Strongest signal for audit and assurance dimension of [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) and [C-10](#c-10-ai-risk-and-model-risk-management) [[39]](#15-references) [Volatile - verified June 2026, reverify before use] |
| ISC2 AI Security Certificate | ISC2 | None (continuing education certificate) | Domain C ([C-11](#c-11-ai-security-and-adversarial-resilience)): AI threat landscape, AI security controls, AI risk in context of cybersecurity | Six courses, 16 CPE; launched July 2025; ISC2 also integrated AI topics into core exams April 2026 [[42]](#15-references) [Volatile - verified June 2026, reverify before use] |

**Suggested pathway by archetype.** An A-01 (governance-and-risk-led) CAIO benefits most from IAPP AIGP followed by ISO/IEC 42001 Lead Implementer. An A-02 (value-and-transformation-led) CAIO benefits most from IAPP AIGP as a governance anchor, since the value track has no equivalent credential. An A-03 (build-and-technical-led) CAIO benefits most from the ISACA AAISM if already CISM/CISSP-qualified, or the ISC2 AI Security Certificate as an accessible first step. An A-04 (consolidated CDAO) CAIO benefits from ISO/IEC 42001 Lead Implementer and IAPP AIGP together to cover the governance span. The most important learning investment for any archetype, however, is hands-on delivery: run an eval-driven development cycle, chair an AI impact assessment, defend a risk-tiering decision with a regulator or internal auditor, or manage an AI incident. Credentials demonstrate awareness; delivery demonstrates competence.

---

### 10) Operating Model Patterns and Benchmarks

How the CAIO organizes the AI function is itself a strategic choice that shapes speed, governance, talent economics, and cultural fit. No single operating model is universally correct; the right choice depends on the organization's size, pace, AI maturity, regulatory environment, and the CAIO's archetype mandate [[29]](#15-references) [[46]](#15-references).

#### The Four Patterns

**Centralized AI function.** All AI capability -- strategy, engineering, data science, governance, and operations -- sits in a single team reporting to the CAIO. Advantages: unified governance, consistent tooling, easier talent concentration, clear accountability. Disadvantages: bottleneck risk (Section 13 failure mode: over-centralized bottleneck), slower business-unit adoption, and the perception that AI is the CAIO's responsibility rather than the business's. Best fit: early-stage AI programmes, highly regulated environments where a single accountable team reduces compliance risk, or organizations where the AI maturity of business units is too low to support distributed delivery.

**AI Center of Excellence (CoE).** A central AI CoE sets standards, builds platforms, and provides shared services (model registry, evaluation infrastructure, LLMOps tooling), while business units deploy and operate AI against those standards using their own resources. Advantages: consistent standards without a delivery bottleneck; scales without proportional headcount growth in the centre. Disadvantages: the CoE can drift into a gatekeeping bureaucracy if its standards are not kept lean; business-unit AI engineers may build around it if the central services are slow or opaque. Best fit: mid-to-large enterprises with sufficient per-business-unit technical capacity and a governance imperative.

**Federated or embedded.** AI capability is distributed into business units, with the CAIO providing a thin central layer of policy, standards, and oversight and no significant central delivery team. Advantages: maximum business-unit speed and ownership. Disadvantages: highest governance and consistency risk; shadow AI and tool sprawl (Section 13) are endemic without strong policy enforcement; talent becomes fragmented and career-pathed away from the AI community. Best fit: very large organizations with mature business-unit AI teams, or post-CoE organizations that have embedded successfully and are maintaining the central governance layer.

**Hub-and-spoke.** A hybrid: a central hub holds the platform, governance, key enabling capabilities, and the most strategically sensitive models, while dedicated "spoke" AI teams sit inside major business units with a strong dotted line to the hub. MIT CISR finds that AI is blurring IT and business-unit boundaries and forcing operating models to be rethought (December 2025, n=152) [[29]](#15-references), and the hub-and-spoke pattern is a common response to that tension. Advantages: balances governance with speed; keeps critical platforms and risk controls central while enabling domain-specific delivery. Disadvantages: requires disciplined RACI and budget discipline; the hub/spoke interface is the most common point of friction.

#### Funding Model

Central budgeting for a shared AI platform and governance function, combined with business-unit budget ownership for domain-specific AI investments, is the most common arrangement for CoE and hub-and-spoke models. Purely centralized models often struggle to recover costs from business units; purely decentralized models lose the economics of shared infrastructure. Regardless of model, the CAIO needs a clear answer to "who funds what" before the operating-model design is final: misaligned funding is the fastest way for an AI function to become a coordination cost without authority.

#### RACI Summary (default for a blended A-01/A-02 enterprise CAIO)

| Decision or activity | CAIO | CIO | CTO | CDO/CDAO | CISO |
|---|---|---|---|---|---|
| Enterprise AI strategy and portfolio | **A/R** | C | C | C | I |
| AI/ML and agentic platform, MLOps/LLMOps | **A** | C | R | C | C |
| AI governance, policy, AI inventory | **A/R** | C | C | C | C |
| AI security and adversarial resilience | C | I | C | I | **A/R** |
| Governed data foundation for AI | C | I | I | **A/R** | C |
| AI literacy and workforce enablement | **R** | I | I | I | I |

#### Spans, Layers, and Benchmarks

AI-function benchmarking data is thin and fast-moving, and much of what is published is vendor-sourced or not disaggregated by archetype, sector, or company size [[46]](#15-references). The figures below are indicative, not normative.

**Heidrick & Struggles' 2026 AI, Data and Analytics Officers report** (February 2026, public data only) documents a wide range of AI-function structures, reporting lines, and compensation arrangements for AI leadership [[46]](#15-references) [Volatile - verified June 2026, reverify before use]; treat its structure and directional data as credible public information, but do not treat specific headcount or spend figures as settled benchmarks.

**MIT CISR's December 2025 study** (n=152 enterprises) identifies four operating models in the AI era and finds that AI-leading organizations are blurring IT and business-unit boundaries, with operating-model redesign as the primary mechanism [[29]](#15-references). The study does not publish specific CAIO-function headcount benchmarks; cite it for the directional pattern rather than a staffing number.

Where vendor benchmarks (Gartner, IDC, McKinsey) are available, flag the sponsor and sample carefully and treat them as directional. The single most defensible benchmark is the organization's own AI-to-production conversion rate ([M-01](#8-kpiokr-and-formulas-library)) and value realized versus business cases ([M-02](#8-kpiokr-and-formulas-library)): these measure whether the operating model is working, not whether it looks like a peer.

**Sourcing mix.** Most AI functions at scale operate a blend of in-house engineers and data scientists (for proprietary models, sensitive data, and governance-critical systems), foundation-model API consumption (for generative AI capabilities where the economic case for in-house training is weak), systems-integrator capacity (for large-scale deployment and integration projects), and managed AI services. The CAIO's role in sourcing is to set the open-versus-closed posture, maintain the model-supply-chain governance policy ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)), and ensure third-party AI vendors meet the same risk, security, and responsible-AI standards as internal systems ([M-15](#8-kpiokr-and-formulas-library), [M-19](#8-kpiokr-and-formulas-library)).

---

### 11) Sector and Geography Modifiers

The base framework is global and industry-agnostic. This section names where specific sector obligations or geographic regimes tighten the competency requirements or change the compliance floor. Where a regime is in flux, it carries a volatility flag; verify current status before board use.

#### Financial Services

Model risk management is a formal regulatory discipline in financial services, with the US Federal Reserve and OCC's SR 11-7 (model risk management) the most-cited analogue for AI/ML model validation, monitoring, and governance ([C-10](#c-10-ai-risk-and-model-risk-management)). Banks, asset managers, and payment processors applying SR 11-7 by analogy to AI systems face a higher evidentiary bar for model documentation, validation, and drift monitoring than general-enterprise organizations. Fair-lending compliance (Equal Credit Opportunity Act, Fair Housing Act, and ECOA) adds a specific layer to any credit or underwriting AI: disparate-impact analysis is mandatory, and model outputs must be explainable to applicants and regulators ([C-08](#c-08-responsible-ai-ethics-and-trust), [C-09](#c-09-ai-governance-policy-and-regulatory-fluency)). The EU Digital Operational Resilience Act (EU DORA, Regulation (EU) 2022/2554) creates ICT and AI-system risk management, testing, and incident reporting obligations for EU financial-sector entities; note the disambiguation -- EU DORA (Digital Operational Resilience Act) is a distinct regime from DORA (DevOps, Four Keys) research metrics, which this framework does not use.

#### Healthcare and Life Sciences

The FDA's draft guidance on AI-enabled device software functions (lifecycle and marketing submissions) [[21]](#15-references) [Volatile - verified June 2026, reverify before use: still DRAFT; do not cite as settled requirement] sets out lifecycle expectations for AI and machine-learning-based software as a medical device (SaMD). A companion Predetermined Change Control Plan guidance was finalized December 2024, but the main AI-device lifecycle guidance remained in draft as of June 2026 with the comment period closed April 2025. CAIOs in health systems or medtech deploying AI in clinical decision support or diagnostics must treat the draft guidance as the operative standard-in-formation and track its finalization. HIPAA overlaps with AI when the AI system processes protected health information; de-identification, minimum-necessary, and business-associate requirements apply to AI training pipelines as well as outputs. Clinical AI validation standards (peer-reviewed literature, prospective evaluation) impose an evidence bar for clinical deployment that exceeds the commercial norm.

#### Insurance

The NAIC Model Bulletin on the Use of AI Systems by Insurers (adopted December 2023, adopted by more than half of US states by early 2026) [[22]](#15-references) [Volatile - verified June 2026, reverify before use: state adoption is increasing] expects insurers to govern AI through documented programmes covering accountability, risk management, and non-discrimination. Underwriting and claims-adjudication AI with disparate-impact potential require the same explainability and audit trail as financial-services credit models. US state-by-state adoption of the NAIC bulletin means the compliance floor is rising at different rates across jurisdictions; a multi-state insurer CAIO needs a state-by-state readiness map updated at least annually.

#### HR and Employment

NYC Local Law 144 (effective 2023, enforcement since 5 July 2023) [[19]](#15-references) requires an annual independent bias audit of any automated employment decision tool (AEDT) used in hiring or promotion of NYC-based workers, with public posting of audit summaries and candidate notice. The EEOC's guidance on AI in employment enforces Title VII and the ADA against discriminatory AI outputs regardless of intent [[20]](#15-references) [Volatile - verified June 2026, reverify before use]. Other US states (Illinois, Maryland, and others) have enacted or proposed AI-in-employment-specific disclosure and audit requirements; the landscape is fragmenting. Any CAIO at an organization using AI in talent acquisition, performance management, or workforce planning needs an HR-AI compliance calendar mapped to the relevant jurisdictions.

#### Public Sector (US Federal)

OMB Memorandum [M-25](#8-kpiokr-and-formulas-library)-21 (3 April 2025) is the operative authority for US federal agency CAIOs [[23]](#15-references) [Volatile - verified June 2026, reverify before use]: it requires each covered agency to designate a CAIO within 60 days, stand up an AI Governance Board within 90 days, publish a public AI use-case inventory, and apply minimum practices to high-impact AI. The federal CAIO sits closest to the A-01 (governance-and-risk-led) archetype by statute, with additional transparency and acquisition duties under [M-25](#8-kpiokr-and-formulas-library)-22 [[24]](#15-references). EO 14179 (January 2025) directed review of Biden-era AI actions and retains the agency CAIO structure; the CAIO Council is established under [M-25](#8-kpiokr-and-formulas-library)-21 [[26]](#15-references) [Volatile - verified June 2026, reverify before use]. Public-sector CAIOs should treat [M-25](#8-kpiokr-and-formulas-library)-21 minimum practices as the mandatory floor and read the enterprise competencies through the lens of a governance-first mandate with public-accountability and FedRAMP procurement overlays.

#### Geographic Modifiers

**EU AI Act and GPAI.** The EU AI Act [[14]](#15-references) [Volatile - verified June 2026, reverify before use] imposes obligations phased by risk tier: prohibited practices and AI literacy (Article 4) from February 2025; GPAI provider obligations from August 2025; Annex III high-risk obligations from 2 August 2026 under the base Regulation. The Digital Omnibus proposal (COM/2025/836) would defer the Annex III high-risk date to 2 December 2027, but as of 1 June 2026 that proposal has reached political agreement (7 May 2026) but is NOT yet adopted or published in the Official Journal; the base-Regulation date of 2 August 2026 remains legally binding until Official Journal publication [[15]](#15-references) [Volatile - verified June 2026, reverify before use: confirm before relying on the deferred date]. The GPAI Code of Practice (finalized 10 July 2025) applies to GPAI model providers under Article 56 [[16]](#15-references). GDPR overlaps with the AI Act where the AI system processes personal data, particularly for bias-testing and explainability [[17]](#15-references). Providers (who place AI systems on the EU market) and deployers (who put systems into service) have distinct obligations; mis-classifying the organization's role is a named failure mode (Section 13).

**US state patchwork.** Colorado SB 26-189, the Automated Decision-Making Technology Act (signed 14 May 2026, effective 1 January 2027) [[18]](#15-references) [Volatile - verified June 2026, reverify before use: AG rulemaking pending], replaces the original Colorado AI Act (SB 24-205) with a notice-and-transparency framework for automated decision-making in consequential decisions. Cite SB 26-189, not the superseded SB 24-205. The US state AI-law landscape is fragmenting; a multi-state enterprise CAIO should maintain a state-by-state compliance calendar updated at least twice yearly.

**UK.** The UK has maintained a pro-innovation, sector-regulator approach rather than a horizontal AI Act: the AI Safety Institute and existing sector regulators (FCA, ICO, CQC, and others) are the operative authorities. The UK AI Opportunities Action Plan (January 2025) and the AI Safety Institute's evaluations are the primary public signals of UK AI governance direction [Volatile - verified June 2026, reverify before use].

**China.** China has enacted multiple AI-specific measures (algorithm recommendation rules, deep-synthesis rules, and the Measures on Generative AI Services), with more anticipated; any enterprise with China operations or a China-facing AI system requires legal counsel current on the Chinese-language primary texts [Volatile - verified June 2026, reverify before use].

**Data sovereignty.** EU GDPR, EU-US Data Privacy Framework, China's PIPL, and a growing number of national data-localization and sovereign-AI requirements affect where AI training data can be processed and where model outputs can flow. The CAIO must partner with the General Counsel and CDO/CDAO to map data-sovereignty constraints before deploying cross-border AI systems.

---

### 12) Board and Executive Engagement Toolkit

The CAIO's mandate is granted and renewed in the executive room. This section provides the templates and structure for building the ongoing board and CEO relationship around AI -- not for the first-impression deck, but for the standing rhythm that builds durable institutional confidence ([C-04](#c-04-stakeholder-influence-board-and-executive-communication); [M-24](#8-kpiokr-and-formulas-library)) [[27]](#15-references).

#### Quarterly Board / AI-Committee Deck Outline

A quarterly AI report to the full board or its designated AI or technology committee should be structured, consistent, and brief -- twelve to sixteen slides is the upper limit for a board setting. NACD reports that more than 62% of directors are scheduling full-board AI time and about 40% of companies are charging a committee with AI oversight, up from roughly 11% a year earlier (NACD, 2025 board-practices survey) [[27]](#15-references) [Volatile - verified June 2026, reverify before use], which means boards are increasingly active participants, not passive recipients.

**Recommended structure:**

1. **AI portfolio summary** (two slides). The active use-case portfolio: what is in production, what is in pilot, what is at the go/no-go gate, and what has been discontinued. [M-01](#8-kpiokr-and-formulas-library) (use-case-to-production conversion rate) is the headline anti-pilot-purgatory metric; show it alongside [M-02](#8-kpiokr-and-formulas-library) (value realized versus approved business cases) so value is paired with conversion.
2. **Value and investment narrative** (two slides). AI-attributable revenue or cost impact ([M-03](#8-kpiokr-and-formulas-library)) against a stated baseline, with the caveats on attribution; AI portfolio return or payback ([M-04](#8-kpiokr-and-formulas-library)). Be explicit about what you can and cannot attribute -- a board that learns attribution methodology from you is harder to mislead by a subsequent AI vendor.
3. **Governance and risk summary** (three slides). AI inventory coverage ([M-13](#8-kpiokr-and-formulas-library)) and high-risk impact-assessment coverage ([M-14](#8-kpiokr-and-formulas-library)); active risk tiering and any escalated high-risk decisions; regulatory readiness coverage ([M-18](#8-kpiokr-and-formulas-library)) with the current EU AI Act and sectoral compliance calendar; control conformance to NIST AI RMF or ISO/IEC 42001 ([M-17](#8-kpiokr-and-formulas-library)). Flag volatility: boards should know which regulatory dates are legally binding and which are subject to pending adoption [[14]](#15-references) [[15]](#15-references).
4. **AI incident and safety summary** (one slide). AI incident rate ([M-11](#8-kpiokr-and-formulas-library)) for the period; incident severity and resolution; AI security test coverage ([M-19](#8-kpiokr-and-formulas-library)) and any significant adversarial findings.
5. **Adoption and workforce summary** (two slides). AI adoption/active-usage rate ([M-05](#8-kpiokr-and-formulas-library)); AI literacy coverage ([M-21](#8-kpiokr-and-formulas-library)); AI tool user satisfaction ([M-23](#8-kpiokr-and-formulas-library)). Adoption metrics without value metrics flatter the programme; present them together.
6. **Decisions required** (one slide). The one to three decisions the board is being asked to make or endorse: a high-risk go/no-go, a significant investment commitment, a policy change, or a regulatory-response approach.
7. **Forward look** (one slide). The next quarter's priority risks, the next significant regulatory milestone, and the CAIO's assessment of the programme's trajectory.

#### AI Value-and-Risk Transparency Pack

For the CEO and the executive committee, a monthly one-to-two-page update with: what changed in the AI portfolio this month (new productions, stalled pilots, discontinued cases); the risk-tiering changes and any new high-risk escalations; the operational health indicators ([M-10](#8-kpiokr-and-formulas-library), [M-11](#8-kpiokr-and-formulas-library)); and the one decision the CEO needs to make before the next board meeting. Keep it under two pages; a CEO who asks for more detail has found something interesting.

#### Responsible-AI and Risk-Narrative Template

When presenting a high-risk AI system for approval or review, a responsible-AI narrative template provides: the use-case definition and business-value case; the risk tier and the basis for that tiering; the impact assessment findings and who reviewed them; the fairness and explainability measures in place; the human-oversight design; the monitoring and incident-response plan; and the regulatory compliance status. This template turns a go/no-go decision into a governed process rather than a political negotiation.

#### AI Portfolio and Investment Narrative

For budget cycles, the CAIO needs a portfolio narrative that: frames the AI investment as a risk-adjusted book (not a list of projects) with a portfolio return ([M-04](#8-kpiokr-and-formulas-library)); separates platform investment (which enables many future use cases) from use-case investment (which delivers specific value); and shows the risk and governance cost as part of the total, not as overhead to be minimized. Boards and CFOs who see governance as a cost centre can be redirected by showing the counterfactual cost of an ungoverned AI incident.

#### AI Maturity and Ambition Story

Periodically (annually or when the strategy is refreshed), a maturity narrative positions the organization's AI programme against a scaled maturity model (Gartner-style, or the NIST AI RMF maturity tiers publicly described) and proposes the next ambition level [[35]](#15-references). The narrative should be honest: a maturity level that the board cannot verify from the evidence signals in the quarterly deck is a red flag, not a confidence builder.

#### Scenario and Tabletop Outlines

**Scenario 1: AI incident (harmful or non-compliant output).** A deployed generative or agentic AI system produces an output that causes harm, violates policy, or triggers regulatory attention. The tabletop should test: How is the incident detected? What is the escalation path to the CAIO, CEO, and board? What is the public or regulatory communication response? What is the immediate containment step (isolate, suspend, or roll back the model)? What is the post-incident review process and timeline? The incident response standard should be defined before the incident -- the AI incident response protocol is a deliverable of the 90-day plan.

**Scenario 2: Major AI go/no-go decision.** A business unit proposes deploying an AI system in a high-risk use case (credit scoring, clinical decision support, large-scale employee-monitoring AI). The tabletop tests the governance process: Does the impact assessment cover the material risks? Is the human-oversight design adequate? What is the regulatory classification and obligation? Does the CISO sign off on the security posture? Does legal sign off on the regulatory risk? Who makes the final go/no-go decision, and on what authority? This scenario exposes gaps in the governance infrastructure before they matter.

---

### 13) Failure Modes and Anti-Patterns

This is the single source of full treatment for CAIO failure modes. One-line previews appear in Sections 1 and 3; all substance is here. The failure modes apply across archetypes, weighted by archetype note where they weight differently.

**Pilot purgatory and unrealized ROI.** The most prevalent failure mode: AI use cases accumulate in pilot without ever reaching sustained production. The root causes are typically a combination of an unclear production path in the original business case, insufficient MLOps/LLMOps infrastructure to productionize reliably, organizational resistance to changing the workflow the AI is meant to improve, and an absence of a formal go/no-go production gate. The anti-pilot-purgatory metric ([M-01](#8-kpiokr-and-formulas-library)) and the benefits-realization metric ([M-02](#8-kpiokr-and-formulas-library)) are the primary diagnostic signals. Only about 25% of organizations have moved 40% or more of their AI pilots into production (Deloitte, January 2026, n=3,235) [[33]](#15-references); the median is stuck.

**Governance theater.** Publishing an AI policy, forming an AI ethics committee, and announcing a set of responsible-AI principles -- without a live AI inventory, enforced gates, actual decision rights, or anyone accountable for follow-through. Governance theater provides liability cover without reducing risk. It is detectable by asking: Can you show me the AI inventory? Can you show me the last impact assessment? Can you show me the last AI governance body meeting minutes and what decision was made? If the answer is no to any of these, the governance is theater.

**Ethics-washing.** Asserting responsible-AI values in public communications while deploying AI systems without the operational infrastructure to enforce those values: no fairness testing, no explainability tooling, no contestation mechanism, no independent audit. Ethics-washing erodes internal and external trust faster than it builds it; the evidence signal is the gap between the stated responsible-AI commitment and the coverage of [M-14](#8-kpiokr-and-formulas-library) (impact assessments) and [M-17](#8-kpiokr-and-formulas-library) (control conformance).

**Shadow AI and ungoverned tool sprawl.** Business units and individual employees adopting generative AI tools -- often consumer-grade, with data-sharing terms that expose confidential data to third-party training -- outside any governance framework, because the CAIO's governance process is too slow or opaque to be useful. Shadow AI is partly a governance failure and partly a service-delivery failure: if the CAIO's AI governance process takes three months and the business unit can get a tool on a credit card in three hours, the incentives are aligned against governance. The remedy is a fast-track sanctioned-tool process, not just stricter controls.

**Treating generative and agentic systems as deterministic software.** Deploying probabilistic, instruction-following, tool-using AI systems with no evaluation pipeline, no production monitoring, no drift detection, and no adversarial testing -- because the delivery team shipped it the same way they would ship a rules engine. Generative AI produces variable outputs; agentic AI takes real-world actions. Both require evals, monitoring ([M-11](#8-kpiokr-and-formulas-library), [M-16](#8-kpiokr-and-formulas-library)), human-oversight design, and red-teaming ([M-19](#8-kpiokr-and-formulas-library)). This failure mode is especially dangerous in agentic systems because the blast radius of a tool-call error is larger than a mistaken text output [[12]](#15-references).

**Over-centralized bottleneck versus ungoverned federation.** The CAIO who centralizes every AI decision, review, and approval becomes a bottleneck that slows business-unit AI delivery and drives shadow AI. The CAIO who federates without adequate governance standards, tooling, and monitoring loses coherence, safety, and regulatory coverage. The design challenge is a governance-services model that is fast enough to be used and rigorous enough to be trusted; the hub-and-spoke operating model (Section 10) addresses this, but it requires genuine investment in the central platform and standards, not just a governance body that meets quarterly.

**Neglecting data foundations.** Treating the governed data foundation as a given rather than as a dependency that requires active management. AI systems are only as good as the data they run on; data quality, lineage, access, and unstructured-data readiness ([C-07](#c-07-data-foundations-and-readiness-for-ai); [M-12](#8-kpiokr-and-formulas-library)) are partnership obligations between the CAIO and the CDO/CDAO, not background assumptions. The failure mode is most visible when a high-priority AI initiative stalls at production because the training or inference data does not meet the quality or access standards the AI requires.

**Chasing model novelty over business value.** Pursuing the latest foundation model or agentic framework as a technical objective, without a business case, a deployment plan, or a governance review. Model novelty does not compound into business value; a rigorous use-case portfolio process ([C-02](#c-02-ai-value-realization-and-portfolio-management)) and an evaluation-driven development standard ([C-05](#c-05-ai-ml-and-generativeagentic-technical-fluency-and-architecture)) are the guardrails.

**Unmanaged model and AI supply-chain risk.** Using foundation-model APIs, open-source models, or third-party AI vendors without applying the same risk, security, and responsible-AI standards as internal systems. Third-party AI supply-chain risk includes model poisoning (data or weights), terms-of-service changes that affect data handling, vendor failure or acquisition, and lock-in. The CAIO's supply-chain governance policy ([C-14](#c-14-ai-operating-model-vendor-and-supply-chain-management)) should require a third-party AI risk review at procurement and at the annual vendor-review cycle.

**Under-investing in AI security.** Treating AI security as a subset of conventional cybersecurity and leaving it entirely to the CISO, without a shared AI-specific threat model. AI systems introduce novel attack surfaces -- prompt injection, data poisoning, model extraction, tool-call abuse in agentic systems -- that conventional security controls do not address [[11]](#15-references) [[13]](#15-references). The CISO partnership ([C-11](#c-11-ai-security-and-adversarial-resilience)) requires the CAIO to understand the AI threat model well enough to commission and review red-team findings, set [M-19](#8-kpiokr-and-formulas-library) coverage targets, and escalate AI security incidents appropriately. Under-investment is particularly expensive in agentic systems with real-world tool access.

**Mismanaging the workforce and change dimension.** Launching AI deployments that displace or significantly alter jobs without a workforce communication plan, a reskilling offer, or engagement with the CHRO and employee-relations teams. Workforce anxiety about AI is real and organizationally costly; it suppresses adoption, generates shadow-AI resistance, and creates regulatory exposure in jurisdictions with worker-consultation obligations. The CAIO's change-leadership competency ([C-13](#c-13-change-leadership-and-ai-adoption)) is the named antidote, but it requires genuine partnership with the CHRO and a genuine upskilling commitment, not a town-hall reassurance.

**A hollow mandate that duplicates the CDO or CTO.** A CAIO appointment with no distinct enterprise decision rights -- no authority over AI policy, no go/no-go power, no budget ownership -- is a coordination cost, not a C-suite executive. The hollow mandate is often the result of an organization wanting the optics of a CAIO without the accountability and decision-rights restructuring that a real CAIO requires. The symptom is a CAIO whose scope is indistinguishable from an AI lead within the CTO's or CDO's organization; the remedy is explicit, written decision rights agreed with the CEO and board before the CAIO is appointed.

**EU AI Act provider/deployer mis-classification.** Organizations deploying third-party AI systems into their own operations and treating themselves as purely a deployer -- and therefore exempt from provider obligations -- when the customization, fine-tuning, or integration work they have done crosses the regulatory threshold for provider status under the EU AI Act. The consequence is that the organization is subject to provider obligations (conformity assessment, technical documentation, CE marking) it has not prepared for. The CAIO needs legal counsel current on the Act's provider/deployer distinction to classify each system correctly [[14]](#15-references) [Volatile - verified June 2026, reverify before use].

---

### 14) Glossary and Abbreviations

This glossary defines terms used in a technical or disambiguated sense throughout this framework. Where a term is overloaded or contested, the definition states the sense used here.

**AIMS.** Artificial Intelligence Management System. A structured system for governing AI risk, performance, and accountability in an organization. ISO/IEC 42001:2023 is the first internationally certified AIMS standard [[4]](#15-references).

**AI governance (enterprise sense).** Board- and executive-level oversight, policy, accountability structures, and risk and compliance management for an organization's AI programme. Distinguished throughout this framework from model governance / MLOps (see below). The enterprise-governance sense encompasses the AI inventory, AI use policy, decision rights, the AI governance body, impact assessments, and regulatory compliance. This is the sense in which [C-09](#c-09-ai-governance-policy-and-regulatory-fluency) uses the term.

**AI governance (model governance / MLOps sense).** The technical lifecycle controls for AI and machine-learning models: model and prompt versioning, validation, evaluation pipelines, monitoring, drift detection and remediation, and rollback. This sense is used in [C-06](#c-06-ai-engineering-mlopsllmops-and-operations) and [C-10](#c-10-ai-risk-and-model-risk-management). The two senses are kept rigorously distinct throughout; "AI governance" alone is never used where the sense is ambiguous.

**AI TRiSM.** AI Trust, Risk, and Security Management. Gartner's publicly described framework of four capability layers for governing AI risk: explainability (making AI outputs interpretable and auditable), ModelOps (deploying and operating AI reliably), AI application security (defending against adversarial attacks and prompt injection), and privacy (protecting personal data in AI systems) [[35]](#15-references).

**Agentic AI.** An AI system that plans and executes multi-step tasks by selecting and calling tools (APIs, code execution, web search, and so on) autonomously or with minimal human intervention, rather than simply returning a text response. Agentic systems introduce distinct operational and security risks, including goal hijack, tool misuse, identity and privilege abuse, and memory poisoning [[12]](#15-references).

**Archetype (A-01 to A-04).** The four CAIO mandate types defined in Section 2 and locked in Section 2.3: A-01 (Governance-and-Risk-Led), A-02 (Value-and-Transformation-Led), A-03 (Build-and-Technical-Led), A-04 (Consolidated Chief Data and AI Officer / CDAO variant). All competency archetype-weighting notes reference these locked IDs. Most sitting CAIOs are a blend; the labels name where the mandate's center of gravity sits.

**CAIO.** Chief AI Officer. The senior-most executive accountable for an organization's enterprise-wide AI value, governance, and capability. Distinct from: CDAO (see below), CDO (Chief Data Officer, data-only mandate), and "Head of AI" (an AI lead without enterprise decision rights). The CAIO's mandate is enterprise-wide and requires explicit decision rights over AI policy, portfolio, and go/no-go; without them, the title is hollow. The US federal CAIO is a mandated role under OMB [M-25](#8-kpiokr-and-formulas-library)-21 [[23]](#15-references), distinct from and more narrowly scoped than the general-enterprise CAIO described by this framework.

**CDAO.** Chief Data and AI Officer. An executive who consolidates the data and AI remits in one seat, sharing an operating model and budget across the governed data foundation and the AI programme. The CDAO is the A-04 archetype of this framework. Distinct from the standalone CAIO, who treats the data foundation as a CDO/CDAO partnership dependency rather than an owned remit.

**CDO.** Chief Data Officer. An executive accountable for data strategy, quality, lineage, access, and the governed data foundation. The CAIO/CDO boundary in this framework: the CAIO depends on the data foundation and co-owns the data-readiness-for-AI agenda ([C-07](#c-07-data-foundations-and-readiness-for-ai)), but does not own data management itself.

**CoE.** Center of Excellence. In AI operating-model terms, a central AI function that sets standards, builds shared platforms, and provides enabling services while business units deliver against those standards. One of the four operating-model patterns in Section 10.

**Eval / Evaluation pipeline.** A systematic test of an AI model or agent against a defined set of inputs and acceptance criteria, used to validate quality, safety, and grounding before deployment and to monitor for drift in production. Not equivalent to traditional software testing; probabilistic AI outputs require repeated, statistically meaningful sampling against acceptance thresholds ([M-07](#8-kpiokr-and-formulas-library)).

**GPAI.** General-Purpose AI. Under the EU AI Act, AI models trained on large amounts of data and capable of performing a wide range of tasks, including large language models. GPAI providers have distinct obligations under the Act from deployers of specific-purpose AI systems, with the GPAI Code of Practice (finalized 10 July 2025) providing implementation guidance [[16]](#15-references).

**Head of AI.** A senior AI leader -- often at the VP or Director level -- who lacks CAIO-level enterprise decision rights. Distinguished from a CAIO throughout this framework: a Head of AI coordinates and enables; a CAIO has accountable authority over policy, portfolio, and go/no-go decisions enterprise-wide.

**LLMOps.** Large Language Model Operations. The MLOps discipline applied specifically to large language model deployment, evaluation, monitoring, prompt management, and FinOps (inference cost discipline). A component of [C-06](#c-06-ai-engineering-mlopsllmops-and-operations).

**MLOps.** Machine Learning Operations. The engineering discipline for reliably deploying, operating, monitoring, and maintaining machine-learning models in production, including CI/CD for models, evaluation pipelines, drift detection, and rollback. A component of [C-06](#c-06-ai-engineering-mlopsllmops-and-operations).

**Model risk management (MRM).** A formal risk-management discipline for identifying, measuring, and managing risks arising from the use of quantitative models, with SR 11-7 (Federal Reserve / OCC, 2011) the most-cited standard. Applied by analogy in this framework to AI and ML models, especially in regulated sectors ([C-10](#c-10-ai-risk-and-model-risk-management)). Distinct from enterprise AI governance (enterprise sense) and from model governance / MLOps.

**NIST AI RMF.** The NIST AI Risk Management Framework (AI 100-1, January 2023): a voluntary US framework structured around four functions -- Govern, Map, Measure, Manage -- for identifying and managing AI risks [[1]](#15-references).

**Pilot purgatory.** A state in which AI use cases have passed a successful pilot but do not progress to sustained production, accumulating as unrealized ROI. The primary anti-pilot-purgatory metric is [M-01](#8-kpiokr-and-formulas-library) (AI use-case-to-production conversion rate). Full treatment of this failure mode is in Section 13.

**Provider / deployer (EU AI Act).** Under Regulation (EU) 2024/1689, a provider places an AI system on the EU market or puts it into service; a deployer uses a third-party AI system under their authority. The distinction is not purely contractual: an organization that fine-tunes, adapts, or significantly modifies a third-party AI system may be reclassified as a provider. Provider mis-classification is a named failure mode (Section 13) [[14]](#15-references).

**RAG.** Retrieval-Augmented Generation. An architecture for grounding a generative AI system's outputs in a retrieved document corpus, reducing hallucination and enabling the system to answer from organization-specific knowledge without full model fine-tuning.

**SaMD.** Software as a Medical Device. AI-based or machine-learning-based software that meets the regulatory definition of a medical device and is subject to FDA oversight in the US, including the FDA's draft AI-device guidance [[21]](#15-references).

---


### 15) References

Numbered endnotes, grouped by type. Every citation in this report resolves to an entry here. All URLs were fetched or resolved live on the access date shown (2026-06-01). Because the Chief AI Officer role and its surrounding standards and regulations move on a timescale of months, items that can plausibly change within 6 to 12 months carry a [Volatile - verified June 2026, reverify before use] flag. Prevalence and adoption figures are cited with their sample and date; where two reputable sources disagree, the spread is reported rather than an average.

#### AI risk, management and governance standards

1. NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), January 2023, NIST. https://www.nist.gov/itl/ai-risk-management-framework (accessed 2026-06-01). Voluntary framework structured around Govern, Map, Measure, Manage; the de facto US AI governance baseline cited by reference.
2. NIST Generative AI Profile (NIST AI 600-1), NIST. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (accessed 2026-06-01). July 2024; companion to AI RMF 1.0 mapping generative-AI risks to the four RMF functions.
3. NIST Adversarial Machine Learning: A Taxonomy and Terminology (NIST AI 100-2 E2025), NIST. https://csrc.nist.gov/pubs/ai/100/2/e2025/final (accessed 2026-06-01). March 2025 edition, superseding the 2023 edition; classifies evasion, poisoning, privacy and abuse attacks across predictive and generative AI. [Volatile - verified June 2026, reverify before use: NIST plans annual editions.]
4. ISO/IEC 42001:2023, Artificial intelligence management system (AIMS), ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/42001 (accessed 2026-06-01). The first certifiable international AI management-system standard; the AI analogue of ISO/IEC 27001.
5. ISO/IEC 23894:2023, AI guidance on risk management, ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/77304.html (accessed 2026-06-01). AI-specific risk guidance complementing ISO 31000; intended companion to ISO/IEC 42001.
6. ISO/IEC 22989:2022, AI concepts and terminology, ISO/IEC JTC 1/SC 42. https://www.iso.org/standard/74296.html (accessed 2026-06-01). The common AI vocabulary underpinning the SC 42 standards family.
7. ISO/IEC 38507:2022, Governance implications of the use of AI by organizations, ISO/IEC JTC 1/SC 40. https://www.iso.org/standard/56641.html (accessed 2026-06-01). Extends IT governance (ISO/IEC 38500 family) to AI, including selection of human-oversight models for the governing body.
8. OECD Recommendation on Artificial Intelligence (AI Principles), OECD. https://oecd.ai/en/ai-principles (accessed 2026-06-01). Originally 2019, updated May 2024 (sustainability, bias, GPAI); 47 adherents including the EU and US; five values-based principles and five policy recommendations.
9. UNESCO Recommendation on the Ethics of Artificial Intelligence, UNESCO. https://www.unesco.org/en/artificial-intelligence/recommendation-ethics (accessed 2026-06-01). November 2021; the first global normative instrument on AI ethics, adopted by all 193 member states, with 11 policy action areas.
10. CSA AI Controls Matrix (AICM), Cloud Security Alliance. https://cloudsecurityalliance.org/artifacts/ai-controls-matrix (accessed 2026-06-01). v1.0 (July 2025); 243 control objectives across 18 domains, aligned to ISO 42001, ISO 27001 and NIST AI RMF. [Volatile - verified June 2026, reverify before use: active roadmap.]

#### AI security

11. OWASP Top 10 for LLM Applications 2025, OWASP GenAI Security Project. https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ (accessed 2026-06-01). Released November 2024; the ten most critical LLM risks (prompt injection, sensitive-information disclosure, supply chain, data and model poisoning, excessive agency, and more). [Volatile - verified June 2026, reverify before use: OWASP revises this list.]
12. OWASP Top 10 for Agentic AI Applications 2026, OWASP GenAI Security Project. https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (accessed 2026-06-01). December 2025; agent-specific risks (goal hijack, tool misuse, identity and privilege abuse, memory and context poisoning, rogue agents). [Volatile - verified June 2026, reverify before use: first edition, cadence not yet set.]
13. MITRE ATLAS (Adversarial Threat Landscape for AI Systems), MITRE. https://atlas.mitre.org/ (accessed 2026-06-01). A living ATT&CK-style knowledge base of adversarial-AI tactics, techniques and case studies. [Volatile - verified June 2026, reverify before use: tactic and technique counts change every release; do not cite a specific count without checking the live matrix.]

#### Regulation and law

14. EU AI Act (Regulation (EU) 2024/1689), European Union. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (accessed 2026-06-01). In force August 2024; phased application, with Annex III high-risk obligations from 2 August 2026 under the base Regulation. High-risk dates would be deferred by the pending Digital Omnibus; see separate entry.
15. Digital Omnibus AI Regulation proposal (COM/2025/836), European Commission. https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal (accessed 2026-06-01). Commission proposal 19 November 2025; Council and Parliament political agreement 7 May 2026 to defer the high-risk application dates; not yet adopted or published in the Official Journal as of June 2026, so the base-Regulation dates remain legally binding until then.
16. EU General-Purpose AI (GPAI) Code of Practice, European Commission / EU AI Office. https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai (accessed 2026-06-01). Final voluntary code, 10 July 2025; transparency, copyright and safety/security for GPAI model providers under Article 56; Commission enforcement of GPAI obligations from 2 Aug 2026.
17. GDPR, Regulation (EU) 2016/679, European Parliament and Council of the EU. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679 (accessed 2026-06-01). Applies fully to AI processing personal data; AI Act Article 10(5) permits limited special-category processing for bias testing under conditions. The two regimes are complementary.
18. Colorado SB 26-189, Automated Decision-Making Technology Act, Colorado General Assembly. https://leg.colorado.gov/bills/sb26-189 (accessed 2026-06-01). Signed 14 May 2026; ADMT obligations apply from 1 Jan 2027 (replacing the original Act's 30 June 2026 date); repeals and reenacts the original Colorado AI Act (SB 24-205) as a narrower notice-and-transparency framework. [Volatile - verified June 2026, reverify before use: effective date reported variously (the act takes effect Aug 2026, the obligations 1 Jan 2027); AG rulemaking pending; cite SB 26-189, not the superseded SB 24-205.]
19. NYC Local Law 144, Automated Employment Decision Tools, NYC Department of Consumer and Worker Protection. https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page (accessed 2026-06-01). Effective 2023; enforcement since 5 July 2023; requires annual independent bias audits of AEDTs used in NYC hiring or promotion, with public summaries and candidate notice.
20. US federal enforcement-by-reference (FTC/EEOC and the NIST AI RMF), FTC / EEOC / NIST. https://www.ftc.gov/business-guidance/blog/2024/09/operation-ai-comply-continuing-crackdown-overpromises-ai-related-lies (accessed 2026-06-01). FTC, EEOC, CFPB and others reference NIST AI RMF principles; FTC's Operation AI Comply (Sept 2024) brought five actions against deceptive AI claims; underlying Title VII / ADA protections remain in force. [Volatile - verified June 2026, reverify before use: US enforcement posture is shifting.]
21. FDA draft guidance, AI-enabled device software functions (lifecycle and marketing submissions), US Food and Drug Administration. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing (accessed 2026-06-01). Draft issued Jan 2025 (comment period closed Apr 2025); the companion Predetermined Change Control Plan guidance was finalized Dec 2024. [Volatile - verified June 2026, reverify before use: still draft; do not cite as settled requirement.]
22. NAIC Model Bulletin on the Use of AI Systems by Insurers, National Association of Insurance Commissioners. https://content.naic.org/sites/default/files/inline-files/2023-12-4%20Model%20Bulletin_Adopted_0.pdf (accessed 2026-06-01). Adopted December 2023; expects insurers to govern AI through documented programs covering accountability, risk management and non-discrimination; adopted by more than half of US states by early 2026. [Volatile - verified June 2026, reverify before use: state adoption is increasing.]

#### Public-sector and federal AI policy

23. OMB Memorandum [M-25](#8-kpiokr-and-formulas-library)-21, Accelerating Federal Use of AI, US Office of Management and Budget. https://www.whitehouse.gov/wp-content/uploads/2025/02/[M-25](#8-kpiokr-and-formulas-library)-21-Accelerating-Federal-Use-of-AI-through-Innovation-Governance-and-Public-Trust.pdf (accessed 2026-06-01). 3 April 2025; rescinds [M-24](#8-kpiokr-and-formulas-library)-10; requires agency Chief AI Officers within 60 days, AI Governance Boards within 90 days, public AI use-case inventories, and minimum practices for high-impact AI; establishes the CAIO Council. The operative federal CAIO authority.
24. OMB Memorandum [M-25](#8-kpiokr-and-formulas-library)-22, Driving Efficient Acquisition of AI in Government, US Office of Management and Budget. https://www.whitehouse.gov/wp-content/uploads/2025/02/[M-25](#8-kpiokr-and-formulas-library)-22-Driving-Efficient-Acquisition-of-Artificial-Intelligence-in-Government.pdf (accessed 2026-06-01). 3 April 2025; companion to [M-25](#8-kpiokr-and-formulas-library)-21 governing how agencies acquire AI (competition, performance tracking, cross-functional procurement).
25. Executive Order 14179, Removing Barriers to American Leadership in AI, The White House. https://www.federalregister.gov/documents/2025/01/31/2025-02172/removing-barriers-to-american-leadership-in-artificial-intelligence (accessed 2026-06-01). Signed 23 Jan 2025; directs review and potential rescission of EO 14110-era actions. The CAIO and AI Governance Board requirements flow from OMB [M-25](#8-kpiokr-and-formulas-library)-21, not the EO text. Historical baseline: EO 14110 (Oct 2023) and OMB [M-24](#8-kpiokr-and-formulas-library)-10 (Mar 2024). [Volatile - verified June 2026, reverify before use.]
26. Federal Chief AI Officer (CAIO) Council, US Office of Management and Budget. https://www.councils.gov/caioc/ (accessed 2026-06-01). Established by [M-25](#8-kpiokr-and-formulas-library)-21 as the primary interagency AI coordination body, with all CFO Act agencies represented. [Volatile - verified June 2026, reverify before use: membership and agency CAIO appointments change; cite [M-25](#8-kpiokr-and-formulas-library)-21 for the mandate.]

#### Governance, board and global research

27. NACD 2024 Blue Ribbon Commission, Technology Leadership in the Boardroom, National Association of Corporate Directors. https://www.nacdonline.org/all-governance/governance-resources/governance-research/blue-ribbon-commission-reports/BRC/2024/tech-leadership-in-the-boardroom/ (accessed 2026-06-01). October 2024; board guidance on governing AI, data and cyber risk. NACD's 2025 board-practices survey reports more than 62% of directors scheduling full-board AI agenda time and about 40% of companies charging a committee with AI oversight (up from roughly 11% a year earlier). [Volatile - verified June 2026, reverify before use.]
28. WEF AI Governance Alliance Briefing Paper Series, World Economic Forum. https://www.weforum.org/publications/ai-governance-alliance-briefing-paper-series/ (accessed 2026-06-01). January 2024; the Presidio AI Framework plus responsible-transformation and global-governance papers; a 250+ member normative output, not a benchmark study.
29. MIT CISR, Enterprise IT Operating Models in the AI Era, MIT Center for Information Systems Research. https://cisr.mit.edu/publication/2025_1201_EntITOperatingModels_ThorogoodWoerner (accessed 2026-06-01). December 2025 (n=152 enterprises); identifies four operating models and finds AI is blurring IT and business-unit boundaries, requiring rethought operating models.
30. Stanford HAI Artificial Intelligence Index Report 2026, Stanford Institute for Human-Centered AI. https://hai.stanford.edu/ai-index/2026-ai-index-report (accessed 2026-06-01). April 2026 (covers 2025); organizational AI adoption around 88%; 47 countries legislating AI while governance lags technical capability. [Volatile - verified June 2026, reverify before use: updated annually.]
31. IAPP AI Governance Profession Report 2025, IAPP and Credo AI. https://iapp.org/resources/article/ai-governance-profession-report (accessed 2026-06-01). April 2025 (n=670+, 45 countries); 77% of organizations working on AI governance (about 90% among AI users); about half of AI-governance professionals sit in ethics, compliance, privacy or legal. [Volatile - verified June 2026, reverify before use.]

#### Benchmarks and market research

32. McKinsey, The State of AI in 2025, McKinsey & Company / QuantumBlack. https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai (accessed 2026-06-01). November 2025 (n=1,993 across 105 nations). 'AI high performers' (attributing 5%+ of EBIT to AI with significant value) are about 6% of respondents and far likelier to pursue enterprise-wide transformation; useful for grounding 'top-decile' proxies. [Volatile - verified June 2026, reverify before use.]
33. Deloitte, State of AI in the Enterprise, 2026 (The Untapped Edge), Deloitte. https://www.deloitte.com/us/en/about/press-room/state-of-ai-report-2026.html (accessed 2026-06-01). January 2026 (n=3,235 across 24 countries; fielded August to September 2025); only about 25% of organizations have moved 40%+ of their AI pilots into production, with about 54% expecting to within three to six months; sanctioned-AI workforce access roughly rose from under 40% to about 60% in a year. [Volatile - verified June 2026, reverify before use.]
34. IBM Institute for Business Value, CEO study on AI-era C-suite roles, IBM Institute for Business Value. https://newsroom.ibm.com/2026-05-04-ibm-study-ceos-are-reshaping-c-suite-roles-for-the-ai-era (accessed 2026-06-01). May 2026 CEO study (n=2,000) reports 76% of organizations with a CAIO, up from 26% in IBM's 2025 CAIO-specific study (n=600+ CAIOs, July 2025), which also found centralized-model CAIOs delivering up to 36% higher ROI. Cite either figure only with its sample and date; the two are frequently misquoted. [Volatile - verified June 2026, reverify before use.]
35. Gartner, AI TRiSM (Trust, Risk and Security Management), Gartner. https://www.gartner.com/en/information-technology/glossary/ai-trism (accessed 2026-06-01). Publicly described as four capability layers (explainability, ModelOps, AI application security, privacy). Gartner's '50% improvement in adoption by 2026' is a 2023 forward forecast, not a measured outcome, and must be tagged [UNVERIFIED - Gartner analyst forecast] if used. [Volatile - verified June 2026, reverify before use.]
36. Foundry (CIO.com), State of the CIO 2026, Foundry. https://foundryco.com/research/state-of-the-cio/ (accessed 2026-06-01). 2026 (n=662 IT leaders + 249 line-of-business); about 19% report AI initiatives met or exceeded business goals; 40% cite a lack of in-house expertise as a scaling barrier. [Volatile - verified June 2026, reverify before use.]

#### Profession and credentials

37. IAPP AIGP (Artificial Intelligence Governance Professional), IAPP. https://iapp.org/certify/aigp (accessed 2026-06-01). Governance-first credential, no prerequisites; body of knowledge versioned and refreshed (v2.1, February 2026). [Volatile - verified June 2026, reverify before use: body of knowledge is updated periodically.]
38. ISACA AAISM (Advanced in AI Security Management), ISACA. https://www.isaca.org/credentialing/aaism (accessed 2026-06-01). Requires an active CISM or CISSP; AI security governance and risk specialization. [Volatile - verified June 2026, reverify before use: domains track EU AI Act and NIST AI RMF updates.]
39. ISACA AAIA (Advanced in AI Audit), ISACA. https://www.isaca.org/credentialing/aaia (accessed 2026-06-01). Requires CISA or an equivalent audit/accounting designation; domains cover governance and risk, AI operations, and AI auditing. [Volatile - verified June 2026, reverify before use.]
40. PECB ISO/IEC 42001 Lead Implementer, PECB. https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001/iso-iec-42001-lead-implementer (accessed 2026-06-01). Implementing and managing an AI management system (AIMS) per ISO/IEC 42001; no formal prior certification required.
41. PECB ISO/IEC 42001 Lead Auditor, PECB. https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001/iso-iec-42001-lead-auditor (accessed 2026-06-01). Auditing an AIMS using ISO/IEC 17021-1 and ISO 19011 principles; no formal prior certification required.
42. ISC2 AI Security Certificate, ISC2. https://www.isc2.org/professional-development/certificates/build-ai-strategy (accessed 2026-06-01). A continuing-education certificate (six courses, 16 CPE) launched July 2025, not a standalone exam; ISC2 separately integrated AI topics into its core exams (April 2026). [Volatile - verified June 2026, reverify before use.]

#### Executive-search and leadership (public structure only)

43. Korn Ferry Leadership Architect, Korn Ferry. https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect (accessed 2026-06-01). Public structure only: 38 competencies in 12 clusters and 4 factors (Thought, Results, People, Self), plus 10 Career Stallers and Stoppers. Detailed definitions and guides are proprietary and not reproduced.
44. Spencer Stuart, The Rise of the Chief Artificial Intelligence Officer, Spencer Stuart. https://www.spencerstuart.com/research-and-insight/rise-of-the-chief-artificial-intelligence-officer (accessed 2026-06-01). February 2024; public CAIO thought leadership on reporting lines, required attributes and early adoption; public framing only.
45. Russell Reynolds, leading through AI transformation (RRA Systems View), Russell Reynolds Associates. https://www.russellreynolds.com/en/insights/articles/the-rra-systems-view-on-leading-through-ai-transformation (accessed 2026-06-01). August 2024; a public systems view of C-suite AI leadership and AI-leadership career pathways; public framing only.
46. Heidrick & Struggles, 2025 AI, Data and Analytics Officers report, Heidrick & Struggles. https://www.heidrick.com/en/insights/data-analytics-artificial-intelligence/2025-ai-data-analytics-officers-ai-report (accessed 2026-06-01). February 2026; public reporting on how organizations structure, govern and reward AI leadership (operating models, compensation, governance). Public structure and data only. [Volatile - verified June 2026, reverify before use.]
47. Gartner, survey on CDAO responsibility for AI strategy, Gartner. https://www.gartner.com/en/newsroom/press-releases/2025-05-12-gartner-survey-finds-seventy-percent-of-cdaos-are-responsible-for-artificial-intelligence-strategy-and-operating-model (accessed 2026-06-01). May 2025; about 70% of CDAOs own AI strategy and the operating model, and while a majority of organizations have a head of AI most lack an explicit CAIO title; useful for the CAIO/CDAO consolidation debate. [Volatile - verified June 2026, reverify before use.]


**Defensibility.** Section 5 Table D (AI standards crosswalk: NIST AI RMF, ISO/IEC 42001, EU AI Act, OECD AI Principles) carries the greatest evidentiary weight -- these are fully public, versioned instruments. Tables A-C (Korn Ferry, Spencer Stuart / Russell Reynolds / Heidrick, Gartner) are inherently weaker for an emergent role: no firm yet publishes a mature CAIO-specific competency instrument, so mappings to general leadership constructs or adjacent-role (CDAO/CTO/CDO) public write-ups are tagged [Inferred] or [Proxy-adjacent]. Table D is the anchor; Tables A-C are supporting context with explicit emergence caveats.

**Verify before board use.** (1) EU AI Act high-risk date: 2 August 2026 under the base Regulation is legally binding; the Digital Omnibus proposal would defer it to 2 December 2027, but as of 1 June 2026 it has political agreement only, not Official Journal adoption -- present both with the "provisional" caveat [[15]](#15-references) [Volatile - verified June 2026, reverify before use]. (2) US federal AI policy: OMB [M-25](#8-kpiokr-and-formulas-library)-21 is the operative CAIO authority, but direction is volatile [[23]](#15-references) [Volatile - verified June 2026, reverify before use]. (3) IBM CAIO prevalence figures (76%, n=2,000, May 2026 CEO study; 26%, n=600+, July 2025 CAIO study) reflect different samples; never cite bare [[34]](#15-references) [Volatile - verified June 2026, reverify before use]. (4) FDA AI-device guidance is still DRAFT [[21]](#15-references) [Volatile - verified June 2026, reverify before use]. (5) Credentials: IAPP AIGP body-of-knowledge version, ISACA AAISM/AAIA prerequisites, and ISC2 certificate structure should be confirmed directly with each credentialing body [[37]](#15-references) [[38]](#15-references) [[39]](#15-references) [[42]](#15-references) [Volatile - verified June 2026, reverify before use]. (6) Colorado SB 26-189 AG rulemaking is pending [[18]](#15-references) [Volatile - verified June 2026, reverify before use].

**Inferences and proxies.** "World-class" anchors are triangulated from adjacent-role evidence (CDAO, CTO, CISO) and observable outcomes -- the CAIO population is thin and recent. The four archetypes (A-01 to A-04) are this framework's own construct; they are not a proprietary instrument. Most AI value metrics (Section 8) carry an Emerging or Proxy maturity tag reflecting the honest state of AI metric practice.
