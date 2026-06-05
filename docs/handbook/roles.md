# Roles

The six roles share one **section spine** — 14 competencies in 4 domains, the three-part
deliverable, numeric `[n]` citations, a SFIA-9 capability anchor, and the same
render/audit/validate pipeline — but they diverge in structure where the seat demands it. This
note maps those differences. For the field mechanics see [[data-model]]; for the shared method
see [[methodology]].

## What every role shares

- **14 competencies (`C-01`–`C-14`) in 4 domains.** Locked IDs, consistent across all parts.
- **The three-part deliverable** held together by cross-file integrity (see [[data-model]] §5).
- **Numeric `[n]` citations** mapped from source keys at render time.
- **SFIA-9 anchoring** via the capability layer (every competency carries `maps_to`; see
  [[capability-layer]]).
- **The same toolchain** — `render` / `audit` / `validate`, all config-driven from `role.yaml`.

## Comparison

| Role | Family | KPIs | Sources | Archetypes | Citation variant | Sections | KPI § | Refs § |
|---|---|---|---|---|---|---|---|---|
| **cio** | Tech & product | M-01–31 | 49 | — | `[n]` | 14 | 7 | 14 |
| **cto** | Tech & product | M-01–32 | 52 | 4 (`A-01`–`04`, separate view) | `[n]` + `[P]`/`[S]` markers | 14 | 7 | 14 |
| **cpo** | Tech & product | M-01–30 | 45 | — | `[n]` | 14 | 7 | 14 |
| **ciso** | Tech & product | M-01–29 | 36 | — | `[n]` | 14 | 7 | 14 |
| **coo** | Operations | M-01–31 | 53 | 7 (Bennett & Miles, embedded) | `[n]` + decoupled `sid` | 14 | 7 | 14 |
| **caio** | AI | M-01–24 | 47 | 4 (`A-01`–`04`, role-definition view) | `[n]` | 15 | 8 | 15 |

cio is the **canonical baseline**: it sets no per-role rendering knobs, so its layout is the
default every other role's `role.yaml` measures against. ciso is the closest to that baseline
(no archetypes, no prompt-DEFAULT overrides — it sits right at the cio-derived core).

## Per-role distinctiveness

### cio — Chief Information Officer (the baseline)
The proof slice the whole architecture was built against. 14/4, 31 KPIs (M-31 was appended
after the first draft), 50 sources, one `term_rule` (DORA). No archetypes; no prompt-engine
DEFAULT overrides. Retains the legacy `_scratch/*.py` scripts as a read-only migration oracle.

### cto — Chief Technology Officer
A **four-archetype model** (`A-01`–`A-04`) in `spine/archetypes.yaml`, rendered as a **separate**
`_shared/archetypes.md` (the only role with five locked contracts), with a per-competency
archetype-weighting note. Per-source **`[P]`/`[S]` markers** label §14 entries primary vs
secondary. `piece_blanks: 1` (single-blank section spacing). Prompt deltas override
`shared_contracts` (five contracts) and `output_spec` (the §3 archetype-weighting row); the
Platform/Architecture-sense disambiguation stays soft delta prose.

### cpo — Chief Product Officer
No archetype model; the largest deviation is **role disambiguation** — bare "CPO" = Chief
Product Officer, a word-boundary-anchored ban on bare "PM" (`\bPM\b`), and the DORA split — all
expressed as `term_rules`. 30-metric registry with §7 metric definitions in **table** form. A
partial Table C crosswalk (`full_coverage: false`). Prompt delta overrides `output_spec` for its
product-specific sections (NRR/LTV-CAC seeds, discovery/roadmap artifacts, the product board
toolkit).

### ciso — Chief Information Security Officer
No archetypes, **no prompt-DEFAULT overrides** (alone among the migrated roles — its sections
sit at the cio-derived baseline, which is richer than its old monolith, so overriding would
only downgrade them). 29 metrics, §7 bold metric form, 37 sources. The EU-DORA disambiguation
is the load-bearing `term_rule`.

### coo — Chief Operating Officer (the operations seat)
The **seven publicly published Bennett & Miles archetypes** (`A-01`–`A-07`), **embedded** in the
competencies view rather than a separate file. A decoupled **`sid`** field lets a source's
citation number differ from its list position (bold-label §14 entries, `group_heading_blanks:
0`). Three `term_rules` (DORA, OpEx, BPM). Prompt delta overrides `output_spec` for
operations-specific content (OEE/OTIF/cash-conversion seeds, the operating-review/S&OP board
toolkit).

### caio — Chief AI Officer (the AI seat; first natively authored)
The **most structurally divergent** role and the first authored natively in the data shape (the
other five were migrated). **15 output sections**: a locked **§2 Role Definition** comes before
competencies, pushing competency tables to §4, crosswalks to §5, the KPI/OKR library to §8, and
References to §15 (`kpi_section: 8`, `references_section: 15`). A **6th `_shared/` contract**,
`role-definition.md`, embeds the four archetypes (`view: role_definition`). Each metric carries a
**maturity tag** (`Established`/`Emerging`/`Proxy`) — AI value metrics are immature — rendered as a
Maturity column. 24 metrics, 47 sources. **No `term_rules`** (the bare-"CAIO" and AI-governance
disambiguations are too pervasive to hard-ban, so they stay soft style/delta prose, like cto's
Platform/Architecture sense). Prompt delta overrides all three DEFAULT regions (`deliverables`,
`shared_contracts`, `output_spec`). See [[adding-a-role]] for how caio's native authoring works.

## The legacy-override bridge

The per-role `references`, `crosswalks`, and section-number knobs in `role.yaml` are a
**bounded legacy-override bridge** frozen by the six committed outputs — they exist so the
migrated roles render byte-exact against their prior hand-authored documents. They all default
to cio's house style, so **role #7 inherits the cio shape and sets none of them**. The knob
semantics are in [[data-model]].

## Related

- [[data-model]] — the `role.yaml` knobs each role sets.
- [[methodology]] — the shared research method.
- [[adding-a-role]] — authoring a new role on this model.
