# Getting started

Set up the vault and run the verification gate. Fifteen minutes, two prerequisites
(Obsidian for reading/authoring; Python for the toolchain).

See also: [[architecture]] for what the pieces are, [[glossary]] for the vocabulary.

## 1. Clone

```bash
git clone git@github.com:Guardantix/competency-framework.git
cd competency-framework
```

The remote is **private** (`Guardantix/competency-framework`, SSH `origin`), default branch
`main`.

## 2. Open in Obsidian (optional but recommended)

The repo root **is** an Obsidian vault (note the tracked `.obsidian/` directory). To browse
the handbook graph and the framework notes:

1. Open Obsidian → *Open folder as vault* → select the cloned repo root.
2. The handbook lives under `docs/handbook/`; `[[wiki-links]]` and the graph view work
   natively. Mermaid diagrams render in Reading view.

Obsidian is only needed to *author and browse* with wiki-links and the graph. Everything
renders on github.com too (where wiki-links do not work — that is why the root
[README](../../README.md) uses relative links).

## 3. Set up the Python toolchain

The toolchain lives in `tools/` as the `competency_tools` package. It targets **Python
3.11+** and has two runtime dependencies — PyYAML and `markdown-it-py` (the renderer behind
`competency publish`); `make check` additionally needs `pytest` and `ruff`.

```bash
python3 -m venv .venv && source .venv/bin/activate   # optional but recommended
pip install pyyaml 'markdown-it-py==4.2.0' pytest ruff
```

No build or install step is required — the CLI runs as a module from the `tools/` directory
(`python3 -m competency_tools.cli …`), and pytest is configured to find the package via
`pythonpath = ["."]`. `markdown-it-py` is pinned to `==4.2.0` to match the byte-exact published
HTML — the oracle test asserts the renderer version, so an unpinned install can fail `make check`.
(An editable install, `pip install -e tools`, is optional and pulls in both runtime dependencies
at their pinned versions for you.)

> **Where to run things.** Run `make` targets from the **repository root** — the `Makefile`
> lives there and each target `cd`s into `tools/` for you. Run the bare CLI
> (`python3 -m competency_tools.cli …`) from **`tools/`**, where the `competency_tools`
> package is.

## 4. Run your first check

From the repository root:

```bash
make check ROLE=cio
```

`make check` is the **local verification path** — it runs, in order:

1. `python3 -m pytest -q` — the full test suite,
2. `ruff check .` — lint,
3. `python3 -m competency_tools.cli audit cio` — the integrity audit for the role,
4. `python3 -m competency_tools.cli facts check` — the shared-facts library gate,
5. `python3 -m competency_tools.cli fit validate` — the public assess→match scoring model.

A green run ends with the test suite passing, `All checks passed!` from ruff, `AUDIT RESULT:
PASS`, `FACTS CHECK: PASS`, and `FIT VALIDATE: PASS`. **There is no test CI** — this command is
the gate, run locally before every PR. (The only GitHub workflow is the `@claude` mention bot;
see [[contributing]].)

## 5. Render a framework

To regenerate a role's three output parts and its `_shared/` contract views from the spine
and prose:

```bash
make render ROLE=cio
```

This rewrites `cio-framework/output/*.md` and `cio-framework/_shared/*.md`. Running it on a
clean checkout should produce **no diff** — the committed outputs are exactly what the spine
and prose render to. That round-trip is the core invariant of the data shape; see
[[architecture]].

## Command quick reference

Run `make` from the repository root (each target `cd`s into `tools/`). Swap `ROLE=cio` for
any of `cio cto cpo ciso coo caio`.

| Command | What it does |
|---|---|
| `make render ROLE=<role>` | spine + prose → `output/` three parts + `_shared/` views |
| `make publish ROLE=<role>` | `output/` three parts → one board-ready themed HTML at `published/<role>-framework.html` |
| `make check ROLE=<role>` | pytest + ruff + audit + facts check + fit validate (the verification gate) |
| `make audit ROLE=<role>` | integrity audit only |
| `make facts` | validate the shared-facts library (repo-wide) |
| `make prompt ROLE=<role>` | assemble the master prompt from core + delta |
| `make capabilities ROLE=<role>` | validate the capability layer for the role |
| `make fit-validate` | validate the public assess→match scoring model (repo-wide) |

The full reference — including `validate`, the `qa-*` family, and every CLI flag — is in
[[tooling]].
