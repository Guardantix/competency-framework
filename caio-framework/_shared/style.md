# _shared/style.md — Binding Style and Integrity Contract

Every sub-agent inherits these rules verbatim. They are not suggestions. The orchestrator checks each one during the Step 4 reconciliation pass. If a rule conflicts with your assignment, follow the rule and note the conflict in your manifest.

---

## 1. Hard formatting rules

- **STANDARD DASHES ONLY.** The plain hyphen, em-dash ("—"), and en-dash ("–") are all allowed. Only three exotic dash codepoints are banned: horizontal bar (U+2015), figure dash (U+2012), and minus sign (U+2212). This is checked mechanically; a single banned codepoint fails reconciliation.
- Markdown tables must render cleanly: header row, separator row, aligned pipes, no stray pipes inside cells (escape or rephrase).
- Use footnote-style numeric citations in square brackets: `[1]`, `[2]`. Every number must resolve to an entry in `_shared/sources.md`. The valid citation range is `[1]` to `[47]`.
- After each crosswalk table and each metric block, list the 3 to 5 most load-bearing citations with publisher, year, and access date.
- Headings: use `##` and `###`. Do not invent a new title page; the orchestrator assembles the three Part files.

## 2. Tone and audience

- Audience: a sitting CAIO doing structured self-assessment, plus their CEO, Board, CFO, CISO, CDO/CDAO, and CHRO for alignment. Reading level: senior executive.
- Board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible claims. The role is young and the median bar is rising fast; say so where it matters rather than implying a settled canon.
- Use second person ("you") for coaching moments (behaviors, drills, "try this next week"). Use neutral executive prose elsewhere.
- Differentiators and proficiency anchors must be **observable outcomes**, not adjectives. "Moves a use-case portfolio from pilots to governed production with a board-visible value report" beats "is excellent at AI value."

## 3. Facts, recency, and conflict handling

- **Facts over speculation.** Timestamp key claims with a year and a citation (for example, "As of 2025, ..."). Prioritize 2022-2026 sources for leadership and market trends; foundational older sources are fine where appropriate.
- The two live debates — CAIO vs CDAO (Chief Data and AI Officer) consolidation, and whether the role is permanent or transitional — are presented even-handedly in Section 2 and never re-argued downstream. Present both views and the practical implication for a CAIO; do not flatten the debate.
- Verify the current status or version of any framework, regulation, or benchmark before stating it. Versions and dates come from `_shared/sources.md`, which the orchestrator verified live.

## 4. Citation integrity (critical, zero tolerance for fabrication)

- **Never fabricate a URL, publication date, access date, or statistic.** A defensible report with honest gaps beats a polished one with invented sources.
- Cite ONLY from `_shared/sources.md`. If you need a source that is not there, you MUST actually fetch it live this session (WebSearch + WebFetch), confirm it resolves, then cite it inline as `[NEW-1]`, `[NEW-2]` and record the full entry (real URL, access date 2026-06-01) in your manifest under "new sources added" — do NOT edit `_shared/sources.md` directly (concurrent agents corrupt it). The orchestrator assigns permanent numbers in reconciliation.
- If a fact cannot be verified live, write the claim and tag it `[UNVERIFIED - confirm before use]` rather than inventing a source. **A tagged gap is the correct, rewarded outcome. Hiding a gap behind a fabricated citation is a critical failure.**
- Do not invent benchmark numbers. Cite each prevalence or adoption statistic ONLY with its sample and date (for example, IBM CAIO prevalence: 76% in the 2026 CEO study, n=2,000; 26% in the 2025 CAIO study, n=600+ — never the bare number). A forward forecast (for example, a Gartner "by 2026" projection) is not a measured outcome; tag it as a forecast, do not pass it off as a benchmark. If you cannot find a cited range, state the metric qualitatively and tag `[UNVERIFIED]`.

## 5. Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Russell Reynolds / Heidrick & Struggles / Gartner)

These are proprietary, gated instruments. For every mapping:
- Map only to the framework's **publicly documented structure** (publicly described factors, clusters, archetypes, pillars) and cite the public source.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag every mapping with **Confidence: High / Medium / Low** AND one of:
  - `[Public-documented]` — the structure is publicly described and you cite it.
  - `[Inferred]` — your reasoned alignment beyond explicit public text; state the rationale in one line.
- Where a framework's structure is not publicly verifiable, say so and prefer "no public basis" over an invented cell. The Section 5 evidentiary weight sits on the AI standards (NIST AI RMF, ISO/IEC 42001, the EU AI Act, OECD, OWASP/MITRE ATLAS), not the search-firm tables.

## 6. Public information and fair use (everywhere)

- Public information only. Paraphrase and cite; prefer paraphrase over quotation. Any quote must be short and attributed.
- AI security is a CISO partnership competency (C-11), not a re-derived security program: reference OWASP for LLM and agentic apps and MITRE ATLAS rather than rebuilding one. Data is a CDO/CDAO partnership competency (C-07), not the spine of the role.

## 7. Role-specific disambiguation and volatility (0.5, critical for this role)

These three rules are carried as soft style guidance rather than mechanical banned-bare-term containment, because for this role the bare phrases are too pervasive to forbid without false-failing board prose. The orchestrator checks them during reconciliation.

- **Role-scope rule.** "CAIO" does not have one settled meaning. Never use the bare term as if it does; always anchor a claim to the locked archetype(s) and scope from `role-definition.md` (the four archetypes A-01..A-04: governance-and-risk-led, value-and-transformation-led, build-and-technical-led, and the consolidated Chief Data and AI Officer variant; enterprise vs public-sector/federal). Distinguish the CAIO from the CDAO (Chief Data and AI Officer), the CDO (Chief Data Officer), and "Head of AI," and note when a source is describing one of those rather than a standalone CAIO.
- **"AI governance" sense rule.** The phrase is overloaded. Always disambiguate "AI governance (enterprise)" (board and executive oversight, policy, accountability structures, risk and compliance) from "model governance / MLOps" (the technical lifecycle controls: model and prompt versioning, validation, evaluation, monitoring, drift, rollback). Never use bare "AI governance" where the sense is ambiguous.
- **Volatility rule.** Items that can plausibly change within roughly 6-12 months get a `[Volatile - verified <month YYYY>, reverify before use]` flag. Apply at minimum to: EU AI Act high-risk application dates and the Digital Omnibus amendment status; US federal AI policy (OMB memoranda, executive orders, the federal CAIO requirement); US state AI laws and their effective dates (e.g., the Colorado AI Act); MITRE ATLAS and OWASP Top 10 version numbers and counts; credential bodies of knowledge and prerequisites; and any prevalence or adoption statistic.

## 8. De-duplicate by reference (do not repeat content)

- **KPIs are defined once** in `_shared/kpi-registry.md` and fully expanded only in Section 8 (the KPI/OKR Library), where each carries its maturity tag (Established / Emerging / Proxy). Everywhere else (especially Section 4 competency tables), reference a metric by its ID (for example, `M-12`) and note leading vs lagging. Do NOT redefine a metric's formula outside Section 8.
- **Failure modes** get a one-line mention in the Executive Summary (Section 3) and full treatment only in Section 13. Section 4 anti-patterns are competency-specific behaviors, not a re-listing of Section 13.
- Where a competency overlaps a later section (notably the operating-model competency with Section 10, the governance and regulatory competency with Section 11, and organization-wide adoption C-13 with the AI-product competency C-03), cross-reference ("see Section 10") instead of repeating.

## 9. Locked identifiers (do not rename or renumber)

- Competency IDs (`C-01` through `C-14`) and names are fixed by `_shared/competencies.md`. Use them exactly. Do not invent new competencies or merge/rename them.
- KPI IDs (`M-01` through `M-24`) are fixed by `_shared/kpi-registry.md`. Reference existing IDs; if a genuinely new metric is required, flag it in your manifest rather than minting an ID inline.
- Archetype IDs (`A-01` through `A-04`) are fixed by `_shared/role-definition.md`. Every Section 4 competency carries a one-line archetype-weighting note using these IDs; never rename or renumber them.

## 10. Locked scope assumptions (general-enterprise defaults)

The user did not specify industry, scale, archetype, or mandate, so the framework runs on these documented defaults, stated explicitly in Section 2 and the Executive Summary.
- **Archetype and mandate:** calibrated to a blended A-01 / A-02 CAIO (governance-and-risk-led and value-and-transformation-led); A-03 (build-led) and A-04 (consolidated CDAO) are treated as weighting modifiers.
- **Industry:** general / cross-industry and industry-agnostic. Sector-specific tightening lives only in Section 11.
- **Scale:** scale-agnostic. Present benchmarks as ranges spanning mid-market to Fortune 500.
- **Geography:** global by default, with the enterprise-vs-public-sector/federal split noted where it changes a competency.
