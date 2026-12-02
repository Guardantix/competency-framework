# Data model

The field-level reference for a role's canonical inputs: `role.yaml` (run-config), the
`spine/*.yaml` corpus, and the `prose/*.md` drafts. For the big picture see [[architecture]];
for terms see [[glossary]]. The authoritative dataclasses live in
`tools/competency_tools/models.py` (spine) and `config.py` (`role.yaml`); this note tracks
them.

A role directory has a fixed shape:

```
<role>-framework/
  role.yaml            run-config (this note, §1)
  spine/
    sources.yaml       the master citation list      (§2.1)
    kpi-registry.yaml  the locked metric registry    (§2.2)
    competencies.yaml  domains + the 14 competencies (§2.3)
    crosswalks.yaml    Section 4 tables, structured  (§2.4)
    archetypes.yaml    archetype roster (some roles) (§2.5)
  prose/*.md           long-form section drafts, cited by source key (§3)
  _shared/*.md         rendered contract views (do not hand-edit)
  output/*.md          the three rendered parts (do not hand-edit)
```

## 1. `role.yaml` — run-config

Loaded by `config.load_role` into `RoleConfig`. Required fields configure identity and
layout; optional fields are per-role rendering knobs that default to cio's house style, so a
**new role sets almost nothing**.

**Prefer omitting an optional field to blanking it.** Only *some* loaders deliberately coalesce
an **explicit YAML null** to the typed default — `crosswalks`, the section-number knobs
(`kpi_section` / `references_section` / `failure_modes_section`), a source's `ref_note`, and
`qa.run_window_hours` map a present-null to their default. The rest use a plain
`raw.get(key, default)`, which fills the default only for a *missing* key — a blank value parses
to `None` and can fault downstream (`term_rules`, `references`, `contract_views`, and a `Part`'s
`normalize` / `piece_blanks` / `post_banner_blanks`). Omitting the key is always safe.

### Required

| Field | Type | Purpose |
|---|---|---|
| `id` | str | role slug (`cio`, `caio`, …) |
| `title` | str | full framework title |
| `version` | str | e.g. `v1.0` |
| `date` | str | ISO date, rendered into banners |
| `anchor` | str | the capability anchor (`sfia-9`) |
| `kpi_range` | `{prefix, first, last}` | the contiguous KPI ID band (e.g. `{M, 1, 31}`); flattens to `kpi_prefix`/`kpi_first`/`kpi_last` on `RoleConfig` |
| `competency_range` | `{prefix, first, last}` | the competency ID band (e.g. `{C, 1, 14}`); flattens to `comp_prefix`/`comp_first`/`comp_last` |
| `source_count` | int | number of sources (audit cross-checks the §14 range) |
| `forbidden_dashes` | list[str] | exotic dash codepoints the audit bans — every role bans horizontal bar `U+2015`, figure dash `U+2012`, minus sign `U+2212`; the plain hyphen, em-dash, and en-dash are allowed |
| `parts` | list[Part] | the three output parts (see below) |
| `banners` | `{banner_id: text}` | the header block emitted atop each part |

Each **`Part`** is `{file, banner_id, prose: [...], normalize: [...]}` plus optional
`piece_blanks` (blank lines between rendered pieces; default 2, cto uses 1),
`post_banner_blanks` (default 1, coo uses 2), and `label` — the board-facing part name for the
[published HTML](publishing.md) header and TOC. Empty (the default) means `publish` derives the
label from the filename slug; set it to the banner's grammatical phrasing where the slug drops
commas/"and" (every Part 3 carries `label: "Plans, Toolkits and References"`; caio Part 1 carries
`"Role, Framework and Crosswalks"`). `render` ignores `label` — it is publish-only. The `prose`
list names the prose IDs joined
into the part, in order; a `§N:crosswalks` or `§N:generated` token splices the generated
Section N (crosswalks / References) at that position. The `normalize` list names any prose IDs
whose leading `## Section 4 …` heading `render` rewrites to the canonical
`## Section 4. Crosswalk Tables` form — a **dormant** affordance for a role that authored §4 as
prose rather than via the `§N:crosswalks` token. All six roles generate §4 from
`crosswalks.yaml` and leave `normalize: []`. Example (cio Part 1):

```yaml
parts:
  - file: cio-framework-part1-framework-and-crosswalks.md
    banner_id: part1
    prose: [sections1-2, section3-domainsAB, section3-domainsCD, "§4:crosswalks"]
    normalize: []
```

### Optional (per-role knobs; omit to inherit cio defaults)

| Field | Type | Default | Used by |
|---|---|---|---|
| `term_rules` | list[`{label, banned, allow_when}`] | none | banned-bare-term audit (DORA; cpo's `\bPM\b`) |
| `contract_views` | `{view: {key: text}}` | none | non-spine chrome for the `_shared/*.md` views |
| `references` | dict | numbered, grouped (cio) | §14 rendering (`entry_template`, `grouped`, `section_heading`, `group_heading`, `group_heading_blanks`, `entry_id_regex`) |
| `archetypes` | `{view: separate\|embedded\|role_definition}` | none | how the archetype roster renders into `_shared/` |
| `crosswalks` | dict | cio defaults | Section 4 chrome (`section_heading`, headers, `competency_cell`, `confidence_display`, `separator_style`, …) |
| `kpi_section` | int | 7 | section the audit slices for KPI definitions (caio: 8) |
| `references_section` | int | 14 | References section (caio: 15) |
| `failure_modes_section` | int | 12 | failure-modes cross-ref in the prompt core (caio: 13) |
| `qa` | `{volatility_patterns, run_window_hours}` | none / 48 | live research-QA tiering (`qa-prep`/`qa-report`); see [[research-qa]] |

The `references`, `crosswalks`, and the section-number knobs are a **bounded legacy-override
bridge** frozen by the six committed outputs — they exist so the migrated roles render
byte-exact; role #7 inherits the cio shape and sets none of them. The knobs table above is the
human summary; the authoritative semantics live in the code (`config.py` and the renderers
under `tools/competency_tools/`). See [[roles]] for which role sets what.

The optional **`qa`** block is the one knob that does **not** feed `render` — it tunes the live
research-QA pass (read by `qa.py`, not `config.load_role`). `qa.volatility_patterns` is a list of
`{class, match}` regex rules that *extends* the six built-in volatility classes and is tried
**first**, deciding which sources earn a deep re-verification tier; `qa.run_window_hours` (default
48) is the date-consistency window `qa-report` enforces. Both are optional — ciso sets
`volatility_patterns` (PCI DSS / NIST / ISO/IEC version drift); every other role inherits the
defaults. See [[research-qa]].

## 2. The spine

### 2.1 `sources.yaml`

`{access_date, intro, groups: [{name, sources: [Source]}]}`. Each **`Source`**:

| Field | Req | Purpose |
|---|---|---|
| `key` | ✓ | the slug prose/crosswalks cite by (`itil-4`, `sfia-9`) |
| `title`, `publisher`, `url` | ✓ | rendered into the §14 entry |
| `ref_note` | | trailing note on the §14 entry |
| `confidence` | | authoring metadata |
| `verification_note` | | authoring metadata |
| `sid` | | explicit citation number, decoupled from list position (coo) |
| `marker` | | per-entry §14 label (cto's `[P]`/`[S]`) |
| `accessed` | | per-entry access date (`YYYY-MM-DD`) rendered as `{date}` in place of the role-wide `access_date`; use only when one source was verified after the rest (e.g. a regulation published later) |
| `claim_anchor` | | QA gate: does an adjacent figure count as an external claim? `true`/`false`/absent (see [[research-qa]]) |

```yaml
groups:
  - name: Standards and frameworks (IT leadership and delivery)
    sources:
      - key: itil-4
        title: ITIL 4
        publisher: PeopleCert (Axelos)
        url: https://www.peoplecert.org/itil-4
        ref_note: Current generation; see the Limitations note on the next generation.
        confidence: High
```

> **Shared sources are owned by the facts library.** When a source is cited by ≥2 roles, its
> `title` / `url` / `publisher` / `ref_note` are single-sourced in `facts/facts-library.yaml`
> and stamped into each role's `sources.yaml` by `facts sync` — **do not hand-edit those four
> fields here for a shared source** (the next `facts check` flags the drift). The role still
> owns `key`, `confidence`, `verification_note`, `sid`, `marker`, `accessed`, and `claim_anchor`. See §7.

### 2.2 `kpi-registry.yaml`

`{dora_note, metrics: [Metric], worked_example_suggestions?}`. Each **`Metric`**:

| Field | Req | Purpose |
|---|---|---|
| `id` | ✓ | the locked `M-NN` (contiguous, no gaps) |
| `name`, `definition`, `unit`, `lead_lag` | ✓ | the registry row |
| `primary_competency` | ✓ | the owning competency ID |
| `binding_phrase` | | regex for the audit's tight KPI-phrase→`M-id` binding |
| `maturity` | | `Established`/`Emerging`/`Proxy` (caio); rendered only when present |

```yaml
- id: M-01
  name: IT spend as % of revenue
  definition: Total IT spend divided by enterprise revenue, the headline cost-intensity ratio
  unit: "%"
  lead_lag: Lagging
  primary_competency: C-02
  binding_phrase: 'IT spend as (?:a )?(?:%|percent)'
```

### 2.3 `competencies.yaml`

`{domains: [{id, name, blurb}], competencies: [Competency]}`. Each **`Competency`**:

| Field | Req | Purpose |
|---|---|---|
| `id` | ✓ | the locked `C-NN` |
| `name`, `domain`, `definition` | ✓ | the competency identity |
| `primary_kpi_refs` | ✓ | list of `M-NN` it references (by ID only) |
| `weighting` | | RtB/TtB or archetype-weighting note |
| `provenance` | | authoring note (which candidate it absorbed) |
| `maps_to` | | the capability IDs it draws on (`[CAP-…]`); never rendered into `output/` |

```yaml
- id: C-01
  name: Enterprise Technology Strategy and Roadmapping
  domain: A
  definition: Translate enterprise strategy into a coherent, sequenced technology vision…
  primary_kpi_refs: [M-01, M-08, M-07, M-03]
  weighting: "balanced; tilts TtB for bets and digital strategy."
  maps_to: [CAP-strategy-roadmapping, CAP-roadmap-prioritization]
```

### 2.4 `crosswalks.yaml`

`{intro, integrity_protocol, closing, tables: [CrosswalkTable]}`. The `intro` /
`integrity_protocol` / `closing` and per-table `preamble` / `load_bearing` / `postamble` are
**author-voice chrome** held next to the rows; competency *names* are **not** stored here —
render looks them up from `competencies.yaml`, so crosswalk labels cannot drift.

Each **`CrosswalkTable`**: `{id, title, target_header, preamble, load_bearing, cells}` plus
optional `note_column` (default `true`), `note_header` (default `Note`; coo overrides),
`full_coverage` (default `true`; `false` lets a table map a subset — cpo Table C), and
`postamble`.

Each **`CrosswalkCell`**:

| Field | Default | Purpose |
|---|---|---|
| `competency` | — | the `C-NN` this row maps (required) |
| `target` | "" | the mapped construct; empty when unmapped |
| `note` | "" | one-line note (note-column tables) |
| `confidence` | "" | `High`/`Medium`/`Low`; empty when unmapped |
| `basis` | `none` | `public-documented` / `inferred` / `none` ("no public basis") |
| `basis_note` | "" | trailing rationale for inferred cells |
| `source_key` | "" | a source ref folded into the generated tag |
| `tag` | "" | a literal author-written tag that overrides the generated builder (coo/cpo) |

A `basis: none` cell is the honest empty mapping — it renders the `n/a` / "no public basis"
trio and must carry no target/confidence/source_key/tag (`validate` enforces this). Conversely,
a **mapped** cell that overrides the generated label with a literal `tag:` must **lead** with the
bracket label matching its `basis` — `[Public-documented]` for `basis: public-documented`,
`[Inferred]` for `inferred` (`validate` checks the *leading* clause, so a tag may legitimately
carry both labels as long as the dominant one agrees with `basis`). The
Crosswalk Integrity Protocol behind these tags lives in [[methodology]].

```yaml
- competency: C-01
  target: "Thought"
  note: "Strategy and roadmap setting sit in the Thought factor."
  confidence: High
  basis: inferred
  basis_note: "vendor names factors only"
```

### 2.5 `archetypes.yaml` (roles with archetypes only)

`{model_name, intro, archetypes: [{id, name, definition?, source_key?}]}`. The roster is
locked like competency/KPI IDs. How it renders into `_shared/` is set by `role.yaml`'s
`archetypes.view`: `separate` → a standalone `_shared/archetypes.md` (cto); `embedded` → folded
into the competencies view (coo); `role_definition` → folded into `_shared/role-definition.md`
(caio). Roles without archetypes (cio, cpo, ciso) omit the file and the knob.

## 3. Prose

`prose/*.md` are manifest-free, long-form section drafts. The **one hard rule**: prose may
cite **only by `sources.yaml` key** — `[itil-4]`, not a positional `[7]`/`[S-07]`. `validate`
enforces this gate and `render` raises on a positional token. Render maps each key to its
numeric `[n]` when assembling the parts (the `sid` field decouples that number from list
position where a role needs it). Section 4 is **not** prose — it renders from
`crosswalks.yaml`.

Prose (and the generated Section 4) may also carry **`{{fact:id}}`** tokens, which render
resolves from the shared facts library to a single-sourced cross-role value — see §7.

## 4. Citation conventions

All six roles render inline citations as **numeric `[n]`**. Two per-source variants exist:

- **COO `sid`** — a source's citation number is decoupled from its list position. A source at
  list position 30 with `sid: 53` renders `[53]` inline and `**53.**` in §14, while the §14
  list numeral stays positional.
- **CTO `marker`** — each §14 entry carries a `[P]` (primary) or `[S]` (secondary) label.

Render builds the key→number map (`Sources.number_map`) once and applies it everywhere, so a
citation and its §14 entry always agree.

## 5. The Part 1/2/3 invariants

The three rendered parts are **one document** held together by cross-file referential
integrity. These are the invariants the `audit` enforces:

```mermaid
flowchart LR
    subgraph p1["Part 1 — §1-4"]
        c["Competency IDs C-01…"]
        cw["§4 crosswalk cells"]
    end
    subgraph p2["Part 2 — §5-7"]
        kpi["§7 KPI registry<br/>(single definition of each M-NN)"]
        rub["§5-6 rubric & questions"]
    end
    subgraph p3["Part 3 — §8-14"]
        plans["§8-13 plans & toolkits"]
        refs["§14 References<br/>(numbered sources)"]
    end

    cw -- "M-NN refs" --> kpi
    rub -- "M-NN refs" --> kpi
    plans -- "M-NN refs" --> kpi
    c -. "consistent across all parts" .-> rub
    p1 -- "[n] citations" --> refs
    p2 -- "[n] citations" --> refs
    p3 -- "[n] citations" --> refs
```

- A **KPI ID** (`M-12`) cited anywhere resolves to its **single** definition in **Part 2 §7**
  (§8 for caio). KPIs expand only there.
- **Competency IDs** (`C-01…`) are identical across all three parts.
- A **citation** (`[n]`) resolves to a numbered entry in **Part 3 §14** (§15 for caio).

Because §4 and §14 are generated from the spine, and prose cites only by key, these
invariants hold by construction; the audit is the backstop that proves it on every render.

## 6. Personal layer (private, separate repo)

The self-assessment profile is **not** stored here. It lives in a separate private git repo
(default sibling `../competency-profile`) and is never committed to this framework repo; the
`fit` write guard enforces this structurally.

The **`profile`** entity (`<id>.yaml`):

| Field | Purpose |
|---|---|
| `id` | safe slug `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` (no leading or trailing hyphen) — becomes the filename |
| `name` | display name |
| `assessments` | list of `{capability, level, evidence, date}` |

Each assessment references a capability by its `CAP-` id from `capability-library.yaml`, rated
on the same 1–7 scale as `capabilities/capability-ladder.yaml`. The `evidence` field is
mandatory (the evidence-backed rule — see the spec). The required levels per seat are defined
in `capabilities/role-demand.yaml` (public, committed here). The rendered fit report
(`<id>-fit.md`) also lives only in the profile repo.

For the computation and the fit CLI, see [[tooling]] (`fit` section) and
[[capability-layer]] (Assess → match section).

## 7. Shared facts library (repo-level)

`facts/facts-library.yaml` is **repo-level, not per-role** — the single source of truth for the
external facts and sources that more than one role cites. Loaded by `facts.load_facts_library`
into a `FactsLibrary` (`sources`, `facts`). For *why* it exists and the two enforcement points
(render resolution + the `facts check` gate), see [[architecture]] (§4); the commands are in
[[tooling]] (Shared facts).

Top-level: `{version, sources: [SharedSource], facts: [Fact]}`.

A **`SharedSource`** is a publication cited by ≥2 roles whose metadata is single-sourced here:

| Field | Req | Purpose |
|---|---|---|
| `key` | ✓ | the source slug, matching the `key` in each role's `sources.yaml` |
| `title`, `url` | ✓ | managed fields stamped into every `used_by` role by `facts sync` |
| `publisher`, `ref_note` | | the other two managed fields (stamped, blank-clears a stale role value) |
| `used_by` | ✓ | the roles this source is stamped into (must be ≥2, all valid role slugs) |
| `verification` | | `{status, verified_at, evidence, fetched_at}` — the verify-once record |

The four **managed fields** (`title`, `url`, `publisher`, `ref_note`) are owned here; a role's
`sources.yaml` keeps only its own chrome (`confidence`, `verification_note`, `sid`, `marker`,
`claim_anchor`). `facts sync` writes the managed fields into each `used_by` role; `facts check`
fails if any have drifted.

A **`Fact`** is a single shared value injected into prose/§4 by token:

| Field | Req | Purpose |
|---|---|---|
| `id` | ✓ | the token id — a **lowercase slug** (`[a-z][a-z0-9-]*`; no underscores or caps, matching render's `_FACT_TOKEN`). `{{fact:id}}` renders the value, `{{fact:id:tag}}` the verification hedge. `validate_library` does **not** shape-check the id, so a non-slug id silently fails to render (no token ever matches it) |
| `label` | ✓ | human description (not rendered) |
| `value` | ✓ | the injected text. No pipe or newline char (it lands in §4 tables); no em-dash or exotic dashes — **stricter than the §1 `forbidden_dashes` rule** because a value can also inject into Part 2, whose legacy oracle bans the em-dash (`facts.py` `_VALUE_DASHES`; shared-source `title`/`ref_note` render only into §14, so they keep the em-dash) |
| `source` | ✓ | the `SharedSource` key this fact derives from |
| `used_by` | ✓ | the roles whose prose/§4 carry the value token (≥2; ⊆ the source's `used_by`) |
| `verification` | | `status` drives the rendered tag: `live` → none, `volatile` → dated hedge (needs `verified_at`), `unverified` → `[UNVERIFIED - confirm before use]` |

```yaml
facts:
  - id: eu-ai-act-annex3-date
    label: "EU AI Act high-risk (Annex III) application date (Digital Omnibus deferral)"
    value: "2 December 2027"
    source: eu-ai-act-digital-omnibus
    used_by: [cio, cto, cpo, ciso, coo, caio]
    verification:
      status: volatile
      verified_at: 2026-06-04
      evidence: "Digital Omnibus political agreement defers Annex III to 2 December 2027; pending OJ publication."
```

## Related

- [[tooling]] — the commands that read and check these files.
- [[architecture]] — how the inputs flow to output.
- [[roles]] — the per-role differences over this shared model.
