# Citation Unification to a Single Style (`numeric` `[n]`) — Design Spec

- **Date:** 2026-06-02
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Scope:** Unify the three inline citation **token** styles in use across the six roles onto one — `numeric` `[n]` — and **delete the token-style abstraction** (`citation_style` + the s-id `format_citation`/audit branches). This re-renders `cto` and `ciso` `output/` (the only two non-`numeric` roles) and re-freezes their byte oracles; `cio`/`coo`/`cpo`/`caio` stay byte-identical. **`sid` is explicitly retained** — it is an orthogonal, live numbering mechanism (decoupling a source's citation number from its list position), used by `coo` *under* `numeric` style, not part of the token-style fork (see §1). **Out of scope:** section-heading-convention unification (tracked separately in **#42**), and any change to prose content, sources, KPIs, competencies, or crosswalk cells. This discharges **Item 2 of the post-Phase-2 backlog (#29)**.
- **Source of truth this builds on:**
  - `docs/superpowers/specs/2026-05-31-phase2-foundation-and-migration-design.md` — the foundation that made citation style render-time configurable (`citation_style`, the `Source.sid` decoupling, the per-role `references` chrome). This spec **reverses the configurability** now that one style is chosen.
  - GitHub issue **#29** (Item 2 — the deferred decision this spec resolves) and **#42** (the heading follow-on filed during this brainstorming).
  - Closed precedent **#21** (decoupled-`sid` ordered-list rendering bug) — its mechanism (`sid`-keyed bullets in `_shared/sources.md`) is **retained**, because `coo` relies on decoupled numbering; we do not retire it.
  - `CLAUDE.md` + each role's `_shared/style.md` — integrity rules (binding).

---

## 1. Decision and rationale

The per-role styles (`cio`/`coo`/`cpo`/`caio` `numeric` `[n]`; `cto` `s-id-padded` `[S-NN]`; `ciso` `s-id-bare` `[S#]`) were deliberate at migration time, preserved to keep each role's byte-exact oracle. They are unified now because three styles complicate later stages that analyze and compare across roles, and because the "stability" argument for s-ids is already moot: **prose cites by stable source *key* for every role** — the inline token is applied purely at render time — so reordering sources only renumbers, leaving prose untouched. There is no functional benefit to s-ids under the key-based model.

The forks resolved during brainstorming:

| Fork | Decision | Why |
|---|---|---|
| **Unify at all?** | **Yes — end-state now, pay the migration once.** | Belt-and-suspenders: carrying three styles into later analysis/comparison stages is the cost we are removing; do it once. |
| **Target style** | **`numeric` `[n]`** for all six roles. | Already used by 4 of 6 roles; simplest; the foundation spec's stated end-state. `cto`/`ciso` re-render to positional `[1]..[N]`. |
| **`cto`'s `[P]`/`[S]` marker** | **Keep as data and keep rendering it** in `cto`'s §14. | The `[P]` (primary, ×36) / `[S]` (secondary, ×16) marker is a per-source classification datum, not the citation style. It is orthogonal to the s-id label and survives. |
| **§14 scope** | **Strip only the s-id labels** (`(S-NN)`, `[S#]`); keep per-role grouping, heading wording, and the `cto` marker. | The s-id labels *are* the unified-away style and must change so §14 leading numbers match the new positional `[n]` tokens. Everything else in §14 is independent chrome and stays. |
| **Section headings** | **Leave as-is** (each role keeps its whole-document heading convention). | The §14/§15 References heading follows each role's section-heading convention, which differs across roles for *every* section, not just References — so heading unification is a separate, whole-document editorial effort (**#42**), not part of citation unification. |
| **Token-style abstraction** | **Delete** it — collapse `citation_style` to one `numeric` path. | Unification becomes enforced *by absence*: no future role can re-fork the *token* to s-id via config. The general per-role `references` chrome (grouping, marker template, heading wording) and the orthogonal `sid` mechanism are retained. |
| **`sid` (numbering axis)** | **Keep** — it is not the token-style fork. | Citation style and numbering scheme are *two independent axes* (see below). `coo` uses `sid` live under `numeric` style for stable decoupled numbering; deleting it would change a role the unification need not touch and remove a useful authoring feature. |

**The two axes (the correction that scoped this spec).** "Citation style" splits into (1) the **token format** — `[n]` vs `[S-n]` vs `[Sn]` — the three-way divergence the brief named, and (2) the **numbering scheme** — *positional* (number = list position) vs ***`sid`-decoupled*** (number detached from position). They are independent: `coo` is `numeric` *and* `sid`-decoupled. Concretely, `coo`'s `eu-ai-act-framework` sits at file position 30 but is cited **`[53]`** (it was appended into a topic group yet given the next free number so existing `[30]`..`[52]` citations did not shift), and `coo`'s §14 renders file-ordered but numbered by `{sid}` — so `53.` literally prints between `29.` and `30.`. This spec unifies **axis 1 only**. `sid` (axis 2) stays, with `marker` and the `references` chrome.

---

## 2. Per-role blast radius

The canonical, analyzable layer is already uniform (prose + spine cite by key). The token-format divergence lives in two render-time places: the inline token shape and the §14 s-id labels. This spec collapses both; it keeps the `sid` numbering axis and the `marker` field.

| Role | Today | After | `output/` change |
|---|---|---|---|
| `cio` / `cpo` / `caio` | `numeric` `[n]`, no `sid`, no `marker`, positional | unchanged | **byte-identical** (only a dead `citation_style` key removed from `role.yaml`) |
| `coo` | `numeric` `[n]`, **`sid`-decoupled** (e.g. `[53]` at list pos 30), no `marker`; §14 `- **{sid}.** …` | unchanged — **keeps `sid`** and its `references` block | **byte-identical** (only the dead `citation_style` key removed) |
| `cto` | `s-id-padded` `[S-NN]`; sparse `sid` (gaps, decoupled, runs to S-54 over 52 sources); `[P]`/`[S]` marker; §14 `{n}. (S-{sid:02d}) … {marker} …` | `numeric` `[n]` positional `[1]..[52]`; **drops its (now purely cosmetic) `sid`**; **keeps** `marker`; §14 `{n}. … {marker} …` | inline tokens renumber; §14 loses `(S-NN)`; `_shared/*.md` re-render; oracle re-frozen |
| `ciso` | `s-id-bare` `[S#]`; permuted `sid`; §14 `{n}. [S{sid}] …` | `numeric` `[n]` positional `[1]..[36]`; **drops its `sid`**; §14 `{n}. …` | inline tokens renumber; §14 loses `[S#]`; `_shared/*.md` re-render; oracle re-frozen |

`cto`/`ciso` drop **their own** `sid` because it was load-bearing *only* through the s-id token; with `numeric` tokens their citations simply become positional. The shared `Source.sid` *field* stays (coo populates it). The §14 *leading* numbers for `cto`/`ciso` are already positional, so list order and entry numbering do not move; only the inline tokens (previously bound to the s-id label) and the parenthetical/bracketed s-id labels change. **Prose is untouched for all six roles** — it already cites by key, and a `validate` gate forbids positional tokens in prose.

---

## 3. Data and config changes

**`cto-framework/spine/sources.yaml`** — remove every `sid:`; **keep** `marker:`. (Safe because the shared `Source.sid` field is retained for `coo` — removing the `sid:` *lines* here just makes `cto` positional.)

**`cto-framework/role.yaml`**
- Drop the `citation_style` key.
- `references.entry_template`: `{n}. (S-{sid:02d}) {title}. {url} {marker} Accessed {date}.` → `{n}. {title}. {url} {marker} Accessed {date}.`
- Remove the `entry_id_regex` override (revert to the default `^(\d+)\.\s`, which reads the positional leading number).

**`ciso-framework/spine/sources.yaml`** — remove every `sid:`.

**`ciso-framework/role.yaml`**
- Drop the `citation_style` key.
- `references.entry_template`: `{n}. [S{sid}] {title} {url}` → `{n}. {title} {url}`.
- Remove the `entry_id_regex` override (revert to default).

**`cio` / `coo` / `cpo` / `caio` `role.yaml`** — remove the now-dead `citation_style: numeric` key (input-only; no output effect). **Do not otherwise touch `coo`** — keep its `sid:` values, its `references` block (`entry_template: "- **{sid}.** …"`, `entry_id_regex`), and its decoupled numbering exactly as-is; `coo` must render byte-identical.

**Content text that describes the s-id scheme (the guard does NOT protect these).** The §14 *intro* strings (rendered) and several YAML comments (not rendered) explain the old citation scheme and must be reworded to numeric — the normalized-diff guard (§5) blanks s-id shapes, so a forgotten edit here would be *masked*, not caught; the §5 residue grep is the backstop.
- **`cto-framework/spine/sources.yaml` `intro:`** (rendered into §14) — *"Inline citations … use the stable source ID (for example **[S-07]**); each endnote below is labeled with its **S-ID** …"* → reword to the numeric scheme (e.g. *"… use the endnote number (for example [7]); each endnote below is numbered …"*). Keep the trailing `\n` and the `Type: P = … S = …` legend (markers stay).
- **`ciso-framework/spine/sources.yaml` `intro:`** (rendered into §14) — *"Citations in the text use these IDs (for example **[S4]**)."* → *"… use these numbers (for example [4])."*
- **`_shared/` contract views (rendered + hand-written) — added after the cto migration surfaced them.** Both roles carry s-id refs here that `apply_citations` does NOT touch (this chrome is verbatim): (a) the `role.yaml` `contract_views.sources` **preamble** and **notes** (rendered into `_shared/sources.md`) — reword the "stable S-ID (for example `[S-07]`/`[S4]`); reconciliation renders S-IDs …" language to source-key/numeric, and rewrite any `[S-NN]`/`[S#]` token in a NOTE to its **source key** (cto's `[S-01]`/`[S-54]` → `[dora-2025]`/`[dx-core-4-benchmarks]`); (b) the **hand-written `_shared/style.md`** — its citation *instruction* (cto: "cite using the stable S-ID … do NOT invent `[1][2]`"; ciso: "ID from `_shared/sources.md` (e.g. `[S4]`)") and any example `[S-NN]`/`[S#]` refs must move to the source-key scheme. `style.md` is not re-rendered, so edit it directly.
- **`role.yaml` Part-1 banner** if it names the scheme (cto's said "Source IDs (S-XX) resolve to …") — reword to the numeric scheme; it renders into output Part 1.
- **YAML comments (accuracy only, not rendered):** `cto-framework/spine/crosswalks.yaml` ("map to **[S-NN]** at render time" → "[n]"); `ciso-framework/spine/sources.yaml` (the multi-line permutation/`sid` comment — now wholly stale, remove/rewrite); `ciso-framework/spine/crosswalks.yaml` ("map to **[S#]** … (s-id-bare)" → "[n]"); the cto/ciso `references`-block comments.

---

## 4. Tooling changes (delete the token-style abstraction)

Only the **token-style** code is removed; everything that serves the `sid` numbering axis or the `marker`/`references` chrome stays. In `tools/competency_tools/`:

- **`models.py`** — **keep `Source.sid`** (coo uses it) and **keep `Source.marker`**. `Sources.number_map()` is **unchanged** (it already falls back to position when `sid is None`, so `cto`/`ciso` go positional automatically once their `sid:` lines are gone, while `coo` stays decoupled). Remove `citation_style` from `RoleConfig` and from `load_role` (so `role.yaml` no longer needs the key; an extra key would be ignored regardless).
- **`render.py`** — `format_citation` collapses to `f"[{n}]"` (drop the `style` parameter and the `s-id-padded`/`s-id-bare` branches). `apply_citations` drops its `style` parameter (always numeric) — update its two `render_role` call sites. **`render_references` is unchanged** — it must keep threading `{sid}`/`{marker}` (coo's template uses `{sid}`; cto's keeps `{marker}`). **Keep** `_POSITIONAL_CITE` and its rejection of `[1]`/`[S-01]`/`[S1]` in prose — prose must still cite by key only.
- **`shared_views.py`** — **unchanged** (its `use_bullets`/`num = sid or n` logic still serves coo's decoupled numbering). As a *consequence* of `cto`/`ciso` dropping their `sid`, their `_shared/sources.md` flips from the bullet form back to a plain numbered list (`use_bullets` is now false for them); this is an expected re-render, not a code change.
- **`audit.py`** — `_INLINE_CITE` collapses to the single numeric regex; `citation_failures` drops its `style` parameter (one path). **Keep** the per-role `entry_id_regex` config (coo's `'^- \*\*(\d+)\.\*\*\s'` still needs it) and the `max(refs14)` range-bound (coo's refs are dense-but-reordered, so `max == source_count` holds; keep it rather than hard-code). **Add a standing S-ID residue guard** (`_SID_RESIDUE = \[S-?\d+\]`) over each `output/` part and each `_shared/*.md` view: post-migration the numeric scan `\[(\d+)\]` ignores an uppercase-`S` token and `_UNRESOLVED_CITE` matches lowercase keys only, so a stale `[S-07]`/`[S7]` in a partially-regenerated or hand-edited file would otherwise pass `audit` silently. The §5 normalized-diff guard + residue grep cover the *one-time* migration; this guard makes `audit` the standing gate for future drift. The digit is required, so cto's bare `[P]`/`[S]` §14 markers and valid numeric `[n]` are not matched. (PR #43 review, codex P2.)
- **`qa.py`** — `citation_label` becomes `format_citation(nmap[src.key])` (drop the `rc.citation_style` argument). `nmap` keeps its `sid` fallback, so coo's labels stay decoupled.
- **`cli.py`** — `_validate_prose_citations` is unchanged in intent (still rejects positional tokens + unknown keys).

The general `references` chrome (`entry_template`, `section_heading`, `group_heading`, `group_heading_blanks`, `grouped`, the per-source `marker`, `entry_id_regex`) and the `sid` mechanism **all stay**. Only the *token-style* fork is removed.

**Tests** — remove only the *s-id-token* assertions; keep every *sid-mechanism* test (`coo` still exercises decoupled numbering):
- `test_render::test_render_references_s_id_template` — remove/rewrite: the s-id `entry_template` shape is gone, but a `{sid}`-template test should remain (coo-shaped) since `render_references` still threads `{sid}`.
- `test_audit_failures` s-id arms (`…_numeric_and_s_id_and_width`, `…_allows_sparse_s_ids`) — drop the `s-id-*` cases; keep the numeric case. (No role is sparse after `cto` goes positional; `coo` is dense-but-reordered.)
- Any `test_models` / `test_shared_views` assertion on `number_map` decoupling or `use_bullets` — **keep** (now anchored by coo, not cto/ciso).
- The byte oracle is **`test_oracle_diff::test_rendered_output_matches_committed_head`** — it re-renders and `git diff`s the committed parts, so "re-freeze" = commit the new `cto`/`ciso` output; the test then passes unchanged. **coo must stay green here** — the explicit proof we kept its `sid` intact.
- **New `cto` marker-preservation test** — assert the re-rendered `cto` §14 carries exactly 36 `[P]` + 16 `[S]` markers bound to the same source keys (the positive check from §5.3), so a future render change cannot silently drop or swap markers.
- Positional-token-rejection tests (`apply_citations` raises; prose `validate` flags `[S-01]`/`[S1]`/`[n]`) — **keep**; the prose gate still rejects all three forms.

**Prompts are unaffected.** The engine core + deltas describe citations abstractly ("cite only from `sources.md`"; `cto`'s §14 as "Numbered endnotes … grouped by type") and never encode the s-id token format. No delta edits, no prompt re-assembly, and no `test_prompt_engine.py` re-freeze are required.

---

## 5. Lossless verification (transform-and-guard)

The migration oracle cannot be "empty diff" — `cto`/`ciso` `output/` changes by design. Instead, prove the change is *exactly* a citation renormalization and nothing else:

1. **Pre-flight** — render `cto`/`ciso` with the *current* config and assert byte-identical to the committed `output/` (confirms the renderer reproduces today's output before any edit).
2. **Normalized-diff guard** — take old vs new `output/`; blank out **only the digit-bearing citation and s-id-label shapes** — inline numeric `\[\d+\]`, old inline s-ids `\[S-?\d+\]`, and the §14 s-id labels `\(S-\d+\)` — in both, then assert the residual diff is **empty except the declared §14-intro rewording** (the two `intro:` sentences enumerated in §3, which intentionally drop the "stable source ID"/"S-ID" wording). Outside those enumerated intro lines the remainder must be byte-identical, proving the rest of the change was citation tokens + s-id labels only, with no reflow or content drift.
2b. **No-residual-s-id check (completeness)** — grep the re-rendered `cto`/`ciso` `output/` **and `_shared/`** with an **open-ended** pattern `\[S-?[0-9N#]` (plus `\(S-[0-9]`); expect **zero matches**. Use the open-ended form (no required closing `]`) so it also catches **range notation** like `[S-44..S-50]` — a closing-`]`-anchored pattern (`\[S[-#0-9Nn]+\]`) silently misses ranges, which is exactly how a dangling `[S-29..S-31]` survived in a cto `_shared/sources.md` NOTE until the final whole-branch review (2026-06-02). This catches a forgotten intro/convention edit that the §5.2 guard would *mask* (it blanks those shapes). The pattern requires ≥1 char after `S`, so it excludes the legitimate letter-only `[P]`/`[S]` markers and never false-fails on them. **`_shared/` is in scope** (added after the cto migration surfaced it): the hand-written `_shared/style.md` and the `contract_views` preambles/notes (rendered into `_shared/sources.md`) also carry s-id references — see §3. **The guard must NOT blank `cto`'s letter-only `[P]`/`[S]` markers** — they are the one preserved non-style bracketed field, so they must remain in the normalized text where any deletion, `[P]↔[S]` swap, or drift surfaces as a diff. (Markers are unambiguously distinguishable from every changing citation/label: markers are letter-only, every changing token is digit-bearing. In `cto`'s §14 specifically, the s-id label is *parenthesized* `(S-NN)`, so the only bracketed tokens there are the markers — a blanket `\[...\]` blanking would mask marker corruption exactly where it is the sole bracketed field.)
3. **Marker-preservation assertion (`cto`, independent of the diff)** — assert the re-rendered `cto` §14 carries exactly **36 `[P]` + 16 `[S]`** markers, each bound to the same source key as before. This is a positive check that the preserved field survived, not a reliance on absence-of-diff.
4. **`audit` + `validate` PASS** for both roles (citations resolve to §14; §14 entry count matches `source_count`; prose cites by key; no unconverted keys leak to output).
5. **Re-freeze** the byte oracle by committing the new `cto`/`ciso` `output/`; `test_oracle_diff` (which re-renders and `git diff`s the committed parts) then passes unchanged.
6. **Regression gate** — `cio`/`cpo`/`caio` *and especially `coo`* `output/` stay byte-identical. `coo` is the load-bearing check: it proves the `sid` mechanism survived the token-style deletion (a regression that broke decoupled numbering would change `coo`'s `[53]`-at-position-30 citation and fail here).

---

## 6. Staleness (same-branch, per CLAUDE.md)

Updated before the PR opens, in the same branch:

- **`CLAUDE.md`** — substantial. Rewrite all per-role citation-style prose: the `cto` `[S-NN]` / `s-id-padded` / sparse-`sid` discussion, the `ciso` `[S#]` / `s-id-bare` / permuted-`sid` discussion, the "Citation style differs per role" lines, and the round-2 `numeric`/`s-id-padded`/`s-id-bare` configurability mentions → "all six roles use `numeric` `[n]` tokens; the token-style abstraction was removed; **`coo` keeps its decoupled `sid` numbering** (e.g. `[53]` at list position 30) under `numeric` style, and `cto` retains the `[P]`/`[S]` marker as a per-source datum in its §14." Do **not** delete `CLAUDE.md`'s `sid`/decoupled-numbering explanations — they still describe live behavior (coo).
- **`cto`/`ciso` `_shared/*.md` views** — re-rendered from the updated spine + `role.yaml`; note `_shared/sources.md` flips from bullets to a plain numbered list for these two (a consequence of dropping their `sid`). `coo`'s `_shared/sources.md` stays bullets.
- **`cto`/`ciso` `_scratch/_orchestrator-notes.md` + `output/_RUN-SUMMARY.md`** — drop s-id references.
- **`tools/README.md`** — citation style is no longer a per-role option (single style); remove `s-id-padded`/`s-id-bare` from the documented config surface, note `sid` is gone and `marker` is retained.
- **`ciso` QA proof** — `qa-prep ciso` hashes `role.yaml` + `spine/sources.yaml` + `prose/*.md`; editing `ciso`'s `role.yaml` and `sources.yaml` changes that input manifest, so `qa-report ciso` would flag stale inputs. Because **no externally verifiable fact changes** (URLs, titles, claims, dates are untouched — only the dropped `sid` and the cosmetic citation label), the verification verdicts carry over: **re-baseline** by re-running `qa-prep ciso` to regenerate the work-list against the new hashes, re-stamp the findings' input manifest, then `qa-report ciso` to re-render. **No live re-verification** is required. (`ciso` is the only role with committed QA artifacts.) *Conservative alternative if preferred at implementation time: a full live QA re-run.*
- **Issue tracking** — this PR closes **#29 Item 2**; **#42** carries the deferred section-heading unification.

---

## 7. Execution shape

**One atomic PR.** The tooling deletion and the two re-renders are interdependent — `sid` support cannot be dropped while spines still use it, and the spines cannot drop `sid` while the renderer still expects it. The PR lands: spine/config edits (§3) + tooling deletion (§4) + re-rendered `cto`/`ciso` `output/` and `_shared/` views + re-frozen oracles (§5) + the staleness updates (§6), gated by the transform-and-guard verification and the four-role byte-identical regression gate.

---

## 8. Risks / tensions held

- **Non-empty oracle diff.** Unlike the Phase-2 migrations, this intentionally changes `cto`/`ciso` `output/`. Mitigated by the §5 transform-and-guard, which makes "lossless" provable: every changed line must be a citation token or an s-id label, or the guard fails.
- **Guard masking the preserved marker (adversarial review, 2026-06-02).** A naive "blank every `[...]` token" normalized-diff would also blank `cto`'s `[P]`/`[S]` markers — and since `cto`'s §14 s-id label is parenthesized, the markers are the *only* bracketed tokens there, so marker deletion/swap/drift would pass the supposedly lossless check undetected. Closed in §5 by blanking only digit-bearing citation/label shapes (never the letter-only markers) and adding the positive 36-`[P]`/16-`[S]`, bound-by-key marker-preservation assertion.
- **`sid` is a second axis, not part of the token fork (discovered during plan drafting, 2026-06-02).** The brainstorming spec wrongly assumed `numeric` ⇒ positional and that `sid` "loses all function," so it proposed deleting `sid` and called `coo` byte-unchanged for the wrong reason. In fact `coo` is `numeric` *and* `sid`-decoupled (`[53]` at list position 30), so deleting `sid` would silently renumber `coo` and reorder its §14. Corrected to **keep `sid`** as a retained numbering mechanism and unify only the token style; `coo` stays byte-identical *because* `sid` is kept, and the §5.6 coo regression gate enforces it.
- **`cto`/`ciso` lose their own citation numbers.** Dropping `cto`/`ciso` `sid` makes their tokens positional, so the previously-distributed `cto` `[S-41]` / `ciso` `[S7]` numbers change; accepted (the deliverables are regenerated research documents, not externally pinned references). `marker` (classification meaning) is kept and its survival asserted in §5.3.
- **CLAUDE.md drift.** The citation description spans several long paragraphs; an incomplete rewrite would leave stale s-id references *or* wrongly delete the still-live `sid`/decoupled-numbering explanation. The PR review must check `CLAUDE.md` against the actual end-state: one token style, `sid` retained.
- **`ciso` QA re-baseline correctness.** The re-baseline (no live re-run) is sound only because no verifiable fact changes. If implementation finds any QA work-item whose verdict depends on a value the citation edit touches, fall back to the conservative live re-run.
- **Regression on the numeric roles.** Touching shared code (`format_citation`/`apply_citations` style params, `_INLINE_CITE`) risks perturbing `cio`/`coo`/`cpo`/`caio`. `number_map`, `render_references`, and `shared_views` are deliberately **left unchanged** to protect coo's decoupled numbering. The byte-identical regression gate (§5.6), with `coo` as the load-bearing case, is the backstop.
