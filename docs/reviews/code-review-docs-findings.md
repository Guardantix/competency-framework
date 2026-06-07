# Code review — Documentation gaps

Generated 2026-06-06 by fanning out read-only review agents over the live Python in
`tools/competency_tools/`. Each agent applied `~/.claude/LCARS/prompts/code-review-docs.md`
to one subsystem — reading `CLAUDE.md` and the handbook first to establish the documented
state, then diffing the code against it. Findings focus on knowledge the code can't express
(rationale, constraints, operational procedure) and on **stale docs that actively mislead**.

**Excluded from review:** the frozen `*/_scratch/*.py` oracles and
`capabilities/_scratch/build_library.py`.

> Nothing in this file has been applied. It is a findings report, not a changeset. Per the
> repo's staleness rule, any doc edit a code change makes necessary belongs in that change's
> branch — these are the doc updates to fold in.

## Severity tally

| Subsystem | Important | Suggestion | Nit |
|---|---:|---:|---:|
| Render pipeline + anchors | 1 | 1 | 2 |
| Data model + config | 1 | 3 | 1 |
| Audit + QA | 1 | 2 | 2 |
| Facts + sources | 1 | 1 | 1 |
| Capabilities + fit | 1 | 3 | 2 |
| CLI | 0 | 2 | 2 |
| **Total** | **5** | **12** | **10** |

## The five load-bearing (important) findings

These are the stale/missing docs most likely to cause a wrong action — fix these first:

1. **`prompt_engine.py:6-9` docstring flatly contradicts the byte-oracle tests** — claims
   "prompts are not diff-tested," but `test_prompt_engine.py` pins every assembled prompt
   byte-for-byte, and all four canonical docs say so. A contributor would skip re-running
   `prompt <role>` after a core/delta edit — the exact mistake the oracle catches.
2. **`data-model.md:277` profile-`id` regex is stale** — doc says `^[a-z0-9][a-z0-9-]*$`
   (permits trailing hyphen); `fit.py:14` `_SLUG` forbids it. The doc blesses an `id` the CLI
   then rejects.
3. **`migrate.py` is a production-dead migration oracle with no docstring or doc home** —
   sits in the live package, looks live, but nothing on the render path imports it; CLAUDE.md's
   frozen-oracle list omits it.
4. **`competency_sources.py:69-77` comment describes dead code as live** — claims some roles
   still hand-author `_shared/competencies.md`; all six now have `spine/competencies.yaml`, so
   the `.md` fallback + both table parsers are unreachable and untested.
5. **`tooling.md` `audit` enumeration omits the fact-token residue guard** — `audit.py` fails
   on `{{fact:…}}` residue in `output/` *and* `_shared/`, but the "complete command reference"
   doesn't list it.

---

## Render pipeline + anchors — render.py, shared_views.py, prompt_engine.py, build_anchors.py, verify_anchors.py

**[important] STALE / INLINE-COMMENT — `prompt_engine.py:6-9` docstring claims prompts are not byte-tested.**
The docstring says *"…not a byte oracle — prompts are not diff-tested; outputs are."* False:
`tests/test_prompt_engine.py:103-106` (cio) and `:150-154` (parametrized cto/cpo/coo/ciso) pin
those five assembled prompts byte-for-byte; the test's own comment (`:128-132`) confirms it.
(CAIO is the exception — `:109-122` checks its cross-references, not byte identity.) The wording is
lifted from the now-stale design spec, and `CLAUDE.md:74`, `architecture.md:124-125`,
`tooling.md:53-54`, `adding-a-role.md:62` all say the assembled prompt IS pinned. A contributor
would wrongly conclude they needn't re-run `prompt <role>` after editing core/delta.
*Update (prompt_engine.py:6-9):* replace the final sentence with — *"Equivalence to the prior
monolithic prompt was proven structurally, but the five non-CAIO assembled prompts (cio, cto,
cpo, coo, ciso) are additionally pinned byte-for-byte to their committed copies by
`tests/test_prompt_engine.py` — so a stale core/delta edit that forgets to re-run
`competency prompt <role>` fails the suite. (CAIO's assembled prompt is checked for
cross-reference correctness, not yet byte-pinned.)"*

**[suggestion] README/BUILD — `$SFIA_EXPORT`, TTL auto-discovery, and the `$USER` default are undocumented.**
`verify_anchors.py:27-41` (`_default_export`) resolves the export `--sfia-export` > `$SFIA_EXPORT`
> the single `*.ttl` in gitignored `capabilities/_sfia-licensed/` (warns if several); `:100`
`--verified-by` defaults to `$USER`. `tooling.md:134` and `capability-layer.md:113-115` show only
the flags. *Update (tooling.md `verify-anchors` bullet):* append the resolution order and the
`$USER` default.

**[nit] BUILD — `verify-anchors --refresh` is fail-closed; not stated.**
`verify_anchors.py:108-114`: under `--refresh` the library-anchor check still runs and the refresh
is *skipped* if any failure remains, so it can't bless a bad library. *Update
(capability-layer.md:113-115 / tooling.md):* note the fail-closed behavior.

**[nit] ARCHITECTURE — `build-anchors` is a no-op when no O*NET anchors are used.**
`build_anchors.py:46-58`: `generate()` writes nothing when the manifest has no `onet` source.
*Update (capability-layer.md:111-112 / tooling.md:131-132):* add "(a no-op that writes nothing if
the manifest declares no O*NET source)."

---

## Data model + config — models.py, config.py, migrate.py

**Headline:** `data-model.md` documents **every** field in `models.py` and `config.py`
accurately — no missing field rows, no stale rows. The gaps are about modules/behaviors the docs
omit, not field drift.

**[important] STALE / CLAUDE.md — `migrate.py` is an undocumented, production-dead module with no status marker.**
`migrate.py:1-24` is imported only by `tests/test_migrate.py`; no production module imports
`strip_manifest`/`read_prose_str`/`rewrite_numeric_citations`. It's a one-time migration oracle
(strips `=== MANIFEST ===` blocks that prose no longer carries; rewrites `[n]`→key, the inverse of
render) but sits in the live package with no docstring. *Updates:* (a) CLAUDE.md frozen-oracle
bullet — add `migrate.py` (the prose-import oracle, not on the render path, pinned by
`tests/test_migrate.py`); (b) add a module docstring to `migrate.py:1` saying so.

**[suggestion] ARCHITECTURE / data-model — `Part.normalize` is shown but never explained, and is dormant.**
`config.py:14,86` → consumed at `render.py:301-302` (passes each listed prose ID through
`normalize_section4`, restamping a canonical §4 header). All six roles set `normalize: []`.
`data-model.md:47-59` lists it in the shape/example but gives no semantics. *Update (§1):* explain
it exists for a role that authored §4 as prose rather than via the `§N:crosswalks` token; all six
current roles generate §4 and leave it `[]`.

**[suggestion] INLINE-COMMENT — `load_archetypes` is the only loader missing the YAML-null-drop filter.**
`models.py:259-265` uses `Archetype(**a)` with no null filter, unlike its four siblings; an explicit
`definition: null`/`source_key: null` would set the attr to `None` and could render literal "None".
*Update:* add the filter (preferred) or an inline comment at `models.py:259` explaining why the
asymmetry is safe. (This mirrors the refactor finding — fixing the code is the better resolution.)

**[suggestion] data-model — the null-drop → typed-default authoring affordance lives only in code comments.**
`models.py:91-94,167-169,230-231` + `config.py:92-94,118-120`: an explicit YAML null falls back to
the typed default rather than becoming `None`. *Update (§2 or §1):* one line — writing an explicit
null for any optional field is treated as omitted.

**[nit] data-model — `kpi_range`/`competency_range` are flattened/renamed in the dataclass.**
`config.py:31-36` exposes `kpi_prefix/first/last` + `comp_*`; `data-model.md:40-41` documents the
nested YAML keys with no note of the flattening. *Update (§1):* add a parenthetical mapping the YAML
keys to the flattened `RoleConfig` fields.

---

## Audit + QA — audit.py, qa.py

**General note:** both modules are exemplary on inline rationale — every non-obvious guard,
regex-breadth choice, and fail-closed decision already carries a why-comment. No INLINE-COMMENT
gaps. All findings are handbook doc-sync gaps.

**[important] STALE — `tooling.md` `audit` check list omits the fact-token residue guard.**
`audit.py:30,212-214,227-231` fails on `{{fact:…}}` residue in `output/` parts *and* `_shared/*.md`.
`tooling.md` (Static checks → `audit <role>`, lines 58-64) ends at "…capability-token (`CAP-`)
containment" and skips it, though `architecture.md:176` lists "fact-token residue" and CLAUDE.md
says the audit fails on a leaked token. *Update:* change the trailing clause to "…competency
headings, capability-token (`CAP-`) containment, and fact-token (`{{fact:…}}`) residue containment
(both checked in `output/` **and** `_shared/`)."

**[suggestion] STALE — `research-qa.md` `--scope` descriptions don't match the tiering/prose-scan code.**
`qa.py:488-497` (`build_worklist`): source tier is `"deep" if (scope=="all" or vclass is not None)
else "cheap"` — volatility-matched, **no tag-based source tiering**; prose is scanned in full for
every scope except `sources`. `research-qa.md:53-56` wrongly says sources get deep tier when
"volatility- or tag-matched" and that `volatile` runs "tagged prose" only. *Update:* restate the
four scopes accurately (`tiered`/`all`/`volatile` all run the full prose scan; only `sources` skips
prose).

**[suggestion] Missing doc — the role.yaml `qa:` block is undocumented in the schema.**
`qa.py:38,214-238` reads `qa.volatility_patterns` (extends engine defaults) and `qa.run_window_hours`
(default 48); ciso uses it live (`ciso-framework/role.yaml:16-20`). It appears only in the stale
specs. *Update (data-model.md role.yaml schema):* document the optional `qa:` block.

**[nit] `tooling.md` `qa-report` check list omits "well-formed tags."**
`qa.py:596-603` (`check_tags_wellformed`) is a registered check; `research-qa.md:126` lists it but
`tooling.md` (lines 116-117) drops it. *Update:* insert "well-formed tags" after
"completeness/exactly-once."

**[nit] Evidence-present description reads as deep-tier-only, but cheap-tier findings also need evidence.**
`qa.py:606-632` (`check_evidence`): any finding with empty `evidence` fails (unless
`claim_class: internal`); every entry needs `url`+`fetched_at`; only `deep` additionally needs
`quote`. `research-qa.md:127-128` and `tooling.md:116` frame it around the deep tier. *Update
(research-qa.md):* "every finding carries `url`+`fetched_at`; deep-tier findings additionally need a
real `quote`."

---

## Facts + sources — facts.py, competency_sources.py

**Headline:** the facts-layer docs are accurate and unusually complete (token syntax, the four
managed fields, the stricter em-dash value rule, fill-only/fail-closed `facts sync`, the
bidirectional `used_by` check). The findings are a stale comment + two small schema gaps.

**[important] STALE — `competency_sources.py:69-77` "migrated vs legacy" comment describes dead code as live.**
The comment claims some roles still hand-author `_shared/competencies.md`. **All six roles now have
`spine/competencies.yaml`** — so `_path`'s `.md` fallback, `_parse_table`, and the
`elif role == "ciso": _parse_ciso_bullets` branch are unreachable in production and exercised by no
test (`test_competency_sources.py` only runs real repo roles). *Update:* rewrite the inline comment
to say every role resolves to the spine YAML and the `.md`/parser paths are kept only for a
hypothetical un-migrated role (currently unreachable/untested). Track the dead code for cleanup via
an issue (no `tasks.md`/roadmap exists). Supporting nit: `test_competency_sources.py:16`
`test_known_names_parse_per_format` is now a misnomer.

**[suggestion] CLAUDE.md / data-model — §7 under-lists the role-owned source fields (omits `verification_note`).**
`facts.py:276` `_MANAGED = ("title","url","publisher","ref_note")`; `models.py:25` has
`Source.verification_note` (role-owned). `data-model.md` §7 (≈310-312) says the role keeps only
`confidence, sid, marker, claim_anchor` — but §2.1 (109-113) correctly includes `verification_note`.
The two sections disagree. *Update (§7):* change the parenthetical to
`(confidence, verification_note, sid, marker, claim_anchor)`; optionally fix the `facts.py:13-14/275`
comment for parity.

**[nit] Fact `id` slug grammar is enforced in code but undocumented, and the library entry isn't shape-validated.**
`render.py:145` `_FACT_TOKEN` requires `id` to be `[a-z][a-z0-9-]*`; `validate_library`
(`facts.py:157-197`) never checks the `id`'s shape, so a non-slug id (e.g. `EU_Act`) passes library
validation yet silently fails to render (residue caught only later by `audit`/`facts check`).
*Update (data-model.md §7 `Fact` `id` row):* note the lowercase-slug grammar (no underscores/caps)
and the `{{fact:id}}` / `{{fact:id:tag}}` forms.

---

## Capabilities + fit — capabilities.py, fit.py

**[important] STALE — profile `id` regex in the docs contradicts the implemented slug rule.**
`fit.py:14` `_SLUG = ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` (forbids leading/trailing hyphen);
`data-model.md:277` (§6 profile table `id` row) says `^[a-z0-9][a-z0-9-]*$` (permits a trailing
hyphen). A user authoring `id: foo-` is told it's valid, then rejected by `fit init`/`fit run`.
*Update (data-model.md:277):* change the cell to the real pattern
`^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` (no leading/trailing hyphen).

**[suggestion] F3 has an undocumented sub-check: a demanded capability must resolve to an *active* library capability.**
`fit.py:229-230`: even when demand == `maps_to` union, F3 fails if that union points at a
retired/typo'd capability id. `tooling.md:152` and `capability-layer.md:55` describe F3 only as
"demand set equals live `maps_to` union." *Update:* append "…and each demanded capability resolves
to an active library capability (a `maps_to` typo or retired id mirrored into demand is rejected
here, not left silently unrankable)."

**[suggestion] The third ranking bucket ("No data", assessed == 0) is undocumented; `--include-incomplete` scope is imprecise.**
`fit.py:400-406`: three buckets — ranked, **insufficient** (assessed>0 but incomplete), **no data**
(zero demanded caps assessed). `--include-incomplete` folds in only partially-assessed seats; a
zero-assessed seat always stays in "No data." `capability-layer.md:142-145` describes only one
held-out block. *Update (capability-layer.md):* document the distinct "No data" block and the
precise `--include-incomplete` scope.

**[suggestion] F2's non-empty evidence-signal requirement isn't documented.**
`fit.py:177-179` requires each active capability's signal to be non-empty (so `fit init` never
scaffolds blank guidance). `tooling.md:152` says only "covers all active capabilities exactly once."
*Update:* "…covers every active capability exactly once *and gives each a non-empty evidence
signal*."

**[nit] Hardcoded "all 31 capabilities" where the count is data-driven.**
`fit.py:444-461` seeds `sorted(active_caps)`; `capabilities.py:184` allows
`_COUNT_MIN,_COUNT_MAX = 30,60`. `tooling.md:155` says "all 31 capabilities." *Update:* "all active
capabilities (~31)."

**[nit] `fit init`'s default profile id (`self`) is unstated.**
`cli.py:353` `pid = args.id or "self"`. *Update (tooling.md:154):* "Without `--id`, scaffolds
`self.yaml` (the default profile)."

---

## CLI — cli.py

**Headline:** `tooling.md` is a near-complete mirror of `cli.py` — **every subcommand, action,
flag, and default is documented, and all 11 Makefile targets appear with no stale/removed
entries.** No command/flag is missing, renamed, or absent from code. The findings are secondary
completeness gaps, not drift.

**[suggestion] STALE/INCOMPLETE — `validate` enforces an undocumented literal-tag rule.**
`cli.py:136-139` (`_validate_crosswalks`): a *mapped* cell's literal `tag:` must **lead with** the
bracket label matching its `basis` (`[Public-documented]` / `[Inferred]`); a leading-substring miss
raises an opaque `VALIDATE FAIL`. `data-model.md` §2.4 (after line 186) documents only the
`basis: none` arm. *Update:* append a note that a mapped cell's literal `tag` must begin with the
bracket label matching its `basis`.

**[suggestion] BUILD — exit-code semantics undocumented.**
`cli.py` deliberately splits **exit 1 = content failed the gate** (e.g. 245, 336, 500, 533) from
**exit 2 = invoked wrong / required file or migration missing** (e.g. 229, 274-281, 355-364,
392-400). `tooling.md` documents none of it. *Update (tooling.md, after "The verification path"):*
add an "Exit codes" subsection — `0` pass, `1` gate failure (fix content), `2` precondition/usage
error (fix invocation/missing file).

**[nit] BUILD — `tooling.md`'s "no make target" callout is selective.**
Line 36 calls out only `validate` as make-less, but `facts sync`, `capabilities build-anchors`,
`capabilities verify-anchors`, and `fit init` are too; `make facts` is check-only. *Update:* extend
the sentence to list all make-less commands and note `make facts` never syncs.

**[nit] INLINE/REF — bare `competency fit` default action not stated.**
`cli.py:468` `action` defaults to `run`. `tooling.md:184` documents `make fit ≡ fit run --render`
but not that bare `competency fit` is `fit run` *without* `--render`. *Update (tooling.md ~142):*
"`fit` with no action defaults to `run` (prints the ranking; add `--render` to write the report)."
