# RESEARCH PROMPT: World-Class CAIO Competency Framework (v2, Claude Code edition)

> This is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing for me between steps.
>
> READ THIS FIRST, EMERGENCE NOTE: The Chief AI Officer is a young, contested, fast-moving role. There is no settled canon, the sitting-executive population is thin and recent, and the surrounding standards and regulations are changing on a timescale of months. The methodology below is deliberately different from a CIO or CISO framework: it locks a role definition and archetypes BEFORE competencies, it grounds "world-class" in observable proxies and adjacent-role evidence rather than a deep bench of long track records, it leans the crosswalks on the AI standards (which are documented) rather than on search-firm instruments (which are not yet CAIO-specific), and it flags volatile facts for reverification. Do not paper over the uncertainty. Surface it, tag it, and make it useful.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, credential detail, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources (NIST, ISO, the EU Official Journal and AI Office, OECD, OMB/White House, the standards and credential bodies themselves) over secondary summaries and vendor blogs.
- This role moves fast and the web is full of recycled, inflated, and contradictory statistics about it (adoption rates, prevalence, salary, "X% of firms now have a CAIO"). Treat any single figure with suspicion. Cite the primary survey or study, give the sample and date, and prefer a cited range over a precise-sounding point estimate. When two reputable sources disagree, report the spread, not an average.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./caio-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./caio-framework/_scratch/` for individual sub-agent outputs
  - `./caio-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./caio-framework/output/caio-framework-part1-role-framework-and-crosswalks.md` (Sections 1-5, target 6,500-8,500 words)
  - `./caio-framework/output/caio-framework-part2-assessment-and-metrics.md` (Sections 6-8, target 4,000-5,500 words)
  - `./caio-framework/output/caio-framework-part3-plans-toolkits-references.md` (Sections 9-15 plus the closing Limitations note, target 4,500-6,000 words)
- The three files form one report. KPI IDs cited in Part 1 must resolve to definitions in Part 2. Competency IDs and archetype labels must be consistent across all three.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations, and, uniquely for this role, drifting definitions of what a CAIO even is) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`:
  - `role-definition.md` (NEW and load-bearing for this role): the locked definition of the CAIO, the 3-4 archetypes and the enterprise-vs-public-sector split, the peer/boundary map against CIO, CTO, CDO/CDAO, CISO, CRO/General Counsel and CHRO, and the locked answer to "which archetype(s) and scope this framework primarily addresses." Every downstream agent inherits this so they stop re-litigating the role. Resolve the CAIO/CDAO and "permanent vs transitional role" debates here once, presenting both sides, and have agents cross-reference rather than re-argue.
  - `competencies.md`: the final 12-14 competencies grouped into the four domains, each with a one-line definition and a stable ID (e.g., `C-03`). Merge the known overlaps (see Section 4) here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID (e.g., `M-12`), name, one-line definition, unit, leading/lagging tag, and a maturity tag (`Established` / `Emerging` / `Proxy`) because many AI value metrics are not yet standardized. (The Section 8 agent later expands each into full formula, range, and worked example; Section 4 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs, publication or version dates, and access dates. Every citation used anywhere must trace to this file. An agent needing a new source appends it here rather than citing ad hoc. Tag each source with a freshness note where the underlying item is volatile (see 0.5).
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, the volatility-flag convention, the role-scope and "AI governance" disambiguation rules in 0.5, and the fair-use and no-proprietary rules) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent the five `_shared/` contracts plus its assignment, and require it to (a) use only the locked role definition, archetype labels, competency set, and KPI IDs, (b) cite only from `sources.md` (appending new verified sources as needed), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return a short manifest (file path, sections covered, KPI IDs referenced, new sources added, and any place it had to mark something `[UNVERIFIED]` or `[Volatile]`). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 4 competency tables, Domains A + B.
  - Agent B: Section 4 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, 3, and 5 (Snapshot, Role Definition and Archetypes, Executive Summary, Crosswalks).
  - Agent D: Section 6 (Assessment Rubric) and Section 7 (Question Bank).
  - Agent E: Section 8 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 9-15 (90/180 Plan plus Credential Pathway, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary). Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files, then verify: every KPI reference resolves to the registry; competency names, IDs, and archetype labels are consistent across all sections; no duplicated failure-mode or operating-model content; the role-scope and "AI governance" disambiguation rules are applied everywhere; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; every volatile fact carries a `[Volatile]` flag with a verification date; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, the count of `[UNVERIFIED]` and `[Volatile]` items, and the single most important thing I should reverify before using this with a Board, CEO, or client.

**0.4 Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Russell Reynolds / Heidrick & Struggles / Gartner), adapted for an emergent role.** These are proprietary or gated instruments, and crucially, none of them yet publishes a mature, CAIO-specific competency model the way Korn Ferry has long published a general Leadership Architect. So the protocol is stricter and more honest here:
- Map only to a framework's **publicly documented structure**, and cite the public source that describes that structure. Three permissible mapping bases, in descending preference:
  1. A firm's **general** public leadership architecture (e.g., Korn Ferry Leadership Architect factors/clusters as publicly described). Tag `[Public-documented]`.
  2. A firm's **CAIO-specific public thought leadership** where it exists (e.g., Spencer Stuart "The Rise of the Chief Artificial Intelligence Officer," Russell Reynolds writing on AI leadership structures and the Chief AI/Analytics Officer, Heidrick & Struggles AI leadership material, Gartner public press on the CAIO role, AI maturity, and AI TRiSM). These are mostly narrative, not structured instruments, so treat them as evidence, not as a rubric. Tag `[Public-documented]` if you cite explicit text, `[Inferred]` if you reason beyond it.
  3. A firm's **adjacent-role** public construct used as a proxy (CDO, CDAO, CTO, or CIO archetypes), where no CAIO-specific structure exists. Tag `[Proxy-adjacent]` and state the rationale for treating the adjacent role as a stand-in.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag every mapping with **Confidence: High / Medium / Low** and one of `[Public-documented]`, `[Inferred]`, or `[Proxy-adjacent]`. Default to Medium or Low for this role; reserve High for mappings to explicit published structure. Where a firm's relevant structure is not publicly verifiable, say so and skip rather than guess.
- Because the search-firm crosswalks are necessarily thin for a new role, the **AI-standards crosswalk (Table D) carries the evidentiary weight of Section 5.** It maps competencies to NIST AI RMF, ISO/IEC 42001, the EU AI Act, OECD AI Principles, and (for the security competency) OWASP and MITRE ATLAS, all of which are publicly documented. Build Table D first and most rigorously; treat Tables A-C as supporting context with explicit emergence caveats.

**0.5 Disambiguation and volatility rules (critical for this role).** Three rules live in `style.md` and are checked during reconciliation:
- **Role-scope rule.** "CAIO" does not have one settled meaning. Never use the bare term as if it does. Always anchor a claim to the locked archetype(s) and scope from `role-definition.md` (governance-and-risk-led vs value-and-transformation-led vs build-and-technical-led; enterprise vs public-sector/federal). Distinguish CAIO from CDAO (Chief Data and AI Officer), CDO (Chief Data Officer), and "Head of AI," and note when a source is describing one of those rather than a standalone CAIO.
- **"AI governance" sense rule.** The phrase is overloaded. Always disambiguate: "AI governance (enterprise)" for board and executive oversight, policy, accountability structures, risk and compliance; versus "model governance / MLOps" for the technical lifecycle controls (model and prompt versioning, validation, evaluation, monitoring, drift, rollback). Never use bare "AI governance" where the sense is ambiguous.
- **Volatility rule.** Items that can plausibly change within roughly 6-12 months get a `[Volatile - verified <month YYYY>, reverify before use]` flag. Apply at minimum to: EU AI Act high-risk application dates and the Digital Omnibus amendment status; US federal AI policy (OMB memoranda, executive orders, the federal CAIO requirement); US state AI laws and their effective dates (e.g., the Colorado AI Act); MITRE ATLAS and OWASP Top 10 version numbers and counts; credential bodies of knowledge and prerequisites; and any prevalence or adoption statistic.

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief AI Officer (or the senior-most AI leader by whatever title), AI-governance and responsible-AI practitioner, executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major AI governance, risk, security, and value frameworks and authorities (NIST AI RMF and its profiles, ISO/IEC 42001 and the related ISO/IEC AI standards, the EU AI Act and the EU AI Office, OECD AI Principles, UNESCO AI ethics, OWASP for LLM and agentic applications, MITRE ATLAS, NACD and WEF on board and global AI governance, MIT and Stanford HAI research). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, Russell Reynolds, Heidrick & Struggles, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4). You are candid about where the role's consensus is forming versus settled.

## OBJECTIVE
Build a rigorous, research-backed, world-class CAIO competency framework I can use to self-assess and develop as a sitting, interim, or fractional CAIO. It must be pragmatic, global, and industry-agnostic, and it must:
- First, define the role: what a CAIO is and is not, the major archetypes, and the boundary with adjacent C-suite roles. This precedes competencies because the role is contested.
- Define the competencies that differentiate **top-decile** CAIOs, where "top-decile" is grounded in observable proxies (AI value realized and scaled beyond pilots, adoption and workflow integration, governance and assurance maturity, incident and harm avoidance, board and regulator outcomes, talent and operating-model maturity), triangulated from adjacent mature roles and from AI-value research, not from a deep bench of long CAIO track records and not from superlatives. State explicitly that this is a consensus that is forming.
- Crosswalk each competency to the AI standards (the anchor) and to Korn Ferry / Spencer Stuart / Russell Reynolds / Heidrick / Gartner per the Integrity Protocol (the supporting context).
- Integrate insights from leading standards bodies, regulators, governance bodies, and credible analysts and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately, with honest treatment of metric immaturity.

## CONTEXT AND AUDIENCE
- Primary audience: me, a senior AI leader doing structured self-assessment and upskilling, including in a fractional or advisory capacity where the role is often delivered precisely because it is new. Secondary: my CEO / Board / CHRO / General Counsel / CISO and (where relevant) a client's executive team, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (startup and mid-market to Fortune 500) and operating models (centralized AI function, AI center of excellence, federated/embedded, and hub-and-spoke).
- The CAIO mandate varies more than almost any other C-role. Account for the full spread from governance-and-risk-led (assurance, policy, compliance, trust) to value-and-transformation-led (adoption, revenue, productivity, new products) to build-and-technical-led (platform, models, engineering), and note where a competency weights differently across that spread and across the enterprise-vs-public-sector split.
- Where data and security sit: treat data foundations as a CDO/CDAO partnership competency and AI security as a CISO partnership competency, not as the spine of the role. Reference the relevant data-management and security standards rather than re-deriving a data program or a security program.
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations, intellectually honest about uncertainty. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Obey fair-use limits: prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation, and consensus over hype.** Timestamp key claims with year and citation (e.g., "As of 2026, ..."). When authorities or practitioners conflict (e.g., whether the CAIO is permanent or transitional, whether AI governance should be centralized or federated, what counts as AI ROI, CAIO vs CDAO scope), present both views and the practical implication for a CAIO. Separate what is documented from what is asserted in vendor and thought-leadership content.
- **De-duplicate by reference.** Each KPI is defined once in the locked registry (`_shared/kpi-registry.md`) and expanded in the central KPI/OKR Library (Section 8); competency tables reference KPIs by ID (e.g., `M-12`) rather than re-defining them. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 13. Where a competency overlaps a later section (notably Operating Model and Regulatory Fluency), cross-reference instead of repeating. The role definition is established once in Section 2 and referenced thereafter, never re-argued.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the disambiguation and volatility rules (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2024-2026 sources for the role, the standards, and market trends; this role barely existed before 2023, so older sources are foundational context only. Verify the current status/version of each item before citing, and apply the volatility rule.

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions, dates, and statuses; apply the volatility rule (0.5).
- **AI risk, management, and governance standards / frameworks:** NIST AI RMF (AI 100-1, 2023) and its profiles, the Generative AI Profile (NIST AI 600-1, 2024) and the emerging Cyber AI Profile (NIST IR 8596, draft) and SP 800-53 control overlays for AI (COSAiS, concept paper); ISO/IEC 42001:2023 (AI management system, certifiable); ISO/IEC 23894:2023 (AI risk management guidance); ISO/IEC 22989 (AI concepts and terminology); ISO/IEC 38507 (governance implications of AI for the governing body); OECD AI Principles (2019, updated 2024); UNESCO Recommendation on the Ethics of AI (2021); CSA AI Controls Matrix (AICM); HITRUST AI framework. Note the published NIST-to-ISO-42001 crosswalk.
- **AI security:** OWASP Top 10 for LLM Applications (2025) and OWASP Top 10 for Agentic Applications (2026); MITRE ATLAS (confirm current version and tactic/technique counts, which change frequently); NIST adversarial machine learning taxonomy (NIST AI 100-2).
- **AI model risk and assurance:** model risk management practice, including the financial-sector anchor (US Federal Reserve / OCC SR 11-7 on model risk management) used by analogy for AI/ML model validation, monitoring, and governance; the concept of AI TRiSM (trust, risk, and security management) as publicly described by Gartner.
- **Regulation and law:** EU AI Act (Regulation (EU) 2024/1689; phased application, with prohibited practices and AI literacy from Feb 2025, GPAI obligations from Aug 2025, high-risk obligations from Aug 2026, full application Aug 2027; confirm the Digital Omnibus amendment status, which may move the high-risk date); GDPR and its overlap with the AI Act; the EU GPAI Code of Practice; US state AI laws (notably the Colorado AI Act and successors, plus NYC Local Law 144 on automated employment decision tools, and Illinois and other state measures); US federal enforcement posture referencing the NIST AI RMF (FTC, CFPB, EEOC, SEC, FDA); sectoral regimes (FDA on AI/ML in medical devices, NAIC AI model bulletin for insurance, financial model-risk supervision); international approaches (UK pro-innovation stance, Canada, China's algorithm, deep-synthesis, and generative-AI measures); IP and copyright exposure for generative AI; data residency and sovereignty.
- **Public-sector / federal CAIO context:** current OMB guidance (M-25-21 on accelerating federal use of AI and M-25-22 on AI acquisition) and the executive order it implements (EO 14179), which retained the agency CAIO requirement and AI Governance Boards after the rescission of EO 14110; the historical Biden-era baseline (EO 14110, OMB M-24-10) for contrast; the federal CAIO Council; agency CDAO/CAIO consolidation patterns. This subsection is the clearest case for the volatility rule.
- **Governance / board and global:** NACD and director guidance on board oversight of AI; WEF AI Governance Alliance and AI outlooks; MIT (CISR and Sloan) AI leadership and operating-model research; Stanford HAI AI Index (for grounded adoption, cost, and capability trends); the OECD.AI Policy Observatory.
- **Benchmarks / adoption / market (cite directly, with sample and date):** McKinsey State of AI / Global Survey on AI (and its "AI high performer" findings, useful for grounding top-decile proxies); Deloitte State of Generative AI in the Enterprise; IBM Institute for Business Value studies on CEOs and CAIOs (the source of widely cited CAIO-prevalence figures, which vary, so cite carefully); Gartner public AI research and press (CAIO role, AI maturity, AI TRiSM, hype cycle positioning); IDC and Foundry/CIO surveys; the IAPP AI Governance Profession Report.
- **Profession and credentials (relevant to developing into and signaling the role):** IAPP AIGP (governance-first, no prerequisites, body of knowledge refreshed periodically); ISACA AAISM (Advanced in AI Security Management, requires an active CISM or CISSP) and AAIA (AI audit); ISO/IEC 42001 Lead Implementer and Lead Auditor tracks (PECB and others); ISC2 AI security certificate and exam guidance. Use these in Section 9 (credential pathway), not as crosswalk targets.
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (general factors/clusters and stallers/derailers); Spencer Stuart public writing on the CAIO role ("The Rise of the Chief Artificial Intelligence Officer") and board readiness; Russell Reynolds public material on AI leadership structures and the Chief AI/Analytics Officer; Heidrick & Struggles AI leadership reports; Gartner public CAIO and AI-leadership research and press. Handle all per Protocol 0.4, with the emergence caveat that none yet publishes a mature CAIO-specific competency instrument.

---

## OUTPUT SPEC (15 sections; word budgets are targets, not caps. Section 2 is a deliberate addition versus the CIO/CISO frameworks because the role is contested.)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class CAIO," each phrased as an observable outcome (value realized and scaled, adoption, governance and assurance maturity, harm avoided, board and regulator trust) rather than an adjective. A list of 8-12 differentiators (what great looks like vs. median), with a one-line note that the median is itself young and the bar is rising fast.

**2) Role Definition, Archetypes, Scope and Boundary Map** (NEW; ~700-1,000w)
- A precise definition of the CAIO and an explicit "what this role is not" list.
- The 3-4 archetypes (governance-and-risk-led, value-and-transformation-led, build-and-technical-led, and the consolidated Chief Data and AI Officer variant), with the conditions under which an organization tends to choose each, and the enterprise vs public-sector/federal distinction.
- A boundary and peer map: how the CAIO's remit divides from and overlaps with the CIO (IT infrastructure, operations, service), CTO (product and engineering), CDO/CDAO (data), CISO (security and algorithmic safety), CRO / General Counsel / Chief Privacy Officer (risk, legal, privacy), and CHRO (workforce and literacy). Include typical reporting lines and the trend toward CEO/board reporting. A small RACI-style table is welcome.
- The two live debates, presented even-handedly: CAIO vs CDAO consolidation, and whether the CAIO is a permanent C-suite fixture or a transitional role that dissolves as AI is embedded into every executive's remit.
- Close by stating which archetype(s) and scope this framework primarily addresses (the locked decision from `role-definition.md`).

**3) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (startup/mid-market vs. Fortune 500), operating model (centralized / CoE / federated / hub-and-spoke), archetype (governance vs value vs build), and the enterprise-vs-public-sector split. A one-line preview of the 5-7 failure modes (full detail deferred to Section 13). One bullet must name the single biggest source of uncertainty in the framework.

**4) CAIO Competency Framework** (core; ~3,500-5,000w)
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably AI Governance/Policy with AI Operating Model and with Regulatory Fluency; AI Risk with AI Security; AI/ML Technical Fluency with AI Engineering/Operations and with AI Product; AI Value with Performance Metrics; AI Talent with Change Leadership), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) AI Strategy, Value and Business Alignment; (B) AI Technology, Data and Delivery; (C) AI Governance, Risk, Ethics and Assurance; (D) Leadership, Talent, Change and Operating Model.

For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level. Because the role is young, anchor "World-Class" in demonstrated outcomes and adjacent-role evidence, and avoid implying a long settled track record exists.
- **Evidence signals:** artifacts/outcomes (board and CEO feedback, audit and regulator outcomes, AI inventory and impact assessments, value and adoption reports, model monitoring and incident records, program-health indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 8 (do not redefine here); note leading vs. lagging and metric maturity.
- **Archetype weighting:** one line on how this competency weights across the governance / value / build archetypes.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
1. AI Vision, Strategy and Business Alignment (enterprise AI strategy, where AI creates value, build/buy/partner posture, executive narrative)
2. AI Value Realization and Portfolio Management (use-case selection by ROI/feasibility/risk, scaling beyond pilots, escaping "pilot purgatory," benefits realization)
3. Responsible AI, Ethics and Trust (fairness, transparency, explainability, human oversight, contestability, OECD/UNESCO principles, ethics board stewardship)
4. AI Governance and Policy (enterprise sense: NIST AI RMF Govern, ISO/IEC 42001 AIMS, AI use policy, AI inventory/registry, governance bodies and decision rights)
5. AI Risk and Model Risk Management (risk tiering, model validation and monitoring, drift, evaluation, AI TRiSM, model risk management by analogy to SR 11-7 in regulated contexts)
6. Regulatory, Legal and IP Fluency (EU AI Act provider/deployer roles and risk tiers, US state and sectoral law, privacy/GDPR overlap, IP and copyright exposure, data sovereignty)
7. AI Security and Adversarial Resilience (OWASP for LLM and agentic apps, MITRE ATLAS, prompt injection, data poisoning, model and tool supply chain; CISO partnership)
8. Data Foundations and Readiness for AI (data governance, quality, lineage, access, and unstructured-data readiness; CDO/CDAO partnership)
9. AI, ML and Generative/Agentic Technical Fluency and Architecture (ML and deep learning literacy, GenAI and agentic systems, RAG, model selection, evaluation and evals, reference architectures)
10. AI Engineering and Operations (MLOps/LLMOps, deployment, observability, reliability, and cost/FinOps for AI including inference economics)
11. AI Product Management and Experimentation (problem framing, eval-driven development, human-in-the-loop design, adoption and workflow integration)
12. Vendor, Model and AI Supply Chain Management (foundation-model and platform selection, open vs closed, third-party AI risk, contracts, lock-in)
13. AI Talent, Literacy and Workforce Enablement (scarce-talent strategy, organization-wide AI literacy including the EU AI Act Article 4 obligation, upskilling, role redesign)
14. Change Leadership and AI Adoption (operating model for AI, CoE vs federated vs embedded, culture, managing workforce fear and the human side of automation)
15. Stakeholder Influence, Board and Executive Communication (demystifying AI, managing hype and expectations, board and regulator engagement, storytelling)
16. AI Operating Model and Capability Maturity (centralized / CoE / federated / hub-and-spoke, RACI with CIO/CTO/CDO/CISO, spans and layers, funding model)
17. Performance Management and AI Value Metrics (outcome-driven AI metrics, adoption metrics, value and cost transparency, benefits realization against business cases)

**5) Crosswalk Tables** (per Protocol 0.4; ~900-1,300w)
- Table D FIRST and most rigorous (the anchor): Competency -> NIST AI RMF functions and categories (Govern/Map/Measure/Manage); ISO/IEC 42001 clauses and Annex A controls; EU AI Act obligations (provider/deployer roles, risk tiers, governance and literacy duties); OECD AI Principles; and for the security competency, OWASP (LLM and agentic) and MITRE ATLAS. Note + confidence + tag.
- Table A: Competency -> Korn Ferry Leadership Architect (general public structure) -> note + confidence + tag (expect mostly `[Public-documented]` at the general level, `[Inferred]` for AI specificity).
- Table B: Competency -> Spencer Stuart / Russell Reynolds / Heidrick public CAIO and adjacent-role (CDAO/CTO/CDO) write-ups -> note + confidence + tag (expect mostly `[Public-documented]` where text is explicit, otherwise `[Proxy-adjacent]` with rationale).
- Table C: Competency -> Gartner publicly described AI constructs (CAIO role research, AI maturity, AI TRiSM, outcome-driven metrics, hype cycle positioning) -> note + confidence + tag.
After each table, list the 3-5 most load-bearing citations. After Tables A-C collectively, add a 2-3 sentence emergence caveat explaining why these crosswalks are thinner than they would be for a CIO or CISO and why Table D carries the weight.

**6) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance (with a note that weights shift by archetype), a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist (AI strategy and roadmap, AI use-case portfolio and business cases, AI inventory/registry, AI use policy and governance charter, impact assessments and model documentation, model monitoring and incident logs, value and adoption reports, vendor and model risk assessments, board and CEO decks, talent and literacy plans).

**7) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers (including hype, ethics-washing, and conflating the CAIO role with CDO or CTO), and the portfolio of evidence to request.

**8) KPI/OKR and Formulas Library** (~1,500-2,500w)
20-30 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, a maturity tag (`Established` / `Emerging` / `Proxy`), and a typical range with citation where available (state plainly where no credible benchmark exists yet). Include at least 5 worked example calculations with units and stated assumptions, for example: AI use-case-to-production conversion rate (anti-pilot-purgatory); AI value realized against approved business cases (benefits realization); AI adoption or active-usage rate; inference unit cost or cost-per-task (FinOps for AI); and AI inventory coverage or percent of high-risk systems with completed impact assessments. This is the single source of truth referenced by Section 4. Add a short preamble acknowledging that AI value metrics are immature, often vendor-defined, and easy to game, and offer guidance on pairing adoption metrics with value and risk metrics so the picture is not distorted.

**9) 90/180-Day Capability Plan and Credential Pathway** (~700-1,000w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO reporting cadence, AI portfolio and risk-tiering calibration, and an early AI inventory and policy baseline. Present the systemic changes as a numbered action plan. Include a short, clearly labeled **Credential and capability pathway** subsection mapping the major credentials (IAPP AIGP, ISO/IEC 42001 Lead Implementer, ISACA AAISM/AAIA, ISC2 AI security) to the competency domains they signal, with a note that for an emergent role, demonstrated delivery evidence usually outweighs any single credential.

**10) Operating Model Patterns and Benchmarks** (~500-800w)
Centralized AI function vs AI center of excellence vs federated/embedded vs hub-and-spoke trade-offs; the funding model (central vs business-unit); RACI with CIO/CTO/CDO/CISO; spans and layers. Team and budget benchmarks where credible ones exist (state ranges and sources, and flag where data is thin or vendor-sourced), sourcing mix (in-house build / foundation-model APIs / systems integrators / managed services).

**11) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens in financial services (model risk, fair lending, EU DORA overlap), healthcare/life sciences (FDA AI/ML device pathways, clinical validation, HIPAA), insurance (NAIC model bulletin, state rules), HR/employment (NYC Local Law 144 bias audits, EEOC), public sector (OMB memoranda, FedRAMP, transparency duties), and consumer/retail. Regulatory and geographic modifiers: EU AI Act and GPAI duties, GDPR overlap, the US state patchwork (Colorado and successors) plus federal enforcement-by-reference, the UK pro-innovation approach, China's AI measures, Canada, and data residency and sovereignty.

**12) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / AI-or-technology-committee deck outline, an AI value-and-risk transparency pack, a responsible-AI and risk-narrative template, an AI portfolio and investment narrative, an AI maturity and ambition story, and a scenario/tabletop outline (an AI incident such as a harmful or non-compliant model output, and a major AI go/no-go decision).

**13) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: pilot purgatory and unrealized ROI; governance theater (policies with no enforcement or inventory); ethics-washing; shadow AI and ungoverned tool sprawl; treating generative and agentic systems as deterministic software with no evaluation or monitoring; over-centralized bottleneck vs ungoverned federation; neglecting data foundations; chasing model novelty over business value; unmanaged third-party and model-supply-chain risk; under-investing in AI security; mismanaging the workforce and change dimension; a hollow mandate where the CAIO duplicates the CDO or CTO without clear decision rights; and regulatory blind spots such as EU AI Act provider/deployer mis-classification.

**14) Glossary and Abbreviations** (~300-500w)
Include the disambiguated terms from 0.5 (the archetypes; AI governance enterprise vs model governance/MLOps; CAIO vs CDAO vs CDO vs Head of AI).

**15) References** (~400-700w)
Numbered endnotes with links, version or publication dates, and access dates, grouped by type (AI standards and frameworks; AI security; regulation and law; public-sector/federal; governance, board and global; research, analyst and market; profession and credentials; executive-search insights). Minimum 18-28 high-quality sources; at least 50% primary/official or recognized bodies and peer-reviewed/standards sources. Apply Protocol 0.1 (no fabricated citations) and flag volatile items per 0.5.

---

## METHOD GUIDANCE
- Establish the role definition and archetypes first; everything downstream references them. Do not let the framework drift back into describing a CIO, CDO, or CTO.
- Start with primary sources (standards bodies, regulators, the EU AI Office, OMB), then add credible research and analyst work, then executive-search thought leadership, then capture current regulator and policy status with the volatility rule applied.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year/version and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]`; mark adjacent-role proxies `[Proxy-adjacent]` with rationale.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units, and state the metric's maturity honestly.
- Where the evidence is genuinely thin (true for parts of this role), say so plainly and reason transparently rather than manufacturing false precision.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; the role definition and archetypes are locked and referenced, not re-argued; 12-14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, archetype weighting, anti-patterns, drills).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1; volatile items flagged per 0.5.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]` / `[Inferred]` / `[Proxy-adjacent]`; no proprietary content reproduced; Table D is the most rigorous and the emergence caveat is present.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; no duplicated failure-mode or operating-model content; the role-scope and "AI governance" disambiguation rules applied everywhere per 0.5.
- Global applicability: sector/geography modifiers present; regulatory and policy status current and flagged for volatility.
- Honesty about maturity: uncertainty is surfaced, not hidden; metric and crosswalk weaknesses are named.
- Style: no exotic dash codepoints; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; that the crosswalks (Tables A-C) are inherently weaker for an emergent role and why Table D carries the weight; which figures, framework versions, regulatory dates (especially the EU AI Act high-risk date and Digital Omnibus status, and US federal AI policy), and credential details I should independently verify before using this with a Board, CEO, or client; and any places you inferred, estimated, or used an adjacent role as a proxy. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1: (1) my industry and whether it is regulated, (2) company size/scale, and (3) which archetype my mandate leans toward (governance-and-risk-led vs value-and-transformation-led vs build-and-technical-led) and my primary jurisdiction (notably whether I have EU exposure). If I do not answer promptly, proceed on the global/general-enterprise assumptions above with a balanced treatment across archetypes, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.