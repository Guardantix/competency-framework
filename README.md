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
```

The master research prompt that *generates* a role is itself assembled from a shared
methodology core (`prompts/_engine/core.md`) plus a per-role delta
(`prompts/_deltas/<role>.md`). See [architecture](docs/handbook/architecture.md).

## The two real commands

There is no build step and no application to run. Two operations matter, both via `make`
from the **repository root** (the `Makefile` `cd`s into `tools/` for you), or the
`competency` CLI run directly from `tools/`:

```bash
make render ROLE=cio    # spine + prose  ->  output/ three parts + _shared/ views
make check  ROLE=cio    # pytest + ruff + audit  (the local verification path)
```

- **`make render ROLE=<role>`** regenerates a role's `output/` (and the `_shared/` contract
  views) from its spine and prose.
- **`make check ROLE=<role>`** runs the full local verification: the pytest suite, `ruff`,
  and the integrity `audit`. **There is no test CI** — `make check` is the gate.

See [getting started](docs/handbook/getting-started.md) for setup; the full command
reference lives in [`tools/README.md`](tools/README.md) (being folded into the handbook).

## Repository map

```
<role>-framework/        one per role (cto, cio, cpo, ciso, coo, caio)
  role.yaml              run-config
  spine/*.yaml           structured corpus (the canonical data)
  prose/*.md             long-form section drafts
  _shared/*.md           rendered locked contracts (competencies, kpi-registry, sources, style, …)
  output/*.md            the three rendered board parts + _RUN-SUMMARY.md
capabilities/            the role-agnostic capability library (SFIA 9 / O*NET anchored)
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
Makefile                 render / prompt / audit / check / capabilities / qa-*
```

## Documentation

The full handbook lives in **[docs/handbook/](docs/handbook/index.md)** (Obsidian-native,
graph-browsable). Highlights:

- **[Getting started](docs/handbook/getting-started.md)** — clone, open in Obsidian, set up
  the Python tooling, run your first `make check`.
- **[Architecture](docs/handbook/architecture.md)** — the render pipeline, prompt engine,
  capability layer, and QA system, with a diagram.
- **[Glossary](docs/handbook/glossary.md)** — every domain term (spine, crosswalk,
  competency, capability, KPI registry, archetype, …).

The `docs/handbook/` notes interlink with Obsidian `[[wiki-links]]`; this README uses
plain relative links because wiki-links do not render on github.com.
