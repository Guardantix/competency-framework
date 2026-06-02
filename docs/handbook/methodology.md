# Methodology

How a board-ready framework is researched and written: the **contract-first → parallel
fan-out** pipeline and the non-negotiable **integrity rules**. This is the consumer-facing
layer — what makes the deliverables defensible. The pipeline is encoded in the role-agnostic
prompt core (`prompts/_engine/core.md`); this note explains it. See [[architecture]] for how
it fits the render pipeline, and [[adding-a-role]] for applying it to a new role.

## Why a method at all

The deliverable is one report in three parts (see [[data-model]] §5). It is produced by
**parallel** research sub-agents — and parallel agents diverge: they rename competencies,
collide on KPI IDs, and invent ad-hoc citations, unless a shared vocabulary is fixed **first**.
The method exists to prevent that divergence and to keep every external claim verifiable.

## The pipeline (five steps)

The orchestrator runs the whole pipeline autonomously, in this mandatory order.

### Step 1 — Lock the shared contracts (sequential, before any sub-agent)

The orchestrator does the foundational web research — verifying every framework version,
regulation status, and benchmark figure against a live source — then writes the locked
contracts that every sub-agent inherits:

- **`competencies.md`** — the final competencies grouped into domains, each with a stable ID;
  known overlaps merged here so no downstream agent re-creates them.
- **`kpi-registry.md`** — the metric registry skeleton (one row per metric: ID, name,
  one-line definition, unit, leading/lagging).
- **`sources.md`** — the deduped master source list with verified URLs and access dates;
  every citation anywhere must trace here.
- **`style.md`** — the binding constraints (no exotic dashes, board tone, confidence tags,
  fair-use / no-proprietary rules, the role-specific disambiguations).

> In the current data shape these contract files are **rendered views of the spine**
> (`competency render <role>`), not hand-written — you author `spine/*.yaml` and render. The
> method is the same; the contracts are just generated now. See [[data-model]].

### Step 2 — Spawn parallel Opus sub-agents

Each content sub-agent (≈6–7 of them) receives **all** the `_shared/` contracts plus one
assignment, and must: (a) use only the locked competency set and KPI IDs; (b) cite only from
`sources.md` — a genuinely new, live-verified source is recorded in the agent's **manifest**
as `[NEW-n]`, never written into `sources.md` (concurrent writes corrupt it); (c) obey
`style.md`; and (d) write its draft to `_scratch/` and return **only** a short
`=== MANIFEST ===` block (file path, sections, KPI IDs referenced, new sources).

The fan-out (per role, rebalanced for load) splits the work by section — typically two agents
on the competency domains, then one each on assessment, the KPI/OKR library, plans + board
toolkit + failure modes, and the snapshot/crosswalks. The exact assignment is the delta's
`fanout` block; see [[roles]].

### Step 3 — Run concurrently

All assignments depend only on the Step-1 contracts, so they parallelize cleanly. The
References section is **not** an agent's job — it is built from `sources.md` in Step 4.

### Step 4 — Reconciliation (orchestrator)

Assemble the `_scratch/` drafts into the three `output/` files (stripping each manifest), then
verify the cross-file integrity: every KPI reference resolves to the registry; competency
names/IDs are consistent across all sections; no duplicated failure-mode or operating-model
content; References is built from the deduped sources with no orphan/fabricated entries; the
role-specific disambiguations are applied everywhere; no exotic dash codepoints. Fix
inconsistencies directly, then write the closing **Limitations and Confidence note** into
Part 3.

### Step 5 — Summary

Print the three output paths, per-file word counts, total source count, and every
`[UNVERIFIED]` item to confirm before board use.

> **Today this method generates *drafts*; the committed `output/` is rendered from the spine.**
> The mechanical regeneration path is always `render` (see [[tooling]]). Running the assembled
> prompt by hand produces a new research pass, not the byte-exact committed output.

## The integrity rules (non-negotiable, mechanically enforced)

These come from `style.md` / the core's Operating Constraints and are checked by `audit` and
`validate` during reconciliation. Honor them in any edit to framework content.

- **Never fabricate** a URL, publication date, access date, or statistic. If a fact cannot be
  verified live, write the claim and tag it `[UNVERIFIED - confirm before use]`. **A tagged
  gap is the rewarded outcome; a fabricated citation is a critical failure.**
- **Cite only from the locked source list.** Every citation must resolve to a Section 14
  entry. (Prose cites by source key; render maps keys to numbers.)
- **Locked identifiers.** Never rename or renumber competency IDs (`C-01…`), KPI IDs
  (`M-01…`), or archetype IDs (`A-01…`).
- **DORA disambiguation.** Never write bare "DORA" — always "DORA (DevOps, Four Keys)" for the
  delivery metrics or "EU DORA (Digital Operational Resilience Act)" for the regulation.
  Enforced via `term_rules` (see [[glossary]]).
- **Crosswalk Integrity Protocol** (proprietary instruments — Korn Ferry, Spencer Stuart,
  Gartner, Heidrick & Struggles): map only to **publicly documented** structure, reproduce no
  proprietary definitions/lists, tag every mapping with Confidence (High/Medium/Low) plus
  `[Public-documented]` or `[Inferred]`, and prefer "no public basis" over an invented cell.
- **De-duplicate by reference.** KPIs expand only in §7; failure modes get full treatment only
  in §12; overlapping competencies cross-reference later sections rather than repeating.

`audit` is the static backstop for these; the live half — re-verifying external claims against
the web after authoring — is [[research-qa]].

## Related

- [[architecture]] — where this sits in the system.
- [[roles]] — the per-role variations on this shared method.
- [[adding-a-role]] — running the method for a brand-new role.
- [[research-qa]] — the live re-verification half of QA.
