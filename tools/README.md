# competency_tools

The full command reference now lives in the handbook:
**[docs/handbook/tooling.md](../docs/handbook/tooling.md)**.

Quick start (run `make` from the **repository root** — the `Makefile` lives there and each
target `cd`s into this `tools/` directory for you; run the bare `python3 -m competency_tools.cli`
from here):

```bash
make render ROLE=cio    # spine + prose -> output/ three parts + _shared/ views
make check  ROLE=cio    # pytest + ruff + audit + facts check + fit validate  (the gate)
```

See also [docs/handbook/data-model.md](../docs/handbook/data-model.md) for the `role.yaml`
and spine schemas, and [docs/handbook/getting-started.md](../docs/handbook/getting-started.md)
for setup.
