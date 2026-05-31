# competency_tools

Config-driven render/audit for the competency frameworks. Run-config lives in each
`<role>-framework/role.yaml`; the spine lives in `<role>-framework/spine/*.yaml`; canonical
prose in `<role>-framework/prose/*.md`; rendered board docs in `<role>-framework/output/`.

- `python3 -m competency_tools.cli render <role>` — spine + prose -> the three output parts, and (from the same spine + `role.yaml` `contract_views` chrome) regenerates the `_shared/*.md` contract views so they cannot drift from the YAML.
- `python3 -m competency_tools.cli prompt <role>` — assemble `prompts/<role>-framework.md` from `prompts/_engine/core.md` (shared methodology) + `prompts/_deltas/<role>.md` (role seeds) + `role.yaml` run-config.
- `python3 -m competency_tools.cli audit <role>` — integrity audit (dashes, DORA, KPI/competency IDs, citations, CAP containment in `output/` and `_shared/*.md`).
- `python3 -m competency_tools.cli validate <role>` — spine loads + counts.
- `make render ROLE=cio` / `make prompt ROLE=cio` / `make audit ROLE=cio` / `make check ROLE=cio`.

## Prompt engine (Plan 1c)

A role research prompt = `core + delta`, assembled by the CLI:

- `prompts/_engine/core.md` — role-agnostic methodology (orchestration pipeline, integrity
  rules, dispatch preamble, the 14-section OUTPUT SPEC frame) with `{{cfg.*}}` (from `role.yaml`)
  and `{{delta.*}}` (from the role delta) placeholders.
- `prompts/_engine/templates/` — spine/contract authoring templates + the sub-agent dispatch skeleton.
- `prompts/_deltas/<role>.md` — role seeds in `<!-- BLOCK: name -->...<!-- END -->` spans
  (persona, competency candidates, regulatory landscape, benchmark sources, role integrity rules).
- The assembler fails loudly on any unresolved placeholder. The engine proof is structural
  (the assembled prompt is equivalent in intent to the prior monolithic prompt), not a byte oracle.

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
