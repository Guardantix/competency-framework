# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

This is an **Obsidian vault** (note the `.obsidian/` directory) that produces **world-class competency frameworks for senior executive roles**: CTO, CIO, CPO, CISO, and COO (the first four are technology and product seats; COO is the operations seat). The deliverables are board-ready research documents, not software. The "code" here is an orchestration *methodology* (the master prompts) plus a small set of Python validation scripts.

**Version control.** This vault is a git repo with a **private** remote at `Guardantix/competency-framework` (SSH `origin`), default branch `main`. `.gitignore` excludes only Obsidian UI state (`.obsidian/workspace.json`) and Python caches (`__pycache__/`, `*.pyc`); the rest of `.obsidian/` config and the `_scratch/` working dirs are intentionally tracked. No Claude attribution in commits/PRs (see global settings).

**Staleness is the branch's job.** All documentation a branch makes stale — `CLAUDE.md`, the role's `_scratch/_orchestrator-notes.md` and `_dispatch-prompts.md`, `output/_RUN-SUMMARY.md`, and any `_shared/` contract it touches — is updated in that same branch before the PR opens; the merged PR is the complete atomic unit. In particular, a branch that edits a `_shared/` contract or a `_scratch/` section draft re-assembles (and, for cio, re-audits) the affected `output/` files in the same branch, so `output/` never lags its inputs.

Each role lives in `<role>-framework/` (`cto-framework/`, `cio-framework/`, `cpo-framework/`, `ciso-framework/`, `coo-framework/`) with the same three-directory shape:

- `_shared/` — the **locked contracts** every sub-agent inherits (see below).
- `_scratch/` — per-sub-agent section drafts, the orchestrator's notes, and the assembly/validation scripts (cio has the full suite; coo has a committed `_assemble.py` only).
- `output/` — the three assembled final files plus `_RUN-SUMMARY.md`.

**cio additionally has the new canonical shape** (going forward): `cio-framework/role.yaml` (run-config + the `contract_views` chrome for the `_shared` views), `cio-framework/spine/{sources,kpi-registry,competencies,crosswalks}.yaml` (structured YAML spine), and `cio-framework/prose/*.md` (manifest-free, citation-keyed section drafts). The three `output/` parts are now **rendered** from the spine + prose (not assembled from `_scratch` drafts) via the `tools/competency_tools` package; **Section 4's crosswalk tables render from `spine/crosswalks.yaml`** (structured cells `{competency, target, note, confidence, basis, source_key}` + author-voice chrome; competency labels are looked up from the competency spine so they cannot drift, and `basis: none` is the honest "no public basis" cell), not from a prose file; the three `_shared/{competencies,kpi-registry,sources}.md` contract views are **rendered from the same spine** (spine rows + `role.yaml` `contract_views` chrome that carries the non-spine orchestration metadata), and `_shared/style.md` stays hand-written (folded into the engine core). The cio research prompt is **assembled** by the CLI as `prompts/_engine/core.md` (role-agnostic methodology) + `prompts/_deltas/cio.md` (cio seeds) — the **prompt engine** (Plan 1c). **coo has also migrated to this data shape** (Phase 2): `coo-framework/role.yaml` + `spine/{sources,kpi-registry,competencies,archetypes}.yaml` + `prose/*.md`, with its three `output/` parts and `_shared/*.md` views rendered by `tools/competency_tools`. coo differs from cio in two intended ways — its **Section 4 crosswalks stay as prose** (no `crosswalks.yaml`; structuring is a deferred follow-on, as it was for cio in #8), and its **Bennett and Miles archetype roster lives in `spine/archetypes.yaml`** rendered into the embedded competencies view. Like cio, coo keeps its monolithic `prompts/coo-framework.md` as the (legacy) regeneration entry point (no prompt delta yet). **cto has also migrated to this data shape** (Phase 2): `cto-framework/role.yaml` + `spine/{sources,kpi-registry,competencies,archetypes}.yaml` + `prose/*.md`, rendered by `tools/competency_tools`. cto exercises the schema's hardest cases — `[S-NN]` (`s-id-padded`) citations with sparse, list-position-decoupled S-ids (`sid`), per-source §14 `[P]`/`[S]` markers, a four-archetype model (A-01..04 in `spine/archetypes.yaml`, separate `_shared/archetypes.md` view), and `piece_blanks: 1` single-blank section spacing. Its Section 4 crosswalks migrate as prose (inside `sections1-4.md`; a standalone `section4-crosswalks.md` is a deferred cleanup), and it keeps its monolithic `prompts/cto-framework.md` (no prompt delta yet). cpo and ciso remain in the legacy `_shared/_scratch/output` shape, and keep their monolithic prompts, until their Phase-2 data migration lands.

**The capability layer** (`capabilities/`, Plan 1b) is a versioned, role-agnostic library that clusters the five roles' 70 competencies into ~31 capabilities (`capability-library.yaml`, `status: provisional`), each `seeded_by` ≥2 roles and anchored to SFIA 9 skill codes (O\*NET for ops/leadership gaps). Immutable `CAP-<kebab>` ids; a rejected capability is `state: superseded` + a `migrations` entry, never renumbered. Each cio competency carries a binary `maps_to: [CAP-…]` in the spine (authored; other roles in Phase 2). **SFIA is license-restricted** — only bare codes + a checksummed receipt (`anchors-attestation.yaml`) are committed; the authoritative SFIA check is the local, out-of-CI `verify-anchors` against the licensed export in the **gitignored** `capabilities/_sfia-licensed/`. **O\*NET is public domain** — the pinned export lives under `capabilities/_sources/onet/` (provenance in `anchors-manifest.yaml`) and `capabilities/anchors-onet.yaml` is generated from it. Provenance is checked, not trusted: every `seeded_by` entry is re-verified against the live source files (A7) and every one of the 70 competencies must be covered (A9). `maps_to` is never rendered into `output/`, and `audit` now fails if a `CAP-` token leaks into `output/` **or** `_shared/*.md`. `capabilities/_scratch/build_library.py` is the authoring aid that first generated the library (it pulls exact seed names from source so A7 cannot drift); like `_assemble.py`, **do not re-run it casually** — it overwrites the curated `capability-library.yaml`.

`prompts/<role>-framework.md` is the master research prompt and the **entry point** for (re)generating that role's framework. For cio it is no longer hand-edited: it is **assembled** by `competency prompt cio` from the role-agnostic engine core (`prompts/_engine/core.md`) plus the cio delta (`prompts/_deltas/cio.md`); edit those, not the assembled file. The other roles keep a monolithic, hand-written prompt until Phase 2.

## The two real "commands"

There is no build/lint/test toolchain. Two operations matter:

1. **Regenerate a framework:** run the contents of `prompts/<role>-framework.md` inside Claude Code. It is written for an orchestrator + sub-agent pipeline and is meant to run autonomously end-to-end.
2. **Render + validate (cio; legacy scripts for other roles):**

   **cio — config-driven (current):** cio is migrated to the `tools/competency_tools` package. Run from the `tools/` directory:
   - `python3 -m competency_tools.cli render cio` — renders the three `output/` parts from `cio-framework/spine/*.yaml` + `cio-framework/prose/*.md`, mapping stable source keys to numbered `[n]` citations at render time. Section 4 is generated from `spine/crosswalks.yaml` (the `§4:crosswalks` part token, sibling to `§14:generated`); the three `_shared/*.md` contract views regenerate from the same spine + `role.yaml` `contract_views` chrome (so the contracts cannot drift from the YAML).
   - `python3 -m competency_tools.cli prompt cio` — assembles `prompts/cio-framework.md` = `prompts/_engine/core.md` (shared methodology) + `prompts/_deltas/cio.md` (cio seeds) + `role.yaml` run-config. The assembler fails on any unresolved placeholder. Engine proof is structural (equivalent in intent to the prior monolithic prompt), not a byte oracle.
   - `python3 -m competency_tools.cli audit cio` — config-driven integrity audit (forbidden dashes, bare "DORA", KPI range, citation resolution, competency headings, and the tight KPI phrase→`M-id` binding driven by the spine registry's per-metric `binding_phrase`). Returns PASS.
   - `python3 -m competency_tools.cli validate cio` — schema validation of the spine YAML files, including the crosswalk spine (every cell resolves to a competency, every mapped cell carries a confidence + basis tag, every `source_key`/inline citation resolves, each table covers all competencies once).
   - `python3 -m competency_tools.cli capabilities validate cio` — status-aware capability-layer validation: enforces **Tier A** (A1–A9: ≥2-role seeding, count ∈ [30,60], anchor resolution + status, no 1:1 rename, cio `maps_to`, id/supersede integrity, seed-source verification, anchor provenance, full-corpus coverage of all 70 competencies) and **lists the deferred Tier-B** invariants. `--promote` additionally enforces Tier B (incl. no `unverified` active anchor) for `provisional → stable`. Reads only committed artifacts — **no SFIA license needed**. Returns PASS (provisional).
   - `python3 -m competency_tools.cli capabilities build-anchors` — regenerate `capabilities/anchors-onet.yaml` deterministically from the pinned public-domain O\*NET export.
   - `python3 -m competency_tools.cli capabilities verify-anchors [--refresh]` — **LICENSE-GATED, local only (never in CI)**: verify the library's SFIA codes + the attestation against the licensed SFIA export in the gitignored `capabilities/_sfia-licensed/`; `--refresh` rewrites the attestation.
   - Or equivalently: `make render ROLE=cio`, `make prompt ROLE=cio`, `make audit ROLE=cio`, `make check ROLE=cio`, `make capabilities ROLE=cio` (from `tools/`).

   The `tools/competency_tools` package is role-generic as of Phase 2 Spec 1: `render`/`audit`/`validate` read all run-config from `role.yaml`, including per-role citation styles (`numeric`/`s-id-padded`/`s-id-bare`), the §14 `references` template, `term_rules` (the cio-only DORA check generalized into a configurable banned-bare-term list), an optional `archetypes` roster (`spine/archetypes.yaml` → `_shared/archetypes.md`, separate or embedded), and a canonical-input prose citation gate in `validate` (prose may cite only by `sources.yaml` key). A second foundation pass (round 2) made the remaining cio-shaped assumptions configurable so non-cio oracles reproduce byte-exact: per-source §14 `{marker}` labels (cto's `[P]`/`[S]`), per-part section spacing (`piece_blanks`/`post_banner_blanks`) and per-group-heading spacing (`references.group_heading_blanks`), §7 metric definitions recognized as bold **or** registry-table **or** heading form, and a role-generic `capabilities validate` that reads `maps_to` from any migrated role's spine. cto/cpo/ciso/coo migrate onto this as pure data PRs (spine + prose + `role.yaml`); until each lands it keeps its legacy `_shared/_scratch/output` shape and monolithic prompt.

   **cio — legacy scripts (migration oracle; read-only verifiers):** the four `_scratch/*.py` scripts are retained as the migration oracle and must not be used to regenerate `output/` (running `_assemble.py` or `_finalcheck.py` would overwrite `output/` from the old `_scratch` drafts). `_audit.py`'s swap heuristic (CHECK-5) is noisy and non-authoritative — it emits adjacency false positives inherent to the committed reference text. The tight KPI phrase→`M-id` binder is now ported into the config-driven `audit` (issue #7), driven by the spine's per-metric `binding_phrase`; `_kpicheck.py` is retained only as a redundant cross-check (it reproduces the audit's result exactly — 111 bindings, 0 mislabels — PASS).

   **Other roles (legacy):** cpo and ciso still use per-role `_scratch/` scripts and the `_shared/_scratch/output` shape until their Phase-2 data migration; they were assembled without committed scripts (coo's legacy `_assemble.py` is retained under `coo-framework/_scratch/` as a historical record, now superseded by the spine render). To validate one of these legacy roles, re-path and re-tune (metric IDs, source count, and citation style) first.

## Architecture: the parts are one report

The single most important thing to understand spans multiple files: **the three output parts form one document held together by cross-file referential integrity.** This is *why* the audit scripts exist.

- **Part 1** (`...-part1-framework-and-crosswalks.md`) = Sections 1-4.
- **Part 2** (`...-part2-assessment-and-metrics.md`) = Sections 5-7.
- **Part 3** (`...-part3-plans-toolkits-references.md`) = Sections 8-14 + a closing Limitations note.

The invariants that tie them together:
- KPI IDs cited anywhere (e.g. `M-12`) must resolve to their **single definition in Part 2, Section 7**. KPIs are defined once, in §7, and referenced by ID everywhere else.
- Competency IDs (`C-01..C-14`) are consistent across all three parts.
- Numeric citations must resolve to a numbered entry in **Part 3, Section 14 (References)**.

### Locked contracts (`_shared/`)

The orchestrator writes these *first*, sequentially, before spawning any sub-agent — parallel agents diverge (rename competencies, collide KPI IDs, invent citations) unless the shared vocabulary is fixed up front. Every sub-agent reads all of them in full before writing:

- `competencies.md` — 14 competencies (`C-01..C-14`) in 4 domains, with locked IDs/names and each competency's "Primary KPI refs".
- `kpi-registry.md` — the locked metric registry (contiguous `M-01..M-NN`), one row per metric. **The count differs per role** (cio and coo have 31); the invariant is "locked, contiguous IDs," not a specific number.
- `sources.md` — the master verified citation list. Sub-agents cite *only* from here. **Citation style differs per role:** cio and coo use `[n]`, cto uses `[S-NN]`.
- `style.md` — the binding style + integrity contract (see Integrity rules below).
- `archetypes.md` — **CTO only.** A four-archetype model (`A-01..A-04`); every CTO competency carries an archetype-weighting note. (COO also uses archetypes, the seven publicly published Bennett and Miles COO archetypes `A-01..A-07`, but embeds them inside its `competencies.md` rather than a separate file.)

### Generation pipeline (contract-first, then parallel fan-out)

1. **Lock contracts.** Orchestrator does the foundational web research (verifying every framework version, regulation status, and benchmark live) and writes `_shared/`.
2. **Fan out.** Dispatch ~6-7 content sub-agents (general-purpose, opus) in parallel, each producing one `_scratch/` section file from a shared preamble. Sub-agents must **not** edit `sources.md` (concurrent writes corrupt it); a genuinely new source is fetched live, cited inline as `[NEW-n]`, and recorded in the agent's manifest for the orchestrator to number during reconciliation. Each draft ends with a `=== MANIFEST ===` block, and the agent's chat return value is *only* that manifest.
3. **Reconcile.** Orchestrator builds Section 14 from `sources.md`, assembles the three output files (assembly strips the manifests), and runs the audits.

The per-agent section assignments and assembly map are not reproduced here — the source of truth is each role's `_scratch/_orchestrator-notes.md` and `_scratch/_dispatch-prompts.md`.

## Integrity rules (non-negotiable; mechanically enforced)

These come from `_shared/style.md` and are checked during reconciliation. Honor them in any edit to framework content:

- **Never fabricate** a URL, publication date, access date, or statistic. If a fact cannot be verified live, write the claim and tag it `[UNVERIFIED - confirm before use]`. A tagged gap is the rewarded outcome; a fabricated citation is a critical failure.
- **Cite only from `_shared/sources.md`.** Every citation must resolve to a Section 14 entry.
- **Locked identifiers.** Never rename or renumber competency IDs (`C-01..`), KPI IDs (`M-01..`), or archetype IDs (`A-01..`, CTO and COO).
- **DORA disambiguation.** Never write bare "DORA". Always "DORA (DevOps, Four Keys)" for the delivery metrics or "EU DORA (Digital Operational Resilience Act)" for the regulation.
- **Crosswalk Integrity Protocol** (for proprietary instruments: Korn Ferry, Spencer Stuart, Gartner, Heidrick & Struggles). Map only to publicly documented structure; reproduce no proprietary definitions/lists. Tag every mapping with Confidence (High/Medium/Low) plus `[Public-documented]` or `[Inferred]`. Prefer "no public basis" over an invented cell.
- **De-duplicate by reference.** KPIs expand only in §7; failure modes get full treatment only in §12; overlapping competencies cross-reference later sections rather than repeating.
