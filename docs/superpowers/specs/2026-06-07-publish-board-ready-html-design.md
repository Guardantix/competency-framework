# Publish: Board-Ready HTML per Seat — Design Spec

- **Date:** 2026-06-07
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans). Ships as **two milestones** (M1 stitch + cover + TOC + theme + print → M2 cross-reference deep-linking + broken-anchor audit), each independently shippable and green against its milestone's gates (§7). The code-binding docs (CLAUDE.md, handbook, README, Makefile) are updated per the repo's staleness rule as the final task of the milestone that makes them stale.
- **Scope:** A **presentation layer over the already-audited corpus.** A new `competency publish` verb packages each role's committed `output/*.md` into **one self-contained, themed, printable HTML document per seat** — the three parts stitched into a single document with a cover, a table of contents, and (M2) clickable in-document cross-references. The artifact is **committed and drift-gated exactly like `output/*.md`.** This is **packaging, not re-authoring**: no framework content is generated, inferred, or changed, and `publish` never touches the spine, prose, or the rendered `output/` bytes. The published artifact reproduces all of each part's section content; the only thing it replaces is the per-part banner chrome, and that replacement is **validated** so no authored content is silently dropped (§3.4).
- **Out of scope (deferred, named in §10):** a multi-role browsable website (the rejected "site" option); the full Guardantix brand system (custom fonts / designed cover / running headers — this cut is a *restrained* theme, structured so a brand layer drops in later); a PDF-engine dependency or an automated `--pdf` (PDF is the browser's Print over the print CSS); any new or synthesized content; a cross-role index/landing page; hosting or deployment.
- **Builds on / binds to:**
  - `tools/competency_tools/render.py` — `render_role(role_yaml) -> list[Path]` is the data→artifact posture `publish_role` mirrors. `publish` **consumes** the committed `output/*.md` that `render` produces; it does not re-render (the two drift-gates compose — see §6).
  - `tools/competency_tools/cli.py` — the `_DISPATCH` dict and the `_handler(args) -> int` convention; `publish` registers beside `render` with no new machinery.
  - `tools/pyproject.toml` — the single dependency declaration (`dependencies = ["PyYAML>=6.0"]`); this adds **one** runtime dependency, `markdown-it-py`.
  - `tools/tests/test_oracle_diff.py` + `tools/tests/test_prompt_engine.py` — the byte-oracle drift-gate pattern the publish oracle mirrors verbatim.
  - `<role>-framework/role.yaml` — `title`, `version`, and the **static authored** `date` feed the cover (no wall-clock — D8); `parts` drives which `output/` files are stitched.
  - The **issue-#42 `## N)` section-heading canonicalization** — the stitch boundary (§3.4) strips each part's heterogeneous banner at its first numbered section, so `publish` is **structure-generic** by depending on that one convention (not on banner shape); the CAIO 15-section variant works unchanged. A stated cross-check dependency (like §3.5's reliance on `audit`'s single-definition guarantee).
  - `CLAUDE.md` integrity + staleness rules (**binding, not relaxed**): generated artifacts are never hand-edited; the **no-silent-failure** posture (an unresolved cross-reference is surfaced and fails the audit, never fabricated into a dead link); staleness is the branch's job.

---

## 1. Locked decisions (resolved this session — not relitigated)

| # | Decision | Resolution |
|---|---|---|
| D1 | **Axis / intent** | **Publish board-ready output.** A presentation layer over the audited corpus that lifts all six existing deliverables at once. Packaging only — no content is authored or altered. |
| D2 | **Artifact shape** | **One self-contained HTML document per seat** — the three `output/` parts stitched into a single document with a generated cover and table of contents, built to **print to a clean PDF** via the browser. The theme CSS is **inlined**, so the file is a single portable artifact. |
| D3 | **Polish** | **Restrained, professional theme** (readable typography, generated cover, TOC, print rules). The CSS is structured as a **swappable theme** (`assets/theme.css`) so a full brand layer is a later drop-in, not a rewrite. |
| D4 | **Storage** | **Committed + drift-gated**, exactly like `output/*.md`. A byte-oracle pins each role's HTML; `make check` (pytest) fails if the committed file differs from a fresh publish. "Staleness is the branch's job" now extends to `published/`. |
| D5 | **Markdown engine** | **`markdown-it-py`** (CommonMark + the GFM `table` rule). Chosen over Python-Markdown for **token-stream control** — the banner strip + heading demotion (§3.4), deterministic anchor ids, the TOC, and the M2 cross-reference linking all operate on the token list, so one library serves both milestones with no regex-over-HTML. |
| D6 | **Cross-reference deep-linking** | **Phased.** **M1** ships stitch + cover + TOC + theme + heading anchors + print-to-PDF (complete and useful on its own). **M2** turns `C-/M-/[n]` tokens into clickable in-document links and adds a broken-anchor audit check. |
| D7 | **Output location** | `<role>-framework/published/<role>-framework.html` — a per-role `published/` sibling of `output/`, consistent with the rest of the per-role layout. |
| D8 | **Determinism** | **No wall-clock anywhere.** The cover keys off `role.yaml`'s static `version` + `date` plus **SHA-256[:12] provenance pins** of the three part files and the theme (reusing `fit run`'s pin idiom). Self-contained ⇒ the theme is inlined; the **theme source stays a single file**, and a theme edit re-publishes all six (a staleness obligation, not drift). |
| D9 | **Stitch boundary** | Publish strips each part's legacy banner **at the first `## N)` section heading** (the issue-#42 canonical marker), *not* by matching banner shape — the six roles' banners are heterogeneous (`## Part N` H2 for cio/caio/cto, a **bold** part line for coo/ciso, a leading **blockquote** with no top `# Title` for cpo). The cover supplies the sole `<h1>` and absorbs the one-document note; body headings demote +1 (a stray in-body title H1 drops below section level so it can't pose as a part/section — §3.4). The strip is **validated, not blind**: only recognized chrome node types are removed, any unrecognized pre-section block fails publish, and the discarded prefix is pinned per role (§3.4/§6) — no authored content is silently dropped. Robust across all six **without touching `output/` bytes**; canonicalizing banners in `render` (option (b)) is decoupled and deferred (§10). |

---

## 2. Architecture & components

One new module, one new CLI verb, one theme asset, one committed artifact per seat, one oracle. Nothing else in the toolchain changes.

```
INPUTS (committed, already audited)
  <role>-framework/output/<role>-framework-partN-*.md   the three board parts (render's artifact)
  <role>-framework/role.yaml                             title · version · date · parts
  tools/competency_tools/assets/theme.css                the swappable restrained theme
        │
        ▼  competency publish <role>          (publish_role, mirrors render_role)
  read parts → md→tokens (markdown-it-py) → strip banner + demote + anchor + TOC → cover → stitch → inline theme
        │                                            └── M2: link C-/M-/[n] tokens to their homes
        ▼
  <role>-framework/published/<role>-framework.html       ← the deliverable (committed)
        │
        ▼  drift-gate (pytest, in make check)
  test_publish_oracle.py: publish each role in-memory, assert byte-equality with the committed file
```

| Piece | Committed? | Responsibility (one job each) |
|---|---|---|
| `tools/competency_tools/publish.py` | ✓ | `publish_role(role_yaml) -> Path`. The **only** module that reads `output/*.md` and writes `published/*.html`. Houses the units below. |
| `publish.md_to_tokens` / `render_tokens` | ✓ | Wrap `markdown-it-py` — the **single library-swap point**. Parse a part's markdown to the token stream; render a (possibly transformed) token stream to HTML. |
| `publish.assign_anchors` | ✓ | Walk heading tokens, assign deterministic slug ids (our own `slugify`, collision-suffixed), and collect `(level, text, id)` for the TOC. Owned in-repo so no plugin's slug algorithm can drift the bytes. |
| `publish.build_cover` | ✓ | The deterministic cover from `role.yaml` (`title`/`version`/`date`) + the provenance pins. Data in, HTML out; no I/O, no clock. |
| `publish.build_toc` | ✓ | The nested table of contents (parts + their numbered sections) from the collected headings; every entry an in-document anchor link. |
| `publish.prepare_part` | ✓ | Per part: **drop the legacy banner** (everything above the first `## N)` heading), **synthesize the part header** (`Part i of n — {label}`, label title-cased from the filename, `Sections X–Y` from the body's min/max section number), and **demote every body heading +1**. Fail-fast if the part has no `## N)` heading. |
| `publish.stitch` | ✓ | Assemble the document shell: `<html>` + inlined theme + cover (the sole `<h1>`) + TOC + each prepared part wrapped in `<section class="part">`. |
| `publish.link_crossrefs` | ✓ (M2) | Rewrite `C-/M-/[n]` token occurrences to `<a href="#…">` against the index of canonical definition anchors; **collect** any unresolved target (never fabricate a link). |
| `tools/competency_tools/assets/theme.css` | ✓ | The restrained theme + print CSS. Inlined at publish. The single file a future brand layer replaces. |
| `cli.py` `publish` handler + subparser | ✓ | `_publish(args)` in `_DISPATCH`; `publish <role>` and `publish all`. Mirrors `_render`. |
| `<role>-framework/published/<role>-framework.html` | ✓ | The board-ready deliverable. Generated — **never hand-edited** (CLAUDE.md). |
| `tools/tests/test_publish_oracle.py` | ✓ | The byte-oracle drift-gate, all six roles (mirrors `test_oracle_diff`). |
| `tools/tests/fixtures/published_prefixes/<role>-partN.txt` | ✓ | The **pinned discarded banner prefix** per role/part (a readable text fixture — the diff shows exactly what `prepare_part` drops). The oracle compares the live discard against it **before** the HTML byte-check, so a chrome-shaped prose change above the first `## N)` fails even though `published/*.html` is byte-unchanged (§3.4/§6). |

**Unit isolation:** every unit is a pure function of its inputs (`role.yaml` data, the part markdown, the theme bytes) with the disk **reads** and **writes** confined to the thin `publish_role` wrapper — the same read/assemble/write seam `render.py` uses (`assemble_part` builds text, `render_role` writes it). The math-free transforms (`slugify`, `build_cover`, `build_toc`, `link_crossrefs`) are testable with string fixtures and no I/O.

---

## 3. The published document

### 3.1 Structure

A single self-contained HTML5 document:

```
<html lang="en"> <head> <meta charset> <title>{role title} — {version}</title>
  <style> … inlined assets/theme.css + print rules … </style> </head>
<body>
  <header class="cover"> …§3.2… </header>
  <nav class="toc"> …§3.3… </nav>
  <main>
    <section class="part" id="part-1"> …Part 1 HTML… </section>
    <section class="part" id="part-2"> …Part 2 HTML… </section>
    <section class="part" id="part-3"> …Part 3 HTML… </section>
  </main>
</body></html>
```

The three parts hold together as **one document** (the architecture's core invariant) — which is exactly what makes the M2 in-document cross-references resolve. The number and identity of parts comes from `role.yaml`'s `parts` list, so a role with a different section shape (CAIO's 15-section variant, still three parts) stitches with no special-casing.

### 3.2 The cover (deterministic)

Rendered from `role.yaml` only — `title`, `version`, `date` — plus a **provenance block**: `SHA-256[:12]` of each of the three part files and of `theme.css` (computed with the exact `hashlib.sha256(p.read_bytes()).hexdigest()[:12]` idiom `fit run` already uses). The cover carries the document's sole `<h1>` (the role title), the version/date line, and the "three parts form one document; IDs and citations are consistent across them" note that the part banners already state. **No generated/“published on” timestamp** — the date is the framework's authored `date`, so the bytes are stable until a real input changes (D8).

### 3.3 The table of contents

A **source-aware** nested list — built **only** from the synthesized `Part i of n` headers (`<h2>`, §3.4) and the headings that were originally `^## \d+)` numbered sections (now `<h3>` after the +1 demotion). Headings that were *not* numbered sections — notably a demoted in-body title (CAIO/CPO restate the role title inside §1) — are **excluded**, so the outline never shows duplicate role-title entries. Default TOC depth = part headers + their numbered sections; deeper subsections are excluded to keep it board-scannable; depth is a single constant, not yet role-config. Every entry links to the heading's anchor id.

### 3.4 Banner strip + part preparation (the one structural rewrite)

The six roles' banners are **heterogeneous** — `# Title` + `## Part N of 3` (cio/caio/cto), a **bold** part line with no `## ` heading (coo/ciso), or a leading **blockquote** with no top `# Title` at all (cpo, whose title `<h1>` appears later, inside §1). So publish does **not** depend on each role's banner *layout* (it validates only coarse node *types* — step 1). It keys off the one shape every part shares: real content begins at the first **`^## \d+)` numbered section heading** — the issue-#42 canonical convention, enforced in `render`. `prepare_part` therefore:

1. **strips the banner prefix — validated, not blind.** The region above the first `## N)` heading must consist *only* of **recognized chrome node types**: a single leading `# H1` (the title), the `## Part N` H2 label, a leading blockquote, paragraphs (version/date/part/navigation lines), and `---` rules. The strip removes exactly those, and the generated cover (§3.2) replaces them. **Any other block above the first `## N)` — a table, list, code block, image, or a heading that is neither the title H1 nor the part-label H2 — is a hard error** (`unexpected pre-section <type> in <part>`), so authored content placed before the first numbered section *fails publish*; it is never silently dropped (the no-silent-failure posture — adversarial review, this branch). And because a chrome-*shaped* paragraph could still hide real prose, the **discarded prefix is pinned per role by the oracle (§6)**: any change to pre-section content trips the gate and forces a human to confirm "chrome" (update the pin) or "content" (move it into a section);
2. **synthesizes the part header** as an `<h2>` — `Part {i} of {n} — {label}` — where `{i}/{n}` are positional, `{label}` is title-cased from the part **filename** (`…part1-framework-and-crosswalks` → "Framework and Crosswalks"), and `Sections X–Y` is computed from the **min/max section number actually present** in the body. No banner text is parsed;
3. **demotes every body heading by +1** so the part's `## N)` sections render at `<h3>` under the part `<h2>` — *except* a **stray in-body `# title`** (CAIO/CPO restate the role title inside §1), which drops **below** the section level (to `<h4>`, never `<h2>`/`<h3>`) so it cannot pose as a part or section in the body outline and is excluded from the source-aware TOC (§3.3). The result: the **cover is the sole `<h1>`**, part headers the only `<h2>`s, numbered sections the only `<h3>`s.

It **fails fast** if a part has no `## N)` heading at all *or* carries an unrecognized block above the first one (step 1) — both far more robust than a banner-shape match, and neither needs per-role special-casing. **Stated dependency:** this boundary relies on the #42 `## N)` canonicalization; if that regresses, the stitch boundary regresses with it (the same kind of cross-check dependency as §3.5's reliance on `audit`'s single-definition guarantee). All section content and numbering **at and below** the first `## N)` is preserved verbatim; only heading *level* shifts.

### 3.5 Cross-references — M2 (the clickable payoff)

The rendered `output/` carries three kinds of cross-reference token, each with a **single canonical home**:

| Token | Canonical definition home | M2 behaviour |
|---|---|---|
| `C-01`…`C-14` | the competency-definition tables (CIO §3, **CAIO §4**) | the competency-table row is the anchor — located by table structure / `role.yaml` metadata, **not** a fixed section number; references elsewhere (snapshot, crosswalks, rubric) link to it, **not** the first occurrence |
| `M-01`…`M-NN` | the KPI registry (Part 2 §7; CAIO §8) | the registry row is the anchor; rubric/question-bank references that occur **before** the registry link forward to it |
| `[n]` | the generated reference list (Part 3 §14; CAIO §15) | entry *n* in the generated list is the anchor; every inline `[n]` links to it |

**Canonical-home detection is structural, not first-occurrence.** A metric is referenced in the rubric and question bank *before* its registry definition (in the committed outputs `M-01` appears in Part 2 well above the registry), and a competency is named in §1's snapshot before its definition table — so "first occurrence wins" would anchor the ID to a passing mention and, worse, make the correct-target audit verify against the wrong home. M2 instead locates each family's home by **structure, section-number-agnostic** (so CAIO stays generic — no hardcoded §7/§14): `[n]` → the **generated reference list** (the `§N:generated` piece `render` already emits, identifiable from `role.yaml`'s `parts`); `M-` → the **KPI-registry** rows (via the `_shared/kpi-registry.md` contract view or the registry table's structure); `C-` → the **competency-definition tables** (CIO §3 but **CAIO §4** — §3 is its Executive Summary — so located by the table's structure or `role.yaml` section metadata, never a hardcoded number). Every *other* occurrence links to that home, and the **correct-target** audit (§6) verifies against it — a mis-located index fails the gate rather than shipping wrong links. (This is the trickiest part of M2; canonical-home detection is the named implementation risk, and its tests use a real pre-registry `M-id` reference.)

**Deliberately not linked** (and not counted by coverage): the canonical **definition** itself (it *is* the anchor, not a link to itself), and **range shorthand in every family** — `M-01 to M-31`, `C-01 to C-14`, `C-05 to C-09`, and citation ranges like `[1] to [49]` — which are spans, not citations to a single target, so their endpoints stay plain text. The existing `audit` already guarantees every `M-`/`[n]`/`C-` resolves *and is defined once* in the markdown; the published check leans on that single-home guarantee and is the backstop one layer down.

### 3.6 The theme (`assets/theme.css`)

A restrained, print-aware stylesheet read relative to the module (`Path(__file__).parent / "assets" / "theme.css"`) and inlined into `<style>`:

- **Screen:** a readable measure, a serif/sans pairing from system stacks (no web-font fetch — keeps the file self-contained and deterministic), restrained palette, styled tables for the crosswalk/registry grids, clear heading hierarchy.
- **Print:** `@page` size + margins; `.part { break-before: page }`; `tr, h1, h2, h3 { break-inside/after: avoid }` so rows and headings don't split; link URLs not expanded (it's a single document, anchors are internal). **Page numbering** is left to the print facility — the browser's own header/footer for the browser-print path (Chromium does **not** render CSS `@page` margin-box content), with CSS margin-box page counters (`@bottom-center { content: counter(page) }`) becoming available only if the deferred WeasyPrint `--pdf` path (§10) lands.

The theme is the **only** file a future brand layer (D3) replaces; nothing in `publish.py` hardcodes presentation. (Packaging note: if this package is ever installed as a wheel, `assets/` must be declared as package data — the same subpackage-inclusion gotcha PR #86 hit; the repo currently runs from source, so reading relative to the module suffices today.)

---

## 4. The tool surface

A new `publish` verb in `tools/competency_tools/`, beside `render` / `audit` / `validate`:

| Command | Does |
|---|---|
| `competency publish <role>` | Read the role's committed `output/*.md`, build the document, write `published/<role>-framework.html`. Prints the written path. |
| `competency publish all` | Publish all six roles (the `ROLES` tuple — single source of truth, issue #68). |
| `make publish ROLE=<role>` | Root target, `cd`-ing into `tools/` like the others (≡ `competency publish <role>`). |
| `make publish-all` | ≡ `competency publish all`. |

- **No new gate wiring in `make check`:** the drift-gate is the pytest oracle (§6), and `make check` already runs `pytest`, which covers all six roles regardless of its `ROLE=` (exactly as `test_oracle_diff`/`test_prompt_engine` do today).
- **Failure posture:** a missing `output/` part or `role.yaml` is a clear hard error (mirrors `render`); a part with no `## N)` section heading — or with an unrecognized block above the first one — fails fast (§3.4); in M2, any unresolved/mis-targeted cross-reference is named (same voice as `audit`).

---

## 5. Dependency

One runtime dependency added to `tools/pyproject.toml`:

```toml
dependencies = ["PyYAML>=6.0", "markdown-it-py==4.2.0"]
```

`markdown-it-py` is pure-Python, CommonMark-compliant, and has no transitive C-extension or Node dependency. The GFM `table` rule is enabled explicitly, and **`html: false`** so raw-HTML/angle-bracket tokens in the board prose (`<`, `>`, `&`, a `<month YYYY>`-style placeholder) are **escaped to literal text** rather than interpreted as tags — correct for trusted prose and defense-in-depth against any stray markup; `linkify` is left **off** (it would add a dependency and auto-linkify URLs non-deterministically). The configuration (preset + the exact enabled/disabled rule set) is pinned in `publish.py`. Because the published bytes depend on the renderer's serialization, the dependency is **exact-pinned** (`==4.2.0`, the one tested version — equivalently a committed constraints file that both `make check` and `competency publish` honor), so a clean install cannot silently select a different 4.x and fail the byte-oracle on an *unchanged* source tree. A renderer upgrade is an **explicit republish** (bump the pin → re-publish all six → commit), never an ambient floating change. The installed version is **asserted in the test** (`markdown_it.__version__` must equal the pin), so a mismatched environment fails with a **clear cause** *before* the byte-diff — and the version is deliberately **not** embedded in the committed cover/provenance, which would make the committed bytes environment-dependent and self-inflict the very drift it is meant to catch. No static-site generator, no PDF engine, no Node (D2/D5).

---

## 6. Determinism, the drift-gate, validation, testing

**Determinism (the precondition for D4).** The published bytes are a pure function of the committed inputs:

- no wall-clock — the cover date is `role.yaml`'s authored `date` (D8);
- our own `slugify` + collision suffixing fixes anchor ids (no plugin slug algorithm in the byte path);
- an **exact-pinned** `markdown-it-py` (`==4.2.0`, or a committed constraints file) with a pinned rule set, the installed version **asserted in the test** (not embedded in committed bytes) so a mismatched environment fails with a clear cause before the byte-diff (§5);
- stable ordering everywhere (headings in document order; provenance pins in part order).

**The drift-gate — `test_publish_oracle.py`.** For each of the six roles, publish in-memory and assert **byte-equality** with the committed `published/*.html`. This is the publish analog of `test_oracle_diff` (render → no diff vs `output/`) and `test_prompt_engine` (assembled prompt byte-oracle). It runs in `pytest`, so `make check` fails on any un-republished drift — including a forgotten re-publish after a theme edit. **The two gates compose:** the render oracle pins `inputs → output/`, the publish oracle pins `output/ → published/`; together they certify `inputs → published/` is current without `publish` having to re-render.

**The broken-anchor check (firm, in `audit`).** A pure `check_published_anchors(html) -> list[problems]` in `publish.py`, called by **both** `audit_role` (per-role, the ad-hoc path) **and** `test_publish_oracle.py` (all six) — one source of truth, the `_require_clean_public_model`-shared-by-three-handlers pattern. It is the published layer's static-integrity gate, mirroring how `audit` already owns `output/` integrity while the oracle owns freshness, and it reads the **committed** `published/*.html`. Three invariants:

- **Resolvability** — every `href="#x"` has a matching `id="x"` (no dangling/broken internal links);
- **Correct-target** — each `C-/M-/[n]` link resolves to the anchor on *that exact token's* canonical definition — its structurally-detected home (§3.5), not merely *some* id and not a pre-registry mention (catches a mis-mapping that pure resolvability is blind to);
- **Coverage** — every linkable reference occurrence is in fact linked (a zero-links document trivially passes resolvability, so coverage is what guards the feature's value); the only permitted non-links are the canonical definition itself and range shorthand in any family (§3.5).

It is plain regex / `html.parser` over HTML *we* generate deterministically — **no new dependency**. **Stated dependency:** correct-target leans on `audit`'s single-definition-per-id guarantee in the markdown; weakening that markdown check would undercut this one. (M1 has no cross-ref links yet, so its slice is just "every TOC/heading `href` resolves"; M2 adds correct-target + coverage.)

**The banner-strip guard (no silent loss).** `prepare_part` validates the discarded prefix against the chrome allowlist (§3.4) and **fails on any unrecognized pre-section block**. Because a chrome-shaped paragraph could still carry real prose, the discarded prefix is a **first-class committed artifact** — a per-role/part readable fixture under `tools/tests/fixtures/published_prefixes/` (§2) — and the oracle **compares the live discard against it before** the HTML byte-check. So an edit or addition above the first `## N)` changes the discard, mismatches the committed pin, and **fails the test even when `published/*.html` is byte-unchanged**, forcing an explicit "chrome vs content" decision rather than a silent drop. Together these enforce the "packaging-only, content preserved" promise at the one boundary where content is removed.

**Tests:**

| | Test |
|---|---|
| Oracle | `test_publish_oracle.py` — all six roles byte-pinned, **and** each part's discarded banner prefix matches its committed fixture (compared **before** the HTML byte-check), so pre-section content loss fails even when the HTML is unchanged. |
| Determinism | publishing the same role twice yields identical bytes (guards against any latent clock/order leak). |
| renderer pin | the installed `markdown-it-py` equals the exact pin; a mismatch fails with a clear "renderer version" cause before any byte-diff (§5). |
| escaping | board-prose special chars render as **literal text**, not markup — `>90%`, `P&L` (bare `&`), and a `<…>`-style token escape to entities (`html: false`, §5); no tag interpretation, blockquote, or mangling. |
| `slugify` | known headings → known ids; duplicate headings collide-suffix deterministically (`-1`, `-2`). |
| `build_cover` | same inputs → same bytes; the provenance pins are present and match `sha256[:12]` of the inputs; the date is `role.yaml`'s, never "today". |
| `prepare_part` | the four real banner styles each strip to clean content — `## Part` H2 (cio/caio/cto), **bold** part line (coo/ciso), **blockquote**-led with no top `# title` (cpo) — fixtures cover all four; the synthesized header + `Sections X–Y` are correct; headings demote +1 and a stray in-body `# title` (CAIO/CPO §1) demotes **below** section level (to `<h4>`, not `<h2>`); a part with **no `## N)`** fails fast; an injected **unrecognized pre-section block** (table/list/extra heading) **fails fast**; and the **pinned discarded prefix** catches a changed/added pre-section paragraph. |
| `stitch` | the document has exactly one `<h1>` (the cover); the theme CSS is inlined (self-contained — no external `<link>`). |
| `build_toc` | **source-aware** — only part headers + originally-`## N)` sections appear (a demoted in-body title from CAIO/CPO §1 is in the body but **excluded** from the TOC, so no duplicate role-title entries); every TOC `href` resolves to a real heading id. |
| `link_crossrefs` + check (M2) | a **pre-registry `M-id`** links to the registry row, **not** its earlier rubric mention, and a **CAIO `C-id`** links to its §4 competency table, **not** the §3 Executive-Summary mention (structural home, not hardcoded §3 — §3.5); the definition is not self-linked; **range shorthand in every family** (`M-01 to M-31`, `C-01 to C-14`, `[1] to [49]`) stays plain text and is not a coverage failure; a dangling, **mis-targeted**, or unlinked token is **collected and fails `check_published_anchors`**, never fabricated. |

No web, no network, no external repo in the suite.

---

## 7. Phased rollout

- **M1 — the pipeline (committed, useful on its own).** `publish.py` (`md_to_tokens`/`render_tokens`, `prepare_part`, `assign_anchors`, `build_cover`, `build_toc`, `stitch`), `assets/theme.css`, the `publish <role>` / `publish all` CLI + `make publish`/`publish-all`, the `markdown-it-py` dependency, the committed `published/*.html` for all six roles **and the `published_prefixes/` pin fixtures**, and `test_publish_oracle.py` + the unit tests above. Ships a self-contained, themed, print-to-PDF board document per seat with a working cover, TOC, and heading anchors.
- **M2 — clickable cross-references (fast-follow).** `link_crossrefs` + the broken-anchor audit check + its tests; re-publish all six (the `C-/M-/[n]` tokens become in-document links). No new CLI surface, no new dependency.

**Per-milestone gate split (what `make check` / `audit` prove at each).** M1's committed `published/*.html` is **final for M1** — a navigable, themed, printable document whose navigation is heading/TOC-level — and is gated by acceptance **#1–#6 and #8** plus the broken-anchor check's **resolvability** slice (every TOC/heading `href` resolves). M1 makes **no claim on #7**: there are no `C-/M-/[n]` deep-links yet, so the shared `check_published_anchors` enforces *only* resolvability over M1's output (correct-target and coverage have nothing to range over). **M2** adds the cross-reference links, **re-publishes all six** (re-pinning the byte-oracle), and is the milestone gated by acceptance **#7** + the check's **correct-target + coverage** invariants. So no committed artifact ever fails an *active* gate — the coverage/correct-target invariants come into force in the same milestone that introduces the links they range over.

**Staleness obligations (per CLAUDE.md, settled within the milestone that triggers them):**

- M1 updates: `docs/handbook/architecture.md` (add `publish` as a pipeline stage + a node on the diagram), `docs/handbook/tooling.md` (the `publish` verb + `make` targets), a short new **`docs/handbook/publishing.md`** note (the document anatomy, the theme/brand seam, the drift-gate) linked from `docs/handbook/index.md`; `README.md` (note `publish` alongside the two commands; add `published/` to the repo map); `CLAUDE.md` (never hand-edit `published/*.html`; the new byte-oracle is part of the gate; `published/` is in the staleness list); the `Makefile`; `tools/pyproject.toml`.
- M2 updates: `docs/handbook/publishing.md` + `docs/handbook/architecture.md` (the cross-reference linking + the broken-anchor check, now part of the static-integrity gate); `docs/handbook/tooling.md` + `CLAUDE.md` document the check as part of `audit` (it is firm, not optional).
- Confirm `.gitignore` does **not** exclude `published/` (it is committed, unlike the gitignored `tools/build/`).

---

## 8. Acceptance criteria

*Milestone scoping: criteria **#1–#6 and #8** are **M1** gates (M2 re-publishes and keeps them green); **#7** is the **M2** gate — see §7's per-milestone gate split.*

1. `competency publish <role>` writes `<role>-framework/published/<role>-framework.html`: a single self-contained HTML document (theme inlined, no external fetch) with a cover, a **source-aware** table of contents (part headers + numbered sections only — no duplicate role-title entries), and the three `output/` parts stitched as sections — each part's legacy banner stripped at its first `## N)` heading, the cover supplying the sole `<h1>`.
2. The document is **byte-deterministic** — no wall-clock; the cover shows `role.yaml`'s authored `version`/`date` and the `sha256[:12]` provenance pins of the three parts + theme — and `test_publish_oracle.py` pins all six roles, so `make check` fails on any un-republished drift (D4/D8); board-prose special characters (`<`/`>`/`&`) escape to literal text (`html: false`, §5), never interpreted as markup.
3. `publish` **consumes** `output/*.md` and changes no spine/prose/`output/` byte; the only content it removes is a chrome prefix that is **validated** (any unrecognized pre-section block fails publish) and **pinned as a committed per-role/part fixture** the oracle checks **before** the HTML byte-compare — so a changed pre-section paragraph fails **even when `published/*.html` is byte-unchanged** (no silent loss, §3.4/§6); and the render and publish oracles **compose** to certify `inputs → published/` (§6).
4. The pipeline is **structure-generic**: the stitch boundary keys off the `## N)` section marker, not banner shape, so all six **heterogeneous** banners (`## Part` H2, **bold** part line, **blockquote**-led) and the CAIO 15-section variant publish through **one** code path with no special-casing.
5. The theme is a single swappable `assets/theme.css`, inlined at publish; print CSS produces clean page breaks between parts (page numbering via the print facility — §3.6); **no** `publish.py` code hardcodes presentation (D3).
6. Exactly **one** new, **exact-pinned** runtime dependency (`markdown-it-py==4.2.0`, or a committed constraints file); the installed version is asserted in the test (not embedded in committed bytes), so a clean install can't drift the byte-oracle on unchanged source and a renderer upgrade is an explicit republish; no Node, no static-site generator, no PDF engine (D2/D5).
7. **M2:** every `C-/M-/[n]` reference links to its single canonical definition — located **structurally** (the registry/reference/competency-table home, §3.5; e.g. a CAIO `C-id` resolves to its §4 table, not §3), never by first occurrence or a hardcoded section number — under **resolvability + correct-target + coverage**, with the definition itself and **range shorthand in every family** (`M-`/`C-`/`[n]` spans) the only permitted non-links; a dangling, mis-targeted, or unlinked token **fails the firm broken-anchor check in `audit`** and is never fabricated (no-silent-failure).
8. Every binding doc the work makes stale (`docs/handbook/` architecture + tooling, a new `docs/handbook/publishing.md` **linked from `docs/handbook/index.md`**, README, CLAUDE.md, Makefile, pyproject) is updated **within the same milestone** (staleness rule).

---

## 9. Tensions held

- **Faithful to the audited bytes vs. a clean single document (D2, §3.4).** `publish` packages `output/` verbatim except for one defined structural rewrite — stripping each part's legacy banner at the first `## N)` and demoting body headings so the cover is the sole `<h1>`. The strip is **validated, not blind**: only recognized chrome is removed, any unrecognized pre-section block fails publish, and the discarded prefix is pinned per role — so the "content preserved" promise holds at the one place content is dropped. It keys off the canonical `## N)` marker (not the heterogeneous banner shape), preserves all section content and numbering verbatim (only heading *level* shifts), and never silently reflows or discards content.
- **Self-contained vs. clean diffs (D2/D4).** Inlining the theme makes each file portable but duplicates the CSS across six committed files, so a theme edit shows in all six. Accepted: the duplication is mechanically maintained and drift-gated (the theme source is one file), the same way `output/` already commits generated, partly-repeated text.
- **Committed artifact vs. churn (D4).** Every content change now also requires a re-publish. Accepted as the price of the repo's "commit the artifact, gate determinism, staleness is the branch's job" ethos — the byte-oracle turns a forgotten re-publish into a failing check, not a silently stale board document.
- **Ship now vs. the clickable payoff (D6).** M1 is genuinely useful without deep-linking (cover + TOC + heading anchors + print), so it ships first; M2's cross-reference links — the thing the single-document stitch uniquely enables — follow as a fast, additive, no-new-dependency pass.

---

## 10. Out of scope (named, deferred)

- **A multi-role browsable website** (nav/search across all six seats) — the rejected "site" option; this cut is per-seat documents.
- **The full Guardantix brand system** — custom fonts, a designed cover, running headers/footers, a color system. The theme is deliberately restrained and *swappable* so this is a later drop-in.
- **A PDF-engine dependency / automated `--pdf`** (WeasyPrint, headless Chromium) — PDF is the browser's Print over the print CSS; an automated export is a clean later seam.
- **Canonicalizing the six roles' part banners in `render`** (option (b)) — uniform banners would be a nice corpus tidy, in the spirit of the #42 section-heading and citation unifications, but it is **decoupled** from publish: the stitch boundary (§3.4) keys off the `## N)` marker and does not need it, and forcing it would re-render five roles' frozen `output/` bytes. Deferred as independent cleanup.
- **Any new or synthesized content** — executive one-pagers, cross-role comparison matrices, a capability atlas. `publish` is packaging only; new deliverables are separate work (the "cross-role synthesis" axis).
- **A cross-role index/landing page** and **hosting/deployment** — the artifact is a file you produce and hand over, not a served site.
