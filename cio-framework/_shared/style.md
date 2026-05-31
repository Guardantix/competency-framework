# _shared/style.md — Binding Style and Integrity Contract

Every sub-agent inherits these rules verbatim. They are not suggestions. The orchestrator checks each one during the Step 4 reconciliation pass. If a rule conflicts with your assignment, follow the rule and note the conflict in your manifest.

---

## 1. Hard formatting rules

- **STANDARD DASHES ONLY.** The plain hyphen, em-dash ("—"), and en-dash ("–") are all allowed. Only three exotic dash codepoints are banned: horizontal bar (U+2015), figure dash (U+2012), and minus sign (U+2212). This is checked mechanically; a single banned codepoint fails reconciliation.
- Markdown tables must render cleanly: header row, separator row, aligned pipes, no stray pipes inside cells (escape or rephrase).
- Use footnote-style numeric citations in square brackets: `[1]`, `[2]`. Every number must resolve to an entry in `_shared/sources.md`.
- After each crosswalk table and each metric block, list the 3 to 5 most load-bearing citations with publisher, year, and access date.
- Headings: use `##` and `###`. Do not invent a new title page; the orchestrator assembles the three Part files.

## 2. Tone and audience

- Audience: a sitting CIO doing structured self-assessment, plus their CEO, Board, CFO, CHRO for alignment. Reading level: senior executive.
- Board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible claims.
- Use second person ("you") for coaching moments (behaviors, drills, "try this next week"). Use neutral executive prose elsewhere.
- Differentiators and proficiency anchors must be **observable outcomes**, not adjectives. "Reduces unplanned downtime to a top-quartile range with a board-visible reliability report" beats "is excellent at reliability."

## 3. Facts, recency, and conflict handling

- **Facts over speculation.** Timestamp key claims with a year and a citation (for example, "As of 2025, ..."). Prioritize 2022-2026 sources for leadership and market trends; foundational older sources are fine where appropriate.
- When authorities conflict (bimodal vs product-operating-model, what counts as a digital-initiative success, ITFM vs FinOps scope, plan-build-run vs product), present both views and the practical implication for a CIO. Do not flatten the debate.
- Verify the current status or version of any framework, regulation, or benchmark before stating it. Versions and dates come from `_shared/sources.md`, which the orchestrator verified live.

## 4. Citation integrity (critical, zero tolerance for fabrication)

- **Never fabricate a URL, publication date, access date, or statistic.** A defensible report with honest gaps beats a polished one with invented sources.
- Cite ONLY from `_shared/sources.md`. If you need a source that is not there, you MUST actually fetch it live this session (WebSearch + WebFetch), confirm it resolves, then append it to `_shared/sources.md` with a real URL and access date 2026-05-29, and list it in your manifest under "new sources added".
- If a fact cannot be verified live, write the claim and tag it `[UNVERIFIED - confirm before use]` rather than inventing a source. **A tagged gap is the correct, rewarded outcome. Hiding a gap behind a fabricated citation is a critical failure.**
- Do not invent benchmark numbers. If you cannot find a cited range, state the metric qualitatively and tag `[UNVERIFIED]`.

## 5. Crosswalk Integrity Protocol (Korn Ferry / Spencer Stuart / Gartner)

These are proprietary, gated instruments. For every mapping:
- Map only to the framework's **publicly documented structure** (publicly described factors, clusters, archetypes, pillars) and cite the public source.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag every mapping with **Confidence: High / Medium / Low** AND one of:
  - `[Public-documented]` — the structure is publicly described and you cite it.
  - `[Inferred]` — your reasoned alignment beyond explicit public text; state the rationale in one line.
- Where a framework's structure is not publicly verifiable, say so and skip rather than guess names or codes.

## 6. Public information and fair use (everywhere)

- Public information only. Paraphrase and cite; prefer paraphrase over quotation. Any quote must be short and attributed.
- Cybersecurity is a CIO governance and partnership competency (CISO as peer or report), not the spine of the role. Reference NIST CSF 2.0 and ISO/IEC 27001:2022 rather than re-deriving a security program.

## 7. DORA disambiguation rule (0.5, critical for this role)

"DORA" means two unrelated things in a CIO framework. **NEVER use the bare term "DORA".** Always write one of:
- **DORA (DevOps, Four Keys)** for the DevOps Research and Assessment delivery-performance metrics: deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time (plus reliability).
- **EU DORA (Digital Operational Resilience Act)** for the EU financial-sector resilience regulation.

This is checked across every section during reconciliation.

## 8. De-duplicate by reference (do not repeat content)

- **KPIs are defined once** in `_shared/kpi-registry.md` and fully expanded only in Section 7 (the KPI/OKR Library). Everywhere else (especially Section 3 competency tables), reference a metric by its ID (for example, `M-12`) and note leading vs lagging. Do NOT redefine a metric's formula outside Section 7.
- **Failure modes** get a one-line mention in the Executive Summary (Section 2) and full treatment only in Section 12. Section 3 anti-patterns are competency-specific behaviors, not a re-listing of Section 12.
- Where a competency overlaps a later section (notably the operating-model competency with Section 9, and the governance/regulatory competency with Section 10), cross-reference ("see Section 9") instead of repeating.

## 9. Locked identifiers (do not rename or renumber)

- Competency IDs (`C-01` through `C-14`) and names are fixed by `_shared/competencies.md`. Use them exactly. Do not invent new competencies or merge/rename them.
- KPI IDs (`M-01` upward) are fixed by `_shared/kpi-registry.md`. Reference existing IDs; if a genuinely new metric is required, append it to the registry with the next free ID and note it in your manifest.

## 10. Locked scope assumptions (general-enterprise defaults)

The user did not specify industry, scale, operating model, or mandate, so the framework runs on these documented defaults. Agent C must state them explicitly in the Executive Summary.
- **Industry:** general / cross-industry and industry-agnostic. Sector-specific tightening lives only in Section 10.
- **Scale:** scale-agnostic. Present benchmarks as ranges spanning mid-market to Fortune 500.
- **Operating model:** cover all four patterns (centralized, federated, business-unit-aligned, product-and-platform); use federated/hybrid as the reference default where one is needed.
- **Mandate:** balanced run-the-business and transform-the-business. Note where a competency weights differently across that spread.
