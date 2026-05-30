# CIO Competency Framework — Run Summary (2026-05-29)

## Deliverables (3 files, one report)
- `cio-framework/output/cio-framework-part1-framework-and-crosswalks.md` — Sections 1-4 — 9,580 words
- `cio-framework/output/cio-framework-part2-assessment-and-metrics.md` — Sections 5-7 — 8,111 words
- `cio-framework/output/cio-framework-part3-plans-toolkits-references.md` — Sections 8-14 + Limitations — 5,060 words
- Total: ~22,750 words

## Sources
- 49 verified sources, all live-checked on 2026-05-29. All 49 are cited in-text; zero orphans, zero dangling references, zero fabricated entries. Roughly two-thirds are primary or official (standards bodies, regulators, NIST, ISO, EU).

## Integrity checks (all PASS)
- No em-dashes or other forbidden dashes anywhere.
- DORA disambiguation applied everywhere (never bare "DORA").
- All 31 KPIs (M-01..M-31) defined once in Section 7; every Section 3 reference resolves and is correctly labeled (111 direct bindings tested, 0 mislabels).
- All 14 competencies (C-01..C-14) consistent across sections; one Section 3, one Section 4.
- Crosswalk Integrity Protocol honored: Korn Ferry and Spencer Stuart mapped to public structure only, mostly [Inferred], with 7 honest "no public basis" cells; no proprietary content reproduced.

## [UNVERIFIED] items to confirm before Board / CEO / CFO use (40 tags total; the load-bearing ones)
1. EU AI Act high-risk timeline: the deferral to 2 December 2027 (Annex III) and 2 August 2028 (Annex I) comes from the Digital Omnibus, a PROVISIONAL Council and Parliament agreement dated 7 May 2026, not yet adopted in the Official Journal. Confirm the final text before planning to it.
2. Benchmark figures are directional and self-reported: cloud waste (~27-32%), IT spend as a percent of revenue, and the run/grow/transform split. Confirm exact numbers against the current cited report.
3. Most Section 7 metric benchmark ranges are organization-specific and tagged [UNVERIFIED] where no single public benchmark exists; set your own targets.
4. Crosswalk Tables A and B (Korn Ferry, Spencer Stuart) are largely [Inferred]; validate against the licensed instruments before quoting.
5. ITIL 4 is current, but a next generation is emerging; confirm before certification decisions.
6. UK and APAC regulatory specifics are directional; localize per jurisdiction.

## Notable corrections made during the run (against stale common knowledge)
- ISO/IEC 38500 is the 2024 edition (not 2015).
- SFIA 9 (Oct 2024) is current; no SFIA 10.
- TBM Taxonomy is v5.0.1; the TBM Council did NOT merge into the FinOps Foundation.
- EU AI Act high-risk dates deferred by the Digital Omnibus (see item 1).

## Spine + tools migration (2026-05-30)

The cio framework was migrated to the config-driven `tools/competency_tools` package (Plan 1a). The `output/` parts above remain the canonical board deliverables; this section records how they are now produced and verified.

### What changed
- Added `cio-framework/role.yaml` (run-config), `cio-framework/spine/{sources,kpi-registry,competencies}.yaml` (structured YAML spine), and `cio-framework/prose/*.md` (manifest-free section drafts, citations rewritten from numeric `[n]` to stable source keys `[key]`).
- The three `output/` parts are now **rendered** (not assembled from `_scratch` drafts) via the `tools/competency_tools` package. Citations are keyed in prose/spine and numbered at render time, reproducing the committed [1]..[49] bibliography.

### Commands (run from `tools/`)
```
python3 -m competency_tools.cli render   cio   # render output/ from spine + prose
python3 -m competency_tools.cli audit    cio   # config-driven integrity audit
python3 -m competency_tools.cli validate cio   # schema validation of spine YAML
```
Or via the Makefile: `make render ROLE=cio`, `make audit ROLE=cio`, `make check ROLE=cio`.

### Mechanical oracle results
- **Rendered output byte-identical** to the prior committed output (`git diff` on the three part files: empty).
- **`audit cio`**: PASS.
- **`_kpicheck.py`** (legacy tight binder): PASS — 0 mislabels across all 31 KPI bindings.
- **`_audit.py` CHECK-5** (legacy swap heuristic): 21 adjacency false positives. These are a ±22-char adjacency heuristic tripped by competency prose listing KPIs in sequence — inherent to the committed reference text, not a regression, and confirmed not-real by the tight binder. This heuristic was never the orchestrator's gate.

### What is deferred (not yet built)
- **Capability layer** (`capability-library.yaml`, `maps_to` fields, `capabilities validate` command) — Plan 1b.
- **Prompt engine** (core + delta prompts) and regenerating `_shared/*.md` contract views from the spine — Plan 1c. The `_shared/*.md` files are intentionally untouched; they hold orchestration metadata the spine does not yet replicate.
- **Tight KPI-binding check** consolidated into the config-driven `audit.py` (currently backstopped by the legacy `_kpicheck.py`) — follow-up item.
- **`crosswalks.yaml`** — Phase 2.
- **Other roles** (cto, cpo, ciso, coo) remain in the legacy `_shared/_scratch/output` shape — Phase 2.

### Legacy scripts (retained as migration oracle)
`_assemble.py`, `_audit.py`, `_kpicheck.py`, `_finalcheck.py` are retained as read-only verifiers. Do **not** run `_assemble.py` or `_finalcheck.py` — they re-run the legacy assembler and would overwrite `output/` from the old `_scratch` drafts.
