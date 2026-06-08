# Adding a role

The playbook for authoring the **next** role (role #7) natively in the data shape — the path
caio (the sixth role, and the first authored natively) proved. The other five roles were
*migrated* from prior hand-authored documents; a brand-new role is *authored* through the
prompt-driven pipeline. For the underlying method see [[methodology]]; for the field schemas
see [[data-model]].

## Two paths

- **Migration** (cio, cto, cpo, ciso, coo): structure an existing monolithic framework into
  `role.yaml` + `spine/*.yaml` + `prose/*.md`, with a mechanical byte-oracle proving the render
  reproduces the committed document. Done — no role remains in the legacy shape.
- **Native authoring** (caio, and every future role): research and write the role from scratch
  via the assembled master prompt, landing the spine + prose + delta together. This is what
  this note covers.

## The flow

```
1. assemble prompt   competency prompt <role>   (core + new delta + role.yaml)
2. run it (human)    the orchestrator researches and drafts (contract-first → fan-out)
3. land the data     spine/*.yaml + prose/*.md + role.yaml
4. wire the role     ROLES corpus + the capability gate
5. map capabilities  maps_to on each competency + fold into the library
6. render + QA        render → audit → validate → facts check → capabilities validate → research-qa
7. staleness          CLAUDE.md + handbook + _RUN-SUMMARY in the same branch
```

## 1. Artifacts a new role needs

| Artifact | Required? | Notes |
|---|---|---|
| `prompts/_deltas/<role>.md` | ✓ | the 12 standard blocks (+ optional DEFAULT overrides) |
| `<role>-framework/role.yaml` | ✓ | run-config (IDs, ranges, parts, banners) |
| `spine/sources.yaml` | ✓ | verified URLs/dates; `claim_anchor` flags for benchmarks |
| `spine/kpi-registry.yaml` | ✓ | contiguous `M-NN`; optional per-metric `maturity` |
| `spine/competencies.yaml` | ✓ | 14 competencies, domains, `maps_to` |
| `spine/crosswalks.yaml` | ✓ | structured Section 4/5 cells (all six roles structure this) |
| `spine/archetypes.yaml` | optional | only if the role has an archetype model |
| `prose/*.md` | ✓ | the long-form section drafts (cited by source key) |

A role inheriting the cio shape sets almost nothing extra in `role.yaml` — the per-role
`references` / `crosswalks` / section-number knobs are a legacy-override bridge that **defaults
to cio's house style** (see [[roles]]).

## 2. The delta structure

`prompts/_deltas/<role>.md` carries 12 standard `<!-- BLOCK: name -->…<!-- END -->` spans that
fill the core's `{{delta.*}}` slots:

`fanout` (the parallel sub-agent assignment) · `role_integrity` (soft disambiguation rules) ·
`persona` · `objective` · `context` · `operating_constraints_extra` · `source_seed` ·
`competency_candidates` · `crosswalk_targets` · `operating_model` · `sector_geo` ·
`failure_modes`.

Where the role's structure diverges from the core baseline, the delta also splices
**DEFAULT-region overrides** over the core: `deliverables`, `shared_contracts`, and/or
`output_spec`. cio and ciso need none; cpo and coo override `output_spec`; cto overrides
`shared_contracts` + `output_spec`; caio overrides all three (for its 15-section structure).
`competency prompt <role>` assembles the master prompt and **fails loudly** on any unresolved
placeholder; the result is pinned byte-for-byte by `tests/test_prompt_engine.py`.

## 3. Wire the role into the tooling

The six-seat roster is a **single tuple — `ROLES` in `tools/competency_tools/models.py`**. Add the
new role there (in canonical order) and every consumer follows automatically; there is no second
copy to keep in sync (the single-source-of-truth fix, issue #68 — never re-declare the literal
elsewhere):

- **`competency_sources.py`** imports it as the capability layer's seed-source verification corpus.
- **`facts.py`** imports it — `facts check` validates every `used_by` value against the tuple and
  scans only those roles for fact tokens, so a role missing from the roster would fail `facts check`
  (unknown role) or have its tokens silently skipped.
- **`cli._role_maps`** imports it, so `capabilities validate` / `fit validate` read the new role's
  `maps_to` against the same roster.

If the role cites a source or fact that's already shared (e.g. the EU AI Act, the NIST AI RMF),
add a source **stub** — a `- key: <key>` entry carrying only the role-owned chrome (`confidence`, plus
`sid`/`marker`/`claim_anchor` if the role uses them) — to the new role's `spine/sources.yaml`, add
the role to that entry's `used_by` in **`facts/facts-library.yaml`**, and run `competency facts
sync` to stamp the four managed fields (`title`/`url`/`publisher`/`ref_note`) into the stub.
**`facts sync` only *fills* an existing entry — a missing key is a silent no-op**
(`_write_source_fields` returns the file unchanged), so skipping the stub leaves the managed fields
unwritten and `facts check` fails with `used_by lists <role> but <role>/sources.yaml has no such
entry`. (A *new* role-local source the role introduces alone stays in its own `sources.yaml`;
promote it to the library only once a second role cites it.) `facts check` verifies the `used_by` ↔
token wiring. See [[data-model]] §7.

## 4. Map the capability layer

Every new competency carries `maps_to: [CAP-…]` into the existing capability library, and the
role is folded into each capability's `seeded_by`. **caio mapped entirely into the existing
~31 capabilities — no new `CAP-*` was needed.** Prefer mapping into existing capabilities;
mint a new `CAP-<kebab>` only when a genuinely role-spanning capability is missing (and anchor
it to an already-attested SFIA/O\*NET code). The library is `stable`, so
`capabilities validate <role>` enforces **Tier B** on every run — the new role must keep the
two-role floor and anchor coverage intact. See [[capability-layer]].

## 5. Render, QA, and close

```bash
# make from the repo root (each target cd's into tools/)
make prompt   ROLE=<role>     # assemble the master prompt
make render   ROLE=<role>     # spine + prose → output/ + _shared/
make audit    ROLE=<role>     # static integrity
make capabilities ROLE=<role>                            # Tier A + B (stable)
make facts                    # shared-facts library gate (if the role touches facts/)
make check    ROLE=<role>     # pytest + ruff + audit + facts check + fit validate (the gate)
make publish  ROLE=<role>     # produce published/<role>-framework.html
cd tools && python3 -m competency_tools.cli validate <role>   # spine schema (from tools/)
```

Commit the generated `published/<role>-framework.html` — the publish byte-oracle is
parametrised over `ROLES`, so a new role without a committed published file fails `make check`.

Then run the live half ([[research-qa]]) to re-verify the new role's external claims. Per
the staleness rule (see [[contributing]]), update `CLAUDE.md`, the relevant handbook notes,
and the role's `output/_RUN-SUMMARY.md` **in the same branch**.

## The backward-compatibility invariant

caio's foundation work generalized the tooling so a divergent role is *possible* — and every
generalization **defaults to cio's behavior when absent**, so the existing roles are
unaffected. The extension points a future role can reach for:

- the per-metric **`maturity`** tag (renders a column only when ≥1 metric sets it);
- the generalized **`§N:crosswalks` / `§N:generated`** part tokens (any section number);
- the configurable audit **`kpi_section` / `references_section`** (and the core's section
  cross-references render from those, so the methodology prose matches the role's layout);
- the **6th `_shared/role-definition.md`** view (archetype `view: role_definition`);
- the prompt-engine **DEFAULT-region overrides + fixpoint** substitution.

The hard gate after touching any shared tooling: **the six committed roles' `output/` and
`_shared/*.md` re-render to zero diff, and every assembled prompt stays byte-identical.** If a
generalization can't preserve that, it isn't backward-compatible yet.

> caio also surfaced one tooling bug it was first to hit: the US federal **OMB AI memoranda**
> (`M-25-21`, `M-24-10`) have `M-YY-NN` identifiers that collided with the audit's `M-NN`
> KPI-reference scan; the fix was a negative lookahead in the audit regex, pinned by a
> regression test. Expect a new role to surface its own edge — add the guard and a test.

## Related

- [[methodology]] — the research method the assembled prompt runs.
- [[data-model]] — the schemas the new spine must satisfy.
- [[capability-layer]] — mapping the new role into the shared space.
- The full design spec: `docs/superpowers/specs/2026-06-01-caio-authoring-design.md`.
