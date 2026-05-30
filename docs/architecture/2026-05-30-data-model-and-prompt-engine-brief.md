# Data Model & Prompt Engine — Requirements + Decisions Brief

- **Date:** 2026-05-30
- **Status:** Approved decisions brief. Detailed schema + implementation are deferred to a fresh build session (see `2026-05-30-launch-prompt.md`).
- **Scope of this document:** Lock the goal-driven data-shape *requirements* and the major *architectural decisions*. It deliberately does **not** specify exact schema fields, file layouts, or DDL — those are the fresh session's job.

---

## Root problem

There is no shared **data model** and no shared **prompt engine** — just six divergent copies (cto, cio, cpo, ciso, coo, plus the caio prompt). The visible symptoms are facets of that one root:

- citation styles split (`[n]` for cio/coo vs `[S-NN]` for ciso/cpo/cto),
- helper scripts duplicated/absent (4 on cio, 1 on coo, 0 on the rest) and hardcoded to one role's numbers,
- monolithic ~190–210-line role prompts that re-state the same run-config,
- outputs shipped as three large assembled files rather than manageable, ingestible chunks.

The deeper gap the long-term goals expose: **there is no common measurement space across roles.** `C-01..C-14` are consistent *within* a role but mean different things *across* roles, so "assess my skillset → match me to the best-fit roles" has nothing to compute against today.

The long-term goals this architecture must serve:
1. **Assess → match.** Broad, deep assessment of the user's own skillset → best-fit role(s) to position for.
2. **Be best-of-the-best** at that role, before and after landing it.
3. **Maybe publish** the corpus as a web app, if it adds unique value.

---

## A. Decisions locked this session

| Decision | Choice |
|---|---|
| **Canonical form** | Hybrid. The structured **spine** is canonical (competencies, capabilities, KPIs, sources, crosswalks, archetypes, + the personal layer); long-form **prose** stays Markdown linked by ID; board docs and app views are **rendered** from these. |
| **Competency model** | A lightweight, **versioned capability layer** (~30–60 role-agnostic capabilities). Each role competency tags the capabilities it draws on via `maps_to` (binary now; weights deferred to v2, once a real profile exists to calibrate against). |
| **IDs / citations** | Stable, **non-positional IDs are canonical** for everything (`C-`, `M-`, capability IDs, source IDs). Numeric `[n]` becomes a **render-time** concern (a numbered bibliography), not storage. One citation style across all roles. |
| **Output decomposition** | Stop treating the three assembled parts as source. **Per-section prose + the spine are canonical; the three parts become render artifacts.** The existing `_scratch` section drafts are already ~the decomposed form — promote them (manifest-free, schema-bound, citation-normalized). |
| **Migration strategy** | **Proof-slice first** (one role end-to-end against a mechanical oracle), then fan out. Not big-bang. |
| **Session split** | This session = requirements + decisions brief. The fresh session = detailed design + build. |

---

## B. Goal-driven data-shape requirements

**Structural insight: there are two datasets, and they must stay cleanly separated.**

1. **Framework corpus (publishable):** roles, competencies, the capability layer, KPIs (with target bands by level), sources, crosswalks, archetypes, prose sections. This is the product (goal #3).
2. **Personal layer (private):** profile(s), assessments (per-capability proficiency + evidence + date), portfolio/accomplishments, development plans. References the corpus **by ID**. Sensitive — must not co-mingle with the publishable corpus.

What the data must support, per goal:

- **Goal 1 — assess → match:** a capability library (the shared space) · role demand expressed as capability requirements/levels · a profile with per-capability proficiency + evidence · a **fit computation** (profile vs role-demand → score + per-capability gap). Matching is linear in the number of roles precisely because of the shared layer.
- **Goal 2 — be best, before & after:** per-capability **development pathways** (resources, experiences, which KPIs to move) · KPI **target bands by level** · evidence linking accomplishments → capabilities/KPIs · **re-assessment over time** (temporal).
- **Goal 3 — web app:** stable public IDs + versioning · a render pipeline (data → board docs **and** data → app views: role explorer, self-assessment, fit dashboard, dev planner) · **profile modeled as an entity** from day one (not "the user" hardcoded as a singleton) so multi-user is *possible* later — without building multi-tenant infrastructure now.

---

## C. Re-architecture targets (the enumerated needs, mapped)

- **Prompt engine (componentize / nest):** decompose the monolithic role prompts into
  - (a) a shared **methodology core** — the orchestration pipeline, integrity rules, and dispatch pattern (today duplicated ~6×),
  - (b) shared **schema / contract templates**,
  - (c) shared **sub-agent dispatch templates**,
  - (d) a per-role **delta** — competency seeds, archetypes, regulatory landscape, benchmark sources.
  
  A role prompt becomes `core + delta`, assembled. Run-config lives in exactly one place.
- **Helper centralization + Python linting:** one top-level `tools/` package with a single **config-driven** assemble + audit that reads a per-role config (KPI range, source count, citation style, section map), replacing the six hardcoded/absent copies. Add **ruff** (lint + format) and a pre-commit hook; a small CLI/Makefile for the two real operations (regenerate, assemble+validate).
- **Citation normalization:** one style; stable IDs canonical (per A).
- **Schema spine:** the structured corpus files (exact fields/layout designed in the fresh session).

---

## D. Proof-slice + mechanical oracle

- **Slice = cio** — best-instrumented (4 scripts, full orchestration docs, a known-good committed output), so it gives the strongest oracle.
- **Build:** schema spine + the extracted capability layer + the prompt-engine core + the config-driven tools + the render pipeline → migrate cio end-to-end into the new shape → **render** the three parts.
- **Oracle (mechanical pass/fail, not vibes):** the rendered output **diff-matches the existing committed cio output** modulo declared normalizations (citation-style unification, heading normalization), **and** the re-pointed cio audit scripts pass against the rendered result. A clean round-trip proves the architecture *before* spending tokens on the other roles.

---

## E. Fan-out + role authoring / QA pipeline

- After the slice proves out: migrate cto / cpo / ciso / coo into the schema; **author caio natively** in the new system (this proves the *generation* path, not just the *migration* path).
- **Role authoring pipeline (the systematic process):** tailored prompt = `core + new role-delta` → **the user runs it manually** → outputs land as per-section prose + proposed spine deltas → **QA as independent prompts/agents**: the config-driven integrity audit, plus a **follow-up-research agent** that re-verifies sources / regulations / benchmarks live and flags `[UNVERIFIED]`. Capability `maps_to` for the new role is authored alongside it, so every new role is matchable on arrival.

---

## F. Mode recommendation (the explicit ask)

Not one mode — a short phased sequence, deliberately not over-orchestrated:

- **Phase 1 — design + proof-slice — spec-driven.** Drop the fresh session into **/brainstorming → writing-plans → executing-plans**, anchored to this committed brief (which pre-answers most questions, so it reaches a plan quickly). This is the load-bearing, high-stakes, human-checkpointed part. **Primary mode.**
- **Phase 2 — fan-out — plain parallel subagents.** At n=5 roles, a subagent-per-role dispatch is sufficient and simpler. An **ultracode workflow** is *optional* — justified only if you want parallel migration plus independent adversarial QA agents, and the role count keeps climbing. Not load-bearing.
- **/goal** fits only if you want autonomous end-to-end pursuit with fewer checkpoints. Not recommended for Phase 1 (novel architecture wants checkpoints); it could wrap Phase 2 if you want it hands-off.

→ **One launch prompt** drops the fresh session into the spec-driven flow against this brief, builds the engine + the cio slice against the mechanical oracle, checkpoints with the user, then fans out (workflow optional).

---

## G. Deferred to the fresh session (explicit — not resolved here)

- Exact schema: fields, file layout, and **SQLite vs flat YAML/JSON** for the spine.
- **Where the personal / private layer physically lives** (same repo gitignored / separate private repo / out-of-repo store). The design must not assume co-location.
- The capability-extraction **validation bar** (a starting proposal is in H).
- How much **per-role prose freedom** the schema preserves.
- The render toolchain (templating choice).

---

## H. Tensions to hold

- **Flattening risk.** The shared capability layer pulls toward cross-role uniformity; the prose is bespoke and deep per role (that depth is the board-ready value). The schema must let prose stay role-specific while the spine stays shared — normalization must not sand off the voice.
- **Extraction creep (keep it lightweight).** Proposed validation bar so capabilities *abstract* rather than *rename*: every capability is drawn on by **≥2 roles**; no role maps to **fewer than ~5**; **~30–60 total**; validated top-down against an external anchor (**SFIA / O\*NET**) so the layer isn't merely our own invention. A "capability" that maps 1:1 to a single role's competency is a rename, not a capability. Extraction is bottom-up (cluster the ~70 existing competencies) checked top-down against the anchor.
- **Weights deferred, not forgotten.** Binary `maps_to` ships now; calibrate weights the moment a real profile exists. The schema should leave room for weights without requiring them.
