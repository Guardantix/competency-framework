# Publishing

The presentation layer that packages a role's committed framework into a single, self-contained
HTML file. `competency publish <role>` (or `publish all`) and the corresponding `make` targets
are the interface; the output lands at `<role>-framework/published/<role>-framework.html`.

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
<role>-framework/published/<role>-framework.html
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
all six roles and asserts byte-equality with the committed `published/*.html` (using `git diff
--exit-code`, plus a tracked-file check so an uncommitted artifact can't slip the gate). It also
asserts that all internal anchor links resolve. This oracle runs inside `make check`'s pytest
invocation — no separate gate wiring is needed.

Beyond the test gate, `publish` **self-validates at build time**: it confirms every internal
anchor resolves and that no discarded banner stranded a CommonMark link-reference definition,
raising *before* writing — so `competency publish` can never emit a document with a dead anchor
or a broken `[label]` link. `publish all` builds every role before writing any, so a failure
leaves the committed set untouched (all-or-nothing, never a half-republished set).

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

## Committed and never hand-edited

`published/*.html` is a **generated artifact** — like `output/*.md`, it is never hand-edited.
The update path is:

1. Edit `role.yaml` / `spine/*.yaml` / `prose/*.md`.
2. `make render ROLE=<role>` — regenerate `output/`.
3. `make publish ROLE=<role>` — package the updated `output/` into `published/`.
4. `make check ROLE=<role>` — the verification gate, run **after** the republish: its publish
   oracle re-runs `publish` and byte-compares against the committed `published/*.html`, so a
   not-yet-republished `published/` fails it.
5. Commit `output/` and `published/` together in the same branch (staleness is the branch's job).

A theme-only change skips steps 1–2: edit `assets/theme.css`, then `make publish-all`, run
`make check`, and commit.

## M2 (fast-follow)

M1 (this feature) ships resolvability only: every internal `href="#id"` resolves to a matching
`id` in the document. **M2** adds:

- Clickable `C-NN`, `M-NN`, and `[n]` cross-reference deep-links (competency, metric, and
  citation tokens become anchor links that jump to their definition).
- A firm broken-anchor check in `audit` (M1 enforces resolvability in the publish test only).

## Related

- [[architecture]] — where publish sits in the full pipeline diagram.
- [[tooling]] — the `publish` CLI and `make publish` / `make publish-all` targets.
- [[contributing]] — when to republish (and what "staleness is the branch's job" means for
  `published/`).
