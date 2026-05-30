# Capability Layer — Plan 1b Design Spec

- **Date:** 2026-05-30
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Scope:** **Plan 1b only** — the lightweight, versioned capability layer: cluster the five roles' competencies into a role-agnostic `capability-library.yaml`, anchor each capability to SFIA 9 (O\*NET fallback), author cio's binary `maps_to`, and add a status-aware `capabilities validate` command enforcing Tier A. Out of scope: migrating cto/cpo/ciso/coo into spine form, authoring their `maps_to`, the Tier-B promotion to `stable`, and the personal layer (all Phase 2 / issue #9).
- **Builds on:**
  - `docs/superpowers/specs/2026-05-30-data-model-and-prompt-engine-design.md` — the approved Phase-1 design. **This document refines §3.6 (capability schema) and makes §3.8 (the two-tier validation contract) concrete.** §1, §3.8, and §H are locked and not relitigated.
  - `docs/superpowers/plans/2026-05-30-phase1a-tools-spine-render-oracle.md` — the Plan 1a build that this layers on (the `tools/competency_tools` package, the cio spine, the render oracle).
  - GitHub issue #5 (scope + acceptance) and #9 (the Phase-2 work this blocks).
  - `CLAUDE.md` + `cio-framework/_shared/style.md` — integrity rules (binding).

---

## 1. Locked decisions (from the brief §1 / spec §3.8 / §H — not relitigated)

- Lightweight, **versioned** capability layer: ~30–60 role-agnostic capabilities; each role competency tags capabilities via **binary** `maps_to` (weights deferred to v2).
- Anchor = **SFIA 9 primary**; **O\*NET** only for non-IT/operations capabilities (COO) SFIA covers poorly.
- **Two-tier validation (§3.8).** Tier A (provable now from clustering provenance) is enforced this plan; Tier B (per-role authored-`maps_to` counts + `provisional → stable` promotion) is gated to Phase 2 / #9.
- **CAP-\* IDs are immutable from creation** (append-only). A rejected/split/merged capability is **superseded** (`state: superseded` + `superseded_by`) with an entry in the append-only `migrations` log — never renumbered or reused.
- Library ships **`status: provisional`**. The personal layer is **not** built here and must bind only to a `stable` library.

## 2. Resolved this session (the four genuinely-open 1b decisions)

| Decision | Resolution |
|---|---|
| **Clustering corpus** | The **five roles that have competency lists**: cio (from `cio-framework/spine/competencies.yaml`) + cto/cpo/ciso/coo (from `<role>-framework/_shared/competencies.md`) = **70 competencies** (14 each). CAIO is *not* clustered — it exists only as a master prompt (`prompts/caio-framework.md`) and is Phase-2 native authoring (#9). The spec's "six roles" is five-with-lists; the ≥2-role existence check works fine at five. |
| **Clustering methodology** | **Bottom-up affinity clustering, validated top-down against SFIA 9.** Cluster the 70 competencies into ~30–60 capabilities, then anchor + reconcile against the SFIA 9 taxonomy (catch over-merges and over-splits). Not a wholesale top-down derivation — SFIA is the validation lens, not the scaffold (it is IT-centric and misses ops/leadership). |
| **Anchoring depth** | A **list of 1–3 verified SFIA 9 skill codes** per capability (primary first); **O\*NET** for ops/leadership gaps; an explicit **`[UNVERIFIED]` / no-clean-anchor tag** when neither fits. Every code verified live; none invented. Codes are not self-attested: they resolve against anchor registries (SFIA 9 catalogue + O\*NET used-elements) that are themselves **reproducibly generated from checksummed, re-downloadable authoritative exports** — regeneration-equality and per-export checksums are enforced, so a code can't be faked by editing a YAML (§4a, §5 A3+A8). |
| **Provenance capture + "no 1:1 rename"** | Read the five lists **in place** (no spine migration). Each capability's `seeded_by[]` stores `{role, competency, name}` so the library is self-documenting. The stored name is **not** trusted: the validator re-derives `(role, C-id, name)` from the source files and asserts every seed matches (role known, C-id exists, name matches after normalization) — `seeded_by` is a **checked mirror**, not a self-attested claim (§5 A7). **No-rename** = `seeded_by` spans ≥2 *distinct* roles **AND** the capability `name` is not the verbatim name of any single seed. |

---

## 3. Clustering methodology (the build's core judgement work)

A five-step pipeline over the 70 competencies:

1. **Extract** `(role, C-id, name, one-line definition)` for all 70 competencies from the five sources, parsing each format in place via a small reusable reader (`competency_sources.py`, §6) with a per-role extractor:
   - cio — `cio-framework/spine/competencies.yaml` (structured: `id`, `name`, `definition`).
   - cto, cpo, coo — `_shared/competencies.md` markdown tables (columns differ; coo embeds archetype/KPI columns).
   - ciso — `_shared/competencies.md` markdown bullet list (`**C-NN Name** — definition`).
   No intermediate normalized file is created (this is read-only extraction, **not** a spine migration); the extraction feeds clustering directly and the result is recorded as `seeded_by` provenance in the library. **The same reader is the validation oracle** — `capabilities validate` re-runs it to verify every `seeded_by` entry against the live source files (§5 A7), so the reader is needed regardless and stored seed names can never drift unnoticed.

2. **Affinity-cluster** the 70 into candidate capabilities. The corpus has three strata:
   - **Cross-cutting executive** (seeded by 4–5 roles): strategy & roadmapping; stakeholder influence & executive communication; financial/economic management; talent, culture & org design; governance & regulatory fluency; risk & resilience; data/AI enablement; transformation & innovation.
   - **Domain** (seeded by 2–3 roles): enterprise/solution architecture; cloud, platform & infrastructure; software delivery performance; service management & operational excellence; sourcing, vendor & supply chain; threat & security operations; operating-model & shared-services design.
   - **Role-unique** competencies (see step 3).

3. **Role-unique competencies do not spawn 1-role capabilities.** A competency with no cross-role twin (e.g. CPO product discovery/UX craft, COO EHS/safety, COO CEO-partnership/second-in-command, CISO detection engineering) **`maps_to` a broader shared capability** rather than minting a single-role capability. Examples: COO EHS → "Operational risk & compliance"; COO CEO-partnership/second-in-command → the cross-cutting "Stakeholder influence & executive communication" capability (no separate 1-role capability); CISO detection engineering → a shared "Threat & security operations" capability (with cio C-12 / cto C-09). The capability layer holds only abstractions ≥2 roles seed; the role-specific detail stays in the role's competency. This is what simultaneously (a) keeps every capability ≥2-role, (b) bounds the count to ~30–45, and (c) honors "no 1:1 rename."

4. **SFIA 9 top-down validation pass** — the reconciliation that makes the result defensible:
   - **Anchor** each candidate capability to SFIA 9 skill(s), verified live at `sfia-online.org` (and O\*NET where SFIA misses).
   - **Over-merge check:** sweep the SFIA 9 categories; if the corpus clearly exercises a SFIA skill area that no capability represents, split a capability out.
   - **Over-split check:** if two candidate capabilities collapse onto the same single SFIA skill with no distinguishing seed set, merge or re-scope them.
   - Adjust the clusters; re-record `seeded_by`.

5. **Author cio `maps_to`** (binary) in `cio-framework/spine/competencies.yaml`: every cio competency maps to ≥1 active CAP-\*; cio maps to **≥5** distinct capabilities overall; every target resolves to an `active` capability.

**Target count.** The ≥2-role constraint is self-limiting: only themes ≥2 roles share become capabilities. Expected outcome ~30–45, comfortably inside the [30, 60] band. If clustering yields <30, that signals over-merging (re-run step 4's over-merge check); >60 signals role-unique competencies leaking into the library (re-run step 3).

---

## 4. `capability-library.yaml` schema (refines spec §3.6)

```yaml
status: provisional            # LIBRARY COVERAGE/validation state, NOT ID churn (§3.8).
                               # `stable` only after the Tier-B gate + a complete migrations map.
capabilities:
  - id: CAP-strategy-translation   # immutable from creation; never renumbered/reused (§3.8).
    state: active                  # active | superseded
    name: Strategy translation and roadmapping
    definition: Convert enterprise or functional strategy into a sequenced, owned delivery roadmap and set of bets.
    anchor:
      sfia9: ["<verified-sfia9-code>"]   # VERIFIED SFIA 9 codes, primary first; [] if none. Each must resolve to the pinned catalogue (A3). Never invented.
      onet: null                   # O*NET element id(s) for ops/leadership gaps; each must resolve to the O*NET registry; null if SFIA suffices.
      status: anchored             # anchored | unverified  (must be consistent with whether resolved codes are present — A3)
      note: ""                     # rationale; REQUIRED when status: unverified or when an O*NET element is used
    seeded_by:                     # clustering provenance, re-verified against source files each run (A7). >=2 distinct roles (A1).
      - { role: cio, competency: C-01, name: Enterprise Technology Strategy and Roadmapping }
      - { role: cto, competency: C-01, name: Technology Vision, Strategy and Bets }
      - { role: cpo, competency: C-01, name: Product Vision and Strategy }
      # ... >=2 distinct roles ...
  # supersede instead of renumber:
  # - id: CAP-old-x
  #     state: superseded
  #     superseded_by: [CAP-new-a, CAP-new-b]   # split; or a single ID for rename/merge
  #     seeded_by: [...]                          # retained for resolvability
migrations: []   # append-only alias log: every superseded id -> replacement(s). Complete => eligible to promote.
```

**Two refinements over the spec's §3.6 representative schema** (folded back into §3.6 during staleness):

1. **`seeded_by[].name`** — the source competency's name. Makes the library self-documenting and is the basis of the no-rename lint (A4). It is **not trusted on its own**: A7 re-derives the name from the source file and fails on any mismatch, so it is a checked mirror, not an unverifiable claim.
2. **`anchor.status` (+ `note`)** — promotes the "[UNVERIFIED] / no clean anchor" state from prose to a machine-checkable field, satisfying the gate's "anchored **or** explicitly [UNVERIFIED]" with `status: unverified`.

`id` immutability, `state`, `superseded_by`, and the append-only `migrations` log are exactly as §3.8.

### 4a. Anchor registries — reproducible, checksummed derivatives (closes anchor self-attestation)

A code in `anchor.sfia9`/`anchor.onet` must resolve to a checked-in registry — but a hand-typed registry just **moves** the trust boundary (an invented code could be added to both the library and the registry). So the registries are **generated artifacts, not hand-authored**: each is the deterministic output of a generator run over a **pinned, checksummed authoritative export**, and validation re-checks both the checksum and the regeneration.

Layout under `capabilities/`:

```
capabilities/
  capability-library.yaml
  anchors-sfia9.yaml          # GENERATED — do not hand-edit
  anchors-onet.yaml           # GENERATED — do not hand-edit
  anchors-manifest.yaml       # provenance: per raw export -> source_url, version, accessed, sha256
  _sources/                   # the pinned authoritative raw exports the registries are generated from
    sfia-9-skills.<ext>       #   (committed when redistributable; checksummed in the manifest either way)
    onet-content-model.<ext>
```

```yaml
# capabilities/anchors-manifest.yaml — the provenance record validation checks against.
sources:
  - id: sfia9
    source_url: https://sfia-online.org/en/sfia-9          # authoritative, re-downloadable
    version: "9"
    accessed: 2026-05-30
    raw: _sources/sfia-9-skills.<ext>                       # the pinned export (or retrieval instructions if license-restricted)
    sha256: "<hex>"                                         # bytes of the pinned export; re-downloadable + re-checksummable
    generated: anchors-sfia9.yaml
  - id: onet
    source_url: https://www.onetcenter.org/database.html    # O*NET DB release (public domain)
    version: "O*NET-SOC 2019 / DB <release>"
    accessed: 2026-05-30
    raw: _sources/onet-content-model.<ext>
    sha256: "<hex>"
    generated: anchors-onet.yaml
```

```yaml
# capabilities/anchors-sfia9.yaml (GENERATED). Each entry traces to a row in the pinned export.
generated_from: sfia9          # manifest source id
skills:
  "<SFIA9-CODE>": "<official skill name>"   # produced by build_anchors from the pinned export; none hand-added
```

`anchors-onet.yaml` is generated the same way (an `elements:` list of `{id, title}` filtered to those the library uses, each traceable to the O\*NET export; capability-specific `note`s explaining the SFIA gap stay on the capability's `anchor.note`, not the registry).

**Trust boundary (held tension, not an unbounded regress).** No *offline* check can prove a code exists in SFIA/O\*NET without trusting some committed artifact — and the authoritative sites are not reliably machine-fetchable in CI (the repo's own `sources.yaml` notes such blocking). A8 (below) therefore reduces the trust boundary to its minimal honest form: a **checksummed, re-downloadable authoritative export** plus a **deterministic generator**, with regeneration-equality enforced. Fabricating a code now requires editing the pinned export in a way that breaks the recorded `sha256` (re-downloadable by any reviewer), not just typing a string into a YAML. Anything not traceable to the pinned export is not registry-eligible: the capability uses `status: unverified` + `note` (surfaced loudly by A3), never a silent anchor.

If SFIA's license forbids committing the bulk export, `_sources/sfia-9-skills.*` holds retrieval instructions instead of the bytes; the manifest still records the `sha256` of the expected export and `build_anchors` reads a locally-provided copy, so regeneration-equality is still checkable wherever the export is present and validation **fails loudly** (not silently passes) when it is absent.

---

## 5. `capabilities validate` — concrete checks (makes §3.8 mechanical)

Status-aware, run from `tools/`. In `provisional` mode it enforces **Tier A** and **lists the deferred Tier-B invariants by name** (never silently passing them); in `--promote` / `stable` mode it adds **Tier B** + the migration-map completeness check.

**Tier A — enforced now (non-zero exit on any violation):**

| ID | Check |
|---|---|
| A1 | Every `active` capability is `seeded_by` ≥2 **distinct** roles. |
| A2 | Total `active` capabilities ∈ **[30, 60]**. |
| A3 | **Anchor resolves, not just non-empty.** Every `anchor.sfia9` code is present in `anchors-sfia9.yaml` and every `anchor.onet` id is present in `anchors-onet.yaml`; `anchor.status` is consistent (`anchored` ⟺ ≥1 resolved code present; `unverified` ⟺ no resolved code); a `note` is present whenever `status: unverified` or an O\*NET element is used. Capabilities with `status: unverified` are **counted and listed loudly**, never silently passed. |
| A4 | **No 1:1 rename:** an `active` capability's `name` does not equal (normalized: case/whitespace/punctuation-folded) the `name` of any single one of its seeds. |
| A5 | cio `maps_to`: every target resolves to an `active` CAP-\*; cio maps to **≥5** distinct active capabilities; every cio competency maps to ≥1. |
| A6 | Integrity: CAP-id format (`CAP-[a-z0-9-]+`) + uniqueness; every `superseded` capability has non-empty `superseded_by` **and** a `migrations` entry; no `superseded_by` / `maps_to` reference dangles. |
| A7 | **Seed-source verification (closes provenance self-attestation).** For every `seeded_by` entry, re-derive the competency from the live source file via the `competency_sources` reader and assert: the `role` is one of the five; the `C-id` exists in that role's source; the stored `name` matches the source name under the A4 normalization. Fail on any stale, missing, mismatched, or duplicated seed. `seeded_by` is thus validated against external evidence, not trusted as written. |
| A8 | **Registry provenance (closes anchor-registry self-attestation).** The anchor registries are not trusted as written: (i) every `anchors-manifest.yaml` source records `source_url` + `version` + `accessed` + `sha256`; (ii) where the pinned export is present under `_sources/`, its bytes match the manifest `sha256` **and** re-running `build_anchors` regenerates `anchors-sfia9.yaml`/`anchors-onet.yaml` byte-for-byte (deterministic generation); (iii) every registry entry traces to a row in the pinned export (no hand-added entries). Fail on checksum mismatch, regeneration drift, an untraceable entry, or a missing pinned export. A fabricated code now requires tampering with a re-downloadable, checksummed authoritative export — not editing a YAML. |

**Tier B — printed as DEFERRED in provisional mode; enforced under `--promote`:**

| ID | Check |
|---|---|
| B1 | Every non-cio migrated role's authored `maps_to` is ≥5. |
| B2 | Every `active` capability is reachable from ≥2 roles' **authored** `maps_to` (not just clustering provenance). |
| B3 | `migrations` map complete (every `superseded` id has a replacement entry). |
| — | On B1–B3 passing: promote library `provisional → stable`. |

**`validate <role>` extension (§3.8 / §6):** additionally check every `maps_to` target resolves to an `active` capability, and **refuse to certify the role publishable/stable while its capability library is `provisional`.**

These three guards from §3.8 remain enforced by tooling, not prose:
- **Containment** — `audit <role>` already fails if any `CAP-` token leaks into `output/` or `_shared/*.md` (wired in Plan 1a; verified non-regressing here).
- **External-binding gate** — any surface persisting CAP-\* independently of the corpus (the personal layer) requires `status: stable`; design-only in Phase 1.
- **Promotion contract** — `provisional → stable` requires Tier B **and** a complete `migrations` map.

---

## 6. Tooling

- **New `tools/competency_tools/competency_sources.py`:** the read-only competency reader with a per-role extractor (cio from spine YAML; cto/cpo/coo from markdown tables; ciso from the bullet list). `iter_competencies(role) -> [(C-id, name, definition)]` and a `competency(role, c_id)` lookup. Used both as the clustering input (§3 step 1) and as the **A7 validation oracle**. Tolerant of the locked formats; raises on an unknown role or a malformed source rather than silently returning empty.
- **New `tools/competency_tools/build_anchors.py`:** the deterministic registry generator. Reads each pinned authoritative export under `capabilities/_sources/` (per `anchors-manifest.yaml`) and writes `anchors-sfia9.yaml` / `anchors-onet.yaml`. Pure + idempotent (same export → identical bytes) so A8 can assert regeneration-equality. Also exposes `verify_manifest()` (checksum each pinned export) and `regenerate_matches()` (re-generate in-memory, diff against the committed registry) for the validator to call.
- **New `tools/competency_tools/capabilities.py`:** dataclasses (`Capability`, `Anchor`, `Seed`, `CapabilityLibrary`, anchor-registry + manifest loaders) + `load_library(path)` + `validate_capabilities(library, *, sources, sfia9, onet, manifest, source_dir, role_maps)` returning a structured result (Tier-A failures, Tier-B deferred-or-failures). Injected with the source reader, the two registries, and the manifest/source dir so A3/A7/A8 check external evidence. One responsibility: typed access + status-aware validation.
- **New corpus files** under `capabilities/`: `capability-library.yaml`; the **generated** `anchors-sfia9.yaml` / `anchors-onet.yaml`; `anchors-manifest.yaml` (provenance + checksums); and `_sources/` (the pinned authoritative exports, or retrieval instructions + expected checksum if license-restricted).
- **`cli.py`:** add `capabilities validate [--promote]` (provisional: Tier A + list deferred Tier B; `--promote`: Tier A + Tier B + migrations completeness) and `capabilities build-anchors` (regenerate the registries from `_sources/`). Extend `validate <role>` per §5.
- **`Makefile`:** add `make capabilities` (≙ `capabilities validate cio`) alongside `render` / `audit` / `check`.
- **`tools/README.md`:** document `capabilities validate` / `build-anchors`, the registries, and the manifest/`_sources/` provenance model.
- **TDD throughout:** fixture libraries + a fixture source set + fixture exports/registries/manifest, each tripping exactly one check (1-role capability → A1; 29 or 61 capabilities → A2; code absent from the registry / `anchored` with no resolved code / O\*NET without a note → A3; verbatim rename → A4; cio<5 / dangling target → A5; bad id / dangling supersede → A6; stale-or-fabricated seed name / unknown C-id → A7; tampered checksum / hand-edited registry that fails regeneration / untraceable registry entry → A8), plus a cio integration test that `capabilities validate cio` passes Tier A against the **real** sources + generated registries + manifest and prints the Tier-B deferral.

---

## 7. No-regression gate (must hold before 1b is done — STOP and checkpoint)

- `capability-library.yaml`: ~30–60 active capabilities, `status: provisional`, every capability `seeded_by` ≥2 roles, every capability anchored or explicitly `unverified`, no 1:1 rename.
- Every `seeded_by` entry **verified against the live source file** (role/C-id/name) — no fabricated or stale provenance (A7).
- Every anchor code **resolves to the `anchors-sfia9.yaml` / `anchors-onet.yaml`** with consistent `status` — no invented/typo/obsolete codes (A3).
- The registries are **reproducibly generated from checksummed authoritative exports**: manifest checksums match, `build_anchors` regenerates the committed registries byte-for-byte, every entry traces to the pinned export — no hand-edited or untraceable entries (A8).
- cio `maps_to` authored (≥5 distinct), every target an `active` CAP-\*.
- `capabilities validate cio` passes **Tier A** and explicitly **lists the deferred Tier-B** invariants (neither blocks forever nor silently accepts).
- **No regression:** `render cio` still byte-matches committed `output/` (maps_to is never rendered — the generated `_shared` competencies view omits it, so no CAP-\* leak path); `audit cio` still PASS incl. CAP-\* containment; full pytest suite + `ruff check` green.

---

## 8. Staleness (same branch, per the repo rule)

Updated before the PR opens, in the `arch/capability-layer` branch:

- **The main spec** (`...-data-model-and-prompt-engine-design.md`) — fold the two §3.6 refinements (`seeded_by[].name`, `anchor.status`) and the pinned anchor registries into the schema, and note the Tier-A checks (incl. A3 anchor-resolution and A7 seed-source verification) are now concretely specified in this 1b doc.
- **`CLAUDE.md`** — add the `capabilities/` corpus dir (`capability-library.yaml`; generated `anchors-sfia9.yaml`/`anchors-onet.yaml`; `anchors-manifest.yaml` + `_sources/`), the `capabilities validate` / `build-anchors` commands and `make capabilities`, and the capability-layer description (provisional library; cio `maps_to` authored; seeds verified against source + anchors reproducibly generated from checksummed exports; CAP-\* containment).
- **`cio-framework/_scratch/_orchestrator-notes.md`** — note cio `maps_to` authored against the capability library.
- **`cio-framework/output/_RUN-SUMMARY.md`** — note the capability layer was added (cio board-doc bytes unchanged).
- **`tools/README.md`** — the new command.

---

## 9. Out of scope (Phase 2 / issue #9)

- Migrating cto/cpo/ciso/coo into spine + prose + `role.yaml`; authoring their `maps_to`; native CAIO authoring (and clustering CAIO as a sixth seeding role).
- The **Tier-B** gate (per-role authored-count checks + `provisional → stable` promotion).
- Any personal-layer files, the fit computation, or app views.

## 10. Risks / tensions held

- **Single migrated role (cio).** Resolved by §3.8's two tiers: `seeded_by` makes the ≥2-role existence checks enforceable now from clustering all five lists; only the per-role authored-`maps_to` counts and the canonical freeze wait for Phase 2. Library ships `provisional`.
- **Role-unique competencies.** Handled by §3 step 3 (map up to a shared capability, don't mint a 1-role capability) — never forced into the library, never dropped from the role.
- **SFIA coverage of ops/leadership.** Handled by the O\*NET fallback + explicit `unverified` tag; A3 surfaces every gap loudly rather than fabricating an anchor.
- **`maps_to` leaking CAP-\* into board docs.** Prevented by the Plan-1a containment audit (A-token scan of `output/` + `_shared/*.md`); re-verified in §7.
- **Self-attesting gates (adversarial-review findings).** A library that only validates fields *inside itself* could pass with fabricated provenance or invented anchors. Closed in layers by checking **external evidence**: A7 re-derives every seed from the source files via `competency_sources`; A3 resolves every anchor code against the registries; and A8 makes the registries themselves reproducible derivatives of **checksummed, re-downloadable authoritative exports** (regeneration-equality enforced) rather than hand-typed lists. The residual trust is the authoritative SFIA 9 / O\*NET export, which any reviewer can re-download and re-checksum — the minimal honest boundary, since the authoritative sites are not reliably machine-fetchable in CI. Anything not traceable to a pinned export is routed to `status: unverified` (surfaced), never silently anchored.
