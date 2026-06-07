# Capability layer

A versioned, **role-agnostic** library that is the shared measurement space across all six
roles. Each role's 14 competencies mean different things *within* a role; the capability layer
is the common vocabulary that lets the corpus compute **"assess a person → best-fit roles"**
across roles. It lives in `capabilities/`. For where it sits in the system see [[architecture]].

## What it is

`capabilities/capability-library.yaml` clusters the six roles' **84 competencies** (6 × 14)
into **~31 capabilities** (`status: stable`). Each capability:

- has an immutable **`CAP-<kebab>`** id (a rejected capability becomes `state: superseded` with a
  `migrations` entry — **never renumbered**);
- is **`seeded_by` ≥2 roles** (a capability that maps 1:1 to a single role's competency is a
  *rename*, not a capability — rejected);
- is anchored to a **SFIA 9** skill code (or **O\*NET** for ops/leadership gaps).

The mapping has two directions: each role's competency carries a binary **`maps_to: [CAP-…]`**
in its spine (authored for all six roles); the library's **`seeded_by`** is the inverse. With
every role mapped, the library was promoted **`provisional → stable`**. `maps_to` is never
rendered into `output/` — and `audit` fails if a `CAP-` token leaks into `output/` or
`_shared/*.md`.

> **caio mapped entirely into the existing ~31 capabilities** — no new `CAP-*` was needed; it
> was folded into `seeded_by` for 24 of them. A new role should expect to map-up into existing
> capabilities, minting a new one only for a genuinely missing role-spanning skill.

## Anchoring: SFIA 9 vs O\*NET

The layer is validated top-down against an external anchor so it isn't merely our own
invention — but the two anchors have different licenses, handled differently:

- **SFIA 9 — license-restricted.** Only **bare notation codes** + a checksummed **attestation**
  (`anchors-attestation.yaml`: the export filename, its SHA-256, the verified date, and the
  skill-code list) are committed. The licensed SFIA export itself lives in the **gitignored**
  `capabilities/_sfia-licensed/` and is never redistributed. There is deliberately **no**
  `anchors-sfia.yaml` registry — SFIA content can't be committed.
- **O\*NET — public domain.** The pinned export lives under `capabilities/_sources/onet/`
  (provenance — source URL, version, access date, SHA-256 — in `anchors-manifest.yaml`), and
  `anchors-onet.yaml` is **generated** from it deterministically.

## The files

| File | Committed? | Purpose |
|---|---|---|
| `capability-library.yaml` | ✓ | the ~31 capabilities (`status`, ids, `seeded_by`, anchors, `migrations`) |
| `anchors-onet.yaml` | ✓ | the O\*NET element registry, generated from the pinned export |
| `anchors-manifest.yaml` | ✓ | O\*NET export provenance (URL, version, date, checksum) |
| `anchors-attestation.yaml` | ✓ | the SFIA bare-codes + checksum receipt (no SFIA content) |
| `_sources/onet/` | ✓ | the pinned public-domain O\*NET export |
| `_sfia-licensed/` | **gitignored** | the licensed SFIA export (local only) |
| `_scratch/build_library.py` | ✓ | the authoring aid that first generated the library — **do not re-run casually** (it overwrites the curated library) |
| `capability-ladder.yaml` | ✓ | the 1–7 own-voice responsibility ladder (levels Assisted → Defining) + one evidence-signal line per active capability (31 signals) |
| `role-demand.yaml` | ✓ | required capability level per seat for all six roles, each entry with a spine-grounded `rationale`; each seat's demand set equals its `maps_to` union *and every demanded capability resolves to an active library capability* (validator F3) |

These two files are the **pre-registered, versioned scoring model** for the Goal-1 assess→match
capability (decision D7). They are frozen and version-controlled before any private personal
profile is scored against them, making the ranking reproducible and not tuned to a result.
`fit validate` (validators F1–F4, F6) is the gate command; `make fit-validate` runs it from the
repo root.

## Validation: Tier A and Tier B

`capabilities validate <role>` is status-aware (`_capabilities_mode`). It reads **only committed
artifacts — no SFIA license needed.**

**Tier A** (A1–A9, structural; enforced on every run):

| | Check |
|---|---|
| A1 | ≥2-role seeding |
| A2 | count ∈ [30, 60] |
| A3 | anchor resolution + status |
| A4 | no 1:1 rename |
| A5 | cio `maps_to` resolves (≥5 distinct; every cio competency maps to ≥1) |
| A6 | id format + supersede integrity |
| A7 | seed-source verification (every `seeded_by` re-derived from the live source) |
| A8 | anchor provenance (O\*NET checksum + byte-exact regeneration; SFIA codes ⊆ attestation) |
| A9 | full-corpus coverage — all **84** competencies appear |

**Tier B** (B1–B4, the promotion gate): the migrated roles' `maps_to` floor, cross-role
reachability (every active capability reachable from ≥2 roles' authored `maps_to`), migrations
completeness, and **no unverified active anchor**.

The mode follows the `--promote` flag **and** the library's `status`:

- a **`stable`** library enforces Tier B on **every** run — `PASS (stable); Tier B enforced` — so
  a later `maps_to`/anchor regression fails the default run, not just an explicit gate;
- a **`provisional`** library defers Tier B (`PASS (provisional); Tier B deferred`) and enforces
  it only under `--promote` (the `provisional → stable` gate, reporting `PASS (promote)`).

The library is now `stable`, so the default run enforces Tier B and certifies the role
publishable.

> **Provenance is checked, not trusted.** A7 re-verifies every `seeded_by` entry against the
> live source files, A8 re-checks the anchor exports' checksums, and A9 requires every one of the
> 84 competencies to be covered. The library can't silently drift from its sources.

## Commands

```bash
make capabilities ROLE=<role>          # from the repo root: capabilities validate <role>
cd tools                               # the bare CLI runs from tools/:
python3 -m competency_tools.cli capabilities build-anchors    # regenerate anchors-onet.yaml
python3 -m competency_tools.cli capabilities verify-anchors   # LICENSE-GATED, local only
```

- **`capabilities validate [role] [--promote]`** — Tier A always; Tier B per status/flag.
  CI-safe.
- **`capabilities build-anchors`** — regenerate `anchors-onet.yaml` from the pinned O\*NET
  export (deterministic; A8 checks it). A no-op when the manifest declares no O\*NET source.
- **`capabilities verify-anchors [--refresh]`** — **license-gated, never in CI**: verify the
  SFIA codes + attestation against the gitignored licensed export; `--refresh` rewrites the
  attestation, but fail-closed — it still verifies every library anchor and refuses to rewrite
  if any fail.

## Assess → match (Goal 1)

Because every seat draws from the same 31 capabilities, the library is the natural space for
cross-seat fit: assess a person once (using the capability ladder), compare against every
seat's demand, and rank all six seats together.

**Public / private line.** `capability-ladder.yaml` and `role-demand.yaml` (both committed
here) are the public scoring model. The personal profile (`<id>.yaml`) and the rendered report
(`<id>-fit.md`) live **only** in a separate private repo (default sibling
`../competency-profile`) and are never committed here. `fit.py` is the code that reads across
the line and writes only to the private side.

**Normalized weighted-shortfall ranking.** For each seat `S`, over its assessed demanded
capabilities:

- `gap_c = max(0, required − yours)` — only shortfalls; surplus is discarded.
- `raw_S = Σ gap_c × required_c` — the absolute total-levels-to-close figure; reported, not
  the ranking key.
- `fit_S = raw_S / Σ required_c` — demand-weighted mean gap; size-invariant (a broader seat
  is not penalized for having more demanded capabilities). **Ranked ascending** (lower = better).
- Ties break by higher coverage, then lower `raw_S`, then role id.

**Divergence flag.** The report flags any seat whose ordering by `raw_S` alone would differ
from its ordering by `fit_S`, surfacing the breadth effect rather than hiding it.

**No imputation.** Unassessed demanded capabilities are excluded entirely; a seat is
rankable only when all its demanded capabilities are assessed. The report therefore has **three
blocks**: the ranked seats; an **"Insufficient data (held out of ranking)"** block for seats with
*some* but not all of their demanded capabilities assessed; and a **"No data"** block for seats
with *none* assessed. `fit run --include-incomplete` folds **only** the partially-assessed
(insufficient) seats into the ranking as a labelled rough read — the no-data seats always stay in
their own block, since there is nothing to score.

**Pre-registration (D7).** The public scoring model — library, ladder, and `role-demand` —
is frozen and versioned *before* any profile run. Each rendered report pins the SHA-256[:12]
of the three files it used, making a ranking reproducible and a later model change detectable.
Every demand level carries a non-empty, spine-grounded `rationale` (F6); the model is never
edited in response to a fit result.

For the CLI (`fit validate`, `fit init`, `fit run`, `make fit`, `make fit-validate`) and
profile-dir resolution, see [[tooling]] (`fit` section).
For the profile entity schema, see [[data-model]] (§6 Personal layer).

Design references:
- Spec: `docs/superpowers/specs/2026-06-05-goal1-assess-match-design.md`
- Plan: `docs/superpowers/plans/2026-06-05-goal1-assess-match.md`

## Related

- [[data-model]] — the `maps_to` competency field and the personal layer (§6).
- [[adding-a-role]] — mapping a new role into the library.
- [[architecture]] — the shared measurement space in context.
- The full design spec: `docs/superpowers/specs/2026-05-30-capability-layer-design.md`.
