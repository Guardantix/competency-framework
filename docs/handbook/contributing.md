# Contributing

How to work in this vault: the branch/PR discipline, the staleness rule, git conventions, and
the lint/verification gate. For the commands themselves see [[tooling]].

## Version control

The vault is a git repo with a **private** remote at `Guardantix/competency-framework` (SSH
`origin`), default branch `main`. `.gitignore` excludes only Obsidian UI state
(`.obsidian/workspace.json`) and Python caches (`__pycache__/`, `*.pyc`) — the rest of
`.obsidian/` config and the `_scratch/` working dirs are **intentionally tracked**.

Work on a branch, open a PR, never commit straight to `main`. PRs merge squashed.

## The atomic-unit rule — "staleness is the branch's job"

This is the central discipline. **All documentation a branch makes stale is updated in that
same branch, before the PR opens.** The merged PR is the complete, self-consistent unit —
nothing is left for a follow-up.

Concretely, a branch that changes inputs updates everything downstream of them in the same
branch:

- Edit a **`_shared/` contract** or a **`spine/`** file or a **`prose/`** section → re-render
  `output/` (and the `_shared/*.md` views) so `output/` never lags its inputs. For roles that
  carry them, also update `_scratch/_orchestrator-notes.md`, `_dispatch-prompts.md`, and
  `output/_RUN-SUMMARY.md`.
- After any **`output/`** or **`assets/theme.css`** change → re-publish (`competency publish
  <role>` / `make publish ROLE=<role>`) so the committed board HTML (`published/*.html`) never
  lags its inputs (the publish byte-oracle in `make check` fails on un-republished drift).
- Edit the **prompt** core or a delta → re-run `competency prompt <role>` so the assembled
  `prompts/<role>-framework.md` matches (the byte-oracle test enforces this).
- Change **behavior, commands, or architecture** → update `CLAUDE.md` and the affected
  **handbook** note(s).

> **The staleness rule now extends to this handbook.** Since `docs/handbook/` is the canonical
> human-facing documentation, a branch that changes how the system works updates the relevant
> handbook note in the same branch — the same way it re-renders `output/`. A doc that lags the
> code is the exact staleness this rule exists to prevent.

## Git conventions

**No Claude attribution in git artifacts.** Never add "Generated with Claude Code", "🤖
Generated", or `Co-Authored-By: Claude` to commit messages, PR titles, or PR bodies — not in
trailers, footers, or anywhere, whether via `git commit -m`, `gh pr create --body`, or text
written directly into command arguments.

Write commit messages and PR descriptions that explain the *why* and the ground-truth
verification (e.g. "audit stays green", "render produces no diff"). Reference the issue
(`Closes #N` / `Refs #N`).

## Linting: `ruff` + pre-commit

Maintained Python lives under `tools/` and is linted by **`tools/pyproject.toml`**
(`select = E, F, I, UP, B`; line-length 110). The root `ruff.toml` excludes the frozen
`**/_scratch` oracle scripts (historical migration artifacts that are deliberately terse and
must not be re-run).

`pre-commit` runs **`ruff` only** (`ruff` + `ruff-format`, scoped to `tools/`). Install it
once:

```bash
pip install pre-commit
pre-commit install
```

## The verification gate (and the CI caveat)

**There is no test CI.** The only GitHub workflow is the `@claude` mention bot
(`.github/workflows/claude.yml`). The test suite, `ruff`, and the `audit` run **locally**.
Before opening a PR, from the repository root (the `Makefile` `cd`s into `tools/`):

```bash
make check ROLE=<role>     # pytest + ruff + audit + facts check + fit validate  — must be green
```

Run it for any role your change touches (and `cio` as the default proof slice). Where older
commit messages or `CLAUDE.md` phrasing says a stale edit "fails CI", read it as **"fails
`make check` locally"** — adding a real test CI is a noted, separate concern.

Claim work is done only after you have *run* the gate and seen it pass — evidence before
assertions.

## Adding or changing a role

Spine/prose/`role.yaml` are the canonical inputs; never hand-edit `output/` or `_shared/*.md`
(they are rendered). The end-to-end playbook for authoring a *new* role is [[adding-a-role]]. For the field schemas, see [[data-model]].

## Related

- [[tooling]] — the commands referenced here.
- [[getting-started]] — environment setup.
- [[architecture]] — why `output/` must never lag its inputs.
