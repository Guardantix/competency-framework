# CTO Framework — Run Summary

**Status:** Migrated to the canonical `spine/ + prose/ + role.yaml` shape (Phase 2, Spec 1). The three `output/` parts are now **rendered**, not hand-assembled.

## How this framework is produced now

The three `output/` parts and the `_shared/*.md` contract views are **rendered from the spine** via `tools/competency_tools`:

```
cd tools
python3 -m competency_tools.cli render cto      # spine + prose -> output/ (+ _shared views)
python3 -m competency_tools.cli audit cto        # AUDIT RESULT: PASS
python3 -m competency_tools.cli validate cto     # schema + §3.4 prose gate + maps_to: OK
python3 -m competency_tools.cli capabilities validate cto   # PASS (provisional)
```

- **Spine:** `cto-framework/spine/{competencies,kpi-registry,sources,archetypes}.yaml`.
- **Prose:** `cto-framework/prose/*.md` (manifest-free, citation-keyed: every inline citation is a `sources.yaml` key, never a positional `[S-NN]`).
- **Run-config:** `cto-framework/role.yaml` (citation style `s-id-padded`; the §14 `references` template with the per-source `[P]`/`[S]` `{marker}`; `term_rules`; the `archetypes` block; the three Part banners; `contract_views` chrome for the `_shared` views).

## Migration facts (counted, not estimated)

- **52 sources** (committed §14 entry count). S-IDs are sparse and decoupled from list position: labels run to **S-54** over 52 entries (gaps at S-40, S-42). Each source carries an explicit `sid` and a `[P]`/`[S]` `marker`.
- **14 competencies** (C-01..C-14) in 4 domains; each carries a binary `maps_to: [CAP-…]` (spine-only; never rendered into output/ or _shared).
- **32 KPIs** (M-01..M-32), defined once in §7 (a registry table).
- **4 archetypes** (A-01..A-04), `view: separate` -> `_shared/archetypes.md`.

## Oracle (this run)

- `render cto`: 3 parts + `_shared` views.
- `audit cto`: **PASS**.
- `validate cto`: **OK** (32 metrics, 14 competencies; §3.4 prose citation gate passes; every `maps_to` target resolves to an active capability; library `provisional`, so not certified publishable).
- `capabilities validate cto`: **PASS (provisional)**; Tier B deferred.
- `git diff -- cto-framework/output/`: **empty** (byte-exact reproduction of the committed parts).

The legacy `prompts/cto-framework.md` remains the monolithic regeneration entry point until a prompt delta is authored (Spec 2).
