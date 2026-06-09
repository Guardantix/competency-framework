# Tooling

The complete command reference for `competency_tools`. This note **supersedes**
`tools/README.md` (now a one-line redirect here). For the files these commands read and
write, see [[data-model]]; for first-time setup, [[getting-started]].

> **Where to run things.** Run `make` targets from the **repository root** — the `Makefile`
> lives there and each target `cd`s into `tools/` for you. Run the bare CLI
> (`python3 -m competency_tools.cli <cmd> <role>`) from **`tools/`**, where the
> `competency_tools` package is. Roles: `cio cto cpo ciso coo caio`.

## The two real operations

There is no build step and no app to run. Two operations matter:

1. **Regenerate a framework** — `make render ROLE=<role>` (spine + prose → `output/` + `_shared/`).
2. **Render + verify** — `make check ROLE=<role>` (pytest + ruff + audit + facts check + fit validate).

After rendering (and passing `make check`), publish the updated output with
`make publish ROLE=<role>` — see [Publish](#publish) below.

## `make` targets

| Target | Expands to | Purpose |
|---|---|---|
| `make render ROLE=<role>` | `cli render <role>` | render the three parts + `_shared/` views |
| `make publish ROLE=<role>` | `cli publish <role>` | package `output/*.md` → `published/<role>-framework.html` (board HTML) + `published/<role>-framework.md` (GitHub/Obsidian Markdown) |
| `make publish-all` | `cli publish all` | publish all six roles |
| `make prompt ROLE=<role>` | `cli prompt <role>` | assemble the master research prompt |
| `make audit ROLE=<role>` | `cli audit <role>` | static integrity audit |
| `make check ROLE=<role>` | `pytest -q && ruff check . && cli audit <role> && cli facts check && cli fit validate` | **the verification gate** (incl. publish byte-oracle) |
| `make facts` | `cli facts check` | validate shared facts, shared-source drift, and fact-token usage |
| `make capabilities ROLE=<role>` | `cli capabilities validate <role>` | capability-layer validation |
| `make qa-prep ROLE=<role>` | `cli qa-prep <role>` | build the live-QA work-list |
| `make qa-report ROLE=<role>` | `cli qa-report <role>` | validate findings + render the QA report |
| `make qa-fix ROLE=<role>` | `cli qa-fix <role>` | apply QA tags + re-render (opt-in) |
| `make fit` | `cli fit run --render` | run the private profile fit engine and write the fit report |
| `make fit-validate` | `cli fit validate` | validate the public assess→match scoring model |

`ROLE` defaults to `cio`; `facts`, `fit`, and `fit-validate` take no `ROLE` (they are
repo-wide). Several commands have **no `make` wrapper** — run them via the bare CLI:
`validate <role>`, `facts sync`, `capabilities build-anchors`, `capabilities verify-anchors`,
and `fit init`. And `make facts` is **check-only** — it runs `facts check` and never `facts sync`.

## CLI reference

`python3 -m competency_tools.cli <command> …`

### Generation

**`render <role>`** (alias `assemble`) — reads `role.yaml` + `spine/*` + `prose/*` and writes
the three `output/` parts **and** regenerates the `_shared/*.md` contract views from the same
spine + `contract_views` chrome. Section 4 is generated from `crosswalks.yaml` (the
`§N:crosswalks` token) and Section 14 from `sources.yaml` (`§N:generated`). On a clean
checkout it produces no diff — the committed output is exactly what the inputs render to.

**`prompt <role>`** — assembles `prompts/<role>-framework.md` = `prompts/_engine/core.md`
(role-agnostic methodology) + `prompts/_deltas/<role>.md` (role seeds) + `role.yaml`
run-config. Fails loudly on any unresolved `{{cfg.*}}`/`{{delta.*}}` placeholder. The
assembled prompt is pinned byte-for-byte by `tests/test_prompt_engine.py`, so forgetting to
re-run this after editing the core or a delta fails the suite.

### Publish

**`publish <role>`** — packages the role's committed `output/*.md` + the inlined
`assets/theme.css` into **two artifacts per seat** (all-or-nothing — they can never drift):

- `<role>-framework/published/<role>-framework.html` — the board/print-to-PDF deliverable:
  self-contained, themed HTML5.
- `<role>-framework/published/<role>-framework.md` — the GitHub/Obsidian reading surface:
  a combined Markdown that renders and navigates natively on GitHub (links click on GitHub; in
  Obsidian it renders without clickable links — navigate via the outline pane).

**Packaging only** — no framework content is generated or changed.

**`publish all`** — publishes all six roles in one pass (the `make publish-all` target).

The publish byte-oracle (`tools/tests/test_publish_oracle.py`) re-runs `publish_role` for all
six roles and asserts byte-equality with the committed `published/*.html` **and**
`published/*.md` via `git diff --exit-code`. It also asserts that every internal anchor link
resolves. This oracle runs inside `make check`'s pytest invocation — no separate gate wiring is
needed. The render + publish oracles compose: a clean `make check` certifies the full
`inputs → published/` pipeline.

Full treatment of the document anatomy, stitch boundary, determinism, and theme seam in
[[publishing]].

### Static checks

**`audit <role>`** — the mechanical integrity audit over `output/` and `_shared/*.md`:
forbidden dashes, banned bare terms (`term_rules`, e.g. DORA), KPI/competency ID resolution,
citation resolution and §14 range, the tight KPI-phrase→`M-id` binding (driven by each
metric's `binding_phrase`), legacy citation-token rejection, competency headings,
capability-token (`CAP-`) containment, and fact-token (`{{fact:…}}`) residue containment. The
three residue guards — legacy citation token, `CAP-`, and `{{fact:…}}` — are scanned in both
`output/` **and** `_shared/`; the rest scan `output/` only. Prints `AUDIT RESULT: PASS` or
`AUDIT FAIL:` with the list. Part of `make check`.

**`validate <role>`** — schema validation of the spine:

- every crosswalk cell resolves to a real competency; every mapped cell carries a
  confidence + basis tag; every `source_key`/inline citation resolves; each `full_coverage`
  table covers all competencies exactly once;
- the **prose-citation gate** — prose may cite only by `sources.yaml` key (no positional
  `[n]`/`[S-NN]`);
- the KPI `maturity` enum (when present);
- `maps_to` targets resolve to an **active** capability; if the capability library is not
  `stable`, it prints that the role is not yet certified publishable.

It also prints a **NOTICE** for any source cited next to a claim-shaped figure but left
`claim_anchor`-untagged (a possible missed external claim — see [[research-qa]]).

### Shared facts

Commands over `facts/facts-library.yaml`, the single source of truth for cross-role facts and
shared source metadata (see [[data-model]] §7).

**`facts check`** — the drift gate (part of `make check`, and `make facts`). Re-runs the
library's structural validation (duplicate keys/ids, `used_by` ≥2 known roles, dash-lint, no
table-breaking chars in a fact `value`, a valid `verification` status/date), then checks that no
role's stamped source fields have drifted from master, that every `{{fact:…}}` token in each
role's prose + `crosswalks.yaml` resolves to a library fact, and that `used_by` is consistent in
both directions (a `used_by` role carries the source / value token, and no other role does).
Prints `FACTS CHECK: PASS` or `FACTS CHECK FAIL:` with the list. CI-safe — reads only committed
files, no role argument.

**`facts sync`** — stamps each shared source's four managed fields (`title`, `url`, `publisher`,
`ref_note`) from the library into every `used_by` role's `spine/sources.yaml`, preserving
comments and the role's own chrome. It only *fills* an entry that already exists — a missing
source key is a silent no-op, so a role newly added to a source's `used_by` needs a `- key:` stub
(carrying its own chrome) in its `sources.yaml` first, else `facts check` fails on the absent entry
(see [[adding-a-role]]). Fail-closed: aborts (writing nothing) if the library is
structurally invalid. Idempotent — a no-drift library prints `nothing to update`; otherwise it
prints the per-role change log. Run it after editing a shared source, then re-render the
affected roles.

### Live research QA

The second QA half, beside `audit` — live/semantic, not static. Driven end-to-end by the
`/research-qa` skill, or run piecewise:

**`qa-prep <role> [--scope tiered|all|volatile|sources]`** (default `tiered`) — builds the
deterministic, content-hashed work-list from `spine/sources.yaml` + `prose/*.md` into
`<role>-framework/_scratch/_qa-worklist.yaml`; the freshness manifest also hashes
`spine/crosswalks.yaml` (the §4 source) for prose-inclusive scopes. Prints the
source/deep/prose-claim counts.

**`qa-report <role>`** — validates the agent's `_qa-findings.yaml` (input-freshness,
completeness/exactly-once, no-fabrication of work-list ids, well-formed tags, evidence incl. the
deep tier, anchor uniqueness, date-consistency, status↔tag binding, `claim_class`) and renders
`_qa-research-report.md`. Prints `PASS` or `QA-REPORT FAIL:` with the problems.

**`qa-fix <role>`** — opt-in, fail-closed, transactional: applies the proposed
`[Volatile]`/`[UNVERIFIED]` tags into `prose/*.md` and re-renders, restoring prose + output on
any failure. Prints applied/skipped counts.

### Capability layer

**`capabilities validate [role] [--promote]`** — status-aware validation (default role
`cio`). Reads only committed artifacts; no SFIA license needed. A `stable` library enforces
Tier B on every run; a `provisional` one defers it except under `--promote` (the
provisional→stable gate). Prints `CAPABILITIES VALIDATE: PASS (<mode>); Tier B
enforced|deferred`.

**`capabilities build-anchors`** — regenerate `capabilities/anchors-onet.yaml`
deterministically from the pinned public-domain O\*NET export. A no-op when the anchor manifest
declares no O\*NET source (writes nothing, prints `no O*NET source; nothing to do`).

**`capabilities verify-anchors [--refresh] [--sfia-export PATH] [--verified-by NAME]`** —
**LICENSE-GATED, local only (never in CI).** Verifies the library's SFIA codes + the
attestation against the licensed SFIA export in the gitignored `capabilities/_sfia-licensed/`.
The export path resolves `--sfia-export` > `$SFIA_EXPORT` > the single `*.ttl` in
`_sfia-licensed/` (it warns and uses the first if several; no export found at all exits `2`).
`--verified-by` defaults to `$USER`. `--refresh` rewrites the attestation — but fail-closed: it
still verifies every library anchor against the export and refuses to rewrite if any fail.

Full treatment of the capability layer is in [[capability-layer]].

### Fit (assess → match)

Commands for the Goal-1 self-assessment and seat-fit engine. `fit` with no action defaults to
`run` (it prints the ranking; add `--render` to also write the report), so bare `competency fit`
≡ `competency fit run`. Profile-dir resolution order: `--profile` flag > `$COMPETENCY_PROFILE_DIR` >
sibling `../competency-profile` (relative to the repo root). The profile YAML and rendered
report live **only** in the separate private repo; the write guard prevents any `fit` command
from writing inside this tree.

**`fit validate`** — structural gate over the public scoring model only (validators F1–F4,
F6). CI-safe: no profile present required. Checks the ladder has levels 1–7 with non-empty
descriptors; `signals` covers all active capabilities exactly once *and gives each a non-empty
evidence signal*; each seat's demand set equals its live `maps_to` union *and every demanded
capability resolves to an active library capability*; all levels are in range; all seats are
present; every demand entry carries a non-empty `rationale`.

**`fit init [--profile PATH] [--id ID] [--name NAME]`** — scaffolds a guided blank
`<id>.yaml` in the profile repo, pre-seeded with all active capabilities (~31) and their
evidence-signal comments. Without `--id` it scaffolds `self.yaml` (the default profile).
Validates the public model first (same F1–F4/F6 gate as `fit run`) — since the scaffold's
guidance is derived from it, init aborts rather than seed a profile from a broken model.
Refuses to overwrite an existing profile.

**`fit run [--profile PATH] [--id ID] [--render] [--include-incomplete]`** — loads the public
scoring model (ladder + demand) and the private profile, then ranks the six seats. Fully-assessed
seats are ranked ascending by the normalized demand-weighted mean gap (`fit_S`); a
partially-assessed seat goes to an "Insufficient data" block and a seat with *no* demanded
capability assessed to a "No data" block. `--render` writes `<id>-fit.md` into the profile repo.
`--include-incomplete` folds **only** the partially-assessed seats into the ordering as a labelled
rough read (no-data seats stay held out).

**Selecting the profile.** `--id ID` picks `<ID>.yaml` from the profile dir (`ID` must be a safe
slug). Without `--id`, `fit run` auto-discovers — but **only** when the dir holds exactly one
`*.yaml`, which it then uses. If it holds more than one, `fit run` aborts and asks for `--id`
(the error lists the available stems) rather than guess which profile you meant. If none is
present it looks for the default `self.yaml`, and tells you to run `fit init` first when that is
missing too. (The `*.yaml` glob already excludes the `*-fit.md` report, so a profile authored as
`team-fit.yaml` stays discoverable.)

**`--id` must match the profile's own `id`.** When you select with `--id`, the file's declared
`profile.id` must equal it; otherwise `fit run` aborts rather than write a mislabeled or
clobbering report — e.g. `alice.yaml` declaring `id: bob` would otherwise render `bob-fit.md`,
overwriting Bob's report while the command looked like it ran Alice. Auto-discovery takes no
`--id` and keeps `profile.id` authoritative (one profile in the dir, so nothing to cross-clobber).
Either way the report basename is the profile's declared `id`, falling back to the file stem when
the profile leaves `id` blank.

```bash
make fit                   # ≡ fit run --render (from the repo root)
make fit-validate          # ≡ fit validate (public model gate, CI-safe)
```

## Exit codes

Every command returns one of three codes — a scriptable pass/fail/usage triage:

| Code | Meaning | What to fix |
|---|---|---|
| `0` | pass | — |
| `1` | a verification gate rejected its input (or an uncaught error — see below) | the reported problems (the printed `… FAIL:` list), then re-run |
| `2` | a **checked** precondition/usage refusal | the invocation or the missing precondition |

Exit `1` (the `_fail` path) is a **gate verdict** — `AUDIT FAIL`, `VALIDATE FAIL`, `FACTS CHECK
FAIL`, `QA-REPORT FAIL`, a capability Tier-A/B failure, or an invalid `fit` profile / public
model. Exit `2` (the `_err` path) is a **usage/precondition refusal** — an unmigrated role (no
authored `maps_to`), a missing capability library or Phase-A fit model, a bad `--id` slug, the
`fit` write-guard tripping, or an ambiguous profile dir (more than one `*.yaml` and no `--id`).
One wrinkle: `qa-report` folds its own missing-input preconditions (no work-list, no findings)
into exit `1` rather than `2`, so a `QA-REPORT FAIL` means "re-run `qa-prep` or fix the findings
YAML" — never "edit the board document."

The clean `2` (and the printed `… FAIL:` messages) cover only the **handled** paths — the `_err`
validators in `capabilities`, `facts`, `fit`, and `verify-anchors`. The role-taking
generation/check commands (`render`, `prompt`, `audit`, `validate`, `qa-*`) do **not**
pre-validate the role argument: an unknown role, or one missing its `role.yaml`/spine, raises an
uncaught exception — a Python traceback, exit `1` — not a clean `2`. In a script, treat a bare
exit `1` with a traceback (no `… FAIL:` line) as a usage error too.

## The verification path (and the CI caveat)

**There is no test CI.** The only GitHub workflow is `.github/workflows/claude.yml` — the
`@claude` mention bot. The test suite, `ruff`, the `audit`, the shared-`facts check`, and the
public-model `fit validate` run **locally** via `make check ROLE=<role>`; `pre-commit` runs
**`ruff` only** (lint + format on `tools/`). So `make check` is the gate — run it before every
PR. Where older notes or commit messages say a stale edit "fails CI," read that as **"fails
`make check` locally"** (and the prompt byte-oracle in the test suite is what catches a
forgotten `prompt` re-assembly).

```bash
make check ROLE=cio          # from the repo root: pytest + ruff + audit + facts check + fit validate
cd tools && python3 -m competency_tools.cli validate cio   # from tools/: spine schema (run separately)
```

## Related

- [[data-model]] — the `role.yaml`/spine fields these commands operate on.
- [[contributing]] — when to run what, and the branch/PR discipline.
- [[getting-started]] — install and first run.
