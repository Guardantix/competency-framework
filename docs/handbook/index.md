# Handbook

The human-facing documentation for this vault — a map of content (MOC) linking every note.
Open it in Obsidian to browse the graph, or read it on GitHub.

> **What is this repo?** An Obsidian vault that produces board-ready competency frameworks
> for six executive seats (CTO, CIO, CPO, CISO, COO, CAIO). The front door for newcomers is
> the root [README](../../README.md); this handbook is the depth behind it. For AI coding
> sessions the entry point is `CLAUDE.md` (rules + pointers back here).

## Three readers

This handbook serves three audiences with cross-linked notes:

1. **Framework consumers** — what the frameworks are and the methodology behind them.
2. **Human contributors** — how to set up, work in, and extend the vault.
3. **AI sessions** — `CLAUDE.md` carries the non-negotiable rules and points here for the why.

## Use and improve the framework

- [Assessment field guide](assessment-field-guide.md) — seat success profiles, evidence, calibration and development.
- [Improvement roadmap](improvement-roadmap.md) — source verification, six-seat coverage, and criteria for expansion.

## Orientation

- [[getting-started]] — clone, open in Obsidian, set up the Python tooling, run your first
  `make check ROLE=cio`.
- [[architecture]] — the whole system on one page: the data-shape render pipeline, the prompt
  engine, the capability layer, and the QA system, with a pipeline diagram.
- [[glossary]] — every domain term used across the handbook (spine, crosswalk, competency,
  capability, KPI registry, archetype, prose, output part, citation, delta/core, oracle, …).

## Reference

- [[data-model]] — every `role.yaml` field and spine schema, the citation conventions, and
  the Part 1/2/3 cross-file invariants.
- [[tooling]] — the full `competency` CLI + `make` command reference; the real verification
  path. Supersedes `tools/README.md`.
- [[publishing]] — the `publish` presentation layer: `output/*.md → published/*.html`,
  document anatomy, the stitch boundary, determinism, and the drift gate.
- [[contributing]] — branch/PR discipline, the "staleness is the branch's job" rule, git
  conventions, `ruff` + pre-commit, the CI caveat.

## Deep dives

- [[methodology]] — the contract-first → parallel fan-out research method and the
  non-negotiable integrity rules.
- [[roles]] — how the six roles differ structurally over the shared section spine.
- [[adding-a-role]] — the playbook for authoring the next role natively.
- [[research-qa]] — the live follow-up-research QA agent.
- [[capability-layer]] — the role-agnostic capability library, its SFIA 9 / O\*NET
  anchoring, and the assess → match (Goal 1) computation.

## Design history (not part of the handbook)

The living docs above are the source of truth. For *why* a decision was made, the
point-in-time briefs, specs, and plans remain under `docs/architecture/` and
`docs/superpowers/{specs,plans}/`. The handbook links back to them for rationale; it does
not duplicate them.

---

*Every note in the handbook is reachable from this page. If you add a note, link it here.*
