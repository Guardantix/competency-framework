# Competency Framework

A world-class competency framework for senior executive roles, produced as an
**Obsidian vault** and version-controlled like software.

This repository is **not an application.** It is a research-and-authoring system that
produces **board-ready competency frameworks** for six C-suite seats. The deliverable for
each role is a three-part reference document a board, CEO, or sitting executive can use to
assess, hire, develop, and benchmark the role. The "code" here is the *methodology* that
generates those documents (master research prompts) plus a small Python toolchain that
renders, audits, and validates them.

> **New here?** Start with the handbook: **[docs/handbook/index.md](docs/handbook/index.md)**.

## Use the framework

- **[Executive assessment field guide](docs/handbook/assessment-field-guide.md):** define role expectations, collect and rate evidence, and turn the findings into a development plan.
- **[Improvement roadmap](docs/handbook/improvement-roadmap.md):** source verification, deeper assessment coverage, and the next executive seats.

## The six roles

| Seat | Role | Family |
|---|---|---|
| CTO | Chief Technology Officer | Technology & product |
| CIO | Chief Information Officer | Technology & product |
| CPO | Chief Product Officer | Technology & product |
| CISO | Chief Information Security Officer | Technology & product |
| COO | Chief Operating Officer | Operations |
| CAIO | Chief AI Officer | AI |

Each role lives in `<role>-framework/` (`cto-framework/`, `cio-framework/`, …).

## The deliverable: one report, three parts

Each role's framework is one document split into three rendered files that hold together
by cross-file referential integrity:

- **Part 1 — Framework and Crosswalks** (Sections 1–4): the competency model and the
  crosswalks that map it to external instruments.
- **Part 2 — Assessment and Metrics** (Sections 5–7): the rubric, question bank, and the
  KPI registry (every metric is defined exactly once, here).
- **Part 3 — Plans, Toolkits and References** (Sections 8–14 + a Limitations note): the
  development plans, board toolkits, and the numbered source list.

Competency IDs (`C-01`…), KPI IDs (`M-01`…), and citations (`[1]`…) are consistent across
the three parts — a KPI cited in Part 1 resolves to its single definition in Part 2 §7, a
citation anywhere resolves to Part 3 §14. (CAIO has a 15-section variant; the
[handbook](docs/handbook/index.md) covers how the roles differ.)

## How a framework is built (the data shape)

A role is **data plus prose, rendered** — not a hand-edited document:

```
role.yaml          run-config (IDs, ranges, parts, chrome)
spine/*.yaml       structured corpus: sources, kpi-registry, competencies, crosswalks, archetypes
prose/*.md         long-form section drafts, cited by source key
        │
        ▼  render
output/*.md        the three board-ready parts        ← deliverable
_shared/*.md       the locked contract views          ← regenerated, never drift
        │
        ▼  publish
published/*.html   one self-contained, themed HTML per role   ← packaged deliverable
published/*.md     one GitHub-rendered combined Markdown per role   ← packaged deliverable
```

The master research prompt that *generates* a role is itself assembled from a shared
methodology core (`prompts/_engine/core.md`) plus a per-role delta
(`prompts/_deltas/<role>.md`). See [architecture](docs/handbook/architecture.md).

## The shared facts layer

A few external facts and sources are cited by more than one role — the EU AI Act, the NIST AI
RMF, Korn Ferry's public structure. Rather than copy (and re-verify) them in every role,
`facts/facts-library.yaml` is the **single source of truth** for those cross-role facts and the
shared source metadata:

- A **shared source** is the same publication cited by ≥2 roles. The library owns its
  `title` / `url` / `publisher` / `ref_note`; `competency facts sync` stamps those four fields
  into each role's `spine/sources.yaml`, so the §14 reference can never drift between roles.
- A **fact** is a single shared value (e.g. an EU AI Act application date). Prose and the
  Section 4 crosswalk tables inject it with a `{{fact:id}}` token; `render` resolves the token to
  the value (or, as `{{fact:id:tag}}`, to a verification hedge), and the `audit` fails if any
  token leaks unresolved.

`make check` runs `competency facts check` to gate the library (structural validity, shared-source
drift, token resolution, and `used_by` consistency). The field-level schema is in the
[data model](docs/handbook/data-model.md); the subsystem overview is in
[architecture](docs/handbook/architecture.md).

## The key commands

There is no build step and no application to run. The key operations, all via `make` from the
**repository root** (the `Makefile` `cd`s into `tools/` for you), or the `competency` CLI run
directly from `tools/`:

```bash
make render  ROLE=cio    # spine + prose  ->  output/ three parts + _shared/ views
make check   ROLE=cio    # pytest + ruff + audit + facts + fit  (the local verification path)
make publish ROLE=cio    # output/*.md  ->  published/<role>-framework.html + published/<role>-framework.md
make publish-all         # publish all six roles
```

- **`make render ROLE=<role>`** regenerates a role's `output/` (and the `_shared/` contract
  views) from its spine and prose, resolving the `{{fact:…}}` tokens from the shared
  [facts library](#the-shared-facts-layer) on the way.
- **`make check ROLE=<role>`** runs the full local verification: the pytest suite (including
  the publish byte-oracle), `ruff`, the integrity `audit`, the shared-`facts check`, and the
  public scoring-model `fit validate`. **There is no test CI** — `make check` is the gate.
- **`make publish ROLE=<role>`** (or `make publish-all`) packages the committed `output/*.md`
  into two artifacts per seat — `published/<role>-framework.html` (self-contained themed HTML,
  board/print-to-PDF) and `published/<role>-framework.md` (GitHub-rendered combined Markdown,
  reading/review surface) — written together so they can never drift apart.
  Packaging only — no framework content is changed. After editing and re-rendering, re-publish
  in the same branch before opening a PR.

See [getting started](docs/handbook/getting-started.md) for setup and
[tooling](docs/handbook/tooling.md) for the full command reference.

## Repository map

```
<role>-framework/        one per role (cto, cio, cpo, ciso, coo, caio)
  role.yaml              run-config
  spine/*.yaml           structured corpus (the canonical data)
  prose/*.md             long-form section drafts
  _shared/*.md           rendered locked contracts (competencies, kpi-registry, sources, style, …)
  output/*.md            the three rendered board parts + _RUN-SUMMARY.md
  published/*.html       the self-contained themed HTML (generated; do not hand-edit)
  published/*.md         the GitHub-rendered combined Markdown (generated; do not hand-edit)
capabilities/            the role-agnostic capability library (SFIA 9 / O*NET anchored)
facts/
  facts-library.yaml     shared cross-role facts + shared source metadata ({{fact:…}} tokens)
prompts/
  _engine/core.md        shared research methodology (role-agnostic)
  _deltas/<role>.md      per-role seeds
  <role>-framework.md    the assembled master prompt (generated; do not hand-edit)
  _qa/                   the follow-up-research QA prompt
tools/                   the competency_tools Python package + test suite
docs/
  handbook/              the human-facing docs (this is where to read)
  architecture/          point-in-time design briefs (history)
  superpowers/           specs + plans (history)
CLAUDE.md                rules + pointers for AI coding sessions
Makefile                 render / prompt / audit / check / capabilities / facts / qa-* / fit / fit-validate
```

## Documentation

The full handbook lives in **[docs/handbook/](docs/handbook/index.md)** (Obsidian-native,
graph-browsable). Highlights:

- **[Getting started](docs/handbook/getting-started.md)** — clone, open in Obsidian, set up
  the Python tooling, run your first `make check`.
- **[Architecture](docs/handbook/architecture.md)** — the render pipeline, prompt engine,
  capability layer, shared facts layer, and QA system, with a diagram.
- **[Glossary](docs/handbook/glossary.md)** — every domain term (spine, crosswalk,
  competency, capability, KPI registry, archetype, …).

The `docs/handbook/` notes interlink with Obsidian `[[wiki-links]]`; this README uses
plain relative links because wiki-links do not render on github.com.
