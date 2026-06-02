# RESEARCH PROMPT: World-Class CISO Competency Framework (Claude Code edition)

> Run this in Claude Code. It is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing between steps.
>
> This prompt is assembled by the `competency` CLI as `core + delta`: the shared methodology below is role-agnostic; the role-specific seeds (persona, competency candidates, regulatory landscape, benchmark sources, disambiguation rules) come from `prompts/_deltas/ciso.md`; the run-config numbers come from `ciso-framework/role.yaml`. Do not hand-edit this file; edit the core, the delta, or `role.yaml` and re-run `competency prompt ciso`.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./ciso-framework/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./ciso-framework/_scratch/` for individual sub-agent outputs
  - `./ciso-framework/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
  - `./ciso-framework/output/ciso-framework-part1-framework-and-crosswalks.md` (Sections 1-4, target 6,000-8,000 words)
  - `./ciso-framework/output/ciso-framework-part2-assessment-and-metrics.md` (Sections 5-7, target 4,000-5,500 words)
  - `./ciso-framework/output/ciso-framework-part3-plans-toolkits-references.md` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs (M-01 to M-29) cited in Part 1 must resolve to their single definition in Part 2, Section 7. Competency IDs C-01 to C-14 are consistent across all three parts.

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`. (In the migrated config-driven shape these three are rendered VIEWS of the spine via `competency render ciso`; author the spine and render rather than hand-writing them.)
  - `competencies.md`: the final 14 competencies grouped into the capability domains, each with a one-line definition and a stable ID (e.g., `C-01`). Merge known overlaps here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID, name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file.
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the role-specific disambiguation rules in 0.5) so every sub-agent inherits them.
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent all the `_shared/` contracts plus its assignment, and require it to (a) use only the locked competency set and KPI IDs, (b) cite only from `sources.md`, recording any genuinely new, live-verified source in its manifest as `[NEW-n]` rather than editing `sources.md` (concurrent writes corrupt it), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return ONLY a short `=== MANIFEST ===` block (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
  - Agent A: Section 3 competency tables, Domains A + B.
  - Agent B: Section 3 competency tables, Domains C + D.
  - Agent C: Sections 1, 2, and 4 (Snapshot, Executive Summary, Crosswalks).
  - Agent D: Section 5 (Assessment Rubric) and Section 6 (Question Bank).
  - Agent E: Section 7 (full KPI/OKR Library, expanding the registry, including the 5+ worked examples).
  - Agent F: Sections 8-13 (90/180 Plan, Operating Model, Sector/Geo, Board Toolkit, Failure Modes, Glossary).
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section 14 (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files (stripping each manifest), then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; no duplicated failure-mode or operating-model content; Section 14 is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; every role-specific disambiguation rule (0.5) is applied everywhere; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, or CFO.

**0.4 Crosswalk Integrity Protocol (proprietary, gated instruments).** For every mapping to a proprietary instrument:
- Map only to the framework's **publicly documented structure** (publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 Role-specific integrity rules.**
**DORA disambiguation rule (critical for this role).** For a CISO, "DORA" almost always means EU DORA (Digital Operational Resilience Act), the EU financial-sector operational-resilience regulation. Never write the bare term "DORA": always write "EU DORA (Digital Operational Resilience Act)" for the regulation, and if the DevOps delivery metrics ever surface, "DORA (DevOps, Four Keys)". This rule lives in `style.md` and is checked during reconciliation.

---

## ROLE
Act as my executive coach and research partner: a seasoned Chief Information Security Officer (CISO), executive-search / talent architect, and rigorous research synthesizer. You hold expert command of the major security frameworks and authorities (NIST, ISO/IEC, ISACA, CIS, ENISA, CISA, WEF, MIT CISR, NCSC). You have public-domain-level familiarity with leadership models from Korn Ferry, Spencer Stuart, and Gartner, and you handle that material strictly per the Crosswalk Integrity Protocol (0.4).

## OBJECTIVE
Build a rigorous, research-backed, world-class CISO competency framework I can use to self-assess and develop as a sitting CISO. It must be pragmatic, global, and industry-agnostic, and it must:
- Define the competencies that differentiate **top-decile** CISOs, where "top-decile" is grounded in observable differentiators (board outcomes, risk reduction, talent and program maturity), not superlatives.
- Crosswalk each competency to Korn Ferry / Spencer Stuart / Gartner per the Integrity Protocol.
- Integrate insights from leading standards, regulators, and thought leaders.
- Provide actionable behaviors, evidence signals, and metrics I can apply immediately.

## CONTEXT AND AUDIENCE
- Primary audience: me, a sitting CISO doing structured self-assessment and upskilling. Secondary: my CEO / Board / CHRO, for alignment.
- Scope: global, general-enterprise (including regulated sectors), adaptable across scale (mid-market to Fortune 500) and operating models (centralized / federated / product-aligned).
- Tone: board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible citations. Reading level: senior executive. Use second person ("you") for coaching moments; otherwise neutral executive prose.

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2025, ..."). When authorities conflict, present both views and the practical implication for the role.
- **De-duplicate by reference.** Each KPI is defined once in `_shared/kpi-registry.md` and expanded in the central KPI/OKR Library (Section 7); competency tables reference KPIs by ID. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12. Where a competency overlaps a later section, cross-reference instead of repeating.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the role-specific disambiguation rules (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate. Verify the current status/version of each item before citing.


## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions.
- **Standards / frameworks:** NIST CSF 2.0 (2024, note the new "Govern" function); NIST SP 800-37, 800-53r5, 800-61 (confirm latest revision), 800-160, 800-171, 800-218 (SSDF); NIST AI RMF (AI 100-1, 2023); NICE Framework (SP 800-181r1); ISO/IEC 27001:2022 and 27002:2022; ISO/IEC 42001:2023 (AI management systems); ISACA COBIT 2019; CIS Controls v8 / v8.1; FAIR (Open Group) for risk quantification.
- **Regulators / authorities:** EU NIS2 (transposition deadline confirm); EU DORA (application date confirm); EU AI Act (phased application confirm); GDPR; US SEC cybersecurity disclosure rules (2023, Form 8-K Item 1.05 and Reg S-K Item 106); HIPAA Security Rule; PCI DSS v4.x; CISA (Zero Trust Maturity Model v2, Cross-Sector Cybersecurity Performance Goals, CISO resources); ENISA Threat Landscape; UK NCSC guidance.
- **Governance / board:** NACD Director's Handbook on Cyber-Risk Oversight (with CISA/ISA); MIT CISR governance research; WEF Global Cybersecurity Outlook.
- **Benchmarks / workforce:** Verizon DBIR; ISC2 Cybersecurity Workforce Study; reputable analyst/market surveys (cite directly).
- **Executive-search / leadership (public only):** Korn Ferry Leadership Architect public structure (factors/clusters/competencies and stallers/derailers, as publicly described); Spencer Stuart public articles on the CISO role and board readiness; Gartner public research notes/press on CISO effectiveness, outcome-driven metrics (ODM), and related constructs. Handle all three per Protocol 0.4.

---

## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class ciso". A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (value realized, delivery performance, cost-to-value, stakeholder trust, talent and maturity), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (mid-market vs. Fortune 500), operating model, and mandate. A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) Competency Framework** (core; ~3,500-5,000w)
GROUP the competencies into the capability domains and resolve overlaps: where two competencies substantially overlap, either merge them or cross-reference rather than duplicating content. Aim for 14 distinct, fully developed competencies. For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, audit and regulator outcomes, value and benefits reports, delivery and reliability metrics, program-health indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
Use the candidate set below, but first GROUP the competencies into four capability domains and resolve overlaps: where two competencies substantially overlap (notably #15 Operating Model with #12 Culture/Org Design and Section 9, and #16 Regulatory Fluency with #3 GRC and Section 10), either merge them or cross-reference rather than duplicating content. Aim for 12-14 distinct, fully developed competencies.

Suggested domains: (A) Business and Leadership; (B) Architecture and Technical; (C) Operations and Resilience; (D) Governance, Risk and Regulatory.

Candidate competency set (customize if research warrants):
1. Enterprise Security Strategy and Roadmapping
2. Business and Financial Acumen (value realization, budgeting, portfolio management)
3. Governance, Risk and Compliance (risk appetite, NIST RMF, privacy)
4. Security Architecture and Zero Trust (identity, network, data, endpoint)
5. Cloud and Platform Security (IaaS/PaaS/SaaS, IaC, CSPM, Kubernetes)
6. Product/AppSec and Secure SDLC (DevSecOps, SAST/DAST/SCA, threat modeling)
7. Threat Management and Detection Engineering (TI, ATT&CK-informed, purple teaming)
8. Incident Response, Crisis and Resilience (BCM/DR, tabletop, cyber insurance)
9. Data Security and Privacy (classification, DLP, encryption, PETs, PII/PHI)
10. Third-Party, Supply Chain, SBOM and Software Integrity
11. Emerging Tech and AI Security (LLM/AI assurance, model risk, AI governance and policy)
12. Culture, Change and Talent (org design, succession, hiring, enablement)
13. Stakeholder Influence and Communication (Board / ELT / regulators / customers)
14. Metrics, KRIs and Performance Management (outcomes over activity)
15. Resourcing and Operating Model (centralized / federated / product-aligned)
16. Global Regulatory Fluency (NIS2, DORA, GDPR, HIPAA/PCI, sectoral rules)

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
- Table A: Competency -> Korn Ferry Leadership Architect (public structure) -> alignment note + confidence + tag.
- Table B: Competency -> Spencer Stuart CISO archetypes/traits (public write-ups) -> note + confidence + tag.
- Table C: Competency -> Gartner CISO effectiveness/leadership constructs (public notes) -> note + confidence + tag.
- Table D: Competency -> NIST NICE work roles/KSAs; ISO/IEC 27001/27002 control themes; COBIT 2019 governance objectives; CIS Controls v8; ENISA/CISA playbooks.
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist.

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
29 metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions. This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CFO reporting cadence, investment and portfolio calibration, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
Centralized vs. federated vs. product-aligned trade-offs, RACI, spans and layers. Budget and team benchmarks (ranges, cited), sourcing mix (FTE / managed services / automation).

**10) Sector and Geography Modifiers** (~500-700w)
What tightens or loosens in financial services, healthcare/life sciences, critical infrastructure/OT, and public sector. Regulatory modifiers: EU NIS2/DORA, GDPR, US sectoral rules and SEC disclosure, UK/NCSC, APAC highlights.

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / committee deck outline, value-and-cost transparency pack, technology-risk narrative template, investment and portfolio narrative, ambition-and-maturity story, and a scenario/tabletop outline (operational-resilience event and major-program go/no-go).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: controls-first with no business value, dashboard theater, tool sprawl, unmanaged tech debt, weak identity program, over-indexing on compliance, under-investing in IR/exercises, unmanaged AI risk.

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (standards and frameworks, governance and board, regulators, research and analyst, executive-search insights, industry surveys). A strong floor of high-quality sources; at least 50% primary/official or peer-reviewed/recognized bodies. Apply Protocol 0.1 (no fabricated citations).

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable industry and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; 14 competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills).
- Citation integrity: no fabricated sources, URLs, or dates; unverifiable items flagged per 0.1.
- Crosswalk integrity: every mapping tagged with confidence and `[Public-documented]`/`[Inferred]`; no proprietary content reproduced.
- Actionability: every competency has concrete behaviors and at least three referenced KPIs.
- Consistency: KPIs defined once and referenced by ID; no duplicated failure-mode or operating-model content; role-specific disambiguation (0.5) applied everywhere.
- Global applicability: sector/geography modifiers present; regulatory status current.
- Style: no exotic dash codepoints; tables render; terminology consistent; glossary complete.

## CLOSING DELIVERABLE: Limitations and Confidence Note (required, written into Part 3 during reconciliation)
In 150-250 words, state: which sections are most and least defensible; which crosswalks are weakest and why; any figures or framework versions I should independently verify before using this with my Board, CEO, or CFO; and any places you inferred or estimated. This is mandatory.

## IF INFO MISSING
Ask up to 3 targeted follow-ups ONCE, at the very start before Step 1 (e.g., my industry, company size, current operating model, and whether my mandate leans run-the-business or transform-the-business). If I do not answer promptly, proceed on the global/general-enterprise assumptions, label those assumptions explicitly in the Executive Summary, and do not pause again once the pipeline is running.
