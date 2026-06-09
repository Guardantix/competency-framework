# Publish: GitHub-Rendered Combined Markdown per Seat — Design Spec

- **Date:** 2026-06-08
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Branch:** `publish-board-ready-markdown` (off `origin/main` `5d53808`, which already carries the M1 HTML publish module from PR #102).
- **Scope:** A **second presentation artifact** from the existing `competency publish` verb. Alongside the board-ready HTML it already writes, `publish` now also writes **one well-formatted Markdown file per seat** — `<role>-framework/published/<role>-framework.md` — stitching the three `output/*.md` parts into a single document that **renders and navigates on GitHub** (and renders, without clickable links, in Obsidian). The HTML is for board hand-off / print-to-PDF; the Markdown is for reading and reviewing the framework where the HTML shows as raw source (GitHub PRs, the Obsidian vault). Like the HTML, the Markdown is **committed and byte-oracle-gated**, and **`publish_role` composes/writes both artifacts together** so they can never drift apart.
- **Posture (unchanged from the HTML):** **packaging, not re-authoring.** No spine/prose/`output/` byte is generated, inferred, or changed. The only content `publish` removes is each part's legacy banner chrome, stripped at the first `## N)` heading by the **same validated, pinned mechanism** the HTML uses (`split_banner` + `validate_prefix` + the `published_prefixes/` fixtures). The only content it *adds* around the verbatim body is a synthesized cover, a Contents block, synthesized part headers, and intra-document links — all derived deterministically from the inputs.
- **Out of scope (deferred, named in §9):** Obsidian-clickable anchors (the user chose GitHub as the link-resolution target); per-row / per-citation **injected** `<a id>` anchors (the user chose section-level linking for M-NN/`[n]`); the deferred **HTML M2** cross-reference pass (separate work — it *reuses* the canonical-home detector this spec introduces); any new or synthesized framework content; a cross-role index; hosting.

---

## 1. Locked decisions (resolved this session)

| # | Decision | Resolution |
|---|---|---|
| D1 | **Why a Markdown sibling** | The committed HTML does not render on GitHub or in Obsidian (it shows as raw markup). A combined Markdown file renders natively on both and is the reading/review surface; the HTML stays the board/print artifact. |
| D2 | **One file, all three parts** | A single `<role>-framework.md` stitching the three `output/` parts (so the whole framework reads in one scroll), mirroring the HTML's one-document stitch. |
| D3 | **Link-resolution target** | **GitHub.** Inline links (Contents + cross-references) use **GitHub kebab-case heading slugs**, which click on GitHub. In Obsidian those links do not resolve (Obsidian links headings by literal text); Obsidian users navigate via its outline pane. This is a verified hard constraint — **no single inline-link syntax clicks on both GitHub and Obsidian** ([Obsidian feature request](https://forum.obsidian.md/t/support-github-gfm-style-kebab-case-heading-slug-anchor-targets/30350), [GitHub anchors discussion](https://github.com/orgs/community/discussions/50962)). The document still **renders** fine on both; only inline links are GitHub-tuned. |
| D4 | **Cross-reference precision** | **C-NN deep-links to its competency heading** (it has one in every role). **M-NN → the KPI/OKR and Formulas Library section heading**; **`[n]` → the References section heading** — *section-level*, because GitHub auto-anchors **only headings**, never the bodies where M-NN / `[n]` are defined (and those bodies are not even uniform — see D10), and injected `<a id>` anchors are flaky inside table cells ([GFM table-cell links](https://github.com/orgs/community/discussions/57810)). Section-level links need **no injected HTML** and are fully deterministic. |
| D10 | **Registry/competency shapes vary across roles** | A corpus check (after the adversarial review) found the canonical definitions are **not** uniformly shaped: the **KPI registry** is a *table* (CTO, CPO), *bold paragraphs* (`**M-01 …**`: CIO, CISO), or *headings* (`#### M-01 …`: COO, CAIO); **C-NN** is always a heading but at *H3* (CISO, CPO) or *H4* (CTO, CIO, COO, CAIO). The **section headings**, by contrast, are uniform: every role has `## N) KPI/OKR and Formulas Library` and `## N) References` (only the number varies — CAIO is offset). Section-level M-NN/`[n]` linking therefore detects the **section by title** and never parses the registry's internal shape; C-NN detection matches a heading at **any** level. |
| D5 | **Storage / drift-gate** | **Committed + byte-oracle-gated**, exactly like the HTML. `test_publish_oracle.py` is extended to pin every role's `.md`. Staleness rule extends to `published/*.md`. |
| D6 | **Composed with the HTML** | `publish_role` builds and writes **both** the `.html` and the `.md` for a role (all-or-nothing within the role); `publish all` stays all-or-nothing across roles. The CLI prints both written paths. |
| D7 | **Slug source** | A faithful in-repo re-implementation of GitHub's `github-slugger` (`gh_slugify`). **No new dependency** — `markdown-it-py` is already present from M1 and the slugger is pure Python. |
| D8 | **Module layout** | A **new `publish_md.py`** module (a faithful text-transform emitter) importing the format-agnostic helpers already in `publish.py`. HTML is a *token-render*; Markdown is a *verbatim text transform* — different strategies, so separate focused files (the user approved the split). |
| D9 | **Determinism** | No wall-clock. The cover keys off `role.yaml`'s `title`/`version`/`date` plus the **same `sha256[:12]` provenance pins** of the three parts the HTML cover already shows (the theme pin is HTML-only — the Markdown does not inline a theme). `gh_slugify`'s dedup is document-order deterministic. |

---

## 2. Architecture & components

One new module, no new CLI verb, no new dependency, one new committed artifact per seat, an extended oracle.

```
INPUTS (committed, already audited — same as the HTML path)
  <role>-framework/output/<role>-framework-partN-*.md     the three board parts
  <role>-framework/role.yaml                               title · version · date · parts
        │
        ▼  competency publish <role>     (publish_role — now emits BOTH artifacts)
  ┌─ build_published(role_yaml)      → (path.html, html)   [existing, unchanged]
  └─ build_published_md(role_yaml)   → (path.md,  markdown) [NEW, publish_md.py]
        read parts → split+validate banner (shared) → demote heading lines + linkify
        C/M/[n] → synthesize cover + Contents + part headers → stitch
        │
        ▼  write both (all-or-nothing within the role)
  <role>-framework/published/<role>-framework.html         ← board / print deliverable
  <role>-framework/published/<role>-framework.md           ← GitHub/Obsidian reading deliverable  [NEW]
        │
        ▼  drift-gate (pytest, in make check)
  test_publish_oracle.py: build each role's .html AND .md in-memory; assert byte-equality
                          with both committed files; the per-part banner-prefix fixtures
                          are reused (the banner strip is shared).
```

| Piece | Committed? | Responsibility (one job each) |
|---|---|---|
| `tools/competency_tools/publish_md.py` | ✓ | The **only** new module. `build_published_md(role_yaml) -> (Path, str)`. Houses the units below. Imports the shared seam from `publish.py`. |
| `publish_md.gh_slugify` | ✓ | Faithful `github-slugger` re-implementation: lowercase, strip GitHub's punctuation set, spaces→`-`, **document-order** `-1/-2` dedup via a shared `seen` dict. The single point that determines whether links resolve on GitHub. |
| `publish_md.detect_homes` | ✓ | **Canonical-home detection (structural, section-number- AND shape-agnostic; see D10).** Returns the home heading for each `C-NN` (its first definition heading, matched at **any** heading level), `M-NN` (the **KPI/OKR and Formulas Library** section heading, found by **title** — the registry's internal shape is irrelevant to a section-level link), and `[n]` (the **References** section heading, by title). **Fails loudly** if any of the three section homes is absent or non-unique, or if a referenced `C-NN` has no definition heading — never silently under-links (the reviewer's concern). **Built to be reused by the deferred HTML M2 linker** (§9) — home *detection* is format-agnostic; each emitter maps a home to its own id scheme. |
| `publish_md.demote_headings` | ✓ | Add one `#` to every body heading line (clamp at H6); a stray in-body `# title` (CAIO/CPO §1) drops to H4 — mirrors the HTML `_demote` rule so the Markdown outline matches the HTML's. Text edit guided by the parsed token map; never touches fenced-code content. |
| `publish_md.linkify_refs` | ✓ | Wrap inline `C-/M-/[n]` occurrences in `[token](#home-slug)`. **Skips** range shorthand (`C-01 to C-14`, `M-01 to M-31`, `[1] to [49]`), inline code spans, fenced code blocks, and heading lines. Collects (never fabricates) anything whose home is missing. |
| `publish_md.build_cover_md` | ✓ | The Markdown cover: `# {title}`, the `{version} · {date}` line, the one-document note, and a `<details>` provenance block of the part `sha256[:12]` pins. Data in, text out; no I/O, no clock. |
| `publish_md.build_contents_md` | ✓ | The Contents block — a **bold `**Contents**` line (not a heading)** so Parts stay the only `##` and the platform outline is clean — listing parts + their numbered sections, each an in-document GitHub-slug link. |
| `publish_md.stitch_md` | ✓ | Assemble the file: cover + Contents + each prepared part (synthesized `## Part i of n — {label} (Sections X–Y)` header + demoted, linkified body). |
| `publish_md.check_md_anchors` | ✓ | The Markdown analog of `check_published_anchors`: every emitted `](#slug)` href must match a heading slug `gh_slugify` produced for this document (internal resolvability). Fails the build on a dangling link. |
| `tools/competency_tools/publish.py` | ✓ | Unchanged HTML path **plus** a small refactor: the format-agnostic helpers (`split_banner`, `validate_prefix`, `sha256_12`, the `## N)` section regex + section/part-label parsing, the cover provenance-pin computation) are exposed for `publish_md` to import. `publish_role` orchestrates build+write of **both** artifacts. |
| `<role>-framework/published/<role>-framework.md` | ✓ | The GitHub/Obsidian reading deliverable. Generated — **never hand-edited** (CLAUDE.md). |
| `tools/tests/test_publish_oracle.py` | ✓ | Extended: byte-pins all six `.md` files (in addition to the `.html`), reusing the `published_prefixes/` fixtures. |

**Unit isolation:** every unit is a pure function of its inputs (`role.yaml` data, the part Markdown) with disk reads/writes confined to `publish_role`. `gh_slugify`, `detect_homes`, `demote_headings`, `linkify_refs`, `build_cover_md`, `build_contents_md`, `stitch_md`, `check_md_anchors` are all I/O-free and string-fixture testable.

---

## 3. The published Markdown document

### 3.1 Anatomy

```markdown
# World-Class CTO Competency Framework
v1.0 · 2026-05-29

> Three parts form one document. Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across all three parts.

<details><summary>Provenance</summary>

- `…-part1-….md` `a1b2c3d4e5f6`
- `…-part2-….md` `…`
- `…-part3-….md` `…`

</details>

**Contents**

- [Part 1 of 3 — Framework and Crosswalks](#part-1-of-3--framework-and-crosswalks)
  - [1) Cover and Snapshot](#1-cover-and-snapshot)
  - …numbered sections only…
- [Part 2 of 3 — Assessment and Metrics](#part-2-of-3--assessment-and-metrics)
  - …
- [Part 3 of 3 — Plans, Toolkits and References](#part-3-of-3--plans-toolkits-and-references)
  - …
  - [Limitations and Confidence Note](#limitations-and-confidence-note)

## Part 1 of 3 — Framework and Crosswalks

*Sections 1–4*

### 1) Cover and Snapshot
…verbatim body, every heading demoted +1, C/M/[n] linkified…
```

- **Sole H1** is the cover title; **Parts are the only H2s**; numbered sections are H3; competency `C-NN` headings land one level below their source (H4 or H5, since roles author them at H3 or H4 — D10) after the uniform +1 demotion. The resulting GitHub "Outline" / Obsidian outline tree is Title → Part → Section → … → Competency.
- The part **heading text is exactly `Part i of n — {label}`** (mirroring the HTML's `_part_header_text`), keeping the **em-dash** separator for a board-readable header; the `Sections X–Y` span is a **separate line** *below* the heading, not part of it. The em-dash is **kept**: GitHub drops it and collapses its surrounding spaces, so the auto-generated slug carries a double hyphen (`part-1-of-3--framework-and-crosswalks`). That `--` lives **only in the invisible href** — readers always see the proper em-dash, and the link resolves correctly because the Contents href is computed from the same heading text by the same `gh_slugify`. (We do **not** swap the separator to dodge the `--`; a hyphen or space would yield a worse slug and a less readable header.) Folding `(Sections X–Y)` into the heading would change the slug and break the link, so it stays a separate line.
- The banner strip, the `Part i of n — {label}` synthesis, the `Sections X–Y` span, and the source-aware Contents (parts + numbered sections + the unnumbered closing *Limitations* H2, excluding any demoted in-body title) all reuse the HTML path's logic, so all six heterogeneous banners and CAIO's 15-section variant flow through one code path with no special-casing.

### 3.2 Slugs (`gh_slugify`)

GitHub auto-generates a heading id by: rendering the heading to plain text, lowercasing, removing its punctuation set (keeps alphanumerics, `-`, `_`, and spaces; drops `()/,.:;!?'"` etc.), replacing spaces with `-`, and de-duplicating repeated slugs with `-1`, `-2`, … **in document order**. `gh_slugify(text, seen)` replicates this exactly; the `seen` dict is threaded across the whole stitched document so the **first** occurrence of a duplicated heading keeps the bare slug.

Worked examples (these are the unit-test fixtures):

| Heading text | GitHub slug |
|---|---|
| `7) KPI/OKR and Formulas Library` | `7-kpiokr-and-formulas-library` |
| `C-01 Technology Vision, Strategy and Bets` (Part 1 §3, first) | `c-01-technology-vision-strategy-and-bets` |
| `C-01 Technology Vision, Strategy and Bets` (Part 2 §6, second) | `c-01-technology-vision-strategy-and-bets-1` |
| `14) References` | `14-references` |

> **Stated limitation (no-silent-failure honesty).** The byte-oracle proves the document is **internally** consistent (every emitted href matches a slug we generated) and **deterministic**; it does **not** prove GitHub-side correctness, because the oracle pins against our own output, not GitHub's renderer. GitHub-correctness rests on (a) `gh_slugify` faithfully replicating `github-slugger` — unit-tested against known pairs — and (b) a **one-time manual spot-check** of the rendered links on the first push. This limitation is documented in `publishing.md`; it is the honest analog of the HTML path's "renderer pin asserted in the test."

### 3.3 Cross-references (section-level for M/`[n]`, deep for C)

`detect_homes` locates each family's canonical home **structurally** (never by hardcoded section number, so CAIO is generic):

| Token | Canonical home | Link target |
|---|---|---|
| `C-01`…`C-NN` | the **first** `C-NN …` heading in document order, matched at **any** level (`#{2,6}`; roles author it at H3 or H4 — D10). This is the Part 1 §3 definition; the Part 2 rubric/question-bank repeat is the `-1` duplicate. | that heading's bare slug — **deep link to the competency** |
| `M-01`…`M-NN` | the **`## N) KPI/OKR and Formulas Library`** section heading, found by **title** (number-agnostic — CTO–CPO §7, CAIO §8). The registry inside may be a table, bold paragraphs, or headings (D10); section-level linking does not care. | that section heading's slug — **section-level** |
| `[n]` | the **`## N) References`** section heading (the render `§N:generated` reference list's section), found by **title** — CTO–CPO §14, CAIO §15 | that section heading's slug — **section-level** |

Detecting M-NN/`[n]` by the **section heading** rather than the definition's body shape is what makes this work across all six roles: the bodies are heterogeneous (D10), but the two section titles are uniform, so a single title-keyed lookup serves every seat. `detect_homes` **fails loudly** if a section title is missing or matches more than one heading — so a future title drift surfaces as a hard error, never as silently-missing navigation.

`linkify_refs` rewrites every qualifying inline occurrence to `[token](#home-slug)`. **Not linked** (and not a coverage failure): the C-NN definition heading itself (it *is* a target, never linkified — heading lines are never touched); range shorthand in every family (`C-01 to C-14`, `M-01 to M-31`, `[1] to [49]` — spans, not single-target citations); and any occurrence inside an inline code span or fenced block (e.g. an `M-XX` placeholder or a formula). A token whose home `detect_homes` cannot find is **collected and fails the build** — never linked to a guessed target.

**Implementation note (for the plan, not a decision here):** to avoid linkifying inside code/links, `linkify_refs` parses each part body with `markdown-it-py` to know the code-span / fenced-block / existing-link spans, then applies the link rewrite only to plain-text runs. Regular Markdown `[text](#slug)` links render inside GitHub table cells, so cross-references that appear in table cells (e.g. crosswalk/competency tables) link normally.

### 3.4 What is *not* in the Markdown that *is* in the HTML

- **No inlined theme/CSS** — GitHub and Obsidian apply their own styling; the Markdown carries none. (The theme pin is therefore omitted from the Markdown cover's provenance; only the three part pins appear.)
- **No print rules / page breaks** — that is the HTML/PDF artifact's job.
- **No `<section>`/`<nav>`/`<header>` HTML scaffolding** — the Markdown is Markdown (the only HTML is the optional `<details>` provenance block, which both platforms render).

---

## 4. Tool surface

No new verb. `competency publish <role>` / `publish all` and `make publish ROLE=<role>` / `make publish-all` are unchanged in spelling; each now writes **two** files per role and prints both paths. The `make check` gate is unchanged in wiring — the extended pytest oracle covers all six roles' `.md` automatically (exactly as it already does for `.html`).

**Failure posture (mirrors the HTML):** a missing `output/` part or `role.yaml` is a hard error; a part with no `## N)` section, or an unrecognized block above the first one, fails fast (shared banner validation); an unresolved cross-reference home, or an emitted href with no matching heading slug, fails the build (`check_md_anchors`) — never a fabricated link.

---

## 5. Dependency

**None added.** `markdown-it-py==4.2.0` (pinned in M1) is reused for the code-span/fenced-block awareness in `linkify_refs`; `gh_slugify` is pure Python. No Node, no `github-slugger` package, no static-site generator.

---

## 6. Determinism, the drift-gate, validation, testing

**Determinism.** No wall-clock (cover date is `role.yaml`'s authored `date`); `gh_slugify` dedup is document-order deterministic; cross-reference homes are structurally detected from the committed inputs; stable ordering throughout. Publishing a role twice yields identical `.md` bytes.

**The drift-gate — `test_publish_oracle.py` (extended).** For each of the six roles, build the `.md` in-memory and assert byte-equality with the committed `published/*.md` (alongside the existing `.html` assertion). The `published_prefixes/` banner fixtures are reused — the strip is shared, so a chrome-shaped pre-section prose change still trips the gate before either byte-compare. `make check` therefore fails on any un-republished `.md` drift, including a forgotten re-publish after a content change.

**The Markdown anchor check — `check_md_anchors` (in the build).** Every emitted `](#slug)` resolves to a heading slug generated for the document (internal resolvability). It runs inside `build_published_md` (so a dangling link fails the publish, not just the test) and is re-asserted by the oracle. *Scope honesty:* this is internal resolvability + correct-home (the link targets the structurally-detected home), not GitHub-side rendering correctness (§3.2 limitation).

**Tests:**

| | Test |
|---|---|
| Oracle | `test_publish_oracle.py` — all six `.md` byte-pinned; the per-part banner prefix matches its committed fixture (checked before the byte-compare). |
| Determinism | building the same role's `.md` twice yields identical bytes. |
| `gh_slugify` | the §3.2 worked-example table (incl. the `-1` document-order duplicate for the twice-occurring `C-NN` heading) → exact slugs; a unit table of punctuation/edge cases. |
| `detect_homes` | **Covers all six roles' shapes (D10), not just two.** C-NN → first definition heading, at **H4** (CTO/CIO/COO/CAIO) **and H3** (CISO/CPO), never the rubric duplicate. M-NN → the KPI library section heading found by title for a *table* registry (CTO/CPO), a *bold-paragraph* registry (CIO/CISO), **and** a *heading* registry (COO/CAIO) — proving shape-independence. `[n]` → the References section heading (all six, incl. CAIO's offset §15). A missing or duplicate section title, or a C-NN with no definition heading, **fails the build**. |
| `linkify_refs` | inline `C-/M-/[n]` link to the right home; **range shorthand** (`C-01 to C-14`, `M-01 to M-31`, `[1] to [49]`) stays plain text; tokens inside code spans/fenced blocks are untouched; a heading line is never linkified; a missing home is collected and fails the build. |
| `demote_headings` | every body heading +1 (clamped at H6); a stray in-body `# title` → H4; fenced-code lines that look like headings are untouched. |
| `build_cover_md` / `build_contents_md` | same inputs → same bytes; provenance pins match `sha256[:12]` of the parts; Contents lists only parts + numbered sections + the closing *Limitations* H2 (no demoted-title duplicate); every Contents href resolves. |
| `check_md_anchors` | a dangling `](#x)` (no matching heading slug) fails. |

No web, no network, no external repo in the suite.

---

## 7. Phased rollout

Single milestone (the feature is cohesive and the HTML M1 it builds on is already merged):

1. `publish_md.py` (`gh_slugify`, `detect_homes`, `demote_headings`, `linkify_refs`, `build_cover_md`, `build_contents_md`, `stitch_md`, `check_md_anchors`, `build_published_md`).
2. The small `publish.py` refactor exposing the shared seam + `publish_role` dual-emit; the CLI prints both paths.
3. The six committed `published/*.md` and the extended `test_publish_oracle.py` + the unit tests above.
4. The staleness/doc updates (§8).

---

## 8. Staleness obligations (per CLAUDE.md — same branch, before the PR)

- Re-publish all six roles (writes the new `.md` and re-confirms the `.html` is unchanged).
- `docs/handbook/publishing.md` — document the `.md` sibling, the GitHub-tuned linking (and the Obsidian caveat), the section-level M/`[n]` vs deep C linking, `gh_slugify`, and the §3.2 GitHub-correctness limitation.
- `docs/handbook/architecture.md` — `publish` now emits two artifacts (note on the pipeline diagram).
- `docs/handbook/tooling.md` — `publish` writes `.html` + `.md`.
- `CLAUDE.md` — never hand-edit `published/*.md`; it is in the byte-oracle and the staleness list.
- `README.md` — repo map shows `published/*.md` beside `*.html`.
- Confirm `.gitignore` does **not** exclude `published/*.md` (it is committed).
- `make check ROLE=<role>` green for at least one role locally; the pytest oracle covers all six.

---

## 9. Out of scope (named, deferred)

- **Obsidian-clickable inline links** — verified incompatible with GitHub links in one file (D3); Obsidian navigates via its outline pane.
- **Per-row / per-citation injected `<a id>` anchors** for precise M-NN/`[n]` deep-linking — rejected for section-level (D4) due to GitHub's flaky in-table-cell anchor support and the `user-content-` fragility; revisitable if precise M/`[n]` linking is later wanted.
- **The HTML M2 cross-reference pass** — a separate, already-planned effort. This spec's `detect_homes` is the **shared canonical-home detector** M2 will reuse (M2 maps a home to the HTML path's `slugify` id; the Markdown path maps it to a `gh_slugify` slug). Named here so M2 does not reinvent it. **Caveat for M2:** the Markdown path links M-NN/`[n]` at *section* level, so it only needs the section home; HTML M2 anchors at *row* level (the HTML M2 design's "the registry row is the anchor"), which means M2 must additionally handle the **three registry shapes (D10)** — table rows, bold paragraphs, and `#### M-NN` headings — when it injects per-row `id`s. The shared detector gives M2 the section; per-row precision is M2's added work.
- **Any new or synthesized content**, a **cross-role index**, and **hosting** — as for the HTML.

---

## 10. Tensions held

- **GitHub-clickable vs. Obsidian-clickable (D3).** One inline-link syntax cannot satisfy both. The Markdown is GitHub-tuned for links and relies on Obsidian's outline pane for navigation; it still renders correctly in both. Accepted as the deliberate, user-chosen trade.
- **Section-level vs. precise M/`[n]` links (D4).** Section-level loses the jump-to-exact-row precision but avoids injected HTML and GitHub's table-cell anchor flakiness, and is fully deterministic. Accepted; precise linking is a clean later seam.
- **Internal-consistency gate vs. true GitHub correctness (§3.2).** The byte-oracle cannot see GitHub's renderer, so a faithful `gh_slugify` + a one-time manual spot-check stand in. Stated openly rather than implied.
- **A second committed artifact's churn (D5/D6).** Every content/theme change now re-publishes two files per seat. Accepted as the repo's "commit the artifact, gate determinism, staleness is the branch's job" ethos — the oracle turns a forgotten re-publish into a failing check.
