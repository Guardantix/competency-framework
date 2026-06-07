# Glossary

The domain vocabulary used across this handbook and the codebase. For how these fit
together, see [[architecture]].

### Archetype (`A-NN`)

A named variant of *how* a role is performed — a locked roster used to calibrate
competencies. Only some roles have one: CTO (a four-archetype model, `A-01`–`A-04`), COO
(the seven publicly documented Bennett & Miles archetypes, `A-01`–`A-07`), and CAIO
(`A-01`–`A-04`). The roster lives in `spine/archetypes.yaml`; each affected competency carries
a one-line archetype-weighting note. IDs are locked like competency and KPI IDs.

### Audit

The **static** integrity check, `competency audit <role>`. A mechanical pass/fail over the
rendered `output/` and `_shared/` views: forbidden dashes, banned bare terms, KPI/competency
ID resolution, citation resolution, the KPI-phrase→`M-id` binding, and capability-token
containment. Part of `make check`. The *live* half of QA is the research-QA agent.

### Banner

The per-part header block (the title, the "Part N of 3" line, and the cross-part reminder
about KPI/competency IDs). Defined in `role.yaml` under `banners` and emitted at the top of
each rendered output part.

### Byte-oracle

A test that pins a rendered artifact — an `output/` part, a `_shared/` view, or an assembled
prompt — **byte-for-byte** to its committed copy. It is what makes "edit the input, re-render"
safe: an input change that forgets to re-render (or a tooling change that shifts a byte) fails
the test. See also **oracle**.

### Capability (`CAP-<kebab>`)

A role-agnostic skill cluster in `capabilities/capability-library.yaml`. The library
clusters the six roles' 84 competencies into ~31 capabilities, each seeded by ≥2 roles and
anchored to a **SFIA 9** (or **O\*NET**) code. Capabilities are the shared measurement space
that lets the corpus compute "assess a person → best-fit roles" across roles. IDs are
immutable; a rejected capability is marked superseded, never renumbered.

### Citation (`[n]`)

A numbered reference into Section 14 (References). Citations are a **render-time** concern:
prose cites a source by its key, and `render` maps keys to numbers. All six roles render
numeric `[n]`. Variants: COO carries a decoupled `sid` (a source's citation number can differ
from its list position); CTO carries per-source `[P]`/`[S]` markers in §14.

### claim_class

An agent-declared tag (`external` | `internal`) on a research-QA `stat`/`claim` finding.
`external` (the default) is a web-verifiable benchmark to re-check live; `internal` is a
non-web framework value (a target, a worked-example result, an illustrative figure) that must
not be tagged or "verified". The guard keeps `qa-fix` from ever tagging a canonical internal
value. See [[research-qa]].

### Competency (`C-NN`)

One of the **14 locked competencies**, grouped in **4 domains**, that make up a role's
framework. IDs and names are fixed and consistent across all three output parts. Never
renamed, renumbered, merged, or added once locked.

### Contract view / locked contract (`_shared/*.md`)

A rendered, locked reference file that every research sub-agent reads in full before writing,
so parallel agents share one vocabulary. The set: `competencies.md`, `kpi-registry.md`,
`sources.md`, `style.md`, and — per role — `archetypes.md` or `role-definition.md`. Each is
**regenerated** from the spine plus `role.yaml`'s `contract_views` chrome, so it cannot drift
from the data.

### Core

`prompts/_engine/core.md` — the **role-agnostic** half of a master research prompt (the
orchestration pipeline, integrity rules, dispatch preamble, and output frame), with
`{{cfg.*}}` and `{{delta.*}}` placeholders. Paired with a **delta** to assemble a role prompt.

### Crosswalk

**Section 4** of each framework: tables mapping the role's competencies to external
instruments (executive-search models, analyst frameworks, SFIA, etc.). Rendered from
`spine/crosswalks.yaml` — never prose — so competency labels are looked up from the spine and
cannot drift. A cell with `basis: none` is the honest "no public basis" empty mapping.

### Crosswalk Integrity Protocol

The rules governing crosswalks to *proprietary* instruments (Korn Ferry, Spencer Stuart,
Gartner, Heidrick & Struggles): map only to publicly documented structure, reproduce no
proprietary definitions or lists, tag every mapping with a Confidence (High/Medium/Low) plus
`[Public-documented]` or `[Inferred]`, and prefer "no public basis" over an invented cell.

### Delta

`prompts/_deltas/<role>.md` — the **per-role** half of a master research prompt (persona,
competency candidates, regulatory landscape, benchmark sources, role-integrity rules) in 12
standard blocks. Some deltas add DEFAULT-region overrides where the role's structure diverges
from the core baseline. Paired with the **core** to assemble the prompt.

### Domain

One of the **4 groupings** of competencies within a role (the framework is "14 competencies in
4 domains").

### DORA disambiguation

A locked integrity rule: never write the bare term "DORA". Always "DORA (DevOps, Four Keys)"
for the delivery metrics, or "EU DORA (Digital Operational Resilience Act)" for the
regulation. Enforced by `audit` via `role.yaml` `term_rules`.

### Fact / facts library (`{{fact:id}}`)

A single cross-role external value (e.g. an EU AI Act application date) single-sourced in
`facts/facts-library.yaml` and injected into prose and Section 4 with a `{{fact:id}}` token
(value) or `{{fact:id:tag}}` (its verification hedge). The same library owns the metadata of any
**shared source** (a publication cited by ≥2 roles), stamping `title`/`url`/`publisher`/`ref_note`
into each role's `sources.yaml` via `facts sync`. `facts check` (part of `make check`) gates
drift and token resolution. See [[data-model]] §7 and [[architecture]] §4.

### Fixpoint

The prompt-engine substitution loop: `{{cfg.*}}`/`{{delta.*}}` placeholders are substituted
**repeatedly until the text stops changing** (max ~10 passes), so an injected block or
DEFAULT-region override can itself embed further tokens that then resolve. For deltas whose
blocks carry no tokens the result is identical to a single pass.

### KPI registry (`M-NN`)

The locked metric list — contiguous IDs `M-01…M-NN`, one row per metric, in
`spine/kpi-registry.yaml`. Each metric is **defined exactly once**, in Section 7 (Section 8 for
CAIO), and referenced by ID everywhere else. The count differs per role; the invariant is
"locked, contiguous IDs," not a specific number.

### maps_to / seeded_by

The two directions of the capability mapping. `maps_to` is the per-competency list of
`CAP-…` IDs it draws on, authored in the role's spine. `seeded_by` is the library's inverse:
which roles seed a capability. `maps_to` is never rendered into `output/`.

### Marker

A per-source §14 label. CTO labels each reference `[P]` (primary) or `[S]` (secondary); other
roles omit it.

### O\*NET

The US Department of Labor's public-domain occupational taxonomy, used to anchor
operations/leadership capabilities where SFIA has gaps. The pinned export lives under
`capabilities/_sources/onet/`.

### Oracle

A **mechanical** pass/fail check that proves a transformation is correct rather than relying on
judgement. The render oracle: the rendered `output/` diff-matches the committed `output/`. The
migration oracle: cio's retained legacy `_scratch/*.py` scripts still pass against the rendered
result. See also **byte-oracle**.

### Output part / Part 1·2·3 model

The three rendered files that together form one report: **Part 1** (Framework and Crosswalks,
§1–4), **Part 2** (Assessment and Metrics, §5–7), **Part 3** (Plans, Toolkits and References,
§8–14 + a Limitations note). They are tied together by cross-file referential integrity — KPI
IDs resolve to §7, competency IDs are consistent across parts, citations resolve to §14.

### Prompt engine

The system that assembles a role's master research prompt as `core + delta` via
`competency prompt <role>`. All six `prompts/<role>-framework.md` files are generated
artifacts; you edit the core and delta, not the assembled file.

### Prose

`prose/*.md` — the manifest-free, citation-keyed long-form section drafts. A **canonical
input** alongside the spine; prose may cite only by `sources.yaml` key.

### Render

`competency render <role>` (`make render ROLE=<role>`): the regeneration path. Reads
`role.yaml` + `spine/*` + `prose/*` and writes the three `output/` parts and the `_shared/`
contract views.

### role.yaml

The per-role **run-config**: IDs and ranges (`C-`/`M-` prefixes and bounds), the source count,
forbidden dashes, `term_rules`, the part/banner layout, the `contract_views` chrome, and the
per-role rendering knobs (`references`, `crosswalks`, `archetypes`, section numbers).

### SFIA 9

The Skills Framework for the Information Age, version 9 — the primary, **license-restricted**
anchor for the capability layer. Only bare codes and a checksummed attestation are committed;
the authoritative check runs locally against a gitignored licensed export.

### sid

COO's optional, decoupled source citation id: a source's inline citation number can differ
from its position in the list (e.g. list position 30 carries `sid: 53`, so it renders `[53]`).

### Source key

The slug a source is keyed by in `spine/sources.yaml`. Prose and crosswalk chrome cite by key;
render maps each key to its numeric `[n]`.

### Spine

The structured YAML corpus under `<role>-framework/spine/`: `sources.yaml`, `kpi-registry.yaml`,
`competencies.yaml`, `crosswalks.yaml`, and (where present) `archetypes.yaml`. The **canonical
data** from which `output/` and `_shared/` are rendered.

### term_rules

A `role.yaml` list of banned-bare-term rules (`label`, a `banned` regex, allowed
disambiguated forms) enforced by `audit` — e.g. the DORA rule, or CPO's word-boundary-anchored
ban on bare "PM".

### Tier A / Tier B

The capability-layer validation tiers. **Tier A** (A1–A9) is structural: ≥2-role seeding, the
30–60 count band, anchor resolution, full coverage of all 84 competencies, and so on. **Tier B**
is the promotion gate (no unverified active anchor, two-role floor). A `stable` library enforces
Tier B on every run; a `provisional` one defers it except under `--promote`.

### Validate

`competency validate <role>`: schema validation of the spine YAML (every crosswalk cell
resolves to a competency, every mapped cell carries a confidence + basis, every citation
resolves, each table covers its competencies, the prose-citation gate, KPI maturity enum).

### Worklist

The deterministic, content-hashed QA work-list built by `qa-prep <role>` from
`spine/sources.yaml` + `prose/*.md` — the input the `/research-qa` agent verifies. Hashing
pins findings to the exact inputs they were generated against. See [[research-qa]].
