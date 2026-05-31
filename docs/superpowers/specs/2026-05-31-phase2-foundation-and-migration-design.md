# Phase 2 (Spec 1) — Foundation + Multi-Role Migration — Design Spec

- **Date:** 2026-05-31
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Scope:** The **first of two Phase-2 specs.** This spec covers the **schema/tooling foundation** (archetype support, render-time citation styles, config-driven term rules) **and the lossless migration of `cto`, `cpo`, `ciso`, `coo`** into the spine + prose + `role.yaml` shape, each gated by the same byte-identical oracle that proved cio. **Native caio authoring, the capability Tier-B gate + library promotion (`provisional → stable`), and the follow-up-research QA agent are out of scope here** — they are Spec 2 (`docs/superpowers/specs/<date>-phase2-caio-and-promotion-design.md`, written after this spec's migration lands). Citation **unification** to a single style is also out of scope (deferred past Phase 2).
- **Source of truth this builds on:**
  - `docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md` §E (fan-out + role authoring/QA), §F (mode: plain parallel subagents at n=5), §A (decisions).
  - `docs/superpowers/specs/2026-05-30-data-model-and-prompt-engine-design.md` §9 (Phase-2 out-of-scope list), §7 (the cio migration recipe + oracle this generalizes), §3 (spine schema), §4 (render seam C).
  - `docs/superpowers/specs/2026-05-30-capability-layer-design.md` §5 (Tier-A/Tier-B checks — authoritative for the capability gate).
  - GitHub issue #9 (the Phase-2 issue this spec begins to discharge).
  - `CLAUDE.md` + each role's `_shared/style.md` — integrity rules (binding).

---

## 1. Decisions feeding this design

Phase 2 (issue #9) decomposes into a single-threaded **foundation** plus tracks with a hard dependency order:

```
0. FOUNDATION (this spec, lands first) — schema: archetypes + render-time citation styles;
   generalize render/audit to be fully role.yaml-driven.
        │
        ├─► 1. MIGRATE cto/cpo/ciso/coo  (this spec; parallel subagent-per-role — the §F fan-out)
        │
        └─► 2. AUTHOR caio natively  (Spec 2; generative, run core+caio-delta manually; QA after)
                    │
                    ▼
        3. CAPABILITY Tier-B gate + promote provisional→stable  (Spec 2; needs ALL roles' maps_to)
```

**Scoping decision:** foundation + the 4-role migration are coupled into **one spec** — the migration of cto/coo immediately validates the new archetype + citation schema, which cannot be fully proved in the abstract. caio (generative) + Tier-B promotion + the QA agent form **Spec 2**.

The three load-bearing forks, resolved during brainstorming:

| Fork | Decision | Why |
|---|---|---|
| **Citation policy / oracle** | **Preserve each role's existing token style and References-section format at render time** → `git diff output/` stays empty modulo declared normalizations (the lossless oracle cio had). Unifying everyone to `[n]` (brief decision A's end-state) is a **separate, isolated effort after Phase 2** where the only diff is renumbering. | The byte-oracle is the strongest possible proof a migration dropped nothing. Decision A wants one style *eventually*, but bundling the restyle into the migration destroys the oracle and entangles two diffs. |
| **Archetype schema** | **Hybrid: roster in spine, emphasis in prose.** A new `spine/archetypes.yaml` holds the enumerable roster (`A-NN`, name, one-line def, `source_key`, model name/intro); the qualitative per-competency emphasis ("Very High for A-03") stays in `prose/`; coo's Table C rides the existing crosswalk schema *when crosswalks are later structured* (prose until then, per B2). | Matches render seam (C): structure the enumerable, keep the voice in prose. Locks the A-IDs per the integrity rule and renders a non-drifting `_shared` view, without front-running per-competency *weight* calibration (deferred to v2 per the brief). The byte-oracle never forces this — every archetype mention in current output is prose — so this is a deliberate, bounded structuring. |
| **Prompt deltas for migration roles** | **Deferred — data-only migration.** Spec 1 migrates spine + prose + `role.yaml` + `maps_to` (+ crosswalks-as-prose); the monolithic `prompts/<role>-framework.md` stays as the (legacy-labeled) regeneration entry point. Deltas are authored later, only when a role is actually regenerated. | The cio migration recipe (spec §7) pointedly did **not** author a delta, and cio already proves the `core + delta` path. Authoring 4 faithful deltas adds substantial prompt work with **no byte-oracle** (engine proof is structural only) onto an otherwise oracle-gated spec. The archetype-aware prompt path is exercised by caio in Spec 2 regardless. |

---

## 2. Per-role facts (load-bearing reference)

Counted, not estimated (survey of each role's `_shared/*` + `output/`). These are the targets the migration must reproduce and the foundation must parameterize.

| Role | Citation token | Comps | KPIs | Sources | Archetypes | Notable term rules |
|---|---|---|---|---|---|---|
| **cio** (done) | `[n]` numeric | C-01..14 | M-01..31 | 49 | none | DORA (DevOps/EU) |
| **cto** | `[S-NN]` padded | C-01..14 | M-01..**32** | **52** (§14 entries; S-id labels run to S-54, sparse — gaps at 40/42) | **4** (A-01..04), separate `archetypes.md` | DORA; Platform sense; Architecture sense |
| **cpo** | `[n]` numeric (cpo's `style.md` says `[S-NN]` but its committed output uses `[n]`) | C-01..14 | M-01..30 | **45** | none | DORA; **"PM" ban** (Product/Project Manager, PMM) |
| **ciso** | `[S#]` bare | C-01..14 | M-01..29 | 36 | none | DORA; Spencer-Stuart CISO-archetype caution (crosswalk) |
| **coo** | `[n]` numeric | C-01..14 | M-01..31 | 53 | **7** (A-01..07), **embedded** in `competencies.md`, Bennett & Miles | DORA (EU-only); OpEx vs Operational Excellence; BPM; Operational Resilience |

References-section formats differ and must each reproduce byte-exact:
- **cto:** numbered entries where the per-entry marker VARIES (`[P]` = primary ×36, `[S]` = secondary ×16) — so the marker is a per-source datum, not a fixed template literal — grouped under headings — e.g. `41. (S-41) MIT CISR … [P] Accessed 2026-05-29.`
- **ciso:** NUMBERED entries (not bulleted) with an inline `[Sn]` label — e.g. `1. [S1] NIST CSF 2.0 …` — grouped under headings. The default `entry_id_regex` `^(\d+)\.\s` works for it.
- **coo / cio:** plain numbered entries — e.g. `1. Title, Publisher. URL (accessed …).`
- **cpo:** plain numbered entries with numeric `[n]` citations — e.g. `1. Silicon Valley Product Group … https://… [1]`.

All four migration roles use the **same 14-section structure as cio** (Part 1 = §1–4, Part 2 = §5–7, Part 3 = §8–14 + Limitations); **§7 = KPI registry, §14 = References**. The section *content* generalizes, but **§7/§14 heading formats differ across roles**: cio/coo use `## Section N.` (H2); cto uses `# N)` (H1); cpo/ciso use `## N)` (H2). The audit's section slicing was therefore made heading-format-tolerant and level-aware (`slice_section`) rather than generalizing unchanged — no role.yaml section-heading config is needed. (caio's 15-section structure — with §8 = KPI library, §15 = References, and a new §2 Role Definition — is the Spec-2 exception.)

---

## 3. Foundation — schema + tooling extensions

Single-threaded; lands as one PR **before** any migration fan-out, because parallel role agents would diverge on the archetype/citation schema exactly as the cio lesson warns. All changes are additive and back-compatible with cio (whose `render`/`audit`/`validate` must still PASS unchanged after the foundation PR — a regression gate).

### 3.1 Archetype schema (A1)

- **`models.py`:** add `Archetype {id, name, definition, source_key}` and `Archetypes {model_name, intro, archetypes: list[Archetype]}` + a `load_archetypes(path)` loader.
- **`spine/archetypes.yaml`** (only for roles that have archetypes): the roster + `model_name` + `intro`. cto = A-01..04; coo = A-01..07. A-IDs are locked identifiers (integrity rule: never rename/renumber).
- **`role.yaml`:** optional `archetypes:` block — `{ model: <name>, view: separate|embedded }`. `separate` → a standalone `_shared/archetypes.md` view (cto); `embedded` → the roster folds into the `_shared/competencies.md` view (coo). Absent for cpo/ciso/cio.
- **`shared_views.py`:** render the archetypes view from the roster + a `contract_views.archetypes` chrome block (preamble). `_shared` views keep their softer check (render cleanly, contain every ID) — they are not the hard oracle.
- **Containment:** A-IDs render into the board parts only via prose (they already do); the audit's existing ID checks are unaffected.

### 3.2 Render-time citation styles + per-role §14 (A2 — the fragile part)

- **`render.py` — citation token.** Add `format_citation(style, n)`: `numeric → "[{n}]"`, `s-id-padded → "[S-{n:02d}]"`, `s-id-bare → "[S{n}]"`. Thread `citation_style` through `apply_citations` so `[source-key]` rewrites to the role's token (currently hardcoded to numeric `[n]`). `number_map` maps key → the **citation number**: a source's explicit `sid` when set, else its 1-based position in group order (cio and every position-keyed role have no `sid`, so they are unchanged). The decoupling is required because ciso's committed oracle carries an S-id that is a fixed permutation of list order (`32. [S35] … 34. [S32]`), so the inline token and §14 label cannot be derived from position; only the emitted token *format* varies by style. The unresolved-`[key]`-slug guard (issue #10) is style-independent and stays.
- **`render.py` — `render_references`.** Currently emits cio's exact `{n}. {title}, {publisher}. {url} (accessed {date}). {ref_note}` under `### {group}`. Generalize to a **per-role §14 template** so cto's `{n}. (S-{n}) {…} [S] Accessed {date}.` grouped format and ciso's `{n}. [S{sid}] {…}` numbered format reproduce byte-exact. The template exposes both `{n}` (positional list numeral) and `{sid}` (the source's explicit S-id, defaulting to `{n}`), so ciso's permuted labels (`34. [S32]`) render correctly while position-keyed roles keep using `{n}`. The **§14 chrome is config too, not just the entry template**: the section heading (`section_heading` — cto `# 14) References` H1, cpo/ciso `## 14) References` H2, cio/coo `## Section 14. References`) and the per-group label (`group_heading` — cto/cpo render bold `**{name}**`, cio/coo/ciso `### {name}`). Defaults reproduce cio; a hardcoded heading or `### {group}` would force a non-empty diff on the other roles even with a correct entry template. The template + any per-role lead text live as chrome next to `sources.yaml` (the pattern `sources.yaml.intro` already uses). This is where byte-drift is most likely; the empty-diff oracle is the backstop. **The migration extracts each role's §14 entry strings verbatim into `ref_note`/`sources.yaml`,** as cio did — render reproduces, it does not paraphrase.

### 3.3 Config-driven term rules + width-safe audit (A3)

- **`config.py`:** replace the boolean `dora_rule` with a `term_rules:` list. Each rule: `{ banned: "<bare term regex>", allow_when: ["<required disambiguated form>", …] }` — a match of `banned` that is not part of an allowed form is a failure. Migrate cio's DORA check to one such rule (back-compat; the rendered cio output is unchanged, so cio still PASSes). Add per-role rules: cpo "PM", cto Platform/Architecture senses, coo OpEx/BPM/Operational-Resilience, each role's DORA variant.
- **`audit.py`:** replace the hardcoded DORA block (step 2) with a loop over `term_rules`. **Make citation/§14 checks citation-style-aware and not 2-digit-limited:** the current `\[(\d{1,2})\]` inline-cite and `^(\d{1,2})\.\s` §14-entry regexes are numeric-only, so they miss the `[S-NN]`/`[S#]` styles (cto/ciso) entirely; the 2-digit cap is also removed for safety (no committed role exceeds ~54, so width is future-proofing, not a present bug — the real driver is style). The range check must also allow **sparse** S-ids (cto's labels run to S-54 over 52 entries). Generalize to the role's citation style (extract `[S-NN]`/`[S#]`/`[n]` inline tokens; count §14 entries in the role's reference format; resolve each inline token to a §14 entry; assert entry count == `role.yaml.source_count`).
- **Per-metric `binding_phrase` stays optional** (empty → skipped). The tight KPI phrase→`M-id` check is best-effort per role: authored where a metric has a distinctive phrase, skipped otherwise. Roles without an authored phrase still PASS the rest of the audit.
- **Untouched, already-generic checks:** forbidden em-dashes (`forbidden_dashes` list), §7-bold-definition coverage, KPI in-range, competency-heading presence, CAP-* containment in `output/` **and** `_shared/*.md`.

### 3.4 Prose citation-integrity — the canonical-input gate (closes the adversarial-review gap)

**The empty-diff oracle has a blind spot the citation model must close.** `render.apply_citations` rewrites `[source-key]` → the role's styled token; a *positional* token left un-migrated in `prose/*.md` (a stale `[7]` for a numeric role, or `[S-07]` for an S-ID role) is passed through untouched and renders to the very token the output already expects — so the output diff stays **empty** even though the canonical prose still carries a positional citation. That defeats the whole point of key-based canonical citations: if `sources.yaml` is later reordered / regrouped / retemplated, the stale positional token does not move with its source and silently mis-cites. The byte-oracle (rendered output) cannot catch this; only validating the canonical *input* can.

**Foundation adds a prose citation-integrity check to `validate <role>`** (plus a matching render-time guard). For every `prose/*.md` file — and, when a role later structures them, the citeable fields of `crosswalks.yaml` (`intro`, `integrity_protocol`, per-table `preamble`/`load_bearing`, cells) — every bracket token must be one of:
- a `[source-key]` resolving to a key in `sources.yaml` (lowercase slug), or
- a whitelisted non-citation tag the renderer already passes through untouched: `[UNVERIFIED …]`, `[Public-documented]`, `[Inferred]`, `[Volatile …]`, or the `[n]` convention placeholder (`_CITE_PLACEHOLDERS`).

The lowercase-key arm **reuses render's own `_CITE_KEY` / `_CITE_PLACEHOLDERS`** (the pattern `_validate_crosswalks` already shares), so it is exactly as strict as `apply_citations` — which raises on any lowercase-slug bracket that is not a source key, Markdown-style `[text](url)` links included; board prose carries none, citing only by key. The genuinely new arm is positional: any **positional citation token** — `[S-NN]`, `[S#]`, or a bare-numeric `[n]` (the forms `_CITE_KEY` does *not* match and `apply_citations` silently passes through) — **fails** the check. Scope is deliberately the **board-document inputs** (`prose/*.md` + crosswalk chrome); it does **not** scan the `_shared`-view chrome (`role.yaml.contract_views`, `sources.yaml.intro`/`notes`), which legitimately *documents* citation forms with illustrative `[5]` / `[NEW-1]` examples and would false-positive.

Defense-in-depth mirrors the issue-#10 posture: `apply_citations` raises at render time on an input positional token (primary guard, as it already does for unknown keys), and `validate` asserts it independently pre-render (authoritative gate, no render required). The foundation's cio-regression gate runs this check on cio too — confirming cio's Phase-1 prose is already key-only.

### 3.5 What the foundation does **not** touch

The prompt engine (no archetype-aware delta/core changes — that lands with caio in Spec 2), `crosswalks.yaml` structuring for the 4 roles (B2: prose), and citation unification.

---

## 4. Migration — per role (parallel subagent-per-role; brief §F fan-out)

### 4.1 Recipe (generalizes the cio §7 recipe)

Per role, a single subagent produces:
1. **`spine/competencies.yaml`** — extract C-01..14 + domains from `_shared/competencies.md`; author binary `maps_to` against the capability library (§5). (coo: lift the embedded per-competency archetype-emphasis text into prose, not the spine.)
2. **`spine/kpi-registry.yaml`** — extract the M-registry; author `binding_phrase` where a metric has a distinctive phrase (optional).
3. **`spine/sources.yaml`** — extract every source with a stable `key`, preserving group order so positions reproduce the committed §14 list numerals; capture each §14 entry's verbatim strings (`ref_note`, lead text) for byte-exact reproduction. **ciso additionally:** give each source an explicit `sid` (its committed S-id), since these are a fixed permutation of list order (`32. [S35] … 34. [S32]`) and so cannot be derived from position.
4. **`spine/archetypes.yaml`** — cto and coo only; the roster (§3.1).
5. **`prose/*.md`** — move the `_scratch` section drafts; strip `=== MANIFEST ===` tails; rewrite inline `[S-NN]`/`[S#]`/`[n]` citations to `[source-key]`. The rewrite is **not assumed — it is checked** by the §3.4 canonical-input gate (no positional token may survive in prose). **Section 4 crosswalks migrate as prose** (`prose/section4-crosswalks.md`), per B2.
6. **`role.yaml`** — `citation_style`, `kpi_range`, `competency_range`, `source_count`, `forbidden_dashes`, `term_rules`, optional `archetypes:`, the three Part banners (verbatim), and `contract_views` chrome (preambles + orchestration metadata the spine does not hold).

### 4.2 Section 4 as prose; structuring deferred (B2)

Crosswalks migrate as `prose/section4-crosswalks.md`, exactly as cio did in Phase 1 **before** issue #8 structured them. Per-role `crosswalks.yaml` structuring (including coo's Table C as archetype-target cells) is a **deferred, separable follow-on** — it was its own PR (#8) for cio, is oracle-neutral, and adds render-from-spine benefits the lossless migration does not need. Keeping §4 as prose means the 4 roles do **not** use the `§4:crosswalks` render token (they use `read_prose`); a role declares `normalize: []` unless its §4 heading needs the cio-style normalization.

### 4.3 Per-role oracle (the gate — STOP and show the diff)

The cio Phase-1 gate, **strengthened by the §3.4 canonical-input check that cio's gate lacked**:
1. `competency render <role>` → `git diff <role>-framework/output/` is **empty modulo declared normalizations** (citation key→styled-token with identical tokens, plus any declared §4 heading normalization). Shown to the user.
2. `competency audit <role>` → **PASS** (all checks in §3.3).
3. `competency validate <role>` → **PASS**: spine loads against schema; IDs contiguous + in range; every `maps_to` target resolves to an **active** capability; refuses to certify publishable/stable while the library is `provisional`; **and the §3.4 prose citation-integrity check passes — every inline citation in `prose/*.md` is a `sources.yaml` key, with no positional `[S-NN]`/`[S#]`/`[n]` surviving.** This last check is what proves the citation *rewrite* actually happened, since an empty output diff alone cannot (§3.4).

If a diff is non-empty for any non-declared reason, the migration dropped or altered content — fix it; **do not** widen the declared-normalizations list to paper over a defect. A clean diff is necessary but **not sufficient**: it must be paired with a passing §3.4 check, or a prose file silently retaining positional citations would still register as a clean migration.

---

## 5. Capability `maps_to`

Author binary `maps_to` for all four roles so every listed role is **matchable on arrival**. The library already carries these roles' `seeded_by` (it was clustered from all five competency lists in Plan 1b), so this tags each competency with the existing `CAP-*` it draws on — no re-clustering. `validate <role>` enforces every target resolves to an `active` capability and that the role maps to ≥5 (Tier-A A5 for cio; Tier-B B1 for the others — the per-role count check).

The library **stays `provisional`.** Promotion to `stable` (the full Tier-B gate — reachability B2, migrations-completeness B3, no-`unverified`-anchor B4) is **deferred to Spec 2**, because issue #9 promotes "once **all** roles' authored maps exist" and caio is the sixth role (and may introduce new AI capabilities requiring a re-cluster). After this spec, five of six roles are matchable; Spec 2 adds caio and runs the promotion.

---

## 6. Staleness (same-branch rule, per CLAUDE.md)

Updated before each PR opens, in the same branch:
- **`CLAUDE.md`** — the four roles now live in the `spine/` + `prose/` + `role.yaml` shape and are render/audit/validate'd by `tools/competency_tools`; they keep their monolithic prompts as the (legacy) regeneration entry point until deltas are authored; archetypes are a spine roster + prose emphasis; per-role `term_rules` replace the cio-only DORA rule.
- Each migrated role's `_scratch/_orchestrator-notes.md` + `_RUN-SUMMARY.md` (regenerated), and the **regenerated `_shared/` views** (now rendered from the spine).
- **`tools/README.md`** — citation-style options, `term_rules`, the `archetypes:` block, and that `render`/`audit`/`validate` are role-generic.

---

## 7. Execution shape

- **Foundation = one PR** (single-threaded). Acceptance: all foundation tooling changes land **and cio still renders + audits + validates clean** (the regression gate — the new code must not perturb the proven role).
- **Then four role migrations as parallel subagents**, each an **atomic PR** gated by its own byte-oracle (§4.3). The cio reference + the per-role oracle make this a low-divergence fan-out — the brief §F "plain parallel subagents at n=5" case, and what `/dispatching-parallel-agents` is for. An ultracode workflow is unnecessary at this scale.
- Migrations may proceed in any order once the foundation lands; cto (archetypes + `[S-NN]` + sparse/decoupled S-ids over 52 sources) and coo (embedded archetypes + `[n]`) are the highest-signal first migrations because they exercise the most new schema.

---

## 8. Out of scope → Spec 2 (and beyond)

- **Native caio authoring** — the generation path: `core + caio-delta` run manually; the new `role-definition.md` 5th contract; the contested-role §2; the volatility rule; the stricter crosswalk protocol; the mandatory Limitations note. Needs the prompt engine's archetype-aware support (also Spec 2).
- **Capability Tier-B gate + library promotion** `provisional → stable`, including the caio re-cluster decision (map-to-existing vs add AI capabilities seeded by ≥2 roles).
- **The follow-up-research QA agent** that re-verifies sources/regulations/benchmarks live and flags `[UNVERIFIED]`.
- **Per-role `crosswalks.yaml` structuring** (follow-on, like #8) and **citation unification** to one style (deferred past Phase 2).
- **Prompt deltas** for cto/cpo/ciso/coo (authored only when a role is regenerated).

---

## 9. Risks / tensions held

- **Empty-diff blind spot on citation migration (adversarial review, 2026-05-31).** A positional token left un-rewritten in prose renders to the expected output token, so the byte-oracle alone cannot prove the prose was migrated to keys — leaving the key-based citation model unenforced and prose that silently mis-cites once sources are reordered. Closed by the §3.4 canonical-input gate (`validate` scans prose for positional tokens; `apply_citations` raises on them). This is why the oracle (§4.3) now pairs the empty diff with a passing §3.4 check.
- **Byte-exact §14 reproduction across four formats (§3.2)** — the fragile part, multiplied by four. Mitigated as cio was: extract entry strings verbatim into the spine, reproduce group order, and let the empty-diff oracle catch any drift. cto (52 sources, grouped, dual-label `[P]`/`[S]`, sparse decoupled S-ids to S-54) is the hardest.
- **Citation S-id decoupled from list position (PR #16 review, 2026-05-31).** Codex flagged that ciso's committed oracle labels sources with an S-id that is a fixed permutation of list order (`32. [S35] … 34. [S32]`), so the original position-only `number_map` could not reproduce ciso byte-exact — the inline token and §14 label would silently bind to the wrong source. Closed in the foundation: `Source.sid` (optional) drives the citation number when set, the §14 template gains a `{sid}` placeholder, and the §14 audit's `entry_id_regex` reads the S-id; cio and every position-keyed role are unaffected (no `sid` → position, as before).
- **Term-rule disambiguation is containment, not a proximity window (PR #16 review, 2026-05-31).** Gemini flagged the fixed `±` window as too narrow for long prefixed disambiguators (coo's planned `Operational Excellence (OpEx)`). The literal widen-to-30 fix was rejected — it false-PASSES a genuinely bare term that merely sits near a disambiguated one. `term_rule_failures` now excuses a bare match only when its span is *contained within* an actual occurrence of an `allow_when` form (exact for any prefix length; matches the §3.3 "not part of an allowed form" wording).
- **§14 heading/group chrome is per-role config (PR #16 review #2, 2026-05-31).** Codex flagged that generalizing only the entry template still hardcoded cio's `## Section 14. References` heading and `### {group}` label, so cto (`# 14) References` + bold group labels) and cpo/ciso (`## 14) References`) would diff non-empty even with a correct template. Closed by adding `section_heading` + `group_heading` to the per-role `references` chrome (defaults reproduce cio); see §3.2.
- **Crosswalk positional-citation gate was unimplemented vs the spec (PR #16 review #2, 2026-05-31).** Codex flagged that the §3.4 positional arm scanned only `prose/*.md`, while §3.4 already declares crosswalk chrome in scope — so a stale `[7]` in a `crosswalks.yaml` field passed `validate` yet `apply_citations` would raise at render. Closed by adding the positional check to `_validate_crosswalks.check_cites` (covers intro/integrity_protocol/closing/preamble/load_bearing + cell target/note/basis_note), matching the spec's stated scope; cio remains clean.
- **Citation S-ids may be sparse, not dense 1..count (PR #16 review #3, 2026-05-31).** Codex flagged that `citation_failures`' out-of-range arm used `n > source_count`, but S-id labels are sparse and decoupled from list position — cto's §14 labels run to `S-54` (with gaps, and `(S-54)` sits at an early list entry). With the correct `source_count` (the §14 *entry* count), a valid `[S-54]` was false-failed as out of range. Closed by bounding the range arm at the highest id actually defined in §14 (`max(refs14)`), not the entry count; `dangling` (`cites − refs14`) remains the authoritative resolution check. For dense numeric roles `max(refs14) == source_count`, so cio is unchanged. **NB:** this also surfaced — and this PR corrected — that the role table's cto/cpo source counts were overstated (`109`→`52`, `103`→`45`; the audited truth is the committed §14 entry count). ciso/coo/cio were already correct.
- **Audit width/style assumptions (§3.3)** — the current `\d{1,2}` regexes silently undercount cto/cpo. The foundation must fix this *and* the foundation's cio-regression gate must still pass; a generalization that breaks cio is wrong.
- **Flattening (brief tension H)** — held by keeping all archetype *emphasis* and all crosswalk narrative in prose; only the archetype *roster* and (later) crosswalk *cells* are structured. The spine never stores prose-grade definitions.
- **Provisional library binding** — `maps_to` is authored against a `provisional` library; `validate` refuses to certify any role publishable/stable until Spec 2 promotes it. No personal-layer or app surface binds to `CAP-*` in this spec.
