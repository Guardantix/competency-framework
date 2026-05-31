# competency_tools

Config-driven render/audit for the competency frameworks. Run-config lives in each
`<role>-framework/role.yaml`; the spine lives in `<role>-framework/spine/*.yaml`; canonical
prose in `<role>-framework/prose/*.md`; rendered board docs in `<role>-framework/output/`.

- `python3 -m competency_tools.cli render <role>` — spine + prose -> the three output parts.
- `python3 -m competency_tools.cli audit <role>` — integrity audit (dashes, DORA, KPI/competency IDs, citations, CAP containment).
- `python3 -m competency_tools.cli validate <role>` — spine loads + counts.
- `make render ROLE=cio` / `make audit ROLE=cio` / `make check ROLE=cio`.

Note: regenerating the `_shared/*.md` contract views from the spine is deferred to the prompt-engine plan (1c).

## Capability layer (Plan 1b)

- `python3 -m competency_tools.cli capabilities validate [cio] [--promote]` — status-aware capability
  validation. Provisional (default): enforces Tier A (A1–A9) and lists the deferred Tier-B invariants.
  `--promote`: also enforces Tier B (B1–B4, incl. no unverified anchor) for `provisional -> stable`.
  Reads only committed artifacts; no SFIA license needed.
- `python3 -m competency_tools.cli capabilities build-anchors` — regenerate `anchors-onet.yaml` from the
  pinned public-domain O*NET export under `capabilities/_sources/` (deterministic; A8 checks it).
- `python3 -m competency_tools.cli capabilities verify-anchors` — LICENSE-GATED, run locally only.
  Checks the library's SFIA codes + the attestation against the licensed SFIA export in
  `capabilities/_sfia-licensed/` (gitignored). Use `--refresh` to rewrite the attestation. Never in CI.
- `make capabilities ROLE=cio`.
