# Goal 1: Assess → Match (Self-Assessment & Seat Fit) — Design Spec

- **Date:** 2026-06-05
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans). Ships as **two PRs** in this repo (Phase A public scaffolding → Phase B+C fit engine + report), plus a one-time bootstrap of a **separate private profile repo** that holds no code. Each PR is independently shippable and green; the code-describing binding docs (CLAUDE.md, handbook, run-summaries) are updated per the repo's staleness rule as the final task of the PR that makes them stale.
- **Scope:** The first concrete realization of the data-model brief's **Goal 1 — "broad, deep assessment of the user's own skillset → best-fit role(s) to position for."** It adds the two pieces the brief named as missing — *role demand expressed as capability requirements/levels* and *a profile with per-capability proficiency + evidence* — plus the *fit computation* and a rendered report, all keyed to the existing 31-capability shared layer. **Single user (the repo owner), lightweight, days-not-weeks.**
- **Out of scope (deferred, named in §10):** per-capability *importance* weights independent of level (the brief's v2 item); multi-user / multi-tenant storage; an interactive assessment wizard or web UI (Goal 3); a behavioral-questionnaire instrument; Goal 2 development *pathways* (the report points at priorities, it does not build pathways); KPI target-bands-by-level; cross-re-assessment trend analysis.
- **Builds on / binds to:**
  - `docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md` — the source of Goal 1 and the deferred items this resolves: **G** (where the private layer physically lives) and **H** (weights deferred, not forgotten).
  - `docs/superpowers/specs/2026-05-30-capability-layer-design.md` — the shared measurement space this computes against. The 31 `CAP-*` capabilities, their SFIA-9/O\*NET anchors, and every role's binary `maps_to` are the substrate; this spec adds a *level* signal on top of the existing *draws-on* signal, and **does not touch** the library's ids, `seeded_by`, anchors, or its Tier A/B verification machinery.
  - `tools/competency_tools/` — `capabilities.py` (the load/validate/drift-check pattern this mirrors), `cli.py` (subcommand-group registration), `render.py` (the data→artifact rendering posture), the `Makefile` (root targets that `cd tools`).
  - `CLAUDE.md` + integrity rules (**binding, not relaxed**): the SFIA license posture (reference notation/structure, reproduce no licensed descriptor text — identical to the Crosswalk Integrity Protocol); never co-mingle the private layer with the publishable corpus.

---

## 1. Locked decisions (resolved this session — not relitigated)

| # | Decision | Resolution |
|---|---|---|
| D1 | **Intent / altitude** | **Self-assess + rank the six seats**, single user, lightweight. No multi-tenant storage, no versioning ceremony, no instrument-grade psychometrics. |
| D2 | **Proficiency scale** | **1–7, SFIA-anchored.** Both proficiency and demand use the same scale, so fit is a level-vs-level gap. We author **own-voice** level descriptors; SFIA's level *numbers/structure* are referenced, its licensed descriptor text is **never** reproduced. |
| D3 | **Assessment rigor** | **Evidence-backed rubric.** Every self-rating MUST cite concrete evidence. Realized lightweight as *one generic 7-level ladder* + *one evidence-signal line per capability* (not a full per-level-per-capability rubric matrix). |
| D4 | **Role demand** | A **central `capabilities/role-demand.yaml`** (not scattered into role spines — that would touch the byte-exact `output/`). Required level per capability per seat; **Claude drafts** from each seat's competency definitions/weightings/KPIs, **user confirms**. Demand is keyed to the shared *capability*, so fit is computed in the one space all six seats share. The per-entry `rationale` is **binding provenance**, not a throwaway draft note (see D7). |
| D5 | **Fit math** | **Normalized weighted shortfall.** Per seat, over its *assessed* demanded caps: `raw_S = Σ max(0, required − yours) × required_level`; ranking key `fit_S = raw_S / Σ required_level` (the demand-weighted mean gap — **size-invariant**, so a broader seat isn't penalized for breadth). Ranked **ascending** by `fit_S` (ties: higher coverage, then lower `raw_S`, then role id). Only shortfalls count (surplus reads as *met*); unmapped caps aren't in demand; **unassessed caps are excluded, never imputed to 0** — rankable only when fully assessed, incomplete seats reported separately. The report shows `fit_S`, `raw_S` (the absolute "total levels to close" Goal-2 figure) + coverage, and **flags any seat whose raw-sum ordering would differ from the normalized ordering**. |
| D6 | **Private-layer location** | A **separate private git repo** (default sibling `~/workspace/vaults/competency-profile/`). The framework tool locates it by config; **framework code never assumes co-location** (brief item G). Version history of re-assessments comes for free (Goal 2's temporal angle). |
| D7 | **Pre-registration / no target leakage** | The public scoring model — capability **library**, **ladder**, and **`role-demand`** — is **frozen, committed, and versioned before any private profile run**, and every rendered report **pins the versions it used**. Each `role-demand` level's `rationale` is **spine-grounded** (the competency/KPI it derives from), never the user's own result. Post-hoc demand/ladder edits are allowed **only** on independent spine evidence — never "my score looked low" — and they **re-version** the model. This makes a ranking reproducible and non-self-fulfilling: the repo's "cite only locked sources / provenance is checked, not trusted" ethos, applied to the target model. |

---

## 2. Architecture & components

Five pieces split by a **public/private line**. Pieces 1–2 extend the publishable capability layer; pieces 3 + 5 are the private personal layer; piece 4 reads across the line and writes only to the private side.

```
PUBLIC  (extends the capability layer — committed to THIS repo)
 1. capabilities/capability-ladder.yaml   the shared 1–7 ladder + 31 evidence signals
 2. capabilities/role-demand.yaml          required level per (seat, capability)
 ───────────────────────────────────────────────────────────── privacy line
PRIVATE (the personal layer — separate repo; never committed here)
 3. <profile-repo>/<id>.yaml               { level, evidence, date } per capability
 4. tools/competency_tools/fit.py          load × compute × render  (code lives HERE)
 5. <profile-repo>/<id>-fit.md             rendered report (ranked seats, gaps, priorities)
```

| Piece | Committed to this repo? | Responsibility (one job each) |
|---|---|---|
| `capabilities/capability-ladder.yaml` | ✓ | **The rubric.** The generic 1–7 ladder (own-voice descriptors) + a per-capability evidence-signal line. Data only. |
| `capabilities/role-demand.yaml` | ✓ | **The demand matrix.** Required 1–7 level per capability per seat, plus a draft `rationale`. Data only. |
| `tools/competency_tools/fit.py` | ✓ | `load_ladder` · `load_demand` · `load_profile` · `compute_fit` · `render_report` · `scaffold_profile`. Mirrors `capabilities.py`. The **only** module that reads the profile or writes the report. |
| `cli.py` `fit` parent parser | ✓ | Subcommands `init` · `run` (default) · `validate`, registered beside `capabilities`. `make fit` at root. |
| profile `<id>.yaml` | ✗ (separate repo) | The profile **entity** (`id`, `name`) + per-capability assessments. |
| fit report `<id>-fit.md` | ✗ (separate repo) | The rendered, private readout. |

**Unit isolation:** the two YAMLs are inert data; `fit.py` is the only parser/computer/renderer; the profile and report live entirely in the external repo; validation is a pure function over the three inputs. Each is independently testable, and the math is testable with hand-worked fixtures and no I/O.

---

## 3. Schemas

### 3.1 `capabilities/capability-ladder.yaml` (public)

```yaml
version: v1.0
# Own-voice responsibility ladder. The level NUMBERS (1..7) are the only hard SFIA anchor;
# the names AND descriptors are authored in our own voice, reproducing no licensed SFIA text
# (same posture as the Crosswalk Integrity Protocol). The labels below are placeholders for
# orientation — Phase A authors the real own-voice names + descriptors.
ladder:
  - { level: 1, name: "<own-voice>", descriptor: "Applies the capability to well-defined tasks under close direction." }
  - { level: 2, name: "<own-voice>", descriptor: "…" }
  - { level: 3, name: "<own-voice>", descriptor: "…" }
  - { level: 4, name: "<own-voice>", descriptor: "…" }
  - { level: 5, name: "<own-voice>", descriptor: "…" }
  - { level: 6, name: "<own-voice>", descriptor: "…" }
  - { level: 7, name: "<own-voice>", descriptor: "Sets enterprise direction for the capability; shapes how others practice it." }
# One evidence-signal line per capability — what stronger proficiency looks like and what
# evidence counts. Guides the evidence-backed rating; covers all 31 capabilities.
signals:
  - { capability: CAP-strategy-roadmapping, signal: "Owned a multi-year roadmap that survived the board and reallocated real budget." }
  # … 31 total, one per active capability in capability-library.yaml
```

### 3.2 `capabilities/role-demand.yaml` (public)

```yaml
version: v1.0
# Required capability levels per seat. Each seat's demand set EQUALS that seat's maps_to
# union (F3 enforces). Level ∈ 1..7. Drafted by Claude from the seat's competency
# definitions/weightings/KPIs; confirmed by the user. `rationale` is BINDING provenance —
# it must cite the spine basis (competency/KPI) the level derives from, never the user's own
# fit result (D7). Not rendered into output/, but required (F6) and validated.
roles:
  - role: cio
    demand:
      - { capability: CAP-strategy-roadmapping, level: 7, rationale: "C-01 is the seat's headline competency." }
      - { capability: CAP-financial-value,      level: 6, rationale: "C-02 IT financial mgmt; central but not the apex." }
      # … one entry per capability in cio's maps_to union
  - role: cto   # … cpo, ciso, coo, caio likewise
```

### 3.3 profile `<id>.yaml` (private, separate repo)

```yaml
version: v1.0
profile:
  id: rick            # entity id — NOT a hardcoded singleton; multiple profiles possible later
  name: "Rick Passero"
assessments:
  - capability: CAP-strategy-roadmapping
    level: 6
    evidence: "Led the X platform roadmap; board-adopted 2025; reallocated $Ym."   # REQUIRED — non-empty
    date: 2026-06-05
  # … one entry per capability you have assessed (need not be all 31 at once)
```

---

## 4. The fit computation

For each seat **S** with demanded capabilities `c` (required level `r_c`) and your assessed level `y_c`, scored over the **assessed** subset `A_S = {c ∈ demand_S : c is in the profile}`:

- **gap** `g_c = max(0, r_c − y_c)` — only shortfalls; surplus is discarded (you cannot be "more than enough" for a seat).
- **raw weighted shortfall** `raw_S = Σ_{c ∈ A_S} g_c × r_c` — missing a level-7 capability costs `7×` more per level than a level-4. The absolute "total levels to close" figure (a Goal-2 development quantity); **reported, not the ranking key**.
- **ranking key — demand-weighted mean gap** `fit_S = raw_S / Σ_{c ∈ A_S} r_c` — `raw_S` normalized by the seat's total required-level weight, so a broader seat (cio/caio demand 24 caps; cpo/ciso 16) is **not** penalized for breadth. Reads as "weighted-average levels short"; ranked **ascending** (lower = better).
- **coverage** `cov_S = |{c ∈ A_S : y_c ≥ r_c}| / |A_S|` and **completeness** `comp_S = |A_S| / |demand_S|` — surfaced for legibility, not ranking keys.

**No imputation; rank only fully-assessed seats.** An unassessed demanded capability is **excluded** from the score, never imputed to `0` — on the ladder a low level is a *real* rating, not "unrated", and conflating them would let blank-heavy seats accrue phantom shortfall and make the *ranking* an artifact of which capabilities you happened to fill in first. A seat is **rankable only when `comp_S = 1.0`**. The primary ordering ranks the rankable seats ascending by `fit_S` (ties broken by higher `cov_S`, then lower `raw_S`, then role id — fully deterministic); seats with `comp_S < 1.0` are listed in a separate **"insufficient data — N of M demanded capabilities unassessed"** block and are **not** placed in the ordering. `fit run --include-incomplete` folds them into the ordering as a clearly-labelled rough read (scored over their assessed subset only). Per-capability gap tables render for whatever is assessed, regardless of completeness — a partial profile is useful, it just does not produce an authoritative cross-seat ranking. The report also computes the ordering `raw_S` *would* produce and **flags any seat whose raw-sum rank differs from its `fit_S` rank**, so the breadth effect is surfaced rather than hidden. (Edge cases, for determinism and reproducibility: a seat whose assessed demand set is **empty** (`A_S = ∅`) is reported as *no data* and never scored — no divide-by-zero in `fit_S` — even under `--include-incomplete`; and the order is fully deterministic via the coverage → `raw_S` → role-id tiebreak.)

Because the shared layer means every seat draws from the same 31 capabilities, assessing the union of all seats' demands makes all six rankable at once — so full-completeness ranking is the normal end state, not an onerous bar.

This is a weighting, but the only weight is the demand level itself (D5) — the brief's deferred **importance** weights (independent of level) are not introduced and remain a clean v2 seam (§10, brief item H).

---

## 5. The tool surface

A new `fit` subcommand group in `tools/competency_tools/`, beside `render` / `validate` / `audit` / `capabilities`:

| Command | Does |
|---|---|
| `competency fit init [--profile PATH]` | Scaffolds a blank `<id>.yaml` into the profile repo, pre-seeded with all 31 capabilities, each carrying its evidence-signal line as a guiding comment. Refuses to overwrite an existing profile. |
| `competency fit [run] [--profile PATH] [--render] [--include-incomplete]` | Loads ladder + demand + profile; computes; prints the ranking of fully-assessed seats, with incomplete seats in a separate "insufficient data" block. `--render` writes `<id>-fit.md` into the profile repo. `--include-incomplete` folds incomplete seats into the ordering as a labelled rough read. |
| `competency fit validate` | Pure structural gate (see §6). Also runnable via the existing `validate` if folded in. |

- **Make:** `make fit` at root (≡ `competency fit run --render`), `cd`-ing into `tools/` like the other targets.
- **Profile location:** resolved as `--profile` > env `COMPETENCY_PROFILE_DIR` > default `../competency-profile` (relative to repo root). No framework code hardcodes co-location; the default is *external to this repo* and gitignored-by-absence (the path simply isn't in this tree).
- **Write guard:** `fit` resolves the final `<id>.yaml` / `<id>-fit.md` path and verifies it stays **under the resolved profile directory** (the F5 slug constraint makes this belt-and-braces, not the sole defense), and refuses to write anywhere inside *this* repo's tree — a structural backstop against both path-escape and co-mingling private data with the publishable corpus.
- **Report provenance:** the rendered report header pins the **library, ladder, and `role-demand` versions** (their `version:` fields, or the repo commit) it was computed against — so a ranking is reproducible and a later target-model change is detectable rather than silent (D7).

---

## 6. Validation, error handling, testing

**`fit validate` (structural, pure, CI-safe — reads only committed public artifacts):**

| | Check |
|---|---|
| F1 | Ladder has exactly levels 1–7, each with a non-empty own-voice descriptor. |
| F2 | `signals` covers **every** active capability in `capability-library.yaml`, exactly once. |
| F3 | Each seat's `role-demand` capability set **equals** that seat's live `maps_to` union — every capability the seat draws on is demanded (no silent omission) and none is demanded that the seat doesn't draw on. Failures name the **missing** and the **extra** capabilities. (The library is the source of truth — the A9 "full-corpus coverage" analog. Without equality, an omitted capability inflates `comp_S` and hides a real gap from the ranking — §4.) |
| F4 | Every demand `level ∈ 1..7`; no duplicate capability within a seat; all six seats present. |
| F5 | (profile, when present) `profile.id` is a safe slug `^[a-z0-9][a-z0-9-]*$` (no path separators, no empty / `.` / `..` — it becomes a filename); every assessment capability resolves to an active library capability and appears **at most once** (no duplicate `capability`; names any dupes — the uniqueness already enforced for demand (F4) and ladder signals (F2), now consistent for the profile); `level ∈ 1..7`; **`evidence` non-empty** (enforces D3's evidence-backed rule); `date` is ISO. |
| F6 | (`role-demand`) every demand entry carries a **non-empty `rationale`** — D7's provenance gate. (That the rationale is *spine-grounded* and *result-independent* is a methodology rule, QA-enforced like the Crosswalk Integrity Protocol; F6 mechanically enforces only its presence.) |

F1–F4 and F6 run with no profile present (CI-safe, public-only). F5 runs only when a profile is supplied, and never requires the private repo to be present for the public checks to pass.

**Error posture:** validation failures are hard errors with the offending capability/seat named (same voice as `audit`/`capabilities`). A missing profile on `fit run` is a clear "no profile at PATH — run `fit init`", not a stack trace. Surplus/unassessed are *reported*, never silently dropped (§4).

**Testing:** unit fixtures pin the math — a hand-worked profile + a tiny demand set → known `raw_S`, `fit_S`, coverage, and completeness; a **two-seat fixture with unequal demand sizes where the raw and normalized orderings diverge** proves the ranking uses `fit_S` and that the divergence flag fires; an over-qualified capability proves surplus is discarded; an unassessed demanded capability proves it is **excluded, not imputed to 0**, and that its seat is held out of the primary ordering (into the "insufficient data" block) until `comp_S = 1.0`; `--include-incomplete` proves the override folds it back in, labelled. Structural validators get pass + each-failure-mode fixtures (including F3 missing/extra demand capability, F5 unsafe `profile.id`, F5 duplicate capability with conflicting levels, and F6 missing `rationale`). No web, no private-repo dependency in the test suite.

---

## 7. Phased rollout

- **PR 1 — Phase A (public scaffolding; committed here, useful on its own):** author `capability-ladder.yaml` (ladder + 31 signals); Claude drafts `role-demand.yaml` (with spine-grounded rationales) and the user confirms/adjusts the levels; add `fit validate` (F1–F4, F6) and wire it into `make`/CI. This PR ships the brief's named-but-missing "role demand expressed as capability requirements/levels" as a standalone, validated artifact, and establishes the **pre-registered, versioned scoring baseline** (D7) — committed before any Phase-D profile run.
- **PR 2 — Phase B + C (the engine + report):** `fit.py` (load/compute/scaffold/render) + the `fit init` / `fit run` CLI + `make fit` + F5 + the math/validator test suite + the report renderer.
- **Phase D — take it (no PR in this repo):** the public scoring model is already frozen + versioned (Phase A complete, D7). Bootstrap the separate `competency-profile` repo; `fit init`; fill in the evidence-backed profile; `make fit`; read the ranking. The **only** Phase-D correction loop is to your *own profile* (ratings/evidence you got wrong) — the demand/ladder are **not** touched in response to a result. If a genuine demand error surfaces, it goes back through Phase A on its own spine-grounded merits and **re-versions** the model (D7) — explicitly *not* justified by the ranking it would move.

**Staleness obligations (per CLAUDE.md, settled within the PR that triggers them):** Phase A updates the **capability-layer** handbook note (the ladder + demand are now part of the layer) and CLAUDE.md (new files); Phase B+C updates the **tooling** note (`fit` commands + `make fit`), the **data-model** note (pointers to `role-demand` + the profile entity), `docs/handbook/index.md`, and adds the spec link. A short **assess-match** handbook note (or a section appended to the capability-layer note) documents the public/private line and the computation.

---

## 8. Acceptance criteria

1. `capability-ladder.yaml` defines a 7-level own-voice ladder and an evidence signal for all 31 capabilities, reproducing no licensed SFIA descriptor text.
2. `role-demand.yaml` carries a user-confirmed required level for **exactly** every capability in each of the six seats' `maps_to` unions — no missing, no extra; F3 enforces the equality and names violations — and `fit validate` (F1–F4) passes in CI with no profile present.
3. `competency fit init` scaffolds a guided blank profile into the configured external repo, rejects an unsafe `profile.id`, and verifies the resolved write path stays under the profile directory and outside this repo's tree.
4. Given a profile, `competency fit` scores each seat over its assessed demanded capabilities (no 0-imputation), ranks **only fully-assessed seats** ascending by the **normalized demand-weighted mean gap `fit_S`** — with the raw weighted shortfall `raw_S` reported alongside and a **flag when the raw-sum ordering diverges** — lists incomplete seats in a separate "insufficient data — N of M unassessed" block, surfaces coverage + completeness, and `--render` produces the report in the profile repo.
5. The math is pinned by hand-worked unit fixtures (surplus-discarded, unassessed-excluded-not-imputed, normalized ranking with a raw/normalized divergence case) with no web or private-repo dependency.
6. No private data is ever committed to this repo; no `CAP-*`/private leak into the public corpus; integrity and SFIA-license rules hold.
7. A partially-assessed profile places **no** incomplete seat in the primary ordering by default; `--include-incomplete` is the only path that folds them in, and it labels them; tests cover the excluded-not-imputed math, the held-out-seat behaviour, and the override.
8. **No target leakage (D7):** the public scoring model (library + ladder + `role-demand`) is frozen and versioned **before** any profile run; each demand level carries a non-empty, spine-grounded `rationale` (F6); demand/ladder are never edited in response to a fit result; and every rendered report pins the library/ladder/demand versions it used.
9. The profile rejects **duplicate** capability assessments (F5), so the score never depends on parser first/last/double-count behaviour.

---

## 9. Tensions held

- **Lightweight vs. honest (D3).** The single ladder + per-capability signal is the minimum that still makes an evidence-backed rating meaningful; a full per-level-per-capability rubric matrix is explicitly *not* built. The `evidence` field being mandatory is what carries the rigor, not rubric volume.
- **Ranking legibility vs. a single number (D5).** `fit_S` decides the order, but the report leads with the per-capability gap table, shows `raw_S` alongside, and flags raw/normalized divergence — so the number is always explainable and the breadth effect is never hidden behind a black-box match score.
- **Co-location convenience vs. publish-safety (D6, brief G).** The separate repo costs a little setup but removes the `git add -A` footgun entirely ahead of the maybe-publish Goal 3, and the write-guard makes co-mingling a hard error rather than a discipline.

---

## 10. Out of scope (named, deferred)

- **Per-capability importance weights** independent of demand level (brief H) — the v2 seam, calibrated once a real profile exists (which this spec produces).
- **Multi-user / multi-tenant** anything — the profile is an entity (so it's *possible* later) but only one is built.
- **Interactive wizard / web UI / fit dashboard** — Goal 3.
- **Behavioral-questionnaire instrument** — the rejected heavier assessment option.
- **Goal 2 development pathways, KPI target-bands-by-level, re-assessment trend analysis** — the report *points at* priorities and the separate repo *retains* history, but building pathways/bands/trends is later work.
