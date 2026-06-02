# Author the CAIO framework natively + fold it into the capability layer

**Status:** Design — approved approach (phased PRs; author the prompt-delta now), pending spec review
**Date:** 2026-06-01
**Resolves:** issue #9 remaining scope — "Native caio authoring" + "caio capability-layer integration" (the QA pipeline half was delivered in #30)
**Precedent:** foundation spec `2026-05-31-phase2-foundation-and-migration-design.md` (the spine/prose/`role.yaml` shape + the round-2 config generalizations); `2026-06-01-structure-crosswalks-design.md` (§4 from `spine/crosswalks.yaml`, "role #6 … inherits the canonical defaults"); the capability-layer spec `2026-05-30-capability-layer-design.md`; the prompt engine (Plan 1c, `prompts/_engine/core.md` + `prompts/_deltas/cio.md`)
**Scope:** one new role (`caio`), authored — not migrated — into the existing data shape, plus the bounded tooling generalizations the role's divergences force, plus its capability-layer integration and its prompt-delta.

---

## 1. Problem

Five roles (cio, coo, cto, cpo, ciso) live on the data shape: `role.yaml` + `spine/*.yaml` + `prose/*.md`, rendered by `tools/competency_tools`, certified by `audit`/`validate`, clustered into the capability library. **caio (Chief AI Officer) is absent.** Its only artifact is the frozen-legacy monolithic `prompts/caio-framework.md`. Unlike the four Phase-2 migrations — which *structured existing output* — caio **has no output**: authoring it natively proves the *generation* path, not just the *migration* path.

caio is the **most structurally divergent** of the six roles. Its divergences (from the legacy prompt's OUTPUT SPEC) are:

1. **15 output sections**, not 14 — an extra **§2 "Role Definition, Archetypes, Scope and Boundary Map"** locked *before* competencies because the role is contested. Everything downstream renumbers: competency tables **§4** (others §3), crosswalks **§5** (§4), KPI library **§8** (§7), References **§15** (§14).
2. A **6th `_shared/` contract** — `role-definition.md` — that no other role has.
3. **Archetypes** (governance-led / value-led / build-led / consolidated CDAO variant), like cto (`A-01..A-04`) and coo (`A-01..A-07`).
4. A per-metric **maturity tag** (`Established` / `Emerging` / `Proxy`) the KPI schema lacks — many AI-value metrics are not yet standardized.
5. **Volatility flagging** (`[Volatile - verified <month YYYY>, reverify before use]`) and `[UNVERIFIED]`, and **standards-led crosswalks**: Table D (NIST AI RMF, ISO/IEC 42001, EU AI Act, OECD, OWASP, MITRE ATLAS) carries the evidentiary weight; the search-firm tables (A–C) are thinner, with an explicit emergence caveat.

### 1.1 What "resolved" means (acceptance)

- `render caio`, `audit caio`, `validate caio`, `capabilities validate` (Tier-B, caio included), and `prompt caio` all clean.
- The library stays `status: stable` with **6** seeding roles; A9 full-corpus coverage extends to caio's competencies.
- **Regression gate:** the five existing roles' rendered `output/` + `_shared/` views, and cio's assembled `prompts/cio-framework.md`, stay **byte-identical** (`git status --porcelain` empty after re-render/re-assemble). Verified-green baseline at design time: 212 tests pass; all five roles render zero-drift, audit + validate PASS; `capabilities validate cio` → PASS (stable); Tier B enforced.
- CLAUDE.md, a `caio-framework/output/_RUN-SUMMARY.md`, and issue #9 updated in the same work.

### 1.2 The integrity constraint (non-negotiable)

caio's content is **generated**, so the framework's own rule governs every citation: never fabricate a URL, date, or statistic; verify each AI-standard version, regulation status, regulatory date, credential, and benchmark figure live against a primary source, or tag it `[UNVERIFIED - confirm before use]`. This role is uniquely exposed to recycled/inflated stats (CAIO prevalence, adoption) — cite the primary survey with sample + date and prefer a cited range over a point estimate.

---

## 2. Architecture: two PRs, the second atomic

A hard coupling sets the phase boundary. The capability checks derive the corpus from a hard-coded `ROLES` tuple; the moment `caio` joins it, **A7** (re-verify every seed against the role's spine) and **A9** (every competency covered by some `seeded_by` or an exclusion) demand caio's spine *and* its library seeds exist — or `capabilities validate` fails. caio therefore cannot be half-added across PRs.

- **PR 1 — Tooling foundation (pure code; no caio artifacts; backward-compatible).** Every change is additive with a default that preserves the five roles + cio's prompt byte-for-byte. caio is **not** added to `ROLES`/`_role_maps` here (that would break A9 with no caio spine yet). Exercised against a synthetic divergent-role fixture + the byte-identical regression on the real five.
- **PR 2 — caio, as one atomic unit.** Spine + prose + `role.yaml` + the prompt-delta + the `ROLES`/library/`maps_to` capability wiring + docs, landing together. After PR 2: caio renders/audits/validates/prompts clean **and** `capabilities validate` passes Tier-B with caio included. This is the "complete atomic unit" the repo's staleness rule requires.

This mirrors the Phase-2 history exactly: foundation PRs (#16/#18) were code; the per-role migrations (#19/#20/#22/#23) were data. caio differs only in that its data PR also *authors* (not migrates) the content and carries the new tooling's first real exercise.

---

## 3. PR 1 — Tooling foundation

Each item names the seam (mapped during design) and the default that preserves the byte oracle.

### 3.1 KPI maturity tag (`models.py`, `shared_views.py`)
Add optional `maturity: str = ""` to the `Metric` dataclass (after `binding_phrase`). The loader does `Metric(**m)` so the YAML key passes through; the `= ""` default means the five existing registries (no `maturity:`) load unchanged. Render a **Maturity** column in `_shared/kpi-registry.md` (`render_kpi_view`) **only when at least one metric in the registry carries a non-empty maturity** — so the five existing views are byte-identical and caio's gains the column. Add a light validator (in `validate`) that a present `maturity` ∈ {`Established`, `Emerging`, `Proxy`}. The §8 prose expansion also states each metric's maturity (authored, not rendered).

### 3.2 Generalized part tokens (`render.py`)
The token dispatch matches the literals `"§4:crosswalks"` and `"§14:generated"`. Generalize to parse `§<N>:crosswalks` and `§<N>:generated` for any integer `N` (regex on the token), so caio's `§5:crosswalks` and `§15:generated` work. `§4`/`§14` still match — five roles unchanged. The section number is display-only chrome carried by the role's `crosswalks.section_heading` / `references.section_heading`; the token's `N` is not otherwise semantically load-bearing.

### 3.3 Config-driven audit section numbers (`audit.py`, `config.py`)
`audit` hard-codes `slice_section(7, …)` (KPI definitions) and `slice_section(14, …)` (References). Add optional `role.yaml` keys — `kpi_section: 7` and `references_section: 14` as defaults on `RoleConfig` — and read them in the audit. caio sets `8` / `15`. Defaults preserve the five roles.

### 3.4 Sixth `_shared/` view: `role-definition.md` (`shared_views.py`, `config.py`)
`write_shared_views` builds a fixed three-view dict (+ optional archetypes). Add a `render_role_definition_view` and emit `_shared/role-definition.md` **only when** the role declares it (a `role.yaml` signal, e.g. a `contract_views.role_definition` block / a `role_definition:` spine reference). The view binds the locked role definition + the archetype roster the §2 author inherits. No existing role declares it → no existing role gains the file.

### 3.5 Prompt-engine generalization for a divergent section structure (`prompt_engine.py`, `core.md`)
The core's OUTPUT SPEC is monolithic 14-section prose with inline numbering; the Step 1 `_shared`-contracts enumeration is likewise hard-coded. To let a role diverge **without** disturbing cio's byte-identical assembly:
- Make the OUTPUT SPEC **delta-overridable**: if the delta supplies an `output_spec` block, the core uses it; otherwise the core keeps its built-in 14-section default. (cio supplies none → identical output. caio supplies its 15-section spec.) Equivalent treatment for the `_shared`-contracts enumeration (`shared_contracts` override) and a `section_count` cfg token.
- The delta blocks that inject into numbered positions (`operating_model`, `sector_geo`, `failure_modes`) are already delta-controlled; caio's delta carries its own numbering.
- **Regression test:** `prompt cio` reproduces the committed `prompts/cio-framework.md` byte-for-byte; a synthetic 15-section role fixture proves the override path assembles.

> Mechanism note: the exact splice (override-block vs. token) is a writing-plans decision; the **requirement** is "a divergent role supplies its own section scaffold; cio stays byte-identical."

> **Known gap (deferred to PR 2).** The `output_spec` override covers the OUTPUT SPEC and the `shared_contracts` override covers **Step 1's** per-contract list (L31–37), but two kinds of literal in the core's **methodology prose** remain hard-coded *outside* any override region: (a) **section-number cross-references** — the "one report" integrity rule (`core.md` ~L27: "Part 2, Section 7"), the Step 3/4 reconciliation (~L40–41: "Section 14"), and the de-dup-by-reference rule (~L67: "Section 7" / "Section 12"); and (b) the **Step 2 sub-agent contract-handoff count** (~L38: "Give each agent the four `_shared/` contracts"), which the `shared_contracts` override does *not* reach. For cio all of these are correct (KPI §7, References §14, failure modes §12, four contracts), so PR 1 stays byte-identical; but caio's §8/§15/§13 numbering — and its **fifth** contract (`role-definition.md`) — would make those lines contradict caio's overridden output spec / contract enumeration (the Section 2 scope and archetype guidance could be locked in Step 1 yet omitted from the parallel agents' inputs). **PR 2 parameterizes them as `cfg` tokens** (`Section {{cfg.kpi_section}}` / `{{cfg.references_section}}` + a failure-modes section token + a contract-count/list token, defaulting to cio's 7/14/12 and "four") when caio's full section map is concrete — keeping the byte oracle green. Surfaced in the PR #37 review (Codex).

### 3.6 What PR 1 does *not* touch
`ROLES`/`_role_maps` (would break A9), the capability library, and any caio file. The `competency_sources.py` `len(comps) != 14` invariant is left as-is — **caio is authored with exactly 14 competencies** (within the legacy's 12–14 target), so the invariant never trips.

---

## 4. PR 2 — caio framework, capability integration, and delta (atomic)

### 4.1 Content generation method (the dominant effort)
The repo's contract-first → fan-out → reconcile pipeline, writing the new shape:
1. **Lock contracts (orchestrator, live web research).** Verify every framework version, regulation status/date (EU AI Act phased dates + Digital Omnibus deferral status; OMB M-25-21/22 + EO 14179), OWASP LLM/Agentic + MITRE ATLAS version/counts, credential body-of-knowledge (IAPP AIGP, ISACA AAISM/AAIA, ISO 42001 tracks, ISC2), and benchmark (McKinsey, Deloitte, IBM IBV prevalence, Gartner, Stanford HAI) against a primary source. Author `spine/sources.yaml` (each with verified URL + dates + `claim_anchor` where it publishes a figure), then `spine/{kpi-registry (with maturity), competencies (14, 4 domains, archetype weightings, maps_to), archetypes (A-01..A-04), crosswalks (Tables A–D, D first/heaviest)}.yaml`.
2. **Fan out** ~6 parallel opus sub-agents (the legacy prompt's A–F split), each given the locked contracts + one assignment, drafting `prose/*.md`, citing only locked sources, tagging `[Volatile]`/`[UNVERIFIED]`, returning only a manifest.
3. **Reconcile.** Number any `[NEW-n]` sources into `sources.yaml`, render, audit, validate, fix until clean; write the Limitations note + `_RUN-SUMMARY.md`.

*Alternative considered:* single-author sequential drafting — rejected as slower and off the house pattern; the contract-first lock is what stops parallel agents from diverging.

### 4.2 `role.yaml` (caio specifics)
`citation_style: numeric`; `competency_range: C-01..C-14`; `kpi_range` per the registry (20–30 metrics); `kpi_section: 8`; `references_section: 15`; three `parts` (§1–5 / §6–8 / §9–15 + Limitations) with the `§5:crosswalks` and `§15:generated` tokens; `archetypes: {view: role_definition}` (the roster folds into `_shared/role-definition.md` — no standalone `archetypes.md`, matching the 6th-contract design in §3.4); `crosswalks:` mostly canonical defaults (generated tag builder; role #6 sets none of the *format* knobs) **except `section_heading: "## Section 5. Crosswalk Tables"`** — the `§5:crosswalks` token number is display-only, so without this override the heading falls back to the default `## Section 4. Crosswalk Tables` inside the §5 slot; `references.section_heading: "## 15) References"`; `contract_views` including the new `role_definition` chrome; `forbidden_dashes` as standard.
- **Term rules.** Encode as `term_rules` only bans that cannot false-fire. Bare "CAIO" and bare "AI governance" are *too pervasive* to hard-ban (exactly how cto leaves Platform/Architecture-sense as soft prose, not a containment rule) → they stay **style/delta guidance**, not mechanical rules. Any cleanly-bannable disambiguation (if one survives authoring) goes in `term_rules`; otherwise the list is empty.

### 4.3 Prompt-delta (`prompts/_deltas/caio.md`)
Author the delta now (user-approved). It ports the legacy `prompts/caio-framework.md` into the engine's `<!-- BLOCK: name -->` structure — the 12 standard blocks (`fanout`, `role_integrity`, `persona`, `objective`, `context`, `operating_constraints_extra`, `source_seed`, `competency_candidates`, `crosswalk_targets`, `operating_model`, `sector_geo`, `failure_modes`) **plus** the divergent-structure overrides from §3.5 (`output_spec` for the 15-section spec; `shared_contracts` for the 5-contract enumeration). `role_integrity` carries the role-scope / AI-governance-sense / volatility rules. `crosswalk_targets` puts **Table D first**. After this, `prompts/caio-framework.md` is the *generated* assembly (`prompt caio`), no longer hand-edited.

### 4.4 Capability integration
- Add `"caio"` to `ROLES` (`competency_sources.py`) and the `_role_maps` tuple (`cli.py`); update `test_unknown_role_raises` to use a different unknown string.
- Author `maps_to: [CAP-…]` on each caio competency in its spine.
- Fold caio into the library's `seeded_by`: **default = map-up** — caio's 14 competencies attach as additional seeders on existing capabilities (CAP-responsible-ai-ethics, CAP-governance-compliance, CAP-risk-internal-control, CAP-ai-ml-productization, CAP-data-management, CAP-data-security-privacy, CAP-application-security / CAP-threat-security-operations, CAP-innovation-emerging-tech, CAP-strategy-roadmapping, CAP-stakeholder-influence, CAP-talent-workforce, CAP-financial-value, …). This strengthens multi-role seeding and keeps A2's [30,60] count.
- **Mint a new `CAP-*` only if** a caio competency has no defensible existing home **and** a second existing role (cto/cpo/ciso) genuinely seeds it **and** it anchors to an **already-attested** SFIA code (AIDE/GOVN/BURM/DATM/MLNG…) or a public-domain O\*NET element — so the SFIA license stays out of the loop and `anchors-attestation.yaml` needs no refresh. Expected new caps: **0–1**.
- Each new `seeded_by` name must be the **exact** caio spine competency name (A7 normalizes but verifies). Re-run `capabilities validate` (Tier-B auto-enforced; B1: caio maps ≥5 distinct caps; B2 unaffected; B4: no unanchored cap).
- `build_library.py`'s `DESIGN` list gains caio's seeds **if** the library is regenerated through it; otherwise edit `capability-library.yaml` directly and keep `DESIGN` in sync. (Do not casually re-run `build_library.py` — it overwrites the curated YAML.)

### 4.5 Docs
CLAUDE.md (caio paragraph alongside the five roles; note the 15-section/§2/role-definition/maturity-tag divergences and that caio is the first role authored — not migrated — natively, and the second on the prompt engine after cio); `caio-framework/output/_RUN-SUMMARY.md`; issue #9 closing comment.

---

## 5. Key decisions (defaults; flagged for spec review)

| Decision | Choice | Why |
|---|---|---|
| Competency count | **exactly 14** | within legacy 12–14; leaves the `!= 14` corpus invariant untouched |
| Archetypes | **A-01..A-04, `role_definition` view** | the roster folds into the 6th contract `role-definition.md` (§3.4/§4.2); no standalone `archetypes.md` |
| Citations | **numeric `[n]`** | legacy caio uses footnote `[1],[2]` |
| Maturity tag | **first-class optional `Metric` field** | the issue's named schema gap; renders only when present |
| Bare-term bans | **soft prose, not `term_rules`** | "CAIO"/"AI governance" too pervasive to hard-ban without false-failing |
| New capabilities | **map-up default; mint 0–1 max, attested anchors only** | satisfies A1/A2/A9/B4 without the SFIA license |
| Prompt-delta | **authored now** (user-approved) | caio becomes 2nd role on the engine; forces the divergent-structure generalization |

---

## 6. Risks & mitigations

- **Prompt-engine generalization** is the trickiest code. Mitigation: cio-byte-identical regression test + synthetic 15-section fixture; keep the override additive (no edit to cio's delta semantics).
- **A9/ROLES coupling** could strand `capabilities validate` red between PRs. Mitigation: caio is atomic in PR 2; `ROLES` changes land with the spine + seeds.
- **Content scale** (~15K board-ready words + live verification) is large/token-intensive. Mitigation: the parallel fan-out; the locked-contract step front-loads verification once.
- **Live-fact volatility** (EU AI Act dates, OWASP/ATLAS counts, prevalence). Mitigation: `[Volatile]`/`[UNVERIFIED]` tags + the existing follow-up research-QA agent (#30) can re-verify caio post-authoring (optional proof pass).
- **New-cap SFIA dependency.** Mitigation: the map-up default + the "already-attested anchor only" gate keep the license out of CI/PR 2.

## 7. Testing

- **PR 1:** new unit tests for the maturity field/column, generalized tokens, config-driven audit sections, the role-definition view, and the prompt-engine override path (synthetic fixture). The whole suite green; the five roles re-render to zero diff; `prompt cio` byte-identical.
- **PR 2:** `render/audit/validate/prompt caio` clean; `capabilities validate` Tier-B PASS with caio; the five roles still zero-diff; suite green; `test_each_role_has_14_competencies` now includes caio.

## 8. Out of scope

- Migrating coo/cto/cpo/ciso onto the prompt engine (they keep frozen-legacy monolithic prompts; their deltas remain deferred).
- Unifying the five roles' legacy §4/citation styles (a separate post-Phase-2 effort).
- Re-running `build_library.py` to regenerate the whole library from scratch (edit-in-place + keep `DESIGN` in sync instead).
