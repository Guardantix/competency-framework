# Code review — Refactoring opportunities

Generated 2026-06-06 by fanning out read-only review agents over the live Python in
`tools/competency_tools/` (plus the pytest suite). Each agent applied
`~/.claude/LCARS/prompts/code-review-refactor.md` to one subsystem. Findings are
structural only — naming/idiom/formatting clarity was deliberately left out of scope.

**Excluded from review:** the frozen `*/_scratch/*.py` oracles and
`capabilities/_scratch/build_library.py` — CLAUDE.md designates these read-only, so
refactor findings against them aren't actionable.

> Nothing in this file has been applied. It is a findings report, not a changeset.

## Severity tally

| Subsystem | Files | Important | Suggestion | Nit |
|---|---|---:|---:|---:|
| Render pipeline | render.py, shared_views.py, prompt_engine.py | 2 | 5 | 2 |
| Data model + config | models.py, config.py, migrate.py | 1 | 3 | 1 |
| Audit | audit.py | 2 | 1 | 1 |
| QA | qa.py | 3 | 4 | 2 |
| Facts + sources | facts.py, competency_sources.py | 2 | 5 | 2 |
| Capabilities + fit | capabilities.py, fit.py | 2 | 5 | 2 |
| CLI | cli.py | 1 | 3 | 1 |
| Anchors | build_anchors.py, verify_anchors.py | 1 | 3 | 1 |
| Tests | tools/tests/*.py | 3 | 2 | 1 |
| **Total** | | **17** | **31** | **13** |

---

## Cross-cutting themes

Several findings recur across subsystems and are worth fixing once, centrally, rather
than per-module:

1. **The "drop YAML nulls so the typed default applies" idiom is copy-pasted ~9×**
   (`models.py` ×5 loaders, `render.py:85,226`, `config.py`). One loader —
   `load_archetypes` (`models.py:264`) — *omits* it and is a latent bug
   (`definition: null` would override the `""` default). Fix: one shared
   `_drop_nulls(d)` / `merge_cfg(default, override)` helper, routed everywhere.
2. **`_load` (read-YAML-mapping) is reimplemented per module** in `models.py`,
   `facts.py`, and inline in `config.py` — and has *already silently diverged*
   (`facts._load` ends in `or {}`, `models._load` doesn't). `fit.py` even imports the
   private `capabilities._load`. Fix: one public `load_yaml_mapping` in a tiny shared
   module.
3. **The `ROLES` six-seat tuple has no single source of truth** — duplicated in
   `facts.py:12`, `competency_sources.py:9`, and `cli.py:35` (the literal inside
   `_role_maps()`, which feeds `capabilities validate`/`fit validate` via
   `_role_maps_union()`). A missed copy fails silently. Fix: define once in
   `models.py`, import everywhere — including `cli.py`, or the validator stays on a
   stale role set after an add/remove-role.
4. **"Monolithic validator bundling many independent checks into one function"** recurs
   in `audit.audit_role`, `qa.check_library`/`check_claim_class`,
   `capabilities._tier_a_inlib`/`_tier_a_external`, and `fit.validate_public`. Each
   lettered/numbered rule should be a small pure `(...) -> list[str]` function the
   orchestrator concatenates — making each rule independently testable.
5. **Hand-rolled failure-message formatting** (`"HEADER FAIL:\n  - " + "\n  - ".join`)
   is inlined 17× in `cli.py` with inconsistent stdout/stderr targeting. Fix: one
   `_fail(header, items, *, code, stream)` helper.

---

## Render pipeline — render.py, shared_views.py, prompt_engine.py

**[important] `render.py:282-307` — citation→facts resolution + error-wrapping duplicated, ordering spelled twice.**
`render_section4` (286-287) and the prose loop (304-305) both do `apply_citations(...)`
then `apply_facts(...)` inside near-identical `try/except ValueError -> raise
ValueError(f"{context}: {e}")`. The "citations before facts" order is encoded twice; if
only one changes, §4 and body prose silently diverge in token resolution.
*Refactor:* extract `_resolve_tokens(text, number_map, fact_map)` returning
`apply_facts(apply_citations(text, number_map), fact_map)`; each caller keeps only its
context string.

**[important] `render.py:266-323` — `render_role` mixes loading, per-part assembly, token resolution, spacing, and disk I/O with no testable seam.**
Part assembly can't be exercised without writing to disk; the `render_section4` closure
re-reads spine files and lazily does I/O. *Refactor:* split a pure
`assemble_part(part, rc, number_map, fact_map) -> str` from a thin I/O wrapper; promote
`render_section4` to a module-level `_render_section4(...)`; lift the prose-id dispatch
(`:generated` / `:crosswalks` / file) into a named mapping.

**[suggestion] `render.py:276` — facts-library path computed by filesystem index (`role_yaml.parents[1]`), duplicating repo-root knowledge that belongs on `RoleConfig`.**
A layout change or a test-built `RoleConfig` breaks this silently. *Refactor:* add
`facts_library_path()` (or `repo_root`) to `RoleConfig` alongside the other `*_path`
methods.

**[suggestion] `render.py:85,226` (+ `models.py`) — the null-dropping shallow-merge idiom is copy-pasted.** See cross-cutting theme #1. *Refactor:* central `merge_cfg(default, override)`.

**[suggestion] `render.py:198-213, 235-240` — the crosswalk column schema is defined four times** (header-with-note, header-without, row-with-note, row-without). Reorder/add a column → four coordinated edits; header/row can drift into misaligned (still-valid) GFM. *Refactor:* one ordered list of `(header, cell_fn)` pairs; derive both header and body rows from it.

**[suggestion] `shared_views.py:132-161` — `render_archetypes_view` and `render_role_definition_view` duplicate the archetype-roster + model-line + intro block.** *Refactor:* extract `_archetype_roster(arch)` and `_archetype_block(arch)`; compose both views from them.

**[suggestion] `shared_views.py:185-204` — archetype-view routing in `write_shared_views` is an intricate multi-mode conditional intertwined with disk I/O** (`embedded` / `separate` / `role_definition` + "chrome declared directly" escape hatch). *Refactor:* compute the `views: dict[str,str]` map purely (dispatch on `view`), then one trivial write loop.

**[nit] `shared_views.py:175-183 vs 194-204` — inconsistent required-vs-optional access to `contract_views` chrome** (`cv["competencies"]` raises bare `KeyError`; archetype paths use `cv.get(...,{})`). *Refactor:* validate required chrome keys up front with a contextual error.

**[nit] `prompt_engine.py:47` — fixpoint expansion uses an unexplained `range(10)` cap with no non-convergence signal.** A deeply nested/self-referential token exits with tokens still present, surfacing as a misleading generic "unresolved placeholders" error. *Refactor:* name `_MAX_EXPANSION_PASSES = 10` and raise an explicit "did not converge" error on hitting it.

---

## Data model + config — models.py, config.py, migrate.py

**[important] `models.py:94,135,171,173,232` (+ `render.py:85,226`) — null-stripping comprehension duplicated 7×, and `load_archetypes` silently omits it (latent bug).**
`Cls(**{k: v for k, v in d.items() if v is not None})` is copy-pasted across
`load_sources`/`load_kpis`/`load_competencies`(×2)/`load_crosswalks` + 2 sites in
`render.py`. `load_archetypes:264` does `Archetype(**a)` with no strip, yet `Archetype`
has optional string-defaulted fields (`definition`, `source_key`) — a `definition: null`
would override the `""` default with `None`. *Refactor:* add `_drop_nulls(d)` and route
every constructor (including `Archetype`) through it.

**[suggestion] `config.py:83-124` + `models.py:217-241` — defaults declared twice (dataclass + loader) and three different "missing-or-null" idioms in one function.**
`Part(piece_blanks=p.get("piece_blanks", 2), …)` repeats the `=2` already on the field;
section ints repeat `7/14/12`; `load_crosswalks` repeats `note_header="Note"` etc.
`load_role` mixes `p.get("normalize", [])` (handles missing, not null),
`raw.get("crosswalks") or {}`, and `ksec if ksec is not None else 7`. *Refactor:* drop
nulls and pass only present keys so the dataclass default applies once.

**[suggestion] `models.py` — inconsistent constructor style** (some loaders splat, some enumerate every field; `load_crosswalks` mixes both in one expression). No single "this is how a loader is written" template. *Refactor:* standardize on the `_drop_nulls` splat, naming fields only where the YAML key differs.

**[suggestion] `config.py:81 vs models.py:9` — YAML-load + null-handling reimplemented per module.** See cross-cutting theme #2.

**[nit] `migrate.py:8-16` — `strip_manifest` is a pure delegating alias over an otherwise-unused `read_prose_str`.** Two public functions where one would do; only referenced by `tests/test_migrate.py`. *Refactor:* collapse into one (low priority — retained migration helper).

---

## Audit — audit.py

**[important] `audit.py:144-246` — `audit_role` mixes orchestration with five inline check implementations.**
Three checks are already extracted (`term_rule_failures`, `citation_failures`,
`kpi_binding_failures`); five remain inline (forbidden dashes 151-154; KPI
definition+range/undef 166-183; competency headings 186-189; citation residue 194-205;
CAP-/fact-token containment 209-231). Inline checks can only be exercised by running the
full function against on-disk `output/` fixtures. *Refactor:* finish the established
pattern — extract each numbered block into a pure `(rc, parts, whole, …) -> list[str]`
function; the KPI block is the highest-value single extraction.

**[important] `audit.py:197-200, 209-214, 215-231` — residue scans duplicated across three loops / two collections, with active drift.**
The same three residue patterns (`_SID_RESIDUE`, `"CAP-"`, `_FACT_TOKEN_RESIDUE`) are
applied across parts S-ID, parts CAP-/fact, and `_shared/*.md`. The two parts loops
already diverge (S-ID checked separately), and parts vs `_shared` differ only in the
message suffix. Adding/fixing a pattern requires up-to-three edits — easy to apply to
parts but forget `_shared`, the exact silent-leak the audit exists to prevent.
*Refactor:* one `_residue_failures(label, txt, context) -> list[str]`, called once per
`(fn, txt)` in parts (`context="output"`) and once per `_shared/*.md`
(`context="contract view"`).

**[suggestion] `audit.py:33-53, 167, 204` — `slice_section`'s `texts: list[str]` forces every caller to deconstruct `parts`** (`[t for _, t in parts]`, `[parts[-1][1]]`). The "§14 lives in the last part" assumption is encoded at the call site. *Refactor:* accept the `parts` tuples directly (or a `texts_of(parts)` accessor).

**[nit] `audit.py:238-239` — deferred `from .models import load_kpis` has no circular-import justification** (`models.py` imports only stdlib + yaml). Reads as if a cycle exists, inviting cargo-cult copying. *Refactor:* hoist to module-level imports.

---

## QA — qa.py (933 lines)

**[important] `qa.py:1-933` — module is five concerns wearing one hat:** (1) seven dataclass models, (2) YAML (de)serialization, (3) the prose feature scanner, (4) the manifest/freshness + check registry, (5) report + auto-fix. *Refactor:* split along the natural seams into `qa/models.py`, `qa/scan.py`, `qa/checks.py`, `qa/fix.py`, keeping `qa.py` as a thin re-export façade so CLI imports don't churn. Highest-leverage change given the size.

**[important] `qa.py:881-933` — `apply_fix` mixes orchestration, edit computation, and a hand-rolled file transaction.** The safety-critical byte-for-byte restore of prose+output+`_shared/` on failure is untestable in isolation; the `None`-means-didn't-exist sentinel in `out_backup` is fragile. *Refactor:* extract a `with _atomic_files(...)` context manager (snapshot on enter, restore on exception) and a `_plan_edits(wl, fnd, rc)`; both become directly unit-testable.

**[important] `qa.py:753-810, 606-632, 723-747` — the "internal claim_class" invariant is smeared across three checks.** The rule is *defined* in `check_claim_class` but `check_evidence` (620) and `check_status_tag_binding` each carry carve-out logic + cross-referencing comments. *Refactor:* compute an `is_internal` flag once per finding (in `_RunCtx` or a per-finding view) and have the other checks branch on the named field instead of re-deriving `getattr(f, "claim_class", None) == "internal"`.

**[suggestion] `qa.py:424, 462, 201, 426, 464` — duplicated anchor-map build and prose-glob iteration.** The `{s.key: s.claim_anchor for …}` map is byte-identical at 424 and 462; the prose walk appears in `scan_prose_claims`, `claim_anchor_notices`, and `manifest_files`. *Refactor:* `_claim_anchor_map(rc)` and `_iter_prose(rc) -> Iterator[(rel, text)]`.

**[suggestion] `qa.py:425, 439-450` — feature tuples carry the whole file text and reinvent a record.** `feats: list[tuple[str,int,int,str,str]]` re-stores full file `text` in every tuple and is unpacked positionally. *Refactor:* a `@dataclass _Feature`, or group features by file so `text` is stored once.

**[suggestion] `qa.py:753-810` — `check_claim_class` is one long guard ladder** (~57 lines, kind-applicability + membership + claim/internal prohibition + four internal-value sub-assertions). *Refactor:* extract `_check_internal_value(f) -> list[str]` for the status/tag/evidence/observed quartet.

**[suggestion] `qa.py:538-541` — `_fid` duck-types over two model types lacking a common id accessor** (`getattr(f,"key",None) or getattr(f,"id",None) or ""`). A renamed field silently degrades to `""`. *Refactor:* give both dataclasses an `fid` property (or a shared `Protocol`).

**[nit] `qa.py:18-36` — top-of-file numbered changelog comments duplicate git history.** *Refactor:* move bump rationale to commits/handbook; keep a one-line pointer at `QA_PREP_VERSION`.

**[nit] `qa.py:525-531, 653-654` — check execution order is implicitly definition order** (`@_check` appends at import time; `check_input_freshness` is deliberately unregistered and run first). *Refactor:* sort `_CHECKS` by an explicit key, or document the convention.

---

## Facts + sources — facts.py, competency_sources.py

**[important] `facts.py:12 + competency_sources.py:9 + cli.py:35` — `ROLES` tuple has no single source of truth.** See cross-cutting theme #3. Three live copies: the two `ROLES` constants plus the literal in `cli.py`'s `_role_maps()` (feeds `capabilities validate`/`fit validate`). A missed copy fails silently (e.g. `check_library` never inspects the new role's drift; the CLI validator runs against a stale role set). *Refactor:* define once in `models.py`, import in all three.

**[important] `facts.py:324-378` — `check_library` runs two independent drift passes plus orchestration in one function** (structural delegation → per-role source-presence/drift → per-role fact-token classification). *Refactor:* extract `_check_shared_sources(...)` and `_check_fact_tokens(...)`; each becomes testable with a minimal fixture.

**[suggestion] `facts.py:168-171 vs 186-189` — duplicated `used_by` validation across the source and fact loops** (unknown-role + `<2 roles` checks, differing only by label). *Refactor:* `_check_used_by(label, used_by, roleset, fails)`.

**[suggestion] `facts.py:159-164` — duplicated duplicate-detection blocks, O(n²) idiom** (`skeys.count(k)` inside a set comprehension). *Refactor:* `_check_duplicates(ids, label, fails)` using `collections.Counter`.

**[suggestion] `facts.py:114-124 vs 139-154` — the verification-status enum lives in two places** (`status_tag` if/elif vs `_check_verification` tuple + volatile rule). If one is updated without the other, the gate passes a library `status_tag` then raises on at render. *Refactor:* hoist `_STATUSES` (and `_STATUS_REQUIRES_DATE`) module constants.

**[suggestion] `facts.py:22-23 vs models.py:9-10` — duplicated `_load` that has already diverged** (`facts._load` ends in `or {}`). See cross-cutting theme #2.

**[suggestion] `competency_sources.py:99` — magic literal `14` for the expected competency count.** *Refactor:* `EXPECTED_COMPETENCIES = 14` constant.

**[nit] `facts.py:258-262` — `_write_source_fields` mixes a safety guard (multi-line scalar detection) with the mutation.** *Refactor:* extract `_assert_single_line_scalar(...)` guard before the assignment.

**[nit] `competency_sources.py:45-61` — `_parse_ciso_bullets` silently drops a flush-left non-bullet line without closing the open bullet**, so a later continuation-indented line attaches to a stale bullet. Only the `len(comps) != 14` guard backstops it. *Refactor:* make the terminate-on-dedent rule explicit, mirroring `facts._entry_bounds`.

---

## Capabilities + fit — capabilities.py, fit.py

**[important] `capabilities.py:195-316` — tier-A validators bundle many independent checks into two monolith functions** (`_tier_a_inlib` = A1/A2/A4/A5/A6, 53 lines; `_tier_a_external` = A3/A7/A8/A9, 67 lines). No rule is unit-testable in isolation. *Refactor:* extract each lettered rule into a small pure function (`_a1_seed_diversity(active)`, `_a5_cio_maps(by_id, role_maps)`, …); the two functions become flat concatenations, mirroring how `_TIER_B_NAMES` already enumerates B-rules.

**[important] `fit.py:145-231` — `validate_public` bundles F1/F2/F3/F4/F6 in one ~85-line function**, with F3/F4/F6 per-role logic nested two loops deep and malformed-row surfacing repeated inline 4×. *Refactor:* split into `_f1_ladder`, `_f2_signals`, `_f4_roleset`, and a per-seat `_check_seat_demand(rd, role_maps, active_caps) -> list[str]`.

**[suggestion] `capabilities.py:218-228 & 340-350` — A5/B1 duplicate "distinct active maps_to targets ≥ 5" with a hardcoded threshold**, expressed two different ways. *Refactor:* `_MIN_CAPS_PER_ROLE = 5` constant + `_distinct_active_targets(comp_map, by_id)` helper.

**[suggestion] `capabilities.py:250 & 373-388` — long external-input parameter lists signal a missing context object** (`sources`, `attestation`, `onet`, `onet_provenance` always travel together through two layers + the CLI). *Refactor:* a frozen `ExternalEvidence` dataclass built once in the CLI.

**[suggestion] `fit.py:12` — cross-module import of the private `capabilities._load`.** See cross-cutting theme #2. *Refactor:* promote to a public `load_yaml_mapping` or a shared `_yamlio.py`.

**[suggestion] `fit.py:468-515` — `render_report` mixes orchestration with four distinct table builders.** *Refactor:* extract `_ranking_table`, `_insufficient_block`, `_no_data_block` (keep `_seat_gap_lines`); `render_report` concatenates.

**[suggestion] `fit.py:408-412` — ranking sort-key closures (`fit_key`/`raw_key`) are pure but trapped inside `compute_fit`**, so the core ranking/divergence policy can only be tested through the full path. *Refactor:* lift `_fit_key`/`_raw_key` to module level.

**[nit] `fit.py:162-163, 182-183, 197-198, 204-205, 312-313` — "row {i} is not a mapping" message hand-repeated 5×.** *Refactor:* `_flag_malformed(fails, prefix, indices)`.

**[nit] `fit.py:483, 490, 510, 514` — near-duplicate "incomplete — X of Y" completeness phrasing with inconsistent framing** (two "assessed", two "unassessed"). *Refactor:* one `_completeness_phrase(seat)` helper.

---

## CLI — cli.py (598 lines)

**[important] `cli.py:444-594` — `main()` mixes parser construction, dispatch, and heavyweight inline command logic.** `capabilities`/`facts`/`fit` are dispatched to extracted handlers, but seven other commands are handled inline in a long `if args.cmd == …` chain; the `validate` arm (504-551, ~48 lines) loads five spine files, runs four validators, and emits three conditional notice blocks. *Refactor:* extract `_validate`/`_render`/`_prompt`/`_audit`/`_qa_*(args) -> int` mirroring `_fit`/`_facts`; replace the chain with a dispatch dict. Make `validate` return `(problems, notices)` with printing at the edge.

**[suggestion] `cli.py:303-441` — `_fit` is a 138-line three-action handler with three near-duplicated guards.** The public-model gate `validate_public(...)` is repeated verbatim 3× (334/348/373); the slug check 2× (354/378); the `assert_writable` try/except 2× (358-362/433-437). *Refactor:* split `_fit_validate`/`_fit_init`/`_fit_run`; extract `_require_clean_public_model(...)`, `_check_slug(...)`, `_safe_write(...)`.

**[suggestion] `cli.py` (17 sites) — the "header + bulleted join + return code" idiom is hand-rolled everywhere**, with inconsistent stdout/stderr targets. See cross-cutting theme #5. *Refactor:* one `_fail(header, items, *, code=1, stream=sys.stderr)`.

**[suggestion] `cli.py:157` — redundant local re-import of `_POSITIONAL_CITE`** (already imported module-scope at line 9, used that way in `_validate_crosswalks`). *Refactor:* delete line 157.

**[nit] `cli.py:249, 294, 441` — unreachable terminal `return 2` in `_facts`/`_capabilities`/`_fit`** (argparse `choices` already constrains the actions). *Refactor:* add a `# unreachable: argparse choices` comment or `else: raise AssertionError`.

---

## Anchors — build_anchors.py, verify_anchors.py

**[important] `build_anchors.py:46-58 & 75-92` — the O*NET regeneration pipeline is duplicated across `generate` (build half) and `regenerate_matches` (verify half).** Both independently run the identical six-step setup; the whole point of `regenerate_matches` is the A8 "committed bytes == regenerated bytes" invariant, which a one-sided change silently defeats. *Refactor:* extract `_expected_registry(capabilities_dir) -> (src, text)` as the single definition of the expected registry; `generate` writes it, `regenerate_matches` diffs it.

**[suggestion] `build_anchors.py:54-57 vs 84-85` vs `verify_anchors.py:61-72` — inconsistent handling of a missing pinned export across three entry points** (`generate` raises a bare `FileNotFoundError`; the verify paths return structured failure strings). *Refactor:* centralize the existence check in the extracted `_expected_registry` helper.

**[suggestion] `verify_anchors.py:76 & 67-70` — the "collect SFIA codes used across active capabilities" traversal is inlined twice**, while the O*NET equivalent already has a `used_onet_ids` helper. *Refactor:* add `used_sfia_codes(library) -> set[str]`, call from both `refresh_attestation` and `verify`.

**[suggestion] `verify_anchors.py:44-71` — `verify` mixes two independent checks gated by the `ignore_stale_attestation` boolean** (a flag-argument selecting a code path). *Refactor:* split `_check_attestation(...)` and `_check_library_anchors(...)`; `verify` parses the export once and composes them.

**[nit] `build_anchors.py:85` — missing-export message hardcodes the literal `"manifest source onet:"` instead of `src.id`**, inconsistent with `verify_manifest:67`. The shared-helper refactor erases this.

---

## Tests — tools/tests/*.py

Scope: all 37 `test_*.py` modules (~5,440 lines), 18 `fixtures/*` data files, `pyproject.toml`.
**There is no `conftest.py` anywhere under `tools/`** — that absence is the throughline for the
three important findings below. Intentional oracle/golden tests (`test_oracle_diff.py`,
`test_oracle_legacy_scripts.py`, the byte-identical prompt assertions, the committed §14/§4
round-trips, the `render_role`→`git diff` oracle) were noted and deliberately left alone.

**[important] (cross-file) — the minimal `role.yaml` builder is reimplemented in ~8 files with no shared factory.**
The same role skeleton is hand-built independently in `test_qa.py` (`write_fixture_role`),
`test_audit_failures.py` (`_BASE_ROLE`+`_role`), `test_audit_kpi_binding.py`
(`_BASE_ROLE`+`_role_with_spine`), `test_render_role.py` (three inline dicts),
`test_shared_views.py` (`_write_archetype_role`/`_write_role_definition_role`),
`test_audit.py`, `test_cli.py`, and `test_config.py`. Copies have **already drifted** — some
emit a dict via `yaml.safe_dump`, others raw YAML text; `forbidden_dashes` is variously
`["—"]`, `["―"]`, `["—","–"]`, or `[]`. A schema change forces an 8-file synchronized edit, and
each test silently exercises a slightly different "minimal role." *Refactor:* add
`tools/tests/conftest.py` (or `tests/_helpers.py`) with one
`make_role(tmp_path, *, parts=…, prose=…, spine=…, **overrides) -> Path` factory; have the eight
builders call it, keeping only their genuinely distinct bits as thin wrappers.

**[important] `test_qa.py:36-1068` — monolithic 1067-line file with three copy-pasted setup blocks repeated ~20× each.**
(1) the clock freeze `monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026,6,2,…))` (~22×,
byte-identical); (2) the `write_fixture_role(...)` + `write_worklist(build_worklist(...))` preamble
(~20×); (3) the "two OK sources" findings block inlined into ~12 `_write_findings(...)` calls even
when the test only cares about `prose_claims`. *Refactor:* promote to conftest fixtures —
`frozen_now`, `prepared_role`, and an `ok_sources()` factory; consider splitting along the existing
comment seams into `test_qa_scan.py` / `test_qa_validate.py` / `test_qa_fix.py`.

**[important] (cross-file) — the capability-test fake `Sources` object and its seed rows are duplicated across 4 files.**
`test_capabilities_model.py` (`_Src`) and `test_validate_tier_a_external.py` (`_FakeSources`+`_SC`)
both implement the same `.competency()`/`.all_competencies()` interface seeded with the *same four
rows* (cio/C-01, cto/C-01, ciso/C-13, coo/C-09); `_att()`/`_onet()`/`_maps()` loaders are each
re-declared in two of four files. A fixture-library change can make one file's checks meaningful and
the other's vacuous. *Refactor:* one `FakeSources` + `library_seed_rows()` constant +
`mini_attestation()`/`mini_onet()`/`mini_role_maps()` loaders in a shared `tests/_capabilities.py`.

**[suggestion] (cross-file) — two overlapping fit-CLI test files + a duplicated subprocess runner and ladder-YAML builder.**
`test_fit_cli.py` (20 lines) and `test_cli_fit.py` (156 lines) both target `fit …` via `cli.main`;
the mirrored names obscure where a test lives. The runner
`subprocess.run(["python3","-m","competency_tools.cli",…])` is duplicated in `test_fit_validate.py`
and `test_cli_capabilities.py`; the 7-level ladder YAML is rebuilt inline in `test_cli_fit.py` (×2)
and ~6 `test_fit_validate.py` tests. *Refactor:* merge the two fit-CLI files; hoist a `cli_run`
helper; extract `write_ladder(path, levels=range(1,8), …)` (or reuse `mini_ladder.yaml`).

**[suggestion] (cross-file) — per-file path constants repeated ~12×** (`FIX = Path(__file__).parent / "fixtures"`, `ROOT = …parents[2]`, `CIO`, `TOOLS = …parents[1]`), encoding the repo layout in a dozen places. *Refactor:* define once as conftest fixtures or `tests/_paths.py` (nearly free once a conftest exists).

**[nit] (cross-file) — repeated function-body imports that should be module-level** (`from competency_tools.config import load_role` inside ~15 `test_qa.py` bodies; `load_profile/validate_profile` in ~8 `test_fit_validate.py` F5 tests; `import textwrap` re-imported inside ~6 `test_crosswalks.py` functions despite the module-level import). *Refactor:* hoist once the shared-helper extraction lands (verify none are load-bearing import-order dodges first).

> Throughline: one shared `conftest.py`/fixtures module absorbs all three important findings.
