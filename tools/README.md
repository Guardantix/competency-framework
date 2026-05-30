# competency_tools

Config-driven render/audit for the competency frameworks. Run-config lives in each
`<role>-framework/role.yaml`; the spine lives in `<role>-framework/spine/*.yaml`; canonical
prose in `<role>-framework/prose/*.md`; rendered board docs in `<role>-framework/output/`.

- `python3 -m competency_tools.cli render <role>` — spine + prose -> the three output parts.
- `python3 -m competency_tools.cli audit <role>` — integrity audit (dashes, DORA, KPI/competency IDs, citations, CAP containment).
- `python3 -m competency_tools.cli validate <role>` — spine loads + counts.
- `make render ROLE=cio` / `make audit ROLE=cio` / `make check ROLE=cio`.

Note: regenerating the `_shared/*.md` contract views from the spine is deferred to the prompt-engine plan (1c).
