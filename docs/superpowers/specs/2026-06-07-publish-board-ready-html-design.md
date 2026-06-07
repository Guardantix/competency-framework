# Publish: Board-Ready HTML per Seat — Design Spec

- **Date:** 2026-06-07
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans). Ships as **two milestones** (M1 stitch + cover + TOC + theme + print → M2 cross-reference deep-linking + broken-anchor audit), each independently shippable and green. The code-binding docs (CLAUDE.md, handbook, README, Makefile) are updated per the repo's staleness rule as the final task of the milestone that makes them stale.
- **Scope:** A **presentation layer over the already-audited corpus.** A new `competency publish` verb packages each role's committed `output/*.md` into **one self-contained, themed, printable HTML document per seat** — the three parts stitched into a single document with a cover, a table of contents, and (M2) clickable in-document cross-references. The artifact is **committed and drift-gated exactly like `output/*.md`.** This is **packaging, not re-authoring**: no framework content is generated, inferred, or changed, and `publish` never touches the spine, prose, or the rendered `output/` bytes.
- **Out of scope (deferred, named in §10):** a multi-role browsable website (the rejected "site" option); the full Guardantix brand system (custom fonts / designed cover / running headers — this cut is a *restrained* theme, structured so a brand layer drops in later); a PDF-engine dependency or an automated `--pdf` (PDF is the browser's Print over the print CSS); any new or synthesized content; a cross-role index/landing page; hosting or deployment.
- **Builds on / binds to:**
  - `tools/competency_tools/render.py` — `render_role(role_yaml) -> list[Path]` is the data→artifact posture `publish_role` mirrors. `publish` **consumes** the committed `output/*.md` that `render` produces; it does not re-render (the two drift-gates compose — see §6).
  - `tools/competency_tools/cli.py` — the `_DISPATCH` dict and the `_handler(args) -> int` convention; `publish` registers beside `render` with no new machinery.
  - `tools/pyproject.toml` — the single dependency declaration (`dependencies = ["PyYAML>=6.0"]`); this adds **one** runtime dependency, `markdown-it-py`.
  - `tools/tests/test_oracle_diff.py` + `tools/tests/test_prompt_engine.py` — the byte-oracle drift-gate pattern the publish oracle mirrors verbatim.
  - `<role>-framework/role.yaml` — `title`, `version`, and the **static authored** `date` feed the cover (no wall-clock — D8); `parts` drives which `output/` files are stitched, so `publish` is **structure-generic** (the CAIO 15-section variant works unchanged).
  - `CLAUDE.md` integrity + staleness rules (**binding, not relaxed**): generated artifacts are never hand-edited; the **no-silent-failure** posture (an unresolved cross-reference is surfaced and fails the audit, never fabricated into a dead link); staleness is the branch's job.

---

## 1. Locked decisions (resolved this session — not relitigated)

| # | Decision | Resolution |
|---|---|---|
| D1 | **Axis / intent** | **Publish board-ready output.** A presentation layer over the audited corpus that lifts all six existing deliverables at once. Packaging only — no content is authored or altered. |
| D2 | **Artifact shape** | **One self-contained HTML document per seat** — the three `output/` parts stitched into a single document with a generated cover and table of contents, built to **print to a clean PDF** via the browser. The theme CSS is **inlined**, so the file is a single portable artifact. |
| D3 | **Polish** | **Restrained, professional theme** (readable typography, generated cover, TOC, print rules). The CSS is structured as a **swappable theme** (`assets/theme.css`) so a full brand layer is a later drop-in, not a rewrite. |
| D4 | **Storage** | **Committed + drift-gated**, exactly like `output/*.md`. A byte-oracle pins each role's HTML; `make check` (pytest) fails if the committed file differs from a fresh publish. "Staleness is the branch's job" now extends to `published/`. |
| D5 | **Markdown engine** | **`markdown-it-py`** (CommonMark + the GFM `table` rule). Chosen over Python-Markdown for **token-stream control** — the banner collapse (§3.4), deterministic anchor ids, the TOC, and the M2 cross-reference linking all operate on the token list, so one library serves both milestones with no regex-over-HTML. |
| D6 | **Cross-reference deep-linking** | **Phased.** **M1** ships stitch + cover + TOC + theme + heading anchors + print-to-PDF (complete and useful on its own). **M2** turns `C-/M-/[n]` tokens into clickable in-document links and adds a broken-anchor audit check. |
| D7 | **Output location** | `<role>-framework/published/<role>-framework.html` — a per-role `published/` sibling of `output/`, consistent with the rest of the per-role layout. |
| D8 | **Determinism** | **No wall-clock anywhere.** The cover keys off `role.yaml`'s static `version` + `date` plus **SHA-256[:12] provenance pins** of the three part files and the theme (reusing `fit run`'s pin idiom). Self-contained ⇒ the theme is inlined; the **theme source stays a single file**, and a theme edit re-publishes all six (a staleness obligation, not drift). |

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
  read parts → md→tokens (markdown-it-py) → anchor + demote + TOC → cover → stitch → inline theme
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
| `publish.stitch` | ✓ | Assemble the document shell: `<html>` + inlined theme + cover + TOC + the three parts as sections (one document H1 from the cover; each part's duplicate title banner collapsed). |
| `publish.link_crossrefs` | ✓ (M2) | Rewrite `C-/M-/[n]` token occurrences to `<a href="#…">` against the index of canonical definition anchors; **collect** any unresolved target (never fabricate a link). |
| `tools/competency_tools/assets/theme.css` | ✓ | The restrained theme + print CSS. Inlined at publish. The single file a future brand layer replaces. |
| `cli.py` `publish` handler + subparser | ✓ | `_publish(args)` in `_DISPATCH`; `publish <role>` and `publish all`. Mirrors `_render`. |
| `<role>-framework/published/<role>-framework.html` | ✓ | The board-ready deliverable. Generated — **never hand-edited** (CLAUDE.md). |
| `tools/tests/test_publish_oracle.py` | ✓ | The byte-oracle drift-gate, all six roles (mirrors `test_oracle_diff`). |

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

The three parts hold together as **one document** (the architecture's core invariant) — which is exactly what makes the M2 in-document cross-references resolve. The number and identity of parts comes from `role.yaml`'s `parts` list, so a role with a different part shape (CAIO's 15-section, four-part-token variant) stitches with no special-casing.

### 3.2 The cover (deterministic)

Rendered from `role.yaml` only — `title`, `version`, `date` — plus a **provenance block**: `SHA-256[:12]` of each of the three part files and of `theme.css` (computed with the exact `hashlib.sha256(p.read_bytes()).hexdigest()[:12]` idiom `fit run` already uses). The cover carries the document's sole `<h1>` (the role title), the version/date line, and the "three parts form one document; IDs and citations are consistent across them" note that the part banners already state. **No generated/“published on” timestamp** — the date is the framework's authored `date`, so the bytes are stable until a real input changes (D8).

### 3.3 The table of contents

A nested list built from the headings collected by `assign_anchors`: the three parts, and within each its **numbered `## N)` section headings** (default TOC depth = parts + sections; deeper `###` subsections are excluded to keep it board-scannable; depth is a single constant, not yet role-config). Every entry links to the heading's anchor id.

### 3.4 Stitch transform (the one structural rewrite)

Each `output/` part begins with a banner whose shape is fixed by `role.yaml` (`# {title}` then `## Part N of 3: …`). Three identical `<h1>`s in one document is wrong, so `stitch` **collapses each part's leading title `<h1>`** (the cover already carries the title) and treats the `## Part N of 3 …` line as the part's top-level section heading. The transform is performed on the **token stream** (drop the first `heading_open/inline/heading_close` triple when it matches the known banner title), and it **fails fast if a part's head does not match the expected banner shape** — a silent mis-stitch is not allowed (no-silent-failure posture). Section-heading numbering inside the parts is preserved verbatim.

### 3.5 Cross-references — M2 (the clickable payoff)

The rendered `output/` carries three kinds of cross-reference token, each with a **single canonical home**:

| Token | Canonical definition home | M2 behaviour |
|---|---|---|
| `C-01`…`C-14` | Section 3 competency tables | first/defining occurrence gets the anchor; every other occurrence → link to it |
| `M-01`…`M-NN` | Part 2 §7 KPI registry (CAIO §8) | the §7 definition row is the anchor target; all ID references link to it |
| `[n]` | Part 3 §14 References (CAIO §15) | the numbered §14 entry is the target; every inline `[n]` links to it |

M2 builds an index of definition anchors by walking the token stream for each ID's canonical-home occurrence, then rewrites the **other** occurrences to `<a href="#…">`. It keys off the **ID tokens themselves**, not fixed section numbers, so CAIO's renumbered sections need no special case. Any reference whose target is **not found** is **collected and reported** and fails the M2 audit check (§6) — it is never linked to a non-existent anchor and never silently dropped. (The existing `audit` already guarantees every `M-`/`[n]`/`C-` resolves in the markdown, so a well-formed corpus yields zero unresolved; the check is the backstop that keeps the published layer honest if that ever regresses.)

### 3.6 The theme (`assets/theme.css`)

A restrained, print-aware stylesheet read relative to the module (`Path(__file__).parent / "assets" / "theme.css"`) and inlined into `<style>`:

- **Screen:** a readable measure, a serif/sans pairing from system stacks (no web-font fetch — keeps the file self-contained and deterministic), restrained palette, styled tables for the crosswalk/registry grids, clear heading hierarchy.
- **Print:** `@page` size + margins; `.part { break-before: page }`; `tr, h1, h2 { break-inside/after: avoid }` so rows and headings don't split; link URLs not expanded (it's a single document, anchors are internal). **Page numbering** is left to the print facility — the browser's own header/footer for the browser-print path (Chromium does **not** render CSS `@page` margin-box content), with CSS margin-box page counters (`@bottom-center { content: counter(page) }`) becoming available only if the deferred WeasyPrint `--pdf` path (§10) lands.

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
- **Failure posture:** a missing `output/` part or `role.yaml` is a clear hard error (mirrors `render`); a banner that doesn't match the expected stitch shape (§3.4) fails fast; in M2, any unresolved cross-reference is named (same voice as `audit`).

---

## 5. Dependency

One runtime dependency added to `tools/pyproject.toml`:

```toml
dependencies = ["PyYAML>=6.0", "markdown-it-py>=3.0"]
```

`markdown-it-py` is pure-Python, CommonMark-compliant, and has no transitive C-extension or Node dependency. The GFM `table` rule is enabled explicitly; `linkify` is left **off** (it would add a dependency and auto-linkify URLs non-deterministically). The configuration (preset + the exact enabled/disabled rule set) is pinned in `publish.py` so the token stream — and therefore the bytes — are stable across the library's patch releases. No static-site generator, no PDF engine, no Node (D2/D5).

---

## 6. Determinism, the drift-gate, validation, testing

**Determinism (the precondition for D4).** The published bytes are a pure function of the committed inputs:

- no wall-clock — the cover date is `role.yaml`'s authored `date` (D8);
- our own `slugify` + collision suffixing fixes anchor ids (no plugin slug algorithm in the byte path);
- a pinned `markdown-it-py` rule set (§5);
- stable ordering everywhere (headings in document order; provenance pins in part order).

**The drift-gate — `test_publish_oracle.py`.** For each of the six roles, publish in-memory and assert **byte-equality** with the committed `published/*.html`. This is the publish analog of `test_oracle_diff` (render → no diff vs `output/`) and `test_prompt_engine` (assembled prompt byte-oracle). It runs in `pytest`, so `make check` fails on any un-republished drift — including a forgotten re-publish after a theme edit. **The two gates compose:** the render oracle pins `inputs → output/`, the publish oracle pins `output/ → published/`; together they certify `inputs → published/` is current without `publish` having to re-render.

**M2 audit check.** A `publish`-side check (run by the oracle test, and optionally surfaced via `audit`) asserts **every** `href="#…"` resolves to an `id` present in the document and **zero** cross-reference tokens were left unresolved. A broken or dangling in-document link fails it.

**Tests:**

| | Test |
|---|---|
| Oracle | `test_publish_oracle.py` — all six roles byte-pinned (the drift-gate). |
| Determinism | publishing the same role twice yields identical bytes (guards against any latent clock/order leak). |
| `slugify` | known headings → known ids; duplicate headings collide-suffix deterministically (`-1`, `-2`). |
| `build_cover` | same inputs → same bytes; the provenance pins are present and match `sha256[:12]` of the inputs; the date is `role.yaml`'s, never "today". |
| `stitch` | output has exactly one `<h1>`; the theme CSS is inlined (self-contained — no external `<link>`); a part whose banner shape is unexpected **fails fast** (§3.4). |
| `build_toc` | parts + their `## N)` sections present; every TOC `href` resolves to a real heading id. |
| `link_crossrefs` (M2) | `C-/M-/[n]` occurrences link to the correct canonical anchor; an injected unresolved token is **collected and fails the check**, never linked to a missing anchor. |

No web, no network, no external repo in the suite.

---

## 7. Phased rollout

- **M1 — the pipeline (committed, useful on its own).** `publish.py` (`md_to_tokens`/`render_tokens`, `assign_anchors`, `build_cover`, `build_toc`, `stitch`), `assets/theme.css`, the `publish <role>` / `publish all` CLI + `make publish`/`publish-all`, the `markdown-it-py` dependency, the committed `published/*.html` for all six roles, and `test_publish_oracle.py` + the unit tests above. Ships a self-contained, themed, print-to-PDF board document per seat with a working cover, TOC, and heading anchors.
- **M2 — clickable cross-references (fast-follow).** `link_crossrefs` + the broken-anchor audit check + its tests; re-publish all six (the `C-/M-/[n]` tokens become in-document links). No new CLI surface, no new dependency.

**Staleness obligations (per CLAUDE.md, settled within the milestone that triggers them):**

- M1 updates: `handbook/architecture.md` (add `publish` as a pipeline stage + a node on the diagram), `handbook/tooling.md` (the `publish` verb + `make` targets), a short new **`handbook/publishing.md`** note (the document anatomy, the theme/brand seam, the drift-gate) linked from `handbook/index.md`; `README.md` (note `publish` alongside the two commands; add `published/` to the repo map); `CLAUDE.md` (never hand-edit `published/*.html`; the new byte-oracle is part of the gate; `published/` is in the staleness list); the `Makefile`; `tools/pyproject.toml`.
- M2 updates: `handbook/publishing.md` + `handbook/architecture.md` (the cross-reference linking + the broken-anchor check); `CLAUDE.md`/`tooling.md` if the check is surfaced through `audit`.
- Confirm `.gitignore` does **not** exclude `published/` (it is committed, unlike the gitignored `tools/build/`).

---

## 8. Acceptance criteria

1. `competency publish <role>` writes `<role>-framework/published/<role>-framework.html`: a single self-contained HTML document (theme inlined, no external fetch) with a cover, a table of contents, and the three `output/` parts stitched as sections under one `<h1>`.
2. The document is **byte-deterministic** — no wall-clock; the cover shows `role.yaml`'s authored `version`/`date` and the `sha256[:12]` provenance pins of the three parts + theme — and `test_publish_oracle.py` pins all six roles, so `make check` fails on any un-republished drift (D4/D8).
3. `publish` **consumes** `output/*.md` and changes no spine/prose/`output/` byte; the render and publish oracles **compose** to certify `inputs → published/` (§6).
4. The pipeline is **structure-generic**: the CAIO part/section variant publishes with no special-casing (it reads `role.yaml`'s `parts`).
5. The theme is a single swappable `assets/theme.css`, inlined at publish; print CSS produces clean page breaks between parts (page numbering via the print facility — §3.6); **no** `publish.py` code hardcodes presentation (D3).
6. Exactly **one** new runtime dependency (`markdown-it-py`); no Node, no static-site generator, no PDF engine (D2/D5).
7. **M2:** every `C-/M-/[n]` token links to its single canonical definition anchor; a broken/dangling in-document link or an unresolved token **fails the audit check** and is never fabricated (no-silent-failure).
8. Every binding doc the work makes stale (architecture, tooling, a new publishing note, README, CLAUDE.md, Makefile, pyproject) is updated **within the same milestone** (staleness rule).

---

## 9. Tensions held

- **Faithful to the audited bytes vs. a clean single document (D2, §3.4).** `publish` packages `output/` verbatim except for the one defined structural rewrite — collapsing the three duplicate title banners into one cover `<h1>`. That transform is explicit, token-level, and fails fast on an unexpected banner, rather than silently reflowing content.
- **Self-contained vs. clean diffs (D2/D4).** Inlining the theme makes each file portable but duplicates the CSS across six committed files, so a theme edit shows in all six. Accepted: the duplication is mechanically maintained and drift-gated (the theme source is one file), the same way `output/` already commits generated, partly-repeated text.
- **Committed artifact vs. churn (D4).** Every content change now also requires a re-publish. Accepted as the price of the repo's "commit the artifact, gate determinism, staleness is the branch's job" ethos — the byte-oracle turns a forgotten re-publish into a failing check, not a silently stale board document.
- **Ship now vs. the clickable payoff (D6).** M1 is genuinely useful without deep-linking (cover + TOC + heading anchors + print), so it ships first; M2's cross-reference links — the thing the single-document stitch uniquely enables — follow as a fast, additive, no-new-dependency pass.

---

## 10. Out of scope (named, deferred)

- **A multi-role browsable website** (nav/search across all six seats) — the rejected "site" option; this cut is per-seat documents.
- **The full Guardantix brand system** — custom fonts, a designed cover, running headers/footers, a color system. The theme is deliberately restrained and *swappable* so this is a later drop-in.
- **A PDF-engine dependency / automated `--pdf`** (WeasyPrint, headless Chromium) — PDF is the browser's Print over the print CSS; an automated export is a clean later seam.
- **Any new or synthesized content** — executive one-pagers, cross-role comparison matrices, a capability atlas. `publish` is packaging only; new deliverables are separate work (the "cross-role synthesis" axis).
- **A cross-role index/landing page** and **hosting/deployment** — the artifact is a file you produce and hand over, not a served site.
