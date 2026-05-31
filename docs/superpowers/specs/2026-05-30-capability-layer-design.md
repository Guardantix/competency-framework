# Capability Layer — Plan 1b Design Spec

- **Date:** 2026-05-30
- **Status:** Approved design (brainstorming complete), hardened across three adversarial-review rounds. Ready for implementation planning (writing-plans). The parent design spec §3.6/§3.8 is reconciled to this doc in the same branch (see §8); the code-describing binding docs (CLAUDE.md, README, notes, run-summary) are updated as the final implementation task per the repo's staleness rule.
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
| **Anchoring depth** | A **list of 1–3 SFIA 9 skill codes** per capability (primary first); **O\*NET** for ops/leadership gaps; an explicit **`[UNVERIFIED]` / no-clean-anchor tag** when neither fits. **SFIA is license-restricted** — its content may not be committed — so only **bare codes** (identifiers, per the repo's Crosswalk Integrity Protocol: map to public structure, reproduce no proprietary names/lists) plus a checksummed **verification attestation** are committed; the authoritative SFIA check is a **local `verify-anchors`** run against a licensed export, deliberately kept out of CI. **O\*NET is public domain**, so it keeps the reproducible committed-export model. CI's Tier-A gate is deterministic from committed artifacts only (§4a, §5 A3+A8, §6). |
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

3. **Role-unique competencies do not spawn 1-role capabilities — they become a *seed* of a broader shared capability.** A competency with no cross-role twin (e.g. CPO product discovery/UX craft, COO EHS/safety, COO CEO-partnership/second-in-command, CISO detection engineering) **joins the `seeded_by` of a broader shared capability** (and, for cio, also `maps_to` it) rather than minting a single-role capability. Examples: COO EHS → seeds "Operational risk & compliance"; COO CEO-partnership/second-in-command → seeds the cross-cutting "Stakeholder influence & executive communication" capability (no separate 1-role capability); CISO detection engineering → seeds a shared "Threat & security operations" capability (with cio C-12 / cto C-09). "Map up" therefore means **the competency appears in that capability's `seeded_by`** — so `seeded_by` carries *full* provenance and **every one of the 70 source competencies lands in ≥1 active capability** (enforced by A9). A single competency may seed several capabilities (a broad competency contributes to more than one). The capability layer holds only abstractions ≥2 roles seed; the role-specific detail stays in the role's competency. This simultaneously (a) keeps every capability ≥2-role, (b) bounds the count to ~30–45, (c) honors "no 1:1 rename," and (d) leaves no competency silently uncovered. A competency that genuinely fits nowhere goes in an explicit, surfaced `coverage_exclusions` record (§4) — never a silent drop.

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
      sfia9: ["<SFIA9-CODE>"]      # BARE SFIA codes only (identifiers, no names — license). Each must be in the attestation's skill_codes (A3). Never invented.
      onet: null                   # O*NET element id(s) for ops/leadership gaps; each must resolve to anchors-onet.yaml; null if SFIA suffices.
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
coverage_exclusions: []   # explicit, reviewed gaps: [{role, competency, reason}] for any source competency that
                          # genuinely seeds no capability. A9 fails on any UN-listed uncovered competency; listed
                          # ones are surfaced loudly. Expected to be empty — a documented gap, never a silent drop.
```

**Two refinements over the spec's §3.6 representative schema** (folded back into §3.6 during staleness):

1. **`seeded_by[].name`** — the source competency's name. Makes the library self-documenting and is the basis of the no-rename lint (A4). It is **not trusted on its own**: A7 re-derives the name from the source file and fails on any mismatch, so it is a checked mirror, not an unverifiable claim.
2. **`anchor.status` (+ `note`)** — promotes the "[UNVERIFIED] / no clean anchor" state from prose to a machine-checkable field, satisfying the gate's "anchored **or** explicitly [UNVERIFIED]" with `status: unverified`.

`id` immutability, `state`, `superseded_by`, and the append-only `migrations` log are exactly as §3.8.

### 4a. Anchor provenance — split by license (closes anchor self-attestation without breaking CI)

A code in `anchor.sfia9`/`anchor.onet` must resolve to a checked-in artifact — but a hand-typed list just **moves** the trust boundary, and (the harder constraint) **SFIA content may not be committed** (its license forbids copying framework content onto our own assets). The two anchor sources therefore have **different, license-appropriate provenance models**, and **CI's Tier-A gate reads only committed artifacts** so a fresh checkout / CI / a reviewer without a SFIA license can still pass.

Layout under `capabilities/`:

```
capabilities/
  capability-library.yaml
  anchors-attestation.yaml    # SFIA: bare codes + checksummed verification receipt (NO SFIA content)
  anchors-onet.yaml           # O*NET (public domain): GENERATED registry — do not hand-edit
  anchors-manifest.yaml       # O*NET export provenance: source_url, version, accessed, sha256
  _sources/
    onet-content-model.<ext>  # the pinned O*NET export (public domain — committable + checksummed)
                              # NO SFIA export here — licensed, not redistributable
  _sfia-licensed/             # GITIGNORED — the licensed SFIA 9 export (TTL + Excel) for local verify-anchors only
```

**SFIA (license-restricted) — bare codes + a checksummed attestation, authoritative check run locally.** SFIA 9 is distributed as RDF/TTL + Excel (`sfia:Skill` nodes carrying a `skos:notation` code under the `https://rdf.sfia-online.org/9/` namespace; ~148 skills). We commit only the **bare notation codes** (identifiers, like citing a standard's clause number — permitted by the Crosswalk Integrity Protocol) and a receipt of the verification, never the names/descriptions:

```yaml
# capabilities/anchors-attestation.yaml — verification receipt; bare identifiers + provenance only, NO SFIA content.
sfia:
  framework: SFIA
  version: "9"
  rdf_namespace: https://rdf.sfia-online.org/9/
  export: SFIA_9_2025-02-27.ttl       # the licensed export verified against (NOT committed)
  export_sha256: "<hex>"              # lets any licensee re-run verify-anchors and confirm
  licensed_not_redistributable: true
  verified_on: 2026-05-30
  verified_by: "<author>"
  skill_codes: ["<SFIA9-CODE>", ...]  # SFIA skill notations the library anchors to; bare codes only, no names
```

The authoritative "does this code exist in SFIA 9" check is **`capabilities verify-anchors`** (§6) — run locally against the licensed export, which lives at the **gitignored** `capabilities/_sfia-licensed/` (the stable repo-local home; `--sfia-export` or `$SFIA_EXPORT` override it). It checks `export_sha256` matches, every `skill_codes` entry exists in the export, and every library `anchor.sfia9` code exists in the export; it refreshes `verified_on`/`export_sha256`/`skill_codes`. It prints SFIA names locally for human sanity-check but **never writes them**. It is deliberately **outside** the CI Tier-A gate (CI has no SFIA license); the PR author runs it and any reviewer with a SFIA license can re-run it, and the run (export + sha256 + date) is recorded in `_RUN-SUMMARY.md`.

**O\*NET (public domain) — committed export + reproducible generation.** O\*NET DB releases are public domain, so the strong model holds: the pinned export lives under `_sources/`, `anchors-manifest.yaml` records its `source_url`/`version`/`accessed`/`sha256`, and `build_anchors` deterministically generates `anchors-onet.yaml` (an `elements: [{id, title}]` list; O\*NET titles are public-domain-OK to commit). Capability-specific rationale for an O\*NET fallback stays on the capability's `anchor.note`, not the registry.

```yaml
# capabilities/anchors-manifest.yaml — O*NET export provenance (SFIA provenance lives in the attestation).
sources:
  - id: onet
    source_url: https://www.onetcenter.org/database.html    # O*NET DB release (public domain)
    version: "<O*NET-SOC / DB release>"
    accessed: 2026-05-30
    raw: _sources/onet-content-model.<ext>
    sha256: "<hex>"
    generated: anchors-onet.yaml
```

**Trust boundary (held tension, not an unbounded regress).** No *offline* check can prove a code exists in SFIA without trusting some committed artifact, and SFIA's content can't be committed at all. So the honest split: **O\*NET** is checked reproducibly in CI (checksum + regeneration, A8); **SFIA** is checked authoritatively **at authoring time** by `verify-anchors` against a checksummed licensed export, and CI then enforces only that every anchored SFIA code is covered by that recorded, checksummed attestation (A3 + A8). A fabricated SFIA code is caught by `verify-anchors` (run by the author, re-runnable by any licensee against the recorded `export_sha256`), not by CI — the maximal mechanical guarantee the license permits. Anything `verify-anchors` cannot confirm is routed to `status: unverified` + `note` (surfaced loudly by A3), never a silent anchor.

---

## 5. `capabilities validate` — concrete checks (makes §3.8 mechanical)

Status-aware, run from `tools/`. In `provisional` mode it enforces **Tier A** and **lists the deferred Tier-B invariants by name** (never silently passing them); in `--promote` / `stable` mode it adds **Tier B** + the migration-map completeness check.

**Tier A — enforced now (non-zero exit on any violation):**

| ID | Check |
|---|---|
| A1 | Every `active` capability is `seeded_by` ≥2 **distinct** roles. |
| A2 | Total `active` capabilities ∈ **[30, 60]**. |
| A3 | **Anchor resolves, not just non-empty** (committed artifacts only). Every `anchor.sfia9` code is present in `anchors-attestation.yaml.sfia.skill_codes`; every `anchor.onet` id is present in `anchors-onet.yaml`; `anchor.status` is consistent (`anchored` ⟺ ≥1 resolved code present; `unverified` ⟺ no resolved code); a `note` is present whenever `status: unverified` or an O\*NET element is used. Capabilities with `status: unverified` are **counted and listed loudly**, never silently passed. |
| A4 | **No 1:1 rename:** an `active` capability's `name` does not equal (normalized: case/whitespace/punctuation-folded) the `name` of any single one of its seeds. |
| A5 | cio `maps_to`: every target resolves to an `active` CAP-\*; cio maps to **≥5** distinct active capabilities; every cio competency maps to ≥1. |
| A6 | Integrity: CAP-id format (`CAP-[a-z0-9-]+`) + uniqueness; every `superseded` capability has non-empty `superseded_by` **and** a `migrations` entry; no `superseded_by` / `maps_to` reference dangles. |
| A7 | **Seed-source verification (closes provenance self-attestation).** For every `seeded_by` entry, re-derive the competency from the live source file via the `competency_sources` reader and assert: the `role` is one of the five; the `C-id` exists in that role's source; the stored `name` matches the source name under the A4 normalization. Fail on any stale, missing, mismatched, or duplicated seed. `seeded_by` is thus validated against external evidence, not trusted as written. |
| A8 | **Anchor-source provenance (committed artifacts only; closes self-attestation as far as each license allows).** *O\*NET (public domain):* `anchors-manifest.yaml` records the export `source_url`+`version`+`accessed`+`sha256`; the committed `_sources/` export bytes match that `sha256`; re-running `build_anchors` regenerates `anchors-onet.yaml` byte-for-byte; every `anchors-onet.yaml` entry traces to the export — fail on checksum mismatch, regeneration drift, or an untraceable entry. *SFIA (licensed, export not committed):* `anchors-attestation.yaml` is well-formed (records `version`+`export`+`export_sha256`+`verified_on`) and every library `anchor.sfia9` code ∈ `skill_codes` (no anchor outpaces the attestation) — fail otherwise. The authoritative SFIA membership check is `verify-anchors` (§6), run at authoring time, **not** in this CI gate. |
| A9 | **Full-corpus coverage (no silent drop).** Re-derive the full five-role competency set via `competency_sources` and assert **every `(role, C-id)` appears in ≥1 `active` capability's `seeded_by`** — or in `coverage_exclusions` with a reason. Fail on any competency that is neither seeded nor explicitly excluded; list `coverage_exclusions` loudly. This proves the clustering covered all 70 competencies, not just the ones that happened to be listed. |

**Tier B — printed as DEFERRED in provisional mode; enforced under `--promote`:**

| ID | Check |
|---|---|
| B1 | Every non-cio migrated role's authored `maps_to` is ≥5. |
| B2 | Every `active` capability is reachable from ≥2 roles' **authored** `maps_to` (not just clustering provenance). |
| B3 | `migrations` map complete (every `superseded` id has a replacement entry). |
| B4 | **No unverified anchor survives promotion.** Every `active` capability has ≥1 *resolved* SFIA/O\*NET anchor (`anchor.status: anchored`); **zero** `status: unverified` active capabilities. (`unverified` is a tolerated, surfaced gap in `provisional` — A3 — but it **blocks `stable`**, since the personal layer binds only to `stable` and must not bind to an unverified-taxonomy capability.) |
| — | On B1–B4 passing: promote library `provisional → stable`. |

**`validate <role>` extension (§3.8 / §6):** additionally check every `maps_to` target resolves to an `active` capability, and **refuse to certify the role publishable/stable while its capability library is `provisional`.**

These three guards from §3.8 remain enforced by tooling, not prose:
- **Containment** — `audit <role>` already fails if any `CAP-` token leaks into `output/` or `_shared/*.md` (wired in Plan 1a; verified non-regressing here).
- **External-binding gate** — any surface persisting CAP-\* independently of the corpus (the personal layer) requires `status: stable`; design-only in Phase 1. Because promotion requires B4 (every active capability anchored), a `stable` library has **no unverified anchors** — so external binders never bind to an unverified-taxonomy capability.
- **Promotion contract** — `provisional → stable` requires Tier B (incl. **B4: no `unverified` active capability**) **and** a complete `migrations` map.

---

## 6. Tooling

- **New `tools/competency_tools/competency_sources.py`:** the read-only competency reader with a per-role extractor (cio from spine YAML; cto/cpo/coo from markdown tables; ciso from the bullet list). `iter_competencies(role) -> [(C-id, name, definition)]` and a `competency(role, c_id)` lookup. Used both as the clustering input (§3 step 1) and as the **A7 validation oracle**. Tolerant of the locked formats; raises on an unknown role or a malformed source rather than silently returning empty.
- **New `tools/competency_tools/build_anchors.py`:** the deterministic **O\*NET** registry generator (O\*NET is public domain). Reads the pinned export under `capabilities/_sources/` (per `anchors-manifest.yaml`) and writes `anchors-onet.yaml`. Pure + idempotent (same export → identical bytes) so A8 can assert regeneration-equality. Exposes `verify_manifest()` (checksum the export) and `regenerate_matches()` (re-generate in-memory, diff against the committed registry).
- **New `tools/competency_tools/verify_anchors.py` + `verify-anchors` CLI (license-gated, OUT of CI):** parses the **licensed SFIA export** (TTL via the `sfia:Skill`/`skos:notation` structure, or the Excel) found at `--sfia-export` / `$SFIA_EXPORT` / the gitignored `capabilities/_sfia-licensed/*.ttl`; extracts the authoritative skill-code set; asserts `anchors-attestation.yaml.export_sha256` matches the export, every `skill_codes` entry exists in it, and every library `anchor.sfia9` code exists in it; refreshes `verified_on`/`export_sha256`/`skill_codes`. Prints SFIA names locally for human review; **never writes SFIA content**. Exits non-zero on any unverifiable code (the author then fixes the code or sets `status: unverified`).
- **New `tools/competency_tools/capabilities.py`:** dataclasses (`Capability`, `Anchor`, `Seed`, `CapabilityLibrary`, attestation + O\*NET-registry + manifest loaders) + `load_library(path)` + `validate_capabilities(library, *, sources, attestation, onet, manifest, source_dir, role_maps)` returning a structured result (Tier-A failures, Tier-B deferred-or-failures). Injected with the source reader, the attestation, the O\*NET registry, and the manifest/source dir so A3/A7/A8 check committed external evidence **without needing a SFIA license**. One responsibility: typed access + status-aware validation.
- **New corpus files** under `capabilities/`: `capability-library.yaml`; `anchors-attestation.yaml` (SFIA receipt — bare codes + checksum); the **generated** `anchors-onet.yaml`; `anchors-manifest.yaml` (O\*NET export provenance); and `_sources/` (the pinned **O\*NET** export only — no SFIA file).
- **`cli.py`:** add `capabilities validate [--promote]` (provisional: Tier A — incl. A9 coverage — + list deferred Tier B; `--promote`: Tier A + Tier B — incl. B4 no-unverified — + migrations completeness), `capabilities build-anchors` (regenerate `anchors-onet.yaml` from `_sources/`), and `capabilities verify-anchors` (the license-gated SFIA check above). Extend `validate <role>` per §5.
- **`Makefile`:** add `make capabilities` (≙ `capabilities validate cio`) alongside `render` / `audit` / `check`. `verify-anchors` is intentionally not a CI/Make default (needs the licensed export).
- **`tools/README.md`:** document `capabilities validate` / `build-anchors` / `verify-anchors`, the attestation vs. O\*NET-registry split, and the manifest/`_sources/` provenance model.
- **TDD throughout:** fixture libraries + a fixture source set + fixture O\*NET export/registry/manifest + a fixture SFIA attestation, each tripping exactly one check (1-role capability → A1; 29 or 61 capabilities → A2; SFIA code absent from the attestation / O\*NET id absent from the registry / `anchored` with no resolved code / O\*NET without a note → A3; verbatim rename → A4; cio<5 / dangling target → A5; bad id / dangling supersede → A6; stale-or-fabricated seed name / unknown C-id → A7; tampered O\*NET checksum / hand-edited registry that fails regeneration / untraceable entry / SFIA code outpacing the attestation / malformed attestation → A8; a source competency absent from every `seeded_by` and from `coverage_exclusions` → A9; an `unverified` active capability under `--promote` → B4). The SFIA TTL parser is unit-tested against a **tiny synthetic TTL fixture** (not real SFIA content); the cio integration test runs `capabilities validate cio` against the **real** committed artifacts (no SFIA license needed), asserts A9 covers all 70 competencies, and prints the Tier-B deferral.

---

## 7. No-regression gate (must hold before 1b is done — STOP and checkpoint)

- `capability-library.yaml`: ~30–60 active capabilities, `status: provisional`, every capability `seeded_by` ≥2 roles, every capability anchored or explicitly `unverified`, no 1:1 rename.
- Every `seeded_by` entry **verified against the live source file** (role/C-id/name) — no fabricated or stale provenance (A7).
- **All 70 source competencies covered**: every `(role, C-id)` from the five lists appears in ≥1 active capability's `seeded_by` or in a surfaced `coverage_exclusions` entry — no silent drop (A9).
- Every anchor code **resolves to committed evidence** with consistent `status` (A3): SFIA codes ∈ `anchors-attestation.yaml.skill_codes`; O\*NET ids ∈ `anchors-onet.yaml`.
- **O\*NET registry** reproducibly generated from a checksummed public-domain export (`build_anchors` regenerates byte-for-byte; every entry traceable; A8). **SFIA attestation** well-formed and covers every anchored SFIA code (A8), **and** `verify-anchors` has been run against the licensed export (`export` + `export_sha256` + `verified_on` recorded in the attestation and `_RUN-SUMMARY.md`).
- `capabilities validate cio` passes **Tier A** **deterministically from committed artifacts** (no SFIA license needed) and explicitly **lists the deferred Tier-B** invariants (neither blocks forever nor silently accepts).
- cio `maps_to` authored (≥5 distinct), every target an `active` CAP-\*.
- **No regression:** `render cio` still byte-matches committed `output/` (maps_to is never rendered — the generated `_shared` competencies view omits it, so no CAP-\* leak path); `audit cio` still PASS incl. CAP-\* containment; full pytest suite + `ruff check` green.

---

## 8. Staleness (same branch, per the repo rule)

Two timing buckets on the `arch/capability-layer` branch. The repo rule is "a branch makes its own docs non-stale before the PR opens" — so the docs that describe **code/commands that don't exist yet** (CLAUDE.md, README, notes, run-summary) are updated as the **final implementation task**, not now (documenting non-existent commands would itself be inaccurate). The one binding **design input** that could mislead implementation — the parent design spec — is reconciled **now**, so no one implements against a stale schema (the medium adversarial-review finding).

**Reconciled now (design input — done in this branch alongside this doc):**
- **The parent spec** (`...-data-model-and-prompt-engine-design.md`) §3.6/§3.8 — fold in the `seeded_by[].name` refinement, the `anchor.status` field, the license-split anchor model (bare SFIA codes + attestation; public-domain O\*NET registry), and a pointer making **this 1b doc authoritative** for the capability schema + the concrete Tier-A/B checks. Until that edit lands, this doc + the parent spec must not disagree.

**Updated as the final implementation task (describe code that must exist first):**
- **`CLAUDE.md`** — add the `capabilities/` corpus dir (`capability-library.yaml`; `anchors-attestation.yaml`; generated `anchors-onet.yaml`; `anchors-manifest.yaml` + `_sources/`; the **gitignored** `_sfia-licensed/` holding the licensed SFIA export for local `verify-anchors`), the `capabilities validate` / `build-anchors` / `verify-anchors` commands and `make capabilities`, and the capability-layer description (provisional library; cio `maps_to` authored; seeds verified against source; SFIA bare-codes-via-attestation + local `verify-anchors`; O\*NET reproducible registry; CAP-\* containment).
- **`cio-framework/_scratch/_orchestrator-notes.md`** — note cio `maps_to` authored against the capability library.
- **`cio-framework/output/_RUN-SUMMARY.md`** — note the capability layer was added (cio board-doc bytes unchanged) and record the `verify-anchors` run (SFIA export + sha256 + date).
- **`tools/README.md`** — the new commands + the anchor-provenance model.

---

## 9. Out of scope (Phase 2 / issue #9)

- Migrating cto/cpo/ciso/coo into spine + prose + `role.yaml`; authoring their `maps_to`; native CAIO authoring (and clustering CAIO as a sixth seeding role).
- The **Tier-B** gate (per-role authored-count checks, **B4 no-unverified-anchor promotion gate**, + `provisional → stable` promotion).
- Any personal-layer files, the fit computation, or app views.

## 10. Risks / tensions held

- **Single migrated role (cio).** Resolved by §3.8's two tiers: `seeded_by` makes the ≥2-role existence checks enforceable now from clustering all five lists; only the per-role authored-`maps_to` counts and the canonical freeze wait for Phase 2. Library ships `provisional`.
- **Role-unique competencies.** Handled by §3 step 3 (seed a broader shared capability, don't mint a 1-role capability) — never forced into the library, never dropped from the role. **A9 proves it**: every one of the 70 competencies must appear in some active capability's `seeded_by` or a surfaced `coverage_exclusions` entry, so a hard-to-fit COO/CPO/CISO competency cannot be silently omitted.
- **SFIA coverage of ops/leadership.** Handled by the O\*NET fallback + explicit `unverified` tag; A3 surfaces every gap loudly rather than fabricating an anchor. An `unverified` capability is acceptable in a `provisional` library but **blocks promotion to `stable`** (B4), so a published/personal-layer-bound `stable` library has every active capability anchored.
- **`maps_to` leaking CAP-\* into board docs.** Prevented by the Plan-1a containment audit (A-token scan of `output/` + `_shared/*.md`); re-verified in §7.
- **Self-attesting gates (adversarial-review findings).** A library that only validates fields *inside itself* could pass with fabricated provenance or invented anchors. Closed in layers by checking **external evidence**, split by license: A7 re-derives every seed from the source files via `competency_sources`; for **O\*NET** (public domain) A8 makes the registry a reproducible derivative of a checksummed committed export (regeneration-equality enforced); for **SFIA** (licensed, content not committable) the authoritative membership check is `verify-anchors` against a checksummed licensed export at authoring time, with CI enforcing only that every anchored code is covered by that recorded attestation. Residual trust differs by source and is the minimal each license allows; anything unconfirmable is `status: unverified` (surfaced), never silently anchored.
- **SFIA license (real-world constraint).** SFIA content may not be committed, and CI has no SFIA license — so the strong "CI re-derives from a committed export" model is impossible for SFIA. Handled by the bare-codes + attestation + local `verify-anchors` split (§4a), which keeps CI reproducible from committed artifacts while keeping the authoritative check real (run by the author, re-runnable by any licensee). The residual gap — a careless author could write a fake code + fake checksum that CI accepts — is the price of the license and is mitigated by `verify-anchors` being part of the PR/run-summary record.
