# Architecture

The whole system on one page. Five subsystems turn structured data into board-ready
documents: the **render pipeline**, the **prompt engine**, the **capability layer**, the
**shared facts layer**, and the **QA system**. This note is the living overview; for *why* each
decision was made it links back to the design briefs under `docs/architecture/` and the specs
under `docs/superpowers/specs/`.

New to the vocabulary? Read [[glossary]] alongside this. For the field-level schema see
[[data-model]].

## The one idea to hold

**A role is data plus prose, rendered — and the three output parts are one document.** The
canonical inputs are a per-role `role.yaml` (run-config), a structured `spine/` (the
corpus), and `prose/` (long-form section drafts). Everything a reader sees — the three
`output/` parts and the `_shared/` contract views — is *rendered* from those inputs. You do
not hand-edit `output/`; you edit the spine or prose and re-render.

## Pipeline diagram

```mermaid
flowchart TD
    subgraph authoring["Prompt engine (how a role is generated)"]
        core["prompts/_engine/core.md<br/>(role-agnostic methodology)"]
        delta["prompts/_deltas/{role}.md<br/>(per-role seeds)"]
        cfg1["role.yaml run-config"]
        core --> asm["competency prompt {role}"]
        delta --> asm
        cfg1 --> asm
        asm --> master["prompts/{role}-framework.md<br/>(assembled master prompt)"]
        master -. "human runs it (research)" .-> spine
        master -. "human runs it (research)" .-> prose
    end

    subgraph inputs["Canonical inputs (per role)"]
        cfg["role.yaml<br/>IDs · ranges · parts · chrome"]
        spine["spine/*.yaml<br/>sources · kpi-registry · competencies · crosswalks · archetypes"]
        prose["prose/*.md<br/>section drafts, cited by source key"]
    end

    cfg --> render["competency render {role}"]
    spine --> render
    prose --> render

    render --> parts["output/ — 3 parts<br/>Part 1 §1-4 · Part 2 §5-7 · Part 3 §8-14 + Limitations"]
    render --> shared["_shared/*.md<br/>locked contract views (regenerated)"]

    theme["assets/theme.css<br/>(swappable brand seam)"]
    parts --> pub["competency publish {role}"]
    theme --> pub
    pub --> html["published/{role}-framework.html<br/>(self-contained themed HTML)"]
    pub --> md["published/{role}-framework.md<br/>(GitHub-rendered Markdown)"]

    spine -. "maps_to" .-> caps["capabilities/<br/>role-agnostic capability library<br/>(SFIA 9 / O*NET anchored)"]

    facts["facts/facts-library.yaml<br/>shared cross-role facts + source metadata"]
    facts -- "{{fact:id}} tokens" --> render
    facts -. "facts sync (stamps shared source fields)" .-> spine

    subgraph qa["QA (two halves)"]
        audit["competency audit {role}<br/>(static integrity)"]
        qaprep["qa-prep → worklist"]
        rqa["/research-qa skill<br/>(live web re-verification)"]
        qarep["qa-report → report"]
        qaprep --> rqa --> qarep
    end

    parts --> audit
    shared --> audit
    spine --> qaprep
    prose --> qaprep
```

## 1. The render pipeline (the regeneration path)

`competency render <role>` (a.k.a. `make render ROLE=<role>`) reads `role.yaml` + `spine/*`
+ `prose/*` and writes:

- **`output/` — the three parts.** Part 1 (Framework and Crosswalks, §1–4), Part 2
  (Assessment and Metrics, §5–7), Part 3 (Plans, Toolkits and References, §8–14 + a
  Limitations note). Section 4 (the crosswalk tables) and Section 14 (the numbered
  References) are *generated* — Section 4 from `spine/crosswalks.yaml` (the `§4:crosswalks`
  part token), Section 14 from `spine/sources.yaml` (the `§14:generated` token) — so they
  cannot drift from the data.
- **`_shared/*.md` — the locked contract views.** `competencies.md`, `kpi-registry.md`,
  `sources.md`, `style.md`, and (per role) `archetypes.md` / `role-definition.md`. These are
  regenerated from the same spine plus `role.yaml`'s `contract_views` chrome, so the
  contracts can never drift from the YAML.

As it assembles each part, render also resolves two kinds of token: source keys in prose
become numeric `[n]` citations, and `{{fact:id}}` tokens (in prose *and* the generated Section
4) become values from the [shared facts layer](#4-the-shared-facts-layer) — a single source of
truth for cross-role facts (§4 below).

Stable, non-positional IDs are canonical: competencies are `C-01…`, metrics `M-01…`,
archetypes `A-01…`, and sources are keyed by slug. Numeric `[n]` citations are a *render-time*
concern — source keys in prose are mapped to numbers when the parts are rendered. This is
why the **round-trip is the core invariant**: render on a clean checkout produces no diff,
because the committed `output/` is exactly what the inputs render to.

### Why three parts are one document

The audit exists because the parts hold together by cross-file referential integrity:

- A **KPI ID** cited anywhere (e.g. `M-12`) resolves to its single definition in **Part 2
  §7**. KPIs are defined once and referenced by ID everywhere else.
- **Competency IDs** (`C-01…`) are consistent across all three parts.
- A **citation** (`[n]`) resolves to a numbered entry in **Part 3 §14**.

The integrity rules behind these invariants — never fabricate a source, cite only from the
locked list, never rename a locked ID, the DORA disambiguation, the Crosswalk Integrity
Protocol — are covered in [[methodology]].

## The publish layer (presentation)

`competency publish <role>` (a.k.a. `make publish ROLE=<role>`, or `publish all` /
`make publish-all` for all six) reads the role's already-rendered `output/*.md` parts and
`tools/competency_tools/assets/theme.css`, and writes **two artifacts per seat** —
all-or-nothing so they can never drift apart:

- **`<role>-framework/published/<role>-framework.html`** — a self-contained, themed, printable
  HTML5 document (board hand-off / print-to-PDF).
- **`<role>-framework/published/<role>-framework.md`** — a GitHub-rendered combined Markdown
  (reading/review surface for GitHub PRs and the Obsidian vault; links click on GitHub,
  renders without clickable links in Obsidian).

**Packaging only** — no framework content is generated or changed.

The render oracle (`inputs → output/`) and the publish oracle (`output/ → published/`) compose
to certify the full pipeline: `inputs → published/`.

Key properties:

- **Byte-deterministic.** No wall-clock; `markdown-it-py==4.2.0` exact-pinned. The
  `test_publish_oracle.py` test re-runs `publish_role` for all six roles and asserts
  byte-equality with the committed `published/*.html` **and** `published/*.md` via
  `git diff --exit-code`. This oracle runs inside `make check`'s pytest — no separate gate wiring.
- **Stitch boundary.** Each part's legacy banner is stripped at the first `## N)` heading
  (issue-#42 convention); the banner type is validated against a chrome allowlist and the
  exact discarded text is pinned per role/part in `tools/tests/fixtures/published_prefixes/`.
- **Theme seam.** `assets/theme.css` is the single swappable brand file, inlined at HTML publish;
  nothing in `publish.py` hardcodes presentation.

Full treatment in [[publishing]].

## 2. The prompt engine

The master research prompt that *generates* a role is itself assembled, not hand-written.
`competency prompt <role>` (`make prompt ROLE=<role>`) assembles
`prompts/<role>-framework.md` from:

- **`prompts/_engine/core.md`** — the role-agnostic methodology (orchestration pipeline,
  integrity rules, dispatch preamble, the 14-section output frame), with `{{cfg.*}}` and
  `{{delta.*}}` placeholders, and
- **`prompts/_deltas/<role>.md`** — the per-role seeds (persona, competency candidates,
  regulatory landscape, benchmark sources, role-integrity rules) in 12 standard blocks, some
  with DEFAULT-region overrides where a role's structure diverges from the core baseline.

**All six roles** are now assembled this way; the per-role `prompts/<role>-framework.md` is a
*generated* artifact — edit `core` and the delta, not the assembled file. Each assembled
prompt is pinned byte-for-byte by `tests/test_prompt_engine.py`, so a stale edit that forgets
to re-run `competency prompt <role>` fails the test suite.

> **The assembled prompt is the methodology of record, not a regeneration shortcut.** Running
> it by hand produces a *new* research draft; it does **not** reproduce the committed
> `output/`. The regeneration path is always `render`.

## 3. The capability layer

`capabilities/` is a versioned, role-agnostic library that clusters the six roles'
84 competencies into ~31 **capabilities** (`CAP-<kebab>` IDs), each seeded by ≥2 roles and
anchored to **SFIA 9** skill codes (with **O\*NET** for ops/leadership gaps). It is the
shared measurement space that lets "assess a person → match them to best-fit roles" compute
across roles. Each role's competency carries a binary `maps_to: [CAP-…]` in its spine; the
library is the inverse (`seeded_by`). With every role mapped, the library is `status:
stable`. SFIA is license-restricted (only bare codes + a checksummed attestation are
committed); O\*NET is public-domain and pinned. Full treatment in [[capability-layer]].

## 4. The shared facts layer

`facts/facts-library.yaml` is the single source of truth for the handful of external facts and
sources that **more than one role cites** — the EU AI Act, the NIST AI RMF, Korn Ferry's public
structure. It exists so a cross-role fact is verified once, not six times, and so a shared
source reads identically across every role's §14. It holds two kinds of entry, each carrying a
`verification` block (`status` live/volatile/unverified + `verified_at` + `evidence`) and a
`used_by` role list:

- **Shared sources** — a publication cited by ≥2 roles. The library owns the four "what it is"
  fields (`title`, `url`, `publisher`, `ref_note`); `competency facts sync` (`make facts` runs
  the *check*, not sync) stamps those into each role's `spine/sources.yaml`, so a role keeps only
  its own citation chrome (`marker`/`sid`/`confidence`/`claim_anchor`) and the §14 entry cannot
  drift between roles.
- **Facts** — a single shared value (e.g. an EU AI Act application date). Prose and the
  generated Section 4 inject it with a **`{{fact:id}}`** token (the value) or **`{{fact:id:tag}}`**
  (just the computed verification hedge, e.g. `[Volatile - verified June 2026, reverify before
  use]`).

Two enforcement points keep it honest. `render.apply_facts` resolves the tokens over prose and
§4 and **raises on an unknown id**; the `audit`'s fact-token residue guard fails if any
`{{fact:…}}` survives into `output/` or `_shared/`. The dedicated gate is **`competency facts
check`** (`make facts`, and part of `make check`): it re-runs the library's structural
validation, verifies no role's stamped source fields have drifted from master, confirms every
`{{fact:…}}` token resolves, and checks `used_by` is consistent in both directions (a role in
`used_by` has the source/value token, and vice-versa). The field-level schema is in
[[data-model]] (§7).

## 5. The QA system (two halves)

Quality is enforced by two complementary checks:

- **Static integrity — `audit`.** Mechanically checks the rendered output and `_shared/`
  views: forbidden dashes, banned bare terms (e.g. "DORA"), KPI/competency ID resolution,
  citation resolution, the KPI-phrase→`M-id` binding, fact-token residue, and capability-token
  containment. Part of `make check`.
- **Live re-verification — the research-QA agent.** `qa-prep <role>` builds a deterministic,
  hashed work-list from the sources and prose; the `/research-qa` skill dispatches a web
  subagent that re-verifies sources, regulations, and benchmarks live and writes findings;
  `qa-report <role>` validates and renders a report; opt-in `qa-fix` tags drifted/unverifiable
  claims and re-renders. This half is standalone (not wired into `audit` or CI). Full
  treatment in [[research-qa]].

## Where the design history lives

This note is the *living* overview. The reasoning behind the architecture is recorded in:

- [`docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md`](../architecture/2026-05-30-data-model-and-prompt-engine-brief.md)
  — the decisions brief (canonical spine, capability layer, render pipeline, prompt engine).
- `docs/superpowers/specs/` — the detailed designs (capability layer, Phase-2 foundation,
  caio native authoring, research-QA agent, crosswalk structuring, citation/heading
  unification).
- `docs/superpowers/plans/` — the corresponding implementation plans.

## Related

- [[getting-started]] — set up and run the pipeline.
- [[glossary]] — the terms used above.
