# Shared Core-Facts Library — Design Spec

- **Date:** 2026-06-04
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans). Ships as **three separate PRs** (Phase 0 scaffold → Phase 1 seed+reconcile → Phase 2 QA-retarget+docs); each phase is independently shippable and green. The code-describing binding docs (CLAUDE.md, handbook, run-summaries) are updated per the repo's staleness rule as the final task of the phase that makes them stale.
- **Scope:** A new top-level **`facts/`** library that is the single source of truth for **cross-cutting external facts** — the canonical claim/value *and* its citation metadata — consumed by all six role renders. It exists to stop the same external fact (regulation dates, named benchmark figures) from being independently maintained, verified, and drifted in six roles. **Out of scope:** the ~1,800-line tail of role-local sources (a source used by one role stays role-local); any change to competency/KPI/archetype spine; the capability layer.
- **Motivating evidence:** the 2026-06-04 research-QA sweep — issues **#54** (EU AI Act Digital Omnibus dates drifted across roles: cio correct, ciso/cto stale), **#56/PR#59** (cio Flexera direction, now merged), **#57** (caio AI-policy source drift), **#58** (cross-role link rot). Each is the same disease: one fact, six independently-maintained copies in conflicting states.
- **Builds on / binds to:**
  - `docs/superpowers/specs/2026-05-30-capability-layer-design.md` — the proven in-repo model this mirrors: a versioned, role-agnostic library re-verified against its live sources (A7). `facts check` is the A7 analog for source metadata.
  - `tools/competency_tools/` — `render.py` (the `apply_citations` seam), `audit.py` (the leak-guard "lockstep" posture), `qa.py` (the research-QA validation suite), `capabilities.py` (the drift-check pattern), `cli.py` (subcommand surface).
  - `CLAUDE.md` + `_shared/style.md` — integrity rules (binding): never-fabricate, locked-source-list, DORA disambiguation, crosswalk confidence, forbidden dashes. **The library is a new home for facts, not a relaxation of any rule.**

---

## 1. Locked decisions (resolved this session — not relitigated)

| # | Decision | Resolution |
|---|---|---|
| D1 | **Unit of centralization** | **Combined facts + sources layer** — the library carries both the canonical *claim/value* and its *source metadata*, with the capability-layer's verify-against-live-source machinery. |
| D2 | **Claim ↔ prose relationship** | **Value injection.** Prose references a fact by a token; render substitutes the value, exactly as `[source-key]` citations resolve to `[n]` today. Each role keeps its own sentence/framing; only the value is single-sourced. |
| D3 | **Verification ownership** | **The library is the verify-once unit.** Each entry carries `verification: {status, verified_at, evidence}`. The research-QA sweep verifies the *library*; per-role QA stops re-checking shared facts and covers only role-local claims. |
| D4 | **Consumption architecture** | **Approach 2 — live facts, stamped+verified sources.** Fact tokens resolve at render time (unavoidable for injection). Shared *source* metadata is projected ("stamped") into each role's `sources.yaml` by a `sync` tool with an A7-style drift check, so the §14/source render path stays **byte-for-byte unchanged**. |
| D5 | **Computed status tag** | The `[Volatile …]` / `[UNVERIFIED …]` tag is **computed from `verification.status`**, not hand-typed per role. Flip `volatile → live` once → all six roles drop the hedge identically. |
| D6 | **Rollout** | **Three separate PRs**, Phase 0/1/2. Phase-1 fact set is fixed (see §7). |

---

## 2. Architecture & components

A new top-level **`facts/`** directory, mirroring `capabilities/` so the repo has one mental model for "role-agnostic, verified-against-source library."

| Piece | Committed? | Responsibility (one job each) |
|---|---|---|
| `facts/facts-library.yaml` | ✓ | **The master.** Two registries — `sources:` (citation metadata) + `facts:` (canonical claims → a source). Data only. |
| `tools/competency_tools/facts.py` | ✓ | `load_library` (parse + structural validation) · `sync` (stamp source fields into roles) · `check` (drift gate, A7 analog) · the `facts verify` prep/report glue. Mirrors `capabilities.py`. |
| `facts/_scratch/` | ✓ | `_facts-worklist.yaml` / `_facts-findings.yaml` / `_facts-verify-report.md` for the central verify pass (tracked, like other `_scratch/`). |
| CLI `facts` parent parser | ✓ | Subcommands `sync` · `check` · `verify-prep` · `verify-report`, registered alongside `capabilities` (cli.py:282 pattern). `make facts` target at root (≡ `facts check`). |
| `render.apply_facts` | ✓ | Render-time pass resolving `{{fact:…}}` tokens → values (+ computed tag). Sibling of `apply_citations`. |
| `audit` fact-token guard | ✓ | Lockstep complement to the citation-leak guard: no `{{fact:…}}` survives into `output/`/`_shared/`. |

**Unit isolation:** the YAML is inert data; `load_library` is the only parser; `sync` is the only writer into role files; `check` is the only drift gate; `apply_facts` is the only render substitution; `audit` is the only output backstop; `facts verify` is the only web-verification path. Each is independently testable.

---

## 3. Library schema

```yaml
# facts/facts-library.yaml
version: v1.0

sources:                                    # the citation metadata, single-sourced
  - key: eu-ai-act                          # GLOBAL key; equals the per-role stamped key
    title: "EU AI Act (Regulation (EU) 2024/1689) — implementation timeline."
    publisher: "European Commission"
    url: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
    ref_note: "Digital Omnibus political agreement 7 May 2026; pending OJ publication."
    used_by: [cto, cio, cpo, ciso, coo, caio]
    verification: { status: live, verified_at: 2026-06-04, evidence: "…quote…" }

facts:                                      # the canonical claims, each → a source
  - id: eu-ai-act-highrisk-annex3-date
    label: "EU AI Act high-risk (Annex III) application date"
    value: "2 December 2027"
    source: eu-ai-act                       # FK → sources[].key
    used_by: [cto, cio, cpo, ciso, coo, caio]
    verification:
      status: volatile                      # live | volatile | unverified
      verified_at: 2026-06-04
      evidence: "Council press release: '…deferred to 2 December 2027'."
```

### 3.1 Field ownership split (the crux of Approach 2)

A **shared `sources[]` entry owns the "what it is" fields**: `title`, `publisher`, `url`, `ref_note`.
Each **role keeps its "how I cite it" fields** in its own `sources.yaml`: `marker` (cto's `[P]`/`[S]`), `sid` (coo), `confidence`, `claim_anchor`, group placement, citation number.

`sync` writes **only** the shared fields into a role's matching entry; `check` compares **only** the shared fields. Consequence: cto's `[P]` marker and ciso's `confidence: High` on the same source are **fine and intended** — only a divergent **URL/title/publisher/ref_note** is drift, and that is exactly what is eliminated.

`sync` is a pure field-updater: it updates the shared fields of a role's **existing** entry matched by `key` and never creates, reorders, or regroups entries (group placement and ordering are role-local and author-owned). If a role listed in a library entry's `used_by` has no `sources.yaml` entry for that `key`, `facts check` **fails loudly** — the author adds the entry once (with its role-local fields) and re-runs. So the library can never silently inject a source into a role. **`facts sync` fails closed:** the CLI runs `validate_library` first and aborts (non-zero, writing nothing) if the master is structurally invalid, so a bad library can never be stamped into role files. *(Added per PR #60 review.)*

**All four shared fields are managed, including when the master value is empty.** If the canonical entry deliberately blanks `ref_note`/`publisher`, `sync` **clears** a stale role value (rewrites the line to `field: ''`) and `check` compares the field as empty — so a removed note cannot survive in a role's §14. To avoid churn, `sync` clears an existing field but never *inserts* an empty field that was already absent. (This closes a drift path an earlier "manage only non-empty fields" optimization would have left open.)

### 3.2 Computed status tag (D5)

The rendered hedge is a function of `verification.status`, applied by `apply_facts`:

| `status` | Rendered tag |
|---|---|
| `live` | *(none)* |
| `volatile` | `[Volatile - verified <Month Year>, reverify before use]` |
| `unverified` | `[UNVERIFIED - confirm before use]` |

The tag text uses plain hyphens (forbidden-dash compliant) and the corpus's existing volatile/unverified wording. Token variants control placement:

- `{{fact:KEY}}` → value only.
- `{{fact:KEY:tag}}` → emit just the computed status tag (so an author places the hedge once, e.g. at first mention, rather than on every reference).

### 3.3 Structural validation (`load_library`, enforced on every load)

- `version` present; `sources[].key` unique; `facts[].id` unique.
- every `facts[].source` resolves to a `sources[].key` (FK).
- every `facts[].used_by` ⊆ its `source`'s `used_by` — a role using a fact must be a role the source is stamped into, else `sync` never writes the source there and the role renders the fact next to an unresolved `[source-key]` citation. *(Added per PR #60 review.)*
- `used_by` ⊆ the six known role ids; non-empty.
- a shared entry is genuinely shared: `len(used_by) ≥ 2` (a one-role fact does not belong in the library — YAGNI gate, mirrors the capability layer's ≥2-role rule).
- `verification.status ∈ {live, volatile, unverified}`; a present `verified_at` must be a **parseable ISO date** (`validate_library` rejects e.g. `June 2026` / `2026-13-01`, so the gate certifies the library is renderable — `status_tag` → `_month_year` would otherwise raise). Only `volatile` *requires* `verified_at` (load-bearing — `status_tag` renders the dated hedge from it); `unverified` renders a static tag and needs no date.
  - **The not-in-the-future / freshness check is deliberately NOT at load time.** It needs a wall-clock, which would make the deterministic structural gate (`validate_library`/`check_library`, run by `make check`) time-dependent — a library valid today would fail tomorrow, breaking reproducible `make check`/CI. Freshness lives in the Phase-2 `facts verify-report`, which has a mockable run window (§5). Load-time = format + membership (deterministic); verify-time = freshness (clock-aware). *(Clarified per PR #60 review.)*
- library values lint clean against the role-forbidden dash set (caught centrally, once).
- a `facts[].value` contains **no `|` or newline** — fact values inject into §4 crosswalk tables (resolved after `_cell()` escaping in `render_section4`), so a delimiter would corrupt the generated Markdown. *(Added per PR #60 review.)*

---

## 4. Data flow into render

Prose keeps its own voice and pairs a fact token with the normal citation:

```
…most high-risk obligations apply from {{fact:eu-ai-act-highrisk-annex3-date}} [eu-ai-act].
        │ apply_facts (new)                                    │ apply_citations (unchanged)
        ▼                                                      ▼
…most high-risk obligations apply from 2 December 2027 [30].
```

- `render_role` loads the global library **once**, builds `fact_map` (id → resolved value, plus computed tag where the `:tag` variant is used), and runs `apply_facts` immediately alongside `apply_citations` (render.py:253 region).
- New token regex `_FACT_TOKEN = re.compile(r"\{\{fact:([a-z][a-z0-9-]*)(?::tag)?\}\}")` — double-brace, disjoint from `[slug]` citations and from Obsidian `[[…]]` vault links.
- The fact's `source` is already stamped into the role's `sources.yaml` by `sync`, so `[eu-ai-act]` resolves through the **completely unchanged** citation/§14 path. Source-side render is byte-exact (D4).
- **Facts resolve in all author content, at parity with citations:** prose pieces AND the generated **§4 crosswalk** cell content (`target`/`note`/`basis_note`/`tag`), where `apply_facts` runs after `apply_citations` in `render_section4`. **§14 (References) stays citation-only** — a pure generated source list, not author content. (Refined per PR #60 review; an earlier draft was prose-only.)
- **No silent failure:** `apply_facts` raises `ValueError` on an unknown `{{fact:KEY}}`, with source-file context (mirrors hardened `apply_citations`, render.py:237–249).

---

## 5. Verification retarget (research-QA → library)

The `research-qa` pipeline (`qa-prep` → web subagent → `_qa-findings.yaml` → `qa-report`) gains a library-targeted sibling:

1. **`facts verify-prep`.** Emits `facts/_scratch/_facts-worklist.yaml`: one tiered item per `sources[]` URL (liveness, ref_note accuracy) and per `facts[]` claim (value, evidence requirement keyed to status).
2. **Dispatch one web subagent** per the existing `prompts/_qa/research-qa.md` contract → `_facts-findings.yaml`.
3. **`facts verify-report`.** Deterministic validation, reusing `qa.py`'s suite where possible (date-consistency: `verified_at` not future, `fetched_at` within window and ≤ `verified_at`; evidence required on non-`ok` findings). **A finding *outcome* (`ok`/`changed`/`dead`/`redirected`/`unverifiable`) is a separate axis from the persisted `verification.status` (`live`/`volatile`/`unverified`).** Only an `ok` finding refreshes an entry's `verified_at`/evidence; the persisted status intent is **never** changed by a finding (flipping `volatile → live` stays a deliberate manual edit). `changed`/`dead`/`redirected`/`unverifiable` are reported as **action items and never stamped**, so a failed URL — the normal case — cannot persist a status the schema rejects. The stamped library is re-validated before write-back; an invalid stamp aborts. Writes `_facts-verify-report.md` (refreshed items + action items).

**Dissolves the tag-evidence gotcha** (memory `research-qa-sweep-gotchas`): shared facts now carry genuine *central* evidence, verified once — no dishonest per-role `[UNVERIFIED]` re-stamp without evidence. The internal-convention values that could never be honestly evidenced were never shared facts; they stay role-local, outside this library.

**Per-role QA shrinks:** `qa-prep <role>` excludes any prose claim that resolves to a `{{fact:…}}` token (covered centrally). The role sweep then covers only role-local prose + role-local sources. This is the concrete "verify once, don't litigate per role" payoff.

**Cadence:** `volatile` facts are re-verified each central pass; `live` facts periodically. `verified_at` makes staleness visible. (An optional `/schedule` reverify hook for volatile facts is noted, not required.)

---

## 6. Audit, error handling, testing

### 6.1 Guards (no-silent-failure posture)

1. **Render:** `apply_facts` raises on an unknown token (see §4).
2. **Audit leak guard:** a new regex flags any surviving `{{fact:…}}` in `output/`/`_shared/`; documented as lockstep with render (audit.py:13 philosophy).
3. **`facts check` — drift gate (A7 analog, capabilities.py:277):**
   - for every `sources[]` with role R in `used_by`, re-derive from the master and assert R's stamped **shared fields** match byte-for-byte; mismatch fails.
   - bidirectional integrity (like `maps_to` ↔ `seeded_by`): every `used_by` role must render the fact's **value**, and a role rendering the value must be in `used_by`. Only the **value** form `{{fact:ID}}` satisfies presence — the `{{fact:ID:tag}}` form renders only the hedge and is resolvable but does **not** count as value presence. The token scan covers a role's **whole fact surface — `prose/*.md` AND `spine/crosswalks.yaml`** (render resolves facts in §4 too) with a **broad** regex, and flags any token that is not a **resolvable** library id — both unknown ids and malformed shapes (`{{fact:Eu-AI-Act}}` / `{{fact:bad_id}}`, which render leaves as residue) — so the gate is self-sufficient without a render. *(Crosswalk surface, unknown/malformed-token scan, and value-vs-tag presence added per PR #60 review.)*
   - status ↔ rendered-tag agreement.
4. **Integrity rules unchanged.** Never-fabricate, locked-source-list, **DORA disambiguation** (library stores the two senses as distinct keys — `dora-fourkeys` vs `eu-dora` — enforcing the bare-"DORA" ban at the source), crosswalk confidence — all still bind.
5. **Where it runs:** `facts check` folds into **`make check ROLE=<role>`** (every role's gate asserts its stamped entries match master) and a standalone **`make facts`**. Drift cannot merge.

### 6.2 Testing & oracle strategy

- **Source/§14 path stays byte-exact** (D4): because `sync` stamps resolved entries, `test_oracle_diff[role]` and `test_cio_sources_round_trip_section14` hold; the migration re-renders once to reset goldens.
- **New unit tests:** `apply_facts` resolves a fixture token → expected value + computed tag (no role coupling); `facts check` **fails** when a stamped entry is mutated off-master (the gate bites); `sync` is **idempotent** (double-run is a no-op; a master edit updates exactly the affected role files); an unresolved `{{fact:…}}` left in a fixture output is flagged (mirrors the existing S-ID/unresolved-key leak tests).
- **Dash lint:** `facts check` lints library values against the role-forbidden dash set centrally — a stray em-dash in a value is caught once, not after it renders into six outputs.

---

## 7. Migration & rollout — three PRs

### PR 1 — Phase 0: scaffold, zero behavior change
`facts/facts-library.yaml` with empty registries; `facts.py` (`load_library`/`sync`/`check`); CLI `facts` parser + `make facts`; no-op `apply_facts` (no tokens exist yet); audit fact-token guard; unit tests for the new module + render pass. `make check` output for all six roles **unchanged** (no tokens, no stamped entries). Green.

### PR 2 — Phase 1: seed the library + reconcile keys (fixed scope)
Populate the initial set — the facts that actually drifted in the sweep — then for each: write the library entry → `sync` to stamp shared fields into the using roles → swap the in-prose value for a `{{fact:…}}` token → re-render → `make check`.

**Phase-1 fact set (corrected after usage verification, 2026-06-04).** Pre-write grep confirmed two originally-scoped items are **single-role** and therefore fail the §3.3 ≥2-role bar, so they are excluded (they stay role-local): **Verizon/DBIR** is cited only by ciso (the #55 drift was a QA false positive, not real divergence) and **Flexera** cloud-waste is stated only by cio (the #56 fix already merged cio-local in PR#59). The remaining set:

| Library entry | Verified usage | What it centralizes | Reconciliation |
|---|---|---|---|
| `eu-ai-act` (source) + facts `…-annex3-date` (2 Dec 2027), `…-annex1-date` (2 Aug 2028), `…-watermarking-date` (2 Dec 2026) | all 6 roles, **drifted** (cio/coo/caio at 2 Dec 2027; cto/ciso/cpo stale at 2 Aug 2026) | EU AI Act Digital Omnibus dates — **closes #54** | collapse the **two URLs** (artificialintelligenceact.eu vs digital-strategy.ec.europa.eu) to one canonical; fold **COO's split** `eu-ai-act-omnibus`/`eu-ai-act-framework` back to the shared `eu-ai-act` key |
| `dora-fourkeys` (source) + fact: the Four-Keys framing | cto, cio, cpo, caio (4 roles) | DORA delivery-metric framing | collapse `dora-dev` / `dora-2025` / `dora-devops`; **EU-DORA kept strictly separate** (`eu-dora`) per the disambiguation rule |
| `nist-ai-rmf`, `gartner`, `korn-ferry`, `spencer-stuart`, `nacd` (sources only) | multi-role | the foundational sources where metadata variance lives | unify `title`/`url`/`publisher`/`ref_note`; roles keep `marker`/`confidence`/`sid` |

This is where **#54** is absorbed (it becomes "add to library + `sync`," not six edits), and **#58** partially — via the foundational-source URL unification and the DORA key reconciliation. **#57** (caio AI-policy sources) is tracked separately and is **not** in Phase 1. **DBIR** (#55, closed false positive) and **Flexera** (#56, merged cio-local) are confirmed single-role and remain role-local — the ≥2-role rule holds.

### PR 3 — Phase 2: retarget QA + docs
`qa-prep <role>` excludes shared-fact claims; `facts verify` becomes the canonical sweep for them. Per the staleness rule, in the same PR: update `CLAUDE.md` (new `facts/` rules — never hand-edit stamped entries, edit the library + `sync`), the `research-qa` skill doc, and the **handbook** (new `facts-library.md` note + edits to `architecture.md`, `data-model.md`, `research-qa.md`, `tooling.md`), re-rendering any affected role in-branch.

### Scope discipline (YAGNI)
Only volatile cross-cutting facts + high-variance foundational sources enter the library. **A source or fact used by one role is not a library entry** — verified per item, not assumed (the Phase-1 pre-write grep dropped DBIR and Flexera on exactly this rule). The ~1,800-line role-local tail stays where it is; the library grows only when a fact proves cross-cutting.

---

## 8. Acceptance criteria

- Changing a Phase-1 fact's `value` or a shared source's `url` in `facts-library.yaml`, then `facts sync` + re-render, updates **all** using roles identically; `facts check` fails if any role's stamped shared fields diverge from the master.
- Flipping `eu-ai-act-highrisk-annex3-date` from `volatile → live` drops the computed hedge from all using roles in one edit.
- An unknown `{{fact:…}}` token fails render; a surviving token fails audit; an off-master stamped entry fails `facts check` (all three folded into `make check`).
- `make check ROLE=<role>` stays green for every role at each phase boundary; source/§14 oracle goldens are byte-stable except for the one intentional re-render in PR 2.
- `facts verify-report` produces a report whose flagged claims carry real central evidence; per-role `qa-prep` no longer lists shared-fact claims.
- #54 closable by the `eu-ai-act` library entries; #58 partially addressed by the foundational-source/DORA reconciliation; #57 remains separate; DBIR/Flexera verified single-role and excluded (≥2-role rule holds).
