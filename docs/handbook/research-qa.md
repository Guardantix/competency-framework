# Research QA

The **live, follow-up-research** half of quality assurance — the second QA component beside the
static [[methodology|integrity audit]]. The `audit` checks *internal* referential integrity
(IDs resolve, citations bind, no banned terms); research-QA re-verifies *external reality*
against the live web: does each source URL still resolve, are the cited versions/dates/figures
still current, are benchmark claims still supported? It is **standalone** — not wired into
`audit`, `validate`, or CI — and run by hand, per role.

> Design goal: an honest **"could not verify"** (`[UNVERIFIED]`) is the rewarded outcome, not a
> failure. The system is built so it can never silently invent a supporting quote or tag a
> value the framework states internally.

## The workflow

```mermaid
flowchart LR
    prep["qa-prep {role}<br/>(deterministic scan)"] --> wl["_qa-worklist.yaml"]
    wl --> skill["/research-qa skill<br/>(web subagent)"]
    skill --> find["_qa-findings.yaml"]
    find --> report["qa-report {role}<br/>(validate_run)"]
    report --> rep["_qa-research-report.md"]
    find -. "opt-in" .-> fix["qa-fix {role}<br/>(tag + re-render)"]
```

All three `_qa-*` files live in `<role>-framework/_scratch/`. The `/research-qa` skill (in
`.claude/skills/`) drives the whole sequence; you can also run the CLI steps directly (see
[[tooling]]).

1. **`qa-prep <role>`** — deterministically scans `role.yaml` + `spine/sources.yaml` +
   `prose/*.md` and writes the **work-list** (`_qa-worklist.yaml`): every source (with a `deep`
   or cheap tier) plus the extracted prose claims, content-hashed against the exact inputs. The
   freshness manifest also hashes `spine/crosswalks.yaml` (the §4 source, since the crosswalk
   tables now render from the spine rather than prose), so a post-prep crosswalk-cell edit stales
   the run — though §4 figures themselves are not separately claim-scanned (see the §4 note under
   *What the scanner extracts* below).
2. **`/research-qa <role>`** — dispatches a web subagent (per `prompts/_qa/research-qa.md`) that
   verifies each work-list item live and writes **findings** (`_qa-findings.yaml`): per source
   and per prose claim a `status`, `observed`, `evidence` (`url` + `quote` + `fetched_at`), and a
   `proposed_tag`.
3. **`qa-report <role>`** — runs the `validate_run` suite over the findings and renders the
   human **report** (`_qa-research-report.md`): status counts, a per-source table, and the
   "most important to reverify" list.
4. **`qa-fix <role>`** — opt-in: applies the proposed freshness tags into `prose/*.md` and
   re-renders.

`qa-prep` stamps the work-list with **`QA_PREP_VERSION` (currently 5)**; any change to the
scanner *or its input manifest* bumps it, which invalidates committed work-lists so findings can
never drift from the scanner that produced them.

### Scope

`qa-prep --scope` picks how much is verified. The **prose scan runs in full for every scope
except `sources`** — there is no tag-based selection of prose, and no tag-based source tiering.
The scopes differ only in how *sources* are tiered and filtered:

- **`tiered`** (default) — a source earns a **deep** tier only when its title/URL matches a
  volatility pattern; every other source gets a cheap liveness check. Prose scanned in full.
- **`all`** — every source is deep. Prose scanned in full.
- **`volatile`** — only volatility-matched sources are included at all (the rest are dropped),
  each deep. Prose still scanned in full.
- **`sources`** — sources tiered as in `tiered`, but prose scanning is skipped entirely, so
  unrelated prose edits won't stale the run.

## What the scanner extracts

From prose it emits `prose_claims` of four kinds: a **`stat`** (an inline `%`-glyph statistic),
a **`claim`** (a citation-attributed dated/numbered assertion — day-counts/regulatory windows
like "241 days" or "four business days"; spelled-out percentages like "10.9 percent"), and the
existing **`[Volatile]`** / **`[UNVERIFIED]`** tags (re-checked on each run).

Three **exclusions** keep internal framework values out of the work-list (so `qa-fix` can never
corrupt canonical prose):

- an **inline-arithmetic** `%` (a worked example / KPI formula result, e.g. `(230/250)×100 =
  92%`) — internal by construction;
- a `%`/claim inside a **markdown table cell** — an internal framework value (a competency
  weight, a crosswalk scoring cell);
- a feature already carrying a **freshness tag** — subsumed by that tag.

### Section 4 (crosswalks) is hashed, not scanned

`spine/crosswalks.yaml` participates in the **freshness manifest** (an edit to a §4 cell after
`qa-prep` stales the run), but its content is **not** claim-scanned, by design (issue #35):

- Crosswalk **cells** are framework *mappings* — competency→target, a Confidence rating, a
  `[Public-documented]`/`[Inferred]` provenance tag — the same internal class the markdown-table
  exclusion already drops; they render as table rows.
- The only external figures in §4 sit in **free-text chrome** (a `load_bearing`/`preamble` line)
  and *restate* figures already scanned in prose (e.g. ciso's "69% / ~3x `[gartner-odm]`" is the
  same datum as the prose "about 69% of top performers" stat), so scanning §4 would duplicate,
  not extend, coverage.
- §4 renders from **structured YAML**, so there is no editable prose anchor for `qa-fix` to splice
  a tag into (`output/` is never hand-edited); any §4 claim could only be report-only — a weaker
  contract than this prose path's find → verify → validate → auto-fix.

## The two safety gates

These are why the system can be trusted to edit canonical prose.

### The `claim_anchor` source gate (issues #31/#33)

A `claim` fires only when **two** conditions hold: the clause terminates on a `[source-key]`
citation, **and** that source carries **`claim_anchor: true`** in `spine/sources.yaml` — a
benchmark/report/regulation that *publishes* the figure (IBM, IANS, SEC, Gartner, DORA), not a
framework/standard cited for its method (WCAG, SFIA, SVPG, NIST AI RMF) whose adjacent number is
the role's own cadence. The gate is **fail-closed**: an untagged source never fires, so `qa-fix`
can't tag canonical prose; and `validate` surfaces an untagged source sitting beside a
claim-shaped figure as a **"possible missed claim"** so a newly-added benchmark isn't dropped
silently.

### The `claim_class` model (issue #32)

Each `stat`/`claim` finding carries an agent-declared `claim_class`:

- **`external`** (the default) — a web-verifiable benchmark. Verify live; status + evidence +
  a status-driven `proposed_tag` required.
- **`internal`** (valid **only on a `stat`**) — a non-web framework value: a target ("target
  100% for privileged accounts"), a worked-example result ("63%"), or an illustrative figure (a
  hypothetical "20% budget cut"). An internal finding **must** carry `status: ok`,
  `proposed_tag: null`, and **no** evidence, and explain itself in `observed`. A `kind: claim`
  is external by construction (it cites a `claim_anchor` source), so `internal` on a claim is
  rejected.

`validate_run`'s `check_claim_class` enforces this, so `qa-fix` can never splice a freshness tag
into a canonical internal value and the agent never improvises a supporting quote.

## The report gate (`validate_run`)

`qa-report` is all-or-nothing: it renders only if the findings are well-formed. The checks:
**input freshness** (the findings' input hashes + `qa_prep_version` match the work-list — any
added/removed/changed input fails the run and tells you to re-`qa-prep`), **completeness /
exactly-once** (every work-list item appears once, nothing fabricated), **well-formed tags**,
**evidence present** (every finding carries a real `url`+`fetched_at` — including an `ok`; a
deep-tier finding additionally needs a real `quote`, so a deep `ok` with no support fails; an
`internal` value is exempt, carrying none per `claim_class` above), **anchor uniqueness** (each
prose anchor matches once),
**date consistency** (tz-aware `verified_at`/`fetched_at` within the run window; a `[Volatile -
verified <Month YYYY>]` tag's month matches), **status↔tag binding** (a `dead`/`unverifiable`
must carry `[UNVERIFIED]`; a `changed`/`redirected` a canonical Volatile/UNVERIFIED tag), and
**`claim_class`**. A non-zero exit means the *run* is broken, not that sources drifted — drift
is a successful finding.

## `qa-fix` safety

Opt-in, **fail-closed**, and **transactional**: it re-runs `validate_run` first and writes
nothing on any failure; it edits only `prose/*.md` (never `output/` or `sources.yaml` directly)
then re-renders; and it snapshots every file it touches, restoring them byte-for-byte on any
exception. It acts only on prose-anchored claims with a non-null `proposed_tag` — `stat`/`claim`
findings get the tag inserted at the clause; `[Volatile]`/`[UNVERIFIED]` findings get re-stamped
in place. Idempotent and graceful (a non-unique anchor is skipped and reported, never
force-placed). Source-level findings are report-only — human action items.

## When to run it

Per role, standalone: after authoring a new role, and whenever external claims may have moved —
a regulation update, a new benchmark release, source drift — typically as a pre-publication QA
gate. It is proven against `ciso`. Not part of `make check` or CI.

## Related

- [[methodology]] — the static `audit` it complements.
- [[tooling]] — the `qa-*` commands.
- [[data-model]] — the `claim_anchor` source field.
- The full design spec: `docs/superpowers/specs/2026-06-01-research-qa-agent-design.md`.
