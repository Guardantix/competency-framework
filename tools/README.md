# competency_tools

The full command reference now lives in the handbook:
**[docs/handbook/tooling.md](../docs/handbook/tooling.md)**.

Quick start (from this `tools/` directory):

```bash
make render ROLE=cio    # spine + prose -> output/ three parts + _shared/ views
make check  ROLE=cio    # pytest + ruff + audit  (the local verification gate)
```

See also [docs/handbook/data-model.md](../docs/handbook/data-model.md) for the `role.yaml`
and spine schemas, and [docs/handbook/getting-started.md](../docs/handbook/getting-started.md)
for setup.
