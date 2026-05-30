# Data Model & Prompt Engine — Phase-1 Design Spec

- **Date:** 2026-05-30
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Scope:** **Phase 1 only** — detailed schema + build of the spine, capability layer, prompt engine, config-driven tools, and render pipeline, proven by migrating the **cio** role end-to-end against a mechanical oracle. Phase 2 (fan-out to cto/cpo/ciso/coo + native caio authoring) is out of scope here and gets its own spec after the oracle passes.
- **Source of truth this builds on:**
  - `docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md` — the approved requirements + decisions brief (sections A–H).
  - `docs/architecture/2026-05-30-launch-prompt.md` — the build instructions.
  - `CLAUDE.md` + `cio-framework/_shared/style.md` — integrity rules (binding).

---

## 1. Decisions feeding this design

**Locked in the brief (section A) — not relitigated:**

- **Canonical form = hybrid.** Structured **spine** is canonical; long-form **prose** stays Markdown linked by ID; the three board parts are **rendered** artifacts.
- **Competency model = lightweight versioned capability layer** (~30–60 role-agnostic capabilities); each role competency tags capabilities via binary `maps_to` (weights deferred to v2).
- **IDs/citations:** stable **non-positional IDs canonical** (`C-`, `M-`, `CAP-`, source keys); numeric `[n]` is a **render-time** bibliography; one citation style across roles.
- **Output decomposition:** per-section prose + spine are canonical; the three parts are render artifacts; the existing `_scratch` drafts are promoted (manifest-free, schema-bound, citation-normalized).
- **Migration:** proof-slice (cio) first, then fan out.

**Resolved this session (the brief's section-G deferrals):**

| Deferral | Decision |
|---|---|
| Storage format + render toolchain | **Flat YAML spine + Python/Jinja2 render**, inside one `tools/` package, ruff-linted. No database. |
| Private personal-layer location | **Separate private repo**, referencing the corpus by stable ID. Phase 1 only stubs the schema + documents the ID boundary; no personal data is built. The design never assumes co-location. |
| Capability validation bar + anchor | **SFIA 9 primary** anchor; **O\*NET** only for non-IT/operations capabilities (COO). Enforce the brief's **section-H bar**: each capability used by ≥2 roles, no role maps to <~5, ~30–60 total, 1:1 renames rejected. |
| Per-role prose freedom | **Locked contract, free prose.** Schema enforces only the contract (IDs/citations resolve, each KPI defined once, a minimal required-block set per competency, the section spine present). Wording, optional sections, and role-specific framing stay free. |

**Render seam (the one open fork): option (C) Balanced — confirmed.** Render generates from the spine only what is tabular/enumerable/cross-referential; prose keeps the voice. See §4.

---

## 2. Repository layout

cio **stays at `cio-framework/`** (no rename) so the oracle is a literal `git diff` of `output/` against HEAD. Internals are reshaped; new corpus-level dirs are added.

```
cio-framework/
  role.yaml              # per-role config — the ONE place run-config lives
  spine/                 # canonical structured data (YAML)
    competencies.yaml
    kpi-registry.yaml
    sources.yaml
    crosswalks.yaml      # schema defined; populated in Phase 2 (Phase 1 keeps crosswalk prose)
  prose/                 # promoted section drafts: manifest-free, citation-keyed, free narrative
    sections1-2.md  section3-domainsAB.md  section3-domainsCD.md  section4-crosswalks.md
    sections5-6.md  section7.md  sections8-13.md  limitations.md
  output/                # rendered artifacts (ORACLE TARGET) + _RUN-SUMMARY.md
  _scratch/              # orchestrator notes + run logs only (transient)
  _shared/               # competencies.md, kpi-registry.md, sources.md = rendered VIEWS of the spine
                         #   style.md = hand-written policy (folded into the engine core)

capabilities/
  capability-library.yaml  # corpus-level SHARED: ~30-60 CAP-* with SFIA9 / O*NET anchor refs

tools/
  competency_tools/
    __init__.py  models.py  config.py  assemble.py  audit.py  render.py  capabilities.py  cli.py
  templates/             # Jinja2: part banners, §14 references, _shared contract views
  pyproject.toml         # ruff (lint + format) config + package metadata
  README.md

prompts/
  _engine/
    core.md              # shared methodology: pipeline, integrity rules, dispatch preamble
    templates/           # schema/contract templates + per-section dispatch-assignment skeletons
  _deltas/
    cio.md               # cio seeds: competencies, regulatory landscape, benchmarks, citation style, KPI count
  cio-framework.md       # regenerated = core + delta (assembled by the CLI)

.pre-commit-config.yaml
Makefile
```

Personal layer (separate private repo) is **design-only** in Phase 1: a documented schema stub (`profile`, `assessment`, `dev-plan` entities that reference corpus IDs) lives in this spec; no files are created here.

---

## 3. Spine schema

Representative fields below. Exact byte-reproduction of any rendered text (notably §14 reference notes) is **verified against the committed cio output during migration** — the migration extracts those strings verbatim into the YAML.

### 3.1 `role.yaml` (per-role config — replaces all hardcoded script constants)

```yaml
id: cio
title: The World-Class CIO Competency Framework
version: v1.0
date: 2026-05-29
citation_style: numeric          # render [n]
anchor: sfia-9                    # capability anchor; o*net fallback recorded per capability
kpi_range: { prefix: M, first: 1, last: 31 }   # contiguous M-01..M-31
competency_range: { prefix: C, first: 1, last: 14 }
source_count: 49
forbidden_dashes: ["—","–","―","‒","−"]
dora_rule: true                  # enforce DORA disambiguation
parts:
  - file: cio-framework-part1-framework-and-crosswalks.md
    banner_id: part1
    prose: [sections1-2, section3-domainsAB, section3-domainsCD, section4-crosswalks]
    normalize: [section4_heading]
  - file: cio-framework-part2-assessment-and-metrics.md
    banner_id: part2
    prose: [sections5-6, section7]
  - file: cio-framework-part3-plans-toolkits-references.md
    banner_id: part3
    prose: [sections8-13, "§14:generated", limitations]
banners:
  part1: |
    # The World-Class CIO Competency Framework
    ## Part 1 of 3: Framework and Crosswalks (Sections 1 to 4)
    ... (verbatim from current _assemble.py TITLE1) ...
  # part2, part3 likewise
```

### 3.2 `spine/competencies.yaml`

```yaml
domains:
  - id: A
    name: Business Leadership and Value
    blurb: The CIO as an enterprise leader who sets technology direction, runs IT as a business, ...
competencies:
  - id: C-01
    name: Enterprise Technology Strategy and Roadmapping
    domain: A
    definition: Translate enterprise strategy into a coherent, sequenced technology vision, roadmap, and set of bets owned with the business, not for it.
    primary_kpi_refs: [M-01, M-08, M-07, M-03]
    weighting: balanced; tilts TtB for bets and digital strategy.
    provenance: Absorbs candidate #1.
    maps_to: [CAP-xx, CAP-yy, ...]     # binary capability tags (authored in Phase 1 for cio)
```

The terse `definition` here feeds the `_shared/competencies.md` contract view and capability extraction. Per seam (C) the **richer prose definition** in `prose/` is what renders into the board doc; render does not inject this field.

### 3.3 `spine/kpi-registry.yaml`

```yaml
dora_note: M-15..M-18 are DORA (DevOps, Four Keys).
metrics:
  - id: M-01
    name: IT spend as % of revenue
    definition: Total IT spend divided by enterprise revenue, the headline cost-intensity ratio.
    unit: "%"
    lead_lag: Lagging
    primary_competency: C-02
worked_example_suggestions: [M-16, M-01, M-02, M-05, M-06, M-03, M-10, M-20, M-08]
```

### 3.4 `spine/sources.yaml` (the load-bearing citation contract)

Stable **non-positional `key`** is canonical. Group order is preserved so render numbers keys → `[1]..[49]`, reproducing the committed numerals, and generates §14 from the same data.

```yaml
access_date: 2026-05-29
intro: Numbered endnotes, grouped by type. Every citation used in this report resolves ...   # §14 lead paragraph
groups:
  - name: Standards and frameworks (IT leadership and delivery)
    sources:
      - key: itil-4
        title: ITIL 4
        publisher: PeopleCert (Axelos)
        url: https://www.peoplecert.org/itil-4
        ref_note: Current generation; see the Limitations note on the emerging next generation.   # rendered into §14 verbatim
        confidence: High
        verification_note: ...        # optional fuller sources.md commentary; feeds _shared/sources.md view + Limitations
```

§14 render template: `{n}. {title}, {publisher}. {url} (accessed {access_date}). {ref_note}`, grouped under `### {group.name}`.

### 3.5 `spine/crosswalks.yaml` — schema defined, populated in Phase 2

Shape: per instrument (korn-ferry, spencer-stuart, gartner, open-standards) a list of cells `{competency: C-01, target: "...", note: "...", confidence: High|Medium|Low, basis: public-documented|inferred, source_key: ...}`. **Phase 1 keeps the crosswalk tables as prose** in `prose/section4-crosswalks.md` (the one-line alignment notes are author voice; structuring them is a Phase-2 enhancement and not needed for the oracle).

### 3.6 `capabilities/capability-library.yaml` (corpus-level, shared)

```yaml
capabilities:
  - id: CAP-strategy-translation
    name: Strategy translation and roadmapping
    definition: Convert enterprise strategy into a sequenced, owned delivery roadmap.
    anchor:
      sfia9: ["<sfia-9-skill-code>"]   # verified against SFIA 9 during extraction; never invented
      onet: null                       # set only for ops capabilities SFIA covers poorly
    drawn_on_by: [cio, cto, ...]   # convenience index; source of truth is each role's maps_to
```

### 3.7 Personal layer (separate private repo) — stub only

Documented entities, no files created in Phase 1: `profile {id, capabilities: [{cap_id, proficiency, evidence[], date}]}`, `assessment` (temporal snapshots), `dev_plan {cap_id, pathway, target_kpis[]}`, `portfolio/accomplishment {evidence -> cap_id|kpi_id}`. All reference corpus by ID; fit = profile vs role capability-demand → score + per-capability gap.

---

## 4. Render pipeline — seam (C) Balanced

`competency render cio` produces the three `output/` parts:

1. **Generated from the spine:** the three **Part banners** (from `role.yaml.banners`, replacing the hardcoded `_assemble.py` titles), the **§14 reference list** (from `sources.yaml`), and the **§4 heading normalization**.
2. **Prose, spliced in:** every narrative section from `prose/*.md` — competency definitions, proficiency tables, evidence signals, anti-patterns, drills, the §7 expansions, the "KPIs/OKRs" commentary lines (these interleave author voice with IDs → prose, not spine).
3. **Citation transform:** prose cites by source `key` (`[itil-4]`); render maps keys → numbers in group order, emitting `[7]` etc. — reproducing the committed numerals.

Render also produces the `_shared/` **contract views** (`competencies.md`, `kpi-registry.md`, `sources.md`) from the spine, so the human/sub-agent contracts cannot drift from the YAML. These have a softer check (render cleanly; contain every ID) — the hard oracle is the three board parts.

**Declared normalizations** (the only permitted output diffs): citation-style unification (key → numeric, identical numerals for cio) and the §4 heading normalization. Anything else in the diff is a defect.

---

## 5. Prompt engine (core + delta)

- `_engine/core.md` — orchestration pipeline, integrity rules (from `style.md`), the manifest/reconciliation protocol, and the shared sub-agent **dispatch preamble** (today copied ~6×).
- `_engine/templates/` — schema/contract templates (how each spine file is authored) + per-section dispatch-assignment skeletons.
- `_deltas/cio.md` — cio-specific seeds: competency list, regulatory landscape, benchmark sources, citation style, KPI count, any archetypes (cio: none).
- A role prompt = `core + delta`, assembled by the CLI; run-config numbers live once in `role.yaml`.
- **Engine proof is structural** (core + cio-delta assembles into a coherent prompt equivalent in intent to the current `prompts/cio-framework.md`), not the byte oracle — prompts are not diff-tested; outputs are.

---

## 6. Config-driven tools

One `competency` CLI, all reading `role.yaml`:

- `render <role>` — spine + prose → three parts (+ `_shared` views).
- `audit <role>` — config-driven integrity audit (see §7) subsuming the four cio scripts.
- `validate <role>` — spine loads against the schema; `maps_to` targets exist; KPI/competency IDs contiguous and in range.
- `capabilities validate` — enforces the section-H bar across the library.
- `assemble <role>` — retained as a thin alias of render for back-compat with the brief's vocabulary.

`pyproject.toml` configures **ruff** (lint + format). `.pre-commit-config.yaml` runs ruff and `audit` on changed roles. `Makefile` wraps the two real ops: `make render ROLE=cio`, `make check ROLE=cio`. The cio-tuned constants (`M-01..M-31`, `49` sources, `[n]` regex) move out of code into `role.yaml`.

---

## 7. cio migration + mechanical oracle (the Phase-1 gate)

**Migration steps:** extract `spine/*.yaml` from the existing `_shared` contracts + `section14-references.md`; move section drafts to `prose/`, strip `=== MANIFEST ===` tails, rewrite `[n]` citations to `[key]`; author cio's competency `maps_to` against the capability library; write `role.yaml`.

**Oracle (must all pass before Phase 2; STOP and checkpoint with the user):**

1. `git diff cio-framework/output/` after `competency render cio` is **empty modulo the declared normalizations** (§4). Shown to the user.
2. The **original four scripts** (`_assemble.py` semantics, `_audit.py`, `_kpicheck.py`, `_finalcheck.py`), re-pointed at the rendered result, **pass** — preserving every existing check: forbidden dashes, no bare "DORA", all 31 metrics defined in §7, KPI IDs in range, KPI swap/mislabel detection, citation resolution to §14, competency headings present, tight KPI-phrase→`M-id` binding.
3. The new config-driven `audit` covers the same checks and passes. Equivalence is demonstrated by running both against the rendered output.

If the diff is non-empty for any non-declared reason, the architecture is wrong — fix before proceeding, do not widen the "declared normalizations" list to paper over a defect.

---

## 8. Staleness (same branch, per the repo rule)

Updated before the PR opens, in the build branch:

- `CLAUDE.md` — the "two real commands", the per-role-script story (now one config-driven `tools/` package), the new `spine/`+`prose/`+`role.yaml` shape.
- cio's `_scratch/_orchestrator-notes.md` and `_dispatch-prompts.md` — reflect the engine (core + delta, config-driven tools).
- `output/_RUN-SUMMARY.md` — regenerated.
- `_shared/` contract views — regenerated from the spine.
- New `tools/README.md` documenting the CLI.

Build happens on a branch off the current `arch/data-model-and-prompt-engine-brief`.

---

## 9. Out of scope (Phase 2 — separate spec after the oracle passes)

- Migrating cto / cpo / ciso / coo into the schema (subagent-per-role); native **caio** authoring (proves the generation path).
- Populating `crosswalks.yaml` and the full ≥2-role / per-role-count capability validation across all roles.
- The role authoring/QA pipeline (config-driven audit + follow-up-research agent that re-verifies sources/regs/benchmarks live).
- Any personal-layer files, the fit computation, or app views.

---

## 10. Risks / tensions held

- **Flattening (tension H).** Seam (C) + "locked contract, free prose" keep all narrative in prose; only sources/banners are spine-generated. The spine never stores prose-grade definitions.
- **Byte-exact §14 reproduction.** The fragile part. Mitigated by extracting §14 note strings verbatim into `ref_note` and reproducing the group order; the empty-diff oracle catches any drift.
- **Capability extraction with one migrated role.** The shared library is clustered from all six competency lists (read-only); only cio's `maps_to` is authored/validated in Phase 1; the cross-role bar checks become a Phase-2 fan-out gate. No silent capping — the partial validation is logged.
- **Extraction creep.** `capabilities validate` enforces the H bar; binary `maps_to` only (no weights).
