# CIO Competency Framework — Run Summary (2026-05-29)

## Deliverables (3 files, one report)
- `cio-framework/output/cio-framework-part1-framework-and-crosswalks.md` — Sections 1-4 — 9,580 words
- `cio-framework/output/cio-framework-part2-assessment-and-metrics.md` — Sections 5-7 — 8,111 words
- `cio-framework/output/cio-framework-part3-plans-toolkits-references.md` — Sections 8-14 + Limitations — 5,060 words
- Total: ~22,750 words

## Sources
- 49 verified sources, all live-checked on 2026-05-29. All 49 are cited in-text; zero orphans, zero dangling references, zero fabricated entries. Roughly two-thirds are primary or official (standards bodies, regulators, NIST, ISO, EU).

## Integrity checks (all PASS)
- No forbidden dash codepoints (horizontal bar, figure dash, minus sign) anywhere; output is pure ASCII (em-dash and en-dash are permitted but unused).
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
- **`audit cio`**: PASS — now includes the tight KPI phrase→`M-id` binding check, driven by the spine's per-metric `binding_phrase` (issue #7).
- **`_kpicheck.py`** (legacy tight binder): PASS — 0 mislabels across all 31 KPI bindings; retained only as a redundant cross-check (the config-driven `audit` reproduces it exactly: 111 bindings, 0 mislabels).
- **`_audit.py` CHECK-5** (legacy swap heuristic): 21 adjacency false positives. These are a ±22-char adjacency heuristic tripped by competency prose listing KPIs in sequence — inherent to the committed reference text, not a regression, and confirmed not-real by the tight binder. This heuristic was never the orchestrator's gate.

### What is deferred (not yet built)
- **`crosswalks.yaml`** — DONE (issue #8); see the crosswalk-spine section below.
- **Other roles** (cto, cpo, ciso, coo) remain in the legacy `_shared/_scratch/output` shape — Phase 2.

(Resolved in Plan 1c: the prompt engine and `_shared/*.md` regeneration — see the section below. Resolved in issue #7: the tight KPI-binding check is now consolidated into the config-driven `audit`, driven by the spine registry. Resolved in issue #8: `crosswalks.yaml` is populated and Section 4 renders from it — see the crosswalk-spine section below.)

### Legacy scripts (retained as migration oracle)
`_assemble.py`, `_audit.py`, `_kpicheck.py`, `_finalcheck.py` are retained as read-only verifiers. Do **not** run `_assemble.py` or `_finalcheck.py` — they re-run the legacy assembler and would overwrite `output/` from the old `_scratch` drafts.

## Capability layer (2026-05-30, Plan 1b)

The role-agnostic capability layer was added at `capabilities/`. **The cio board deliverables above are unchanged** — `render cio` remains byte-identical (`maps_to` is never rendered), and `audit cio` still PASSes (now including a `CAP-*` containment scan of `_shared/*.md`).

- **Library:** `capabilities/capability-library.yaml`, `status: provisional` — 31 capabilities clustered from the five roles' 70 competencies; every capability `seeded_by` ≥2 distinct roles; all 70 competencies covered (A9); no capability name is a 1:1 rename of a single seed (A4). cio `maps_to` authored on all 14 competencies (23 distinct active capabilities).
- **`capabilities validate cio`:** PASS (provisional); Tier A (A1–A9) enforced, Tier B listed DEFERRED. `--promote` FAILS (gated until other roles migrate in Phase 2).
- **SFIA anchors (license-restricted):** only bare SFIA 9 codes are committed, plus the checksummed receipt `capabilities/anchors-attestation.yaml`. `verify-anchors` was run locally against the licensed export — export `SFIA_9_2025-02-27.ttl`, sha256 `0a09796c033933d6494348e62f98fd14d32752dcfa8323b538f5f50fbbcdb734`, verified 2026-05-30 (147 SFIA skills in the export; 58 anchored). The licensed export lives in the **gitignored** `capabilities/_sfia-licensed/` and is never committed; CI does not run `verify-anchors`.
- **O\*NET anchors (public domain):** O\*NET 30.3 Content Model Reference pinned under `capabilities/_sources/onet/` (sha256 in `anchors-manifest.yaml`); `capabilities/anchors-onet.yaml` is generated from it. One capability (sourcing/supply chain/vendor) carries O\*NET work-activity anchors for the physical procurement/logistics dimension SFIA does not cover.
- **Surfaced gaps:** zero `unverified` anchors; zero `coverage_exclusions` (every competency is seeded).

## Prompt engine + _shared views (2026-05-30, Plan 1c)

**The cio board deliverables above are unchanged** — `render cio` output stays byte-identical, `audit cio` PASS. Plan 1c finished the two pieces deferred from 1a.

- **Prompt engine (core + delta).** `prompts/cio-framework.md` is now **assembled** by `competency prompt cio` (or `make prompt ROLE=cio`) from `prompts/_engine/core.md` (role-agnostic methodology) + `prompts/_deltas/cio.md` (cio seeds) + `cio-framework/role.yaml` run-config. `prompts/_engine/templates/` carries the spine/contract authoring template and the sub-agent dispatch skeleton. The assembler fails on any unresolved placeholder; the engine proof is structural (equivalent in intent to the prior monolithic prompt), not a byte oracle. Edit the core/delta/role.yaml, not the assembled file.
- **_shared views rendered from the spine.** `render cio` now also regenerates `_shared/{competencies,kpi-registry,sources}.md` from the spine rows + the `contract_views` chrome in `role.yaml` (preambles + the orchestration metadata the spine does not hold: Section-3 agent assignments, overlap-resolution summary, KPI worked-examples note, orchestrator source NOTES). `competencies.md` and `kpi-registry.md` regenerate byte-identical to the prior committed files; `sources.md` now carries the canonical (terser, more current — e.g., NACD 5th edition 2026) spine ref-notes while preserving the integrity rules, DORA disambiguation, and orchestrator NOTES verbatim. `_shared/style.md` remains hand-written.
- **Containment held:** the audit's CAP-* containment scan covers the regenerated `_shared/*.md`; no capability id leaks into the contract views.
- **Spine fix:** quoted seven `provenance: "Absorbs candidate #N."` values in `spine/competencies.yaml` (a bare `#` was parsed as a YAML comment, silently dropping the candidate number); output parts are unaffected.
- **Verification:** full pytest + ruff green; `render cio` then `git diff` on the three `output/` parts is empty.

## Crosswalk spine + Section 4 render (2026-05-30, issue #8)

**The cio board deliverables above are unchanged** — `render cio` output stays byte-identical, `audit cio` PASS. This finishes the Phase-1a `crosswalks.yaml` deferral: Section 4 is now a rendered view of structured data, not a prose file.

- **`cio-framework/spine/crosswalks.yaml`** holds the four crosswalk tables (Korn Ferry, Spencer Stuart, Gartner, open standards) as structured cells `{competency, target, note, confidence, basis, source_key}` (spec §3.5) plus the author-voice chrome (intro, integrity protocol, closing, and per-table title/preamble/load-bearing). `basis: none` is the honest "no public basis" cell. This is the same "rows + chrome co-located in one YAML" shape `sources.yaml` uses for the §14 intro.
- **Section 4 renders from the spine.** `role.yaml` part 1 now lists the generated token `§4:crosswalks` (sibling to `§14:generated`) in place of the `section4-crosswalks` prose slice; `prose/section4-crosswalks.md` was deleted. Competency labels are looked up from `spine/competencies.yaml`, so a crosswalk row cannot drift from the competency spine. Citation keys map to numbers through the existing render pass; `Medium` abbreviates to `Med` per the protocol.
- **Crosswalk Integrity Protocol preserved verbatim:** the structuring relocates the committed prose into YAML, it does not re-author it. Gated families (A/B/C) still map to public structure only, tagged `[Public-documented]`/`[Inferred]`, with the 7 "no public basis" cells intact; no proprietary content was added.
- **Oracle + checks:** `render cio` then `git diff` on the three `output/` parts is **empty** (Section 4 byte-identical). `audit cio` PASS. New `validate cio` crosswalk checks: every cell resolves to a competency, every mapped cell carries confidence + a basis tag, every `source_key`/inline citation resolves, each table covers all 14 competencies exactly once. Full pytest (85) + ruff green.
