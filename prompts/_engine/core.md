# RESEARCH PROMPT: {{cfg.title}} (Claude Code edition)

> Run this in Claude Code. It is written for an orchestrator + sub-agent workflow. Read Section 0 fully, draft a plan with TodoWrite, then execute the whole pipeline autonomously without pausing between steps.
>
> This prompt is assembled by the `competency` CLI as `core + delta`: the shared methodology below is role-agnostic; the role-specific seeds (persona, competency candidates, regulatory landscape, benchmark sources, disambiguation rules) come from `prompts/_deltas/{{cfg.role_id}}.md`; the run-config numbers come from `{{cfg.role_dir}}/role.yaml`. Do not hand-edit this file; edit the core, the delta, or `role.yaml` and re-run `competency prompt {{cfg.role_id}}`.

---

## 0) RUN CONFIGURATION (read and resolve before producing anything)

**0.1 Environment and citation integrity (critical).**
- You are running in Claude Code with file-system, bash, and web (WebSearch/WebFetch) tools. Use the web to verify every framework version, regulation status, and benchmark figure against a live, citable source before stating it. Prefer primary/official sources over secondary summaries.
- Never fabricate URLs, publication dates, access dates, or statistics. If a fact cannot be verified live, mark it `[UNVERIFIED - confirm before use]` rather than inventing a source. A defensible report with honest gaps beats a polished one with invented sources.
- Never invent proprietary content. See the Crosswalk Integrity Protocol (0.4).

**0.2 Working directory and final deliverables.**
- Create this working tree:
  - `./{{cfg.role_dir}}/_shared/` for the locked contracts (see 0.3, Step 1)
  - `./{{cfg.role_dir}}/_scratch/` for individual sub-agent outputs
  - `./{{cfg.role_dir}}/output/` for the three final files
- Final deliverables (assembled in the reconciliation pass):
<!-- DEFAULT: deliverables -->
  - `./{{cfg.role_dir}}/output/{{cfg.part1_file}}` (Sections 1-4, target 6,000-8,000 words)
  - `./{{cfg.role_dir}}/output/{{cfg.part2_file}}` (Sections 5-7, target 4,000-5,500 words)
  - `./{{cfg.role_dir}}/output/{{cfg.part3_file}}` (Sections 8-14 plus the closing Limitations note, target 4,000-5,500 words)
- The three files form one report. KPI IDs ({{cfg.kpi_range}}) cited in Part 1 must resolve to their single definition in Part 2, Section {{cfg.kpi_section}}. Competency IDs {{cfg.comp_range}} are consistent across all three parts.
<!-- END DEFAULT -->

**0.3 Orchestration: contract-first, then parallel Opus sub-agents.** Run the full pipeline autonomously; do not stop to ask me to continue between steps. Parallel agents diverge (different competency names, conflicting KPI IDs, ad-hoc citations) unless the shared contracts are fixed first, so the order below is mandatory.

<!-- DEFAULT: shared_contracts -->
- **Step 1, lock the shared contracts (orchestrator does this directly and sequentially, BEFORE spawning any sub-agent).** Do the foundational web research here, then write each contract to `_shared/`. (In the migrated config-driven shape these three are rendered VIEWS of the spine via `competency render {{cfg.role_id}}`; author the spine and render rather than hand-writing them.)
  - `competencies.md`: the final {{cfg.comp_count}} competencies grouped into the capability domains, each with a one-line definition and a stable ID (e.g., `{{cfg.comp_first}}`). Merge known overlaps here so no downstream agent re-creates them.
  - `kpi-registry.md`: the KPI/OKR registry as a skeleton, one row per metric: stable ID, name, one-line definition, unit, leading/lagging tag. (The Section 7 agent later expands each into formula, range, and worked example; Section 3 agents only reference IDs.)
  - `sources.md`: the master, deduped source list with verified URLs and access dates. Every citation used anywhere must trace to this file.
  - `style.md`: the binding constraints (no exotic dashes, board-ready tone, confidence tags, fair-use and no-proprietary rules, plus the role-specific disambiguation rules in 0.5) so every sub-agent inherits them.
<!-- END DEFAULT -->
- **Step 2, spawn parallel sub-agents on the Opus model via the Task tool.** Give each agent the four `_shared/` contracts plus its assignment, and require it to (a) use only the locked competency set and KPI IDs, (b) cite only from `sources.md`, recording any genuinely new, live-verified source in its manifest as `[NEW-n]` rather than editing `sources.md` (concurrent writes corrupt it), (c) obey `style.md`, and (d) write its output to a named file in `_scratch/` and return ONLY a short `=== MANIFEST ===` block (file path, sections covered, KPI IDs referenced, new sources added). Recommended fan-out (rebalance for load if needed):
{{delta.fanout}}
- **Step 3, run the sub-agents concurrently.** All assignments depend only on the Step-1 contracts, so they parallelize cleanly. Section {{cfg.references_section}} (References) is built from `sources.md` in Step 4, not by a sub-agent.
- **Step 4, reconciliation pass (orchestrator).** Assemble the `_scratch/` outputs into the three `output/` files (stripping each manifest), then verify: every KPI reference resolves to the registry; competency names and IDs are consistent across all sections; no duplicated failure-mode or operating-model content; Section {{cfg.references_section}} is built from the deduped `sources.md` with no orphan or fabricated entries; word budgets are roughly met; every role-specific disambiguation rule (0.5) is applied everywhere; no exotic dash codepoints (horizontal bar, figure dash, minus sign). Fix inconsistencies directly, then write the closing Limitations and Confidence note into Part 3.
- **Step 5, print a one-screen summary:** the three output paths, word count per file, total source count, and any `[UNVERIFIED]` items I must confirm before using this with my Board, CEO, or CFO.

**0.4 Crosswalk Integrity Protocol (proprietary, gated instruments).** For every mapping to a proprietary instrument:
- Map only to the framework's **publicly documented structure** (publicly described factors/clusters/archetypes/pillars), and cite the public source that describes that structure.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, survey datasets, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag each mapping with **Confidence: High / Medium / Low** and one of: `[Public-documented]` (the structure is publicly described and you cite it) or `[Inferred]` (your reasoned alignment beyond explicit public text, with rationale stated).
- Where a framework's structure is not publicly verifiable, say so explicitly and skip rather than guess names or codes.

**0.5 Role-specific integrity rules.**
{{delta.role_integrity}}

---

## ROLE
{{delta.persona}}

## OBJECTIVE
{{delta.objective}}

## CONTEXT AND AUDIENCE
{{delta.context}}

## OPERATING CONSTRAINTS
- **Public information only.** Do not reproduce proprietary or gated content. Paraphrase and cite. Prefer paraphrase over quotation; any quote must be short and attributed.
- **Facts over speculation.** Timestamp key claims with year and citation (e.g., "As of 2025, ..."). When authorities conflict, present both views and the practical implication for the role.
- **De-duplicate by reference.** Each KPI is defined once in `_shared/kpi-registry.md` and expanded in the central KPI/OKR Library (Section {{cfg.kpi_section}}); competency tables reference KPIs by ID. Failure modes get a one-line mention in the Executive Summary and full treatment only in Section {{cfg.failure_modes_section}}. Where a competency overlaps a later section, cross-reference instead of repeating.
- **Style:** The plain hyphen, em-dash, and en-dash are all fine; only the exotic dash codepoints (horizontal bar U+2015, figure dash U+2012, minus sign U+2212) are banned. Apply the role-specific disambiguation rules (0.5). Consistent terminology. Define jargon in the glossary. Markdown tables must render cleanly.
- **Recency:** Prioritize 2022-2026 sources for leadership and market trends; include foundational older sources where appropriate. Verify the current status/version of each item before citing.
{{delta.operating_constraints_extra}}

## SOURCE SEED LIST (starting set; expand as needed, verify each)
Use this as a floor, not a ceiling. Confirm current versions.
{{delta.source_seed}}

---

<!-- DEFAULT: output_spec -->
## OUTPUT SPEC (14 sections; word budgets are targets, not caps)

**1) Cover and Snapshot** (~300-400w)
Title, version, date. A 5-7 bullet definition of "world-class {{cfg.role_id}}". A list of 8-12 differentiators (what great looks like vs. median), expressed as observable outcomes (value realized, delivery performance, cost-to-value, stakeholder trust, talent and maturity), not adjectives.

**2) Executive Summary** (~400-600w)
6-10 key-finding bullets. What changes across scale (mid-market vs. Fortune 500), operating model, and mandate. A one-line preview of the 5-7 failure modes (full detail deferred to Section 12).

**3) Competency Framework** (core; ~3,500-5,000w)
GROUP the competencies into the capability domains and resolve overlaps: where two competencies substantially overlap, either merge them or cross-reference rather than duplicating content. Aim for {{cfg.comp_count}} distinct, fully developed competencies. For EACH competency, a compact table with:
- **Definition** (1-2 lines).
- **Proficiency levels:** Practitioner -> Advanced -> Expert -> World-Class, with 2-3 specific, observable behaviors per level.
- **Evidence signals:** artifacts/outcomes (board and CEO/CFO feedback, audit and regulator outcomes, value and benefits reports, delivery and reliability metrics, program-health indicators).
- **KPIs/OKRs:** reference 3-5 metrics by ID from Section 7 (do not redefine here); note leading vs. lagging.
- **Anti-patterns:** 2-3 failure behaviors.
- **Practice drills:** a 30-60 day micro-habit to advance one level.
- A short **"Try this next week"** callout.

Candidate competency set (customize if research warrants):
{{delta.competency_candidates}}

**4) Crosswalk Tables** (per Protocol 0.4; ~800-1,200w)
{{delta.crosswalk_targets}}
After each table, list the 3-5 most load-bearing citations.

**5) Assessment Rubric and Self-Diagnostics** (~500-800w)
A 0-4 scale with behavioral anchors per level across competencies. Weighted-scoring guidance, a heatmap template, and a gap-to-goal plan template. An "artifacts to review" checklist.

**6) Interview / Reflection Question Bank** (~1,200-2,000w)
5-7 targeted questions per competency (behavioral + situational + case prompts). For each set: what a great answer includes, red-flag answers, and the portfolio of evidence to request.

**7) KPI/OKR and Formulas Library** (~1,500-2,500w)
{{cfg.kpi_count}} metrics, each with a stable ID, definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation where available. Include at least 5 worked example calculations with units and stated assumptions. This is the single source of truth referenced by Section 3.

**8) 90/180-Day Capability Plan** (~600-900w)
Quick wins (first 30), foundational enablers (60), systemic changes (90/180). Stakeholder map, operating rhythm, board and CEO/CFO reporting cadence, investment and portfolio calibration, talent actions. Present the systemic changes as a numbered action plan.

**9) Operating Model Patterns and Benchmarks** (~500-800w)
{{delta.operating_model}}

**10) Sector and Geography Modifiers** (~500-700w)
{{delta.sector_geo}}

**11) Board and Executive Engagement Toolkit** (~500-800w)
Quarterly board / committee deck outline, value-and-cost transparency pack, technology-risk narrative template, investment and portfolio narrative, ambition-and-maturity story, and a scenario/tabletop outline (operational-resilience event and major-program go/no-go).

**12) Failure Modes and Anti-Patterns** (~300-500w)
Full treatment: {{delta.failure_modes}}

**13) Glossary and Abbreviations** (~300-500w)

**14) References** (~400-700w)
Numbered endnotes with links and access dates, grouped by type (standards and frameworks, governance and board, regulators, research and analyst, executive-search insights, industry surveys). A strong floor of high-quality sources; at least 50% primary/official or peer-reviewed/recognized bodies. Apply Protocol 0.1 (no fabricated citations).
<!-- END DEFAULT -->

---

## METHOD GUIDANCE
- Start with primary sources, then add reputable industry and executive-search thought leadership, then capture current regulator status.
- Use footnote-style numeric citations [1], [2]. After each table or metric block, list the 3-5 most load-bearing citations with year and access date.
- Mark mappings beyond explicit public text as `[Inferred]` with rationale; mark documented ones `[Public-documented]` with the source.
- For every quantitative KPI, show the explicit formula and a short sample calculation with units.

## QUALITY CHECKLIST (orchestrator applies this during the Step-4 reconciliation pass)
- Completeness: all assigned sections present; {{cfg.comp_count}} competencies fully developed (levels, behaviors, evidence, referenced KPIs, anti-patterns, drills).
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
