# Publishing

The presentation layer that packages a role's committed framework into two artifacts per seat.
`competency publish <role>` (or `publish all`) and the corresponding `make` targets are the
interface; `publish_role` builds and writes **both** together — an all-or-nothing pair that
can never drift apart:

- **`<role>-framework/published/<role>-framework.html`** — the self-contained, themed,
  printable HTML (board hand-off / print-to-PDF).
- **`<role>-framework/published/<role>-framework.md`** — a GitHub-rendered combined Markdown
  (reading/review surface for GitHub PRs and the Obsidian vault).

For where publishing sits in the pipeline see [[architecture]]; for the `publish` CLI and
`make` targets see [[tooling]].

## What `publish` is

Publishing is **packaging only** — no framework content is generated or changed. It reads the
role's already-audited `output/*.md` parts and the shared theme, assembles them into one
self-contained HTML5 document, and writes it to `<role>-framework/published/`. The
spine/prose/render pipeline has already enforced every integrity invariant; `publish` adds the
presentation wrapper.

```
output/*.md  +  assets/theme.css
        │
        ▼  competency publish <role>
<role>-framework/published/<role>-framework.html   (board HTML)
<role>-framework/published/<role>-framework.md     (GitHub-rendered Markdown)
```

## Document anatomy

The generated file is one HTML5 document:

1. **Generated cover** — the sole `<h1>`. Built from `role.yaml`'s authored `title`,
   `version`, and `date` (no wall-clock) plus SHA-256[:12] provenance pins of each part file
   and the theme, so the cover identifies exactly which inputs produced it.
2. **Source-aware table of contents** — built from the synthesized part headers and the
   originally-`## ` section headings: every numbered `## N)` section plus an unnumbered closing
   h2 such as the **Limitations and Confidence Note**. A demoted in-body *title* is an `h1`, so
   it is excluded and the outline never doubles the role title. Every entry is a live
   in-document anchor link.
3. **Three `<section class="part">` blocks** — one per `output/` part, each wrapped in a
   generated `<h2>` part header reading *Part N of M — &lt;label&gt;*, where the label comes from
   `role.yaml`'s per-part `label` (falling back to the filename slug when unset). The body
   headings inside each part are demoted +1 so the generated cover is the sole `<h1>`.

## The stitch boundary and non-lossy strip

Each `output/` part begins with a legacy banner (a heterogeneous block above the first numbered
section). `publish` keys the stitch boundary off the **first `## N)` heading** (the
issue-#42 convention), not the banner shape — making the split robust to any banner formatting
variation. The banner prefix is **discarded** (the cover replaces its information), but not
silently:

- **Chrome allowlist validation** — every block token in the discarded prefix must be a
  recognized chrome type (headings, paragraphs, a blockquote, or a thematic rule). An
  unrecognized block type — a table, list, code block, or an out-of-level heading — fails
  `publish` loudly, so authored content accidentally placed before the first section heading is
  never silently dropped.
- **Per-role prefix oracle** — the exact discarded prefix text for each role/part is pinned in
  `tools/tests/fixtures/published_prefixes/<role>-part<N>.txt`. A chrome-shaped content
  change above the first `## N)` heading fails the oracle even when the HTML is otherwise
  byte-unchanged, so no pre-section content is ever lost without a deliberate pin update.

## Determinism and the drift gate

The published HTML is **byte-deterministic**:

- No wall-clock. The cover date comes from `role.yaml`'s authored `date` field.
- `markdown-it-py==4.2.0` is exact-pinned and asserted in the test (not embedded in the
  committed bytes, so a renderer upgrade is a deliberate step: bump the pin, republish all six,
  commit). A mismatched environment fails the test before any byte-comparison.
- No external slugging plugins — the slug algorithm is an owned pure function so nothing
  external can drift the committed anchor ids.

**`tools/tests/test_publish_oracle.py`** is the drift gate: it re-runs `publish_role` for
all six roles and asserts byte-equality with the committed `published/*.html` **and**
`published/*.md` (using `git diff --exit-code`, plus a tracked-file check so an uncommitted
artifact can't slip the gate). It also asserts that all internal anchor links resolve. This oracle
runs inside `make check`'s pytest invocation — no separate gate wiring is needed.

Beyond the test gate, `publish` **self-validates at build time**: it confirms every internal
anchor resolves (for both the HTML and the Markdown — `check_md_anchors` verifies the `.md`'s
intra-document links at build time, just as the HTML path checks its own anchors) and that no
discarded banner stranded a CommonMark link-reference definition, raising *before* writing — so
`competency publish` can never emit a document with a dead anchor or a broken `[label]` link.
`publish all` builds every role before writing any, so a failure leaves the committed set untouched
(all-or-nothing, never a half-republished set).

The render oracle (`inputs → output/`) and the publish oracle (`output/ → published/`) compose
to certify the full pipeline: `inputs → published/`.

## The theme / brand seam

One file — **`tools/competency_tools/assets/theme.css`** — is inlined at publish time. It is
the single file a future brand layer replaces. Nothing in `publish.py` hardcodes presentation
choices; swap the CSS file and republish to change the entire look.

> **Packaging note.** `publish` reads the theme relative to its module, which resolves from a
> checkout or an editable install. So that a non-editable wheel/sdist ships it too, `assets/*.css` is
> declared as setuptools package-data (`[tool.setuptools.package-data] competency_tools =
> ["assets/*.css"]`); without that the asset is dropped from the wheel and `publish`
> `FileNotFoundError`s post-install — the same package-inclusion gotcha PR #86 hit for the qa
> subpackage.

## The Markdown sibling (GitHub/Obsidian reading surface)

Alongside the board HTML, `publish` writes one **combined Markdown** file per seat at
`<role>-framework/published/<role>-framework.md`, stitching the three `output/` parts into a
single document that renders and navigates natively on GitHub (and renders, without clickable
links, in Obsidian). The HTML is the board hand-off / print-to-PDF artifact; the Markdown is the
reading/review surface where the HTML shows as raw source (GitHub PRs, the Obsidian vault).
`publish_role` builds and writes **both**, all-or-nothing, so they can never drift apart.

Same posture — **packaging, not re-authoring.** The only content removed is each part's legacy
banner, stripped at the first `## N)` heading by the **same** validated, pinned mechanism the HTML
uses (`split_banner` + `validate_prefix` + the `published_prefixes/` fixtures). Around the verbatim
body it adds only a synthesized cover, a Contents block, synthesized `## Part i of n — {label}`
headers, and intra-document links.

**Links are GitHub-tuned.** The Contents and cross-references use GitHub kebab-case heading slugs
(`gh_slugify`, a faithful in-repo `github-slugger` — no new dependency). They click on GitHub; in
Obsidian they do not resolve (Obsidian links headings by literal text — no single inline syntax
clicks on both), so Obsidian users navigate via the outline pane. The document still **renders**
correctly on both.

**Cross-reference precision.** `C-NN` deep-links to its competency definition heading (every role
has one). `M-NN` links to the **KPI/OKR and Formulas Library** section heading; `[n]` links to the
**References** section heading — *section-level*, because GitHub auto-anchors only headings, the
registry/citation bodies are heterogeneous across roles (table, bold paragraph, or `####` heading),
and injected `<a id>` anchors are flaky in table cells. `detect_homes` finds both sections by
**title** (number- and shape-agnostic, so CAIO's §8/§15 offset is generic) and **fails loudly** if
a section title is missing or non-unique. Range shorthand (`C-01 to C-14`, `M-01 through M-31`,
`[1] to [49]`), inline code, and fenced blocks are never linkified.

**GitHub-correctness limitation (stated honestly).** The byte-oracle proves the document is
*internally* consistent (every emitted `](#slug)` matches a heading slug we generate) and
deterministic; it does **not** prove GitHub-side rendering, because it pins our own output, not
GitHub's renderer. GitHub-correctness rests on (a) `gh_slugify` faithfully replicating
`github-slugger` (unit-tested against known pairs) and (b) a one-time manual spot-check of the
rendered links on the first push. This is the honest analog of the HTML path's renderer pin.

## Committed and never hand-edited

`published/*.html` and `published/*.md` are **generated artifacts** — like `output/*.md`, they are never hand-edited.
The update path is:

1. Edit `role.yaml` / `spine/*.yaml` / `prose/*.md`.
2. `make render ROLE=<role>` — regenerate `output/`.
3. `make publish ROLE=<role>` — package the updated `output/` into `published/`, writing both
   `published/<role>-framework.html` and `published/<role>-framework.md`.
4. `make check ROLE=<role>` — the verification gate, run **after** the republish: its publish
   oracle re-runs `publish` and byte-compares against the committed `published/*.html` and
   `published/*.md`, so a not-yet-republished `published/` fails it.
5. Commit `output/` and `published/` together in the same branch (staleness is the branch's job).

A theme-only change skips steps 1–2: edit `assets/theme.css`, then `make publish-all`, run
`make check`, and commit.

## Milestones and what's still deferred

- **HTML M1 — board HTML (shipped).** The self-contained HTML above, with internal-anchor
  resolvability: every `href="#id"` resolves to a matching `id`.
- **The Markdown sibling (shipped — this branch).** The
  [combined Markdown](#the-markdown-sibling-githubobsidian-reading-surface) above: clickable
  `C-NN` / `M-NN` / `[n]` cross-reference links **in the Markdown**, a build-time
  `check_md_anchors` guard, and a publish oracle that now byte-pins **both** artifacts for all six
  roles. It also introduces `detect_homes`, the structural, format-agnostic canonical-home detector.
- **HTML M2 — clickable HTML cross-references (still deferred).** Making `C-NN` / `M-NN` / `[n]`
  clickable deep-links **in the HTML** (today the HTML carries no cross-reference links), plus a
  firm broken-anchor check in `audit` (M1 enforces HTML resolvability only in the publish test).
  This is a separate, already-planned effort that will **reuse** the Markdown path's `detect_homes`
  (the shared home-detection seam), mapping each home to the HTML's own `slugify` id scheme instead
  of the GitHub slug.

## Related

- [[architecture]] — where publish sits in the full pipeline diagram.
- [[tooling]] — the `publish` CLI and `make publish` / `make publish-all` targets.
- [[contributing]] — when to republish (and what "staleness is the branch's job" means for
  `published/`).
