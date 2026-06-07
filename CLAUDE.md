# CLAUDE.md

Guidance for Claude Code (claude.ai/code) when working in this repository. This file is the
**non-negotiable rules + pointers**; the narrative explanation lives in the handbook, which
this file links to. (CLAUDE.md is auto-loaded every session; the handbook is not — so the
agent-critical rules stay here.)

## What this is

An **Obsidian vault** (note `.obsidian/`) that produces **board-ready competency frameworks**
for six senior executive seats: **CTO, CIO, CPO, CISO** (technology & product), **COO**
(operations), and **CAIO** (AI). The deliverables are documents, not software. A role is
**data plus prose, rendered**: `<role>-framework/role.yaml` + `spine/*.yaml` + `prose/*.md` →
`render` → the three `output/` parts + the `_shared/*.md` contract views.

## Read this first — the handbook

The canonical human-facing documentation is **[docs/handbook/](docs/handbook/index.md)**. Do
not duplicate its narrative here; when something changes, update the relevant note there (see
the staleness rule). Most relevant for working sessions:

- [Architecture](docs/handbook/architecture.md) — the render pipeline, prompt engine,
  capability layer, shared facts layer, and QA, on one page.
- [Data model](docs/handbook/data-model.md) — every `role.yaml` field and spine schema.
- [Tooling](docs/handbook/tooling.md) — the full `competency` CLI + `make` reference.
- [Methodology](docs/handbook/methodology.md) — the research method + the integrity rules.
- [Roles](docs/handbook/roles.md) · [Adding a role](docs/handbook/adding-a-role.md) ·
  [Research QA](docs/handbook/research-qa.md) ·
  [Capability layer](docs/handbook/capability-layer.md) ·
  [Contributing](docs/handbook/contributing.md).

## Version control

Private remote `Guardantix/competency-framework` (SSH `origin`), default branch `main`.
`.gitignore` excludes machine-local/volatile state — `.obsidian/workspace.json`, Python caches,
and the setuptools `tools/build/` + `*.egg-info/` output (unmaintained artifacts, never a source
of truth; the source package + run target is `tools/competency_tools/`); the rest of `.obsidian/`
and the `_scratch/` working dirs are intentionally tracked. **No Claude attribution in
commits/PRs** — not in messages, titles, bodies, trailers, or footers (see global settings).

## Staleness is the branch's job

**All documentation a branch makes stale is updated in that same branch, before the PR opens;
the merged PR is the complete atomic unit.** This includes `CLAUDE.md`, the **handbook**
note(s) the change affects, any `_shared/` contract or `spine/`/`prose/` input it touches
(re-render `output/` so it never lags its inputs), the prompt (`prompt <role>` after editing
the core/delta), and the role's `_scratch/_orchestrator-notes.md`, `_dispatch-prompts.md`, and
`output/_RUN-SUMMARY.md`.

## Regeneration and verification (the two real operations)

There is no build/lint/test toolchain beyond `tools/`. **Run `make` targets from the repo
root** (the `Makefile` lives at root and each target `cd`s into `tools/`); run the bare
`python3 -m competency_tools.cli …` from `tools/`.

- **Regenerate a framework with `render`, never by running the prompt.** For all six roles
  `render <role>` (`make render ROLE=<role>`) produces `output/` + the `_shared/*.md` views from
  the spine + prose. The assembled `prompts/<role>-framework.md` is the research-methodology of
  record; **running it by hand is not the regeneration path** (it would produce a framework
  outside the spine/prose render and overwrite the byte-exact artifacts).
- **Never hand-edit `output/*.md` or `_shared/*.md`.** They are rendered. Edit
  `role.yaml`/`spine/*.yaml`/`prose/*.md` and re-render. Section 4 and Section 14 are generated
  from `spine/crosswalks.yaml` and `spine/sources.yaml`. `maps_to` (capability IDs) is never
  rendered into `output/` — `audit` fails if a `CAP-` token leaks into `output/` or `_shared/`.
- **Shared facts live in `facts/facts-library.yaml`** (cross-role facts + sources cited by ≥2
  roles). `{{fact:id}}` tokens inject values into prose/§4 (render raises on an unknown id; the
  audit fails on a leaked token). `facts sync` *owns* the four managed source fields (`title`,
  `url`, `publisher`, `ref_note`) — **do not hand-edit those for a shared source in a role's
  `spine/sources.yaml`**; edit the library and re-sync. `facts check` (part of `make check`)
  fails on drift. See the [data-model note](docs/handbook/data-model.md) §7.
- **`make check ROLE=<role>` is the verification gate** (pytest + ruff + audit + facts check +
  fit validate). **There is no
  test CI** — the only Actions workflow is the `@claude` mention bot, though opened PRs also get
  an automated review from the Codex bot (`chatgpt-codex-connector`, a GitHub App, not in
  `.github/workflows/`). Run `make check` locally before every PR. After editing the prompt core/delta, re-run `prompt <role>` (a byte-oracle test
  pins each assembled prompt). `validate <role>` and the `qa-*` family are separate; see the
  tooling note.
- **`fit validate` (`make fit-validate`) gates the assess→match public scoring model** —
  `capabilities/capability-ladder.yaml` (1–7 responsibility ladder + evidence signals) and
  `capabilities/role-demand.yaml` (required level per seat, all six roles). These are the
  pre-registered artifacts for Goal-1; see the [capability-layer note](docs/handbook/capability-layer.md).
- **Do not casually re-run the frozen scripts** under `*/_scratch/` (`_assemble.py`,
  `_finalcheck.py`, `_kpicheck.py`, `_audit.py`) or `capabilities/_scratch/build_library.py`.
  They are retained as read-only migration/authoring oracles; re-running them overwrites curated
  artifacts (`output/`, the capability library) from stale inputs.

## The three parts are one document

The single most important architectural fact: **the three output parts form one document held
together by cross-file referential integrity** — this is *why* the audit exists.

- **Part 1** = Sections 1–4; **Part 2** = Sections 5–7; **Part 3** = Sections 8–14 + a closing
  Limitations note. (CAIO has a 15-section variant — see the roles note.)
- A **KPI ID** (`M-12`) cited anywhere resolves to its **single** definition in **Part 2 §7**
  (CAIO: §8). Competency IDs (`C-01..C-14`) are consistent across all parts. **Citations**
  (`[n]`) resolve to a numbered entry in **Part 3 §14** (CAIO: §15).

## Integrity rules (non-negotiable; mechanically enforced)

These bind any edit to framework content; `audit` (static) and the research-QA agent (live)
enforce them. The [methodology note](docs/handbook/methodology.md) explains the why.

- **Never fabricate** a URL, publication date, access date, or statistic. If a fact cannot be
  verified live, write the claim and tag it `[UNVERIFIED - confirm before use]`. A tagged gap is
  the rewarded outcome; a fabricated citation is a critical failure.
- **Cite only from the locked source list** (`spine/sources.yaml`; prose cites by source key).
  Every citation must resolve to a Section 14 entry.
- **Locked identifiers.** Never rename or renumber competency IDs (`C-01..`), KPI IDs
  (`M-01..`), or archetype IDs (`A-01..`).
- **DORA disambiguation.** Never write bare "DORA". Always "DORA (DevOps, Four Keys)" for the
  delivery metrics or "EU DORA (Digital Operational Resilience Act)" for the regulation.
- **Crosswalk Integrity Protocol** (proprietary instruments — Korn Ferry, Spencer Stuart,
  Gartner, Heidrick & Struggles): map only to publicly documented structure; reproduce no
  proprietary definitions/lists; tag every mapping with Confidence (High/Medium/Low) plus
  `[Public-documented]` or `[Inferred]`; prefer "no public basis" over an invented cell.
- **De-duplicate by reference.** KPIs expand only in §7; failure modes get full treatment only
  in §12; overlapping competencies cross-reference later sections rather than repeating.
