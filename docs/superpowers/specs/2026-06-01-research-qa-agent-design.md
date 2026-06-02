# Follow-up-Research QA Agent — Design Spec

- **Date:** 2026-06-01
- **Status:** Approved design (brainstorming complete). Ready for implementation planning (writing-plans).
- **Scope:** Build the **follow-up-research QA agent** — the live/semantic second half of the role authoring/QA pipeline (brief §E). It re-verifies a role framework's external claims against the live web (sources resolve, regulation/standard versions and benchmark figures still current), tags drift `[Volatile - verified <Month YYYY>, reverify before use]` and unverifiable claims `[UNVERIFIED - confirm before use]`, and **proves end-to-end against `ciso`**. Out of scope: native caio authoring and its `maps_to` (stays with #9), adversarial/multi-agent QA, auto-fixing dead/superseded sources, and any wiring into `validate`/`audit` or CI.
- **Source of truth this builds on:**
  - `docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md` §E — "QA as independent prompts/agents: the config-driven integrity audit, plus a follow-up-research agent that re-verifies sources / regulations / benchmarks live and flags `[UNVERIFIED]`." Line 90 names optional adversarial QA agents (deferred here).
  - `docs/superpowers/specs/2026-05-31-phase2-foundation-and-migration-design.md` — names this agent as the deferred "Spec 2" deliverable.
  - `prompts/caio-framework.md:11` (citation integrity 0.1) and `:59` (the Volatility rule) — the volatility categories and the never-fabricate integrity contract this enforces.
  - `tools/competency_tools/` — the existing config-driven `render`/`audit`/`validate` package this extends (the static/mechanical QA half).
  - `CLAUDE.md` + each role's `_shared/style.md` — integrity rules (binding): never fabricate a citation/date/stat; a tagged gap is the rewarded outcome; output never lags its canonical inputs.
  - GitHub issue #28 (scope + acceptance) and its parent #9.

---

## 1. Problem & framing

QA of a role framework has two complementary halves:

| | Config-driven integrity audit (**built**) | Follow-up-research agent (**this spec**) |
|---|---|---|
| Nature | Static / mechanical | Live / semantic |
| Checks | Internal referential integrity (dashes, citation→§14 resolution, KPI phrase→`M-id` binding, competency headings, banned bare terms) | External reality (does each URL still resolve, is the cited date/version/figure still accurate, is the claim still supported) |
| Tech | Pure Python, deterministic (`tools/competency_tools audit`) | Web-enabled agent (WebSearch/WebFetch), non-deterministic |
| Web | None | Required |

The audit cannot catch a dead link, a superseded regulation date, or a stale adoption statistic; the research agent must not re-do the audit's mechanical checks. They are siblings.

The design challenge is that the live half is **non-deterministic and token-heavy**, yet must be **reviewable**. The repo's answer everywhere else is *deterministic Python wrapped around a non-deterministic core*. This spec applies that pattern: Python builds a reproducible work-list and mechanically checks the agent's completeness; the agent does only what Python can't (read the live web, judge drift).

## 2. Architecture — a three-stage, standalone, role-generic pipeline

Standalone: **not** wired into `audit`/`validate` (those stay pure/offline/CI-safe). Run by hand, per role.

```
┌─ competency qa-prep <role>   (Python, deterministic) ──────────────────┐
│  reads  role.yaml + spine/sources.yaml + prose/*.md                    │
│  writes <role>-framework/_scratch/_qa-worklist.yaml                    │
│         (every source + every inline stat / [Volatile] / [UNVERIFIED]  │
│          tag, each classified cheap|deep; same inputs → same file)     │
└────────────────────────────────────────────────────────────────────────┘
            │
            ▼
┌─ /research-qa <role>   (project skill → spawns a web-enabled Task       │
│   subagent that follows prompts/_qa/research-qa.md) ────────────────────│
│  reads  _qa-worklist.yaml                                               │
│  does   live WebFetch/WebSearch per item (tiered); never fabricates     │
│  writes <role>-framework/_scratch/_qa-findings.yaml                     │
└────────────────────────────────────────────────────────────────────────┘
            │
            ▼
┌─ competency qa-report <role>   (Python, deterministic) ────────────────┐
│  reads  _qa-worklist.yaml + _qa-findings.yaml                          │
│  VALIDATES findings (completeness, no fabricated keys, well-formed      │
│            tags, evidence present, anchors unique) — fails on a broken  │
│            run, NOT on finding stale sources                            │
│  writes <role>-framework/_scratch/_qa-research-report.md  (human)       │
└────────────────────────────────────────────────────────────────────────┘
            │  (optional, opt-in)
            ▼
   competency qa-fix <role>  → inserts proposed tags into prose/*.md
                               (exact-unique anchor match), then re-renders
```

The **project skill** `/research-qa <role>` is the ergonomic front door (runs all three stages and dispatches the web subagent). The three `competency qa-*` subcommands are also callable individually. The load-bearing methodology lives in the committed, diff-reviewable `prompts/_qa/research-qa.md`.

**Why the deterministic wrapper earns its place.** A live-web run is non-deterministic and token-heavy, so the Python halves give review the two things it needs: a *reproducible work-list* (what should be checked, derived mechanically from the spine — the reproducibility floor) and a *mechanical completeness check* (did the agent account for every item, or silently skip sources / invent keys). The agent does only the irreducibly-live part.

### 2.1 Placement & invocation (all repo-local)

- `competency qa-prep <role>`, `competency qa-report <role>`, `competency qa-fix <role>` — new flat subcommands beside `render`/`audit`/`validate`; plus `Makefile` targets.
- `.claude/skills/research-qa/SKILL.md` — a **project skill**, committed to this repo, available only when working in this vault. Nothing is installed to global `~/.claude/`.
- `prompts/_qa/research-qa.md` — the role-generic verification prompt + structured-output contract, committed under `prompts/`.

## 3. Component contracts

### 3.1 `_qa-worklist.yaml` (emitted by `qa-prep`)

```yaml
role: ciso
access_date: 2026-05-29          # from sources.yaml — what the framework last verified against
inputs:                          # provenance manifest — proves this work-list matches current inputs
  qa_prep_version: 1             # bumped when qa-prep's extraction/classification recipe changes
  files:                         # sha256 of every file qa-prep read, by repo-relative path
    role.yaml: "sha256:9f2c…"
    spine/sources.yaml: "sha256:4a1e…"
    prose/sections1-4.md: "sha256:b7d0…"
    prose/sections5-7.md: "sha256:1c88…"
    prose/sections8-13.md: "sha256:e35a…"
sources:
  - key: pci-dss
    citation_label: "[S25]"      # via sources.number_map() + role.yaml citation_style
    url: https://www.pcisecuritystandards.org/...
    group: "Standards and frameworks"
    claim: "PCI DSS v4.0.1, 2024; future-dated v4.x requirements effective 31 Mar 2025."
    volatility_class: standard-version-date   # matched by pattern; null ⇒ no class
    tier: deep
  - key: nist-csf
    citation_label: "[S1]"
    url: https://www.nist.gov/cyberframework
    group: "Standards and frameworks"
    claim: "NIST Cybersecurity Framework (CSF) 2.0, 2024 ..."
    volatility_class: nist-version
    tier: deep
  # a stable source with no volatility match → tier: cheap
prose_claims:
  - id: PC-001
    kind: stat                   # stat | claim | volatile-tag | unverified-tag
    file: prose/sections1-4.md
    excerpt: "... 73% of breaches involved a human element ..."
    anchor: "73% of breaches involved a human element"   # exact substring, for qa-fix
    tier: deep
```

**Per-source dates/versions are embedded in the title prose, not structured fields** — that is how the spine actually stores them (e.g. `"NIST SP 800-37 Rev. 2 … 2018"`). So `claim` is the source title string verbatim and the agent judges drift against it; we do **not** brittle-parse dates into columns. `citation_label` is derived from `Sources.number_map()` and the role's `citation_style` so the report can name a source the way the framework does (`[S25]`, `[7]`, `[S-07]`).

The work-list is **deterministic**: identical `role.yaml` + `spine/sources.yaml` + `prose/*.md` always produce an identical file (stable ordering, no timestamps). This is the reproducibility floor and is committed.

**The `inputs` manifest is what makes a reused work-list safe.** It records the `sha256` of every file `qa-prep` consumed *for the run's scope* — `role.yaml`, `spine/sources.yaml`, and every scanned `prose/*.md` (the full set, so an *added* prose file is detectable too) — plus the `scope` itself and a `qa_prep_version` that bumps whenever the extraction/classification recipe in `qa.py` changes (a code-level volatility-pattern change that no input-file hash would catch; per-role patterns in `role.yaml` are already covered by its hash). This mirrors the capability layer's existing provenance-by-hash pattern (`anchors-manifest.yaml` / `verify_manifest`). `qa-report` recomputes these hashes against the current files and refuses to certify a run whose work-list no longer matches the inputs (§5.1.0) — so editing `sources.yaml`/`prose` after `qa-prep` (a newly added source, a new statistic, a changed title/URL, a removed volatility cue) can no longer slip past as a "complete" run against a stale work-list. The manifest is scoped to what the run actually consumed: a `--scope sources` run (no prose scanning, §4) records `scope: sources` and **omits the prose hashes entirely**, so unrelated prose editing between `qa-prep` and `qa-report` cannot falsely reject a source-only run; `qa-report` reads the recorded `scope` and recomputes the matching file set (a pre-`scope` work-list defaults to the prose-inclusive `tiered` set, so it validates unchanged).

### 3.2 `_qa-findings.yaml` (emitted by the agent, validated by `qa-report`)

```yaml
role: ciso
verified_at: 2026-06-01T15:10:00Z   # ISO 8601 w/ timezone — the instant the run finalized; the
                                     # single source of truth for the tag date (UTC month/year)
sources:
  - key: pci-dss
    status: changed              # ok | changed | dead | redirected | unverifiable
    observed: "v4.0.1 current; the future-dated v4.x requirements are now in effect (post 31 Mar 2025)."
    evidence:
      - url: https://www.pcisecuritystandards.org/...
        quote: "These requirements are best practices until 31 March 2025, after which they are required."
        fetched_at: 2026-06-01T14:22:00Z
    proposed_tag: "[Volatile - verified June 2026, reverify before use]"
  - key: nist-csf
    status: ok
    observed: "CSF 2.0 (Feb 2024) still current; page resolves."
    evidence:
      - { url: https://www.nist.gov/cyberframework, quote: "Version 2.0 ... February 2024", fetched_at: 2026-06-01T14:25:00Z }
    proposed_tag: null
prose_claims:
  - id: PC-001
    status: unverifiable
    observed: "Could not locate the cited figure at that value on a live primary source."
    evidence: [...]
    proposed_tag: "[UNVERIFIED - confirm before use]"
    anchor: "73% of breaches involved a human element"   # echoed from the work-list for qa-fix
```

**Status enum:** `ok` (resolves and claim still holds), `changed` (resolves but version/date/figure drifted), `dead` (does not resolve), `redirected` (resolves elsewhere — confirm it's still the right document), `unverifiable` (could not confirm either way). A non-`ok` status **must** carry the tag its status implies (`dead`/`unverifiable` → `[UNVERIFIED …]`; `changed`/`redirected` → a canonical Volatile or UNVERIFIED tag) — `proposed_tag: null` on a failed/uncertain verification is rejected by `qa-report` (§5.1.7), so a failed check can never masquerade as a clean, no-action result.

**A source-level `proposed_tag` is advisory/report-only** — it tells the human "a claim depending on this source should be re-tagged," but `qa-fix` does not auto-apply it, because a source's claim has no single prose location (it may be asserted in several prose spots, or none). Only **prose-anchored** claims (§3.1 `prose_claims`, each carrying an exact `anchor`) are `qa-fix`-appliable. See §5.2.

**Evidence is mandatory for every deep-tier finding, including `ok`.** A deep `ok` is itself a *confirmation* ("I checked the live source and the version/date/figure still holds") — so it must carry the evidence that backs it (a `url` + `quote` + `fetched_at`), exactly like a `changed`/`dead` finding. An un-evidenced `ok` is precisely how a stale claim survives undetected, so `qa-report` rejects it (§5.1.4). Cheap-tier findings (liveness only) carry lighter evidence — a `url` + `fetched_at`, `quote` optional.

**The agent's prime directive (binding, from the brief integrity rule):** never fabricate a confirmation. Unverifiable → `status: unverifiable` + `[UNVERIFIED - confirm before use]`. Confirmed-but-volatile → `[Volatile - verified <Month YYYY>, reverify before use]`. An honest "could not verify" is the rewarded outcome; an invented confirmation is a critical failure. `verified_at` is an ISO 8601 timestamp **with timezone** (the instant the run finalized); the `<Month YYYY>` in a Volatile tag must equal `verified_at`'s **UTC** month/year, and every evidence `fetched_at` (also a tz-aware ISO 8601 timestamp) must fall within the run window — `qa-report` enforces this (§5.1.6) so the freshness stamp written into prose by `qa-fix` reflects the run that actually produced it, not an aspirational date.

## 4. Tiering & volatility classification

`qa-prep` assigns each work-item a tier:

- **`cheap`** (a source with no volatility match): the agent confirms the URL resolves and the title still plausibly names the same document. One fetch, no semantic claim-matching.
- **`deep`** (any volatility match, and every `prose_claim`): full re-verification — fetch + targeted search, confirm the version/date/figure, capture an evidence quote + timestamp.

Classification is **pattern-driven**. A shared default list lives in `qa.py` covering the universal categories from `caio-framework.md:59`:

- EU AI Act high-risk application dates + Digital Omnibus amendment status
- US federal AI policy (OMB memoranda, executive orders, the federal CAIO requirement)
- US state AI laws + effective dates (e.g. Colorado AI Act)
- MITRE ATLAS / OWASP Top-10 version numbers and counts
- credential bodies of knowledge and prerequisites
- any prevalence/adoption statistic (a `%`/"X% of"/"surveyed"/sample-and-date figure)

A role extends the default via an optional `qa:` block in `role.yaml`: `volatility_patterns: [ { class, match } … ]` (extends the shared list — for ciso, PCI DSS effective-dates and NIST/ISO version bumps; patterns match the source `title`/`url`) and `run_window_hours` (the date-consistency window used by §5.1.6, default 48). The block is optional; absent, the shared defaults apply.

**Prose-level dated/numbered claims (issue #31, closed).** Beyond `%`-glyph statistics, the prose scanner also emits a `prose_claim` of `kind: claim` for citation-attributed dated/numbered assertions the glyph scanner misses: day-counts and regulatory windows ("241 days", "four business days") and spelled-out percentages ("10.9 percent"). The original sketch — running the source volatility patterns over every prose line — was rejected (it would flood the work-list with framework mentions like `NIST`/`OWASP`/`adoption`); instead a dedicated, scoped `_CLAIM_RE` extracts only the driftable numeric shapes, and each candidate is gated **twice**: its clause must terminate in a `[source-key]` citation (the external-attribution signal) **and** the cited source must carry `claim_anchor: true` in `spine/sources.yaml`. Citation-adjacency alone proved insufficient (PR #33 review): internal cadences whose clause ends on a framework/standard citation — "Practice drill (30-60 days) [wcag]", "Over 90 to 180 days … [svpg]" — over-fired in cpo (×3) and cio (×1), not just the `ciso` first validated. Keying on the cited source's type (a benchmark/report/regulation that publishes the figure — IBM/IANS/SEC/Gartner/DORA — versus a framework/standard cited for its method, whose adjacent number is the role's own cadence) fixes it. The source gate is **fail-closed**: an untagged source never fires (so `qa-fix` can never tag canonical prose), and `validate` surfaces an untagged source cited beside a claim-shaped figure as a "possible missed claim" so a newly-added benchmark left untagged isn't dropped silently. Together this keeps the same numeric shapes used *internally* out of the work-list: methodology cadences ("60-day plan", "30-day baseline"), worked-example results ("36 hours", "1.5 days"), and stated internal targets ("at or near 100 percent;"). Glyph `%` stats stay un-gated (the glyph is itself a strong statistic signal); the weaker spelled-out "N percent" form rides the citation-gated `claim` path rather than broadening the stat regex. `claim` shares the `stat` insertion path in `qa-fix` (the tag splices at the claim's clause end, never the tag-replacement path). Closing issue #31 bumped `qa_prep_version` to 3; the PR #33 source-type gate bumped it to 4.

**Internal (non-web) prose figures (issue #32, closed).** The one internal class the scanner cannot separate from an external benchmark — a glyph-`%`/numeric figure the framework *itself states* with no external source (a target like "target 100% for privileged accounts", a worked-example result like "63%", or an illustrative/hypothetical figure like a "20%" budget-cut interview case) — has no robust syntactic signal (an internal `100%` and an external `22%` can occupy one sentence). So it is resolved on the **agent + guard** path, not by narrowing the scanner: the agent declares a `claim_class` on each `stat`/`claim` finding — `external` (the default; verify live, evidence required) or `internal` (a non-web value) — and `validate_run`'s `check_claim_class` makes the declaration safe and consistent. An `internal` finding MUST carry `status: ok`, `proposed_tag: null`, and **no** evidence (it is exempt from §5.1.4's deep-tier evidence rule and instead explains itself in `observed`); `claim_class` is rejected on a `volatile-tag`/`unverified-tag` (re-stamp) item. `internal` is valid **only on a `stat`**: a `kind: claim` is external by construction (the scanner emits it only when the clause cites a `claim_anchor` source), so `check_claim_class` rejects `internal` on a claim — without that, the agent could mark a dated SEC/IBM-style claim `internal` and the evidence exemption would let it pass unverified (PR #36 review). The null tag is what guarantees `qa-fix` never splices a freshness/`[UNVERIFIED]` tag into a canonical internal value; forbidding evidence stops the agent improvising a quote (the prior ciso run had attached real-but-irrelevant URLs with glossed pseudo-quotes to satisfy the evidence rule). Because the scanner extraction is unchanged, **`qa_prep_version` stays 4** and the committed work-list is unaffected; only the findings schema gains the optional `claim_class` field. The refreshed ciso proof reclassifies six such values (PC-013, PC-014, PC-026, PC-028, PC-034, PC-057) as `internal` and drops their improvised evidence. The class was named `internal` rather than the issue's narrower "internal-target" because the ciso audit showed the same fragility in worked-example results and a hypothetical-case figure, not only targets.

`--scope all|volatile|sources` overrides default tiering for a run: `all` forces every item deep; `volatile` checks only volatility-matched items + prose tags (skips cheap liveness on stable sources); `sources` skips prose-claim scanning. Default (no flag) is the tiered behavior above and still gives **every source a live status** (the acceptance criterion).

## 5. `qa-report` validation & the `qa-fix` writer

### 5.1 `qa-report` (deterministic, the wrapper's value-add)

Loads the work-list + findings and **mechanically validates the run** (not the world). The eight checks below are a **single shared function** — `validate_run(role) -> list[failure]` in `qa.py` — that both `qa-report` and `qa-fix` (§5.2) call against the *current* files; neither command trusts a previously-passing run. `qa-report` renders the report only when it returns empty; `qa-fix` writes nothing unless it returns empty.

0. **Input freshness (precondition)** — recompute the `sha256` of the files the work-list's recorded `scope` consumed (`role.yaml`, `spine/sources.yaml`, and — except for `scope: sources` — the current set of `prose/*.md`), and compare against the work-list's `inputs` manifest (§3.1); also compare `qa_prep_version` against the running `qa.py`. Any differing hash, any added/removed file path, or a version mismatch ⇒ FAIL with the specific drift ("`spine/sources.yaml` changed since qa-prep; re-run `qa-prep`"). This runs first: a complete, well-evidenced findings file built against a *stale* work-list is still a stale run, and without this gate `qa-report` would exit `0` while sources/stats added after `qa-prep` were never verified. It also defines "fresh" mechanically for the skill's reuse decision (§6) — reuse a work-list iff its manifest still matches.
1. **Completeness, exactly once** — every work-list source `key` and every `prose_claim` `id` appears in findings **exactly once**. A missing one ⇒ FAIL listing it (the agent silently skipped an item); a *duplicate* one ⇒ FAIL listing all duplicates. The duplicate check matters because the skill may batch verification into several subagents and concatenate their findings fragments (§6): two fragments emitting the same `key` with conflicting statuses would otherwise pass a naive completeness/no-fabrication check while one result silently overwrites or obscures the other — a clean-looking report hiding a dropped disagreement. This runs before any rendering or `qa-fix`.
2. **No fabrication** — no findings `key`/`id` absent from the work-list.
3. **Well-formed tags** — every non-null `proposed_tag` matches the canonical shapes: `[Volatile - verified <Month YYYY>, reverify before use]` or `[UNVERIFIED - confirm before use]` (the forms in `style.md`).
4. **Evidence present & well-formed (incl. `ok`)** — every **deep-tier** finding, *regardless of status* (`ok` included), carries ≥1 evidence entry, and each entry has a `url`, a `quote`, and a `fetched_at`. A deep `ok` with no support ⇒ FAIL: an unsupported confirmation is exactly the fabricated-confirmation failure mode this gate exists to stop (the agent could otherwise stamp a volatile regulation/version/stat `ok` with nothing behind it and pass). **Cheap-tier** findings carry ≥1 evidence entry with a `url` + `fetched_at` (`quote` optional — a liveness check); a `dead`/`redirected` cheap finding still records the attempted `url` + `fetched_at`. A malformed evidence entry (a missing required field) ⇒ FAIL.
5. **Anchor uniqueness** — each `prose_claim.anchor` still matches exactly once in its prose file (precondition for safe `qa-fix`).
6. **Date consistency** — the freshness signal must be tied to the actual run, not just shape-checked. `verified_at` and every evidence `fetched_at` are **timezone-aware ISO 8601 timestamps**, compared as instants (no date-only coercion — that ambiguity is what made an earlier draft both reject valid same-day runs and mask bad ones). Let `W = qa.run_window_hours` (default 48). FAIL when: any `fetched_at > verified_at` (evidence gathered after the run finalized) or `fetched_at < verified_at − W` (outside the window); `verified_at` is in the future relative to the report-run clock; or a `[Volatile - verified <Month YYYY>, …]` tag's `<Month YYYY>` ≠ the **UTC** month/year of `verified_at`. This stops a sloppy agent from stamping `[Volatile - verified June 2026, …]` onto a claim it actually checked months earlier — which, after `qa-fix`, would write a false freshness signal into canonical prose. The window is configurable in the `qa:` block; `verified_at` is the single source of truth for the tag date.
7. **Status↔tag binding** — checks 3 and 6 only constrain a tag's *shape* and *date*; this check requires the *right* tag to be *present* for the finding's status, closing the "fail the verification, then ship a null tag" hole (a `changed`/`unverifiable` finding with `proposed_tag: null` would otherwise pass and `qa-fix` would skip it, leaving canonical prose silently untagged). Per finding: a `dead` or `unverifiable` status ⇒ `proposed_tag` must be exactly `[UNVERIFIED - confirm before use]`; a `changed` or `redirected` status ⇒ `proposed_tag` must be non-null and one of the two canonical shapes (the agent chooses `[Volatile - verified <run month>]` when the claim still holds but is version/date-sensitive, or `[UNVERIFIED]` when it no longer holds — a Volatile choice is still subject to check 6); an `ok` status with `kind: volatile-tag` (a re-stamp target) ⇒ `proposed_tag` must be the canonical Volatile tag carrying the run month (a null here would make the re-stamp a silent no-op, leaving the old date); an `ok` status otherwise ⇒ `proposed_tag` may be null. FAIL on any null-where-required or status/tag mismatch, listing the finding id. This binds **source-level** findings too — a `dead` source must carry `[UNVERIFIED]` in the findings so the report can't silently drop it (qa-fix still won't auto-apply a source tag — it has no prose anchor (§5.2) — but the report lists it as a required human action, not a no-op).

Then it renders `_scratch/_qa-research-report.md`: counts by status, a per-source table (key · label · status · observed · proposed tag), the flagged-claims list with evidence, and "the single most important thing to reverify before use" — mirroring the role prompts' one-screen summary ethos.

**Exit code:** `0` when the run is well-formed *even if it found stale sources* (finding drift is success); non-zero only when the findings file is malformed/incomplete (a broken run).

### 5.2 `qa-fix` (opt-in, conservative)

- **Fails closed: runs the full `validate_run(role)` suite (§5.1, all of 0–7) against the current files first, and writes nothing if it returns any failure.** `qa-fix` is independently callable, so it cannot lean on a prior `qa-report` pass: between that run and this one, `sources.yaml`/`prose` may have changed (input-freshness, 5.1.0), or the findings may carry stale/inconsistent dates (5.1.6) or a status with no required tag (5.1.7). Anchor uniqueness (5.1.5) is only a *write-safety* guard — it proves *where* to write, not that the research result is *fresh or complete*. Without this precondition a stale `_qa-findings.yaml` whose anchor still matches once could stamp an obsolete `[Volatile - verified …]`/`[UNVERIFIED …]` into canonical prose. The shared suite closes that path.
- Applies **only prose-anchored claims** (work-list `prose_claims` with a non-null `proposed_tag`). Source-level findings are report-only action items (§3.2) — `qa-fix` ignores them.
- Behavior depends on the claim `kind`:
  - `stat` — **insert** the proposed tag immediately after the `anchor` span.
  - `volatile-tag` / `unverified-tag` — **replace** the existing tag at the `anchor` (the prep scanner captured the tag region as the anchor) with the agent's `proposed_tag`, e.g. re-stamp `[Volatile - verified March 2026, …]` → `[Volatile - verified June 2026, …]`. This is the primary `--fix` use case: re-dating still-valid volatile tags after confirmation.
- Writes tags **into `prose/*.md`** (the canonical input), never into `output/`, then runs `render <role>` so `output/` reflects the change (honors "output never lags its inputs").
- **Transactional, all-or-nothing.** A run may edit several prose files and then re-render; a failure partway (a bad insertion, a render/schema error, a disk error, a concurrent change) must not leave canonical prose mutated while `output/` is stale — that is the exact "output lags inputs" state the repo forbids. So `qa-fix`: (1) snapshots the original bytes of every prose file it will touch **and** every `output/` file render would regenerate; (2) computes all edits in memory and applies them; (3) runs `render`; (4) on **any** exception in (2)–(3), restores every snapshot (prose and output) so the tree is byte-identical to the pre-run state, then exits non-zero with the failure. A run either fully lands (prose tagged + output re-rendered) or leaves nothing changed — no manual `git` cleanup.
- Acts by **exact, unique anchor match**. A non-unique/absent anchor is **skipped and reported**, never force-placed. **Idempotent**: a `stat` already bearing the proposed tag is left alone; re-running a `volatile-tag` re-stamp to the same date is a no-op.
- **Never edits `spine/sources.yaml`** URLs/titles. A `dead`/`changed`/superseded source is a research + authoring decision (find the new URL, restate the claim); `qa-fix` leaves those for the human and the report lists them as action items.
- Two independent guards, doing different jobs: the **`validate_run` precondition** (above) proves the run is fresh/complete/consistent; **anchor uniqueness** proves each edit lands in exactly one place. `qa-fix` re-checks uniqueness immediately before each write (a claim resolved at validation time could still be edited away by a concurrent change), but uniqueness alone is never treated as sufficient.

## 6. The skill & verification prompt

`.claude/skills/research-qa/SKILL.md` orchestrates: (1) run `qa-prep <role>` (reuse an existing work-list **only if its `inputs` manifest still matches** the current files — §5.1.0 — else regenerate); (2) spawn a web-enabled Task subagent (opus) that follows `prompts/_qa/research-qa.md` with the work-list, writing `_qa-findings.yaml`; (3) run `qa-report <role>`; (4) surface the report and the `qa-fix` option. For a large work-list the skill may batch the verification into a few subagents by source `group` (each writing a findings fragment the skill concatenates); v1's single-subagent pass is sufficient for ciso's 36 sources.

`prompts/_qa/research-qa.md` is role-generic and carries: the tiered per-item verification procedure, the volatility categories, the never-fabricate prime directive, and the exact `_qa-findings.yaml` output schema (§3.2).

## 7. Files to create / change

- `tools/competency_tools/qa.py` — work-list builder (incl. the `inputs` manifest hasher); the input-freshness + date-consistency checks; work-list/findings dataclasses + loaders; report renderer; fix-writer; the default volatility patterns; the `qa_prep_version` constant.
- `tools/competency_tools/cli.py` — wire `qa-prep` / `qa-report` / `qa-fix <role>` into the flat subcommand dispatch.
- `Makefile` — `qa-prep` / `qa-report` / `qa-fix` targets.
- `prompts/_qa/research-qa.md` — the role-generic verification methodology + structured-output contract.
- `.claude/skills/research-qa/SKILL.md` — the project skill.
- `tools/tests/test_qa.py` — deterministic tests, **no live web** (the agent step is stubbed with a canned `_qa-findings.yaml` fixture).
- `tools/README.md` + `CLAUDE.md` — document the QA agent as the second QA component beside `audit` ("the two real commands" / QA section), per the staleness rule, in the same branch.

## 8. Testing

All deterministic; the live-web agent step is never exercised in tests (a canned findings fixture stands in):

- `qa-prep` **determinism** — running twice on a fixture role yields byte-identical work-lists; tier classification matches expected (a volatile source → `deep`, a plain one → `cheap`); a prose stat/tag is captured with a correct exact `anchor`; the `inputs` manifest hashes every consumed file.
- `qa-report` **input-freshness gate** — editing any input after `qa-prep` is caught: a changed `spine/sources.yaml` (incl. a **newly added source**), a changed `prose/*.md` (incl. a **newly added statistic** or a **newly added prose file**), and a `qa_prep_version` bump each ⇒ FAIL with the specific drift; an unchanged fixture passes the gate.
- `qa-report` **validation** catches each failure mode: a skipped source (incompleteness), a **duplicate** source key / prose-claim id, a fabricated key, a malformed `proposed_tag`, a **deep `ok` finding with no evidence**, any deep finding whose evidence entry is missing a `url`/`quote`/`fetched_at`, a non-`ok` deep status with no evidence, a non-unique anchor, and **date inconsistencies** computed on tz-aware timestamps (a Volatile tag's UTC month ≠ `verified_at`; a `fetched_at` strictly after `verified_at`; a `fetched_at` earlier than `verified_at − run_window_hours`; a future `verified_at`). A clean fixture whose evidence timestamps sit just before `verified_at` on the same day passes — guarding against the date-vs-timestamp coercion bug. A clean fixture run renders the report and exits `0`.
- `qa-report` **status↔tag binding** (5.1.7) — a `changed`/`unverifiable`/`dead` finding with `proposed_tag: null` ⇒ FAIL; a `dead`/`unverifiable` finding whose tag is a Volatile shape (wrong family) ⇒ FAIL; an `ok` `volatile-tag` re-stamp with a null tag ⇒ FAIL; an `ok` `stat` with a null tag passes.
- `qa-fix` **fail-closed** — given a findings file that `validate_run` rejects (stale `inputs` manifest, missing evidence, a date inconsistency, or a status/tag-binding violation), `qa-fix` writes nothing and reports the failures, *even when the target anchor still matches uniquely* (proving uniqueness is not treated as the freshness guard).
- `qa-fix` **transactional rollback** — inject a `render` failure after the prose edits are applied; assert every prose file **and** every `output/` file is byte-identical to the pre-run state (the snapshot/restore path leaves nothing half-applied) and the command exits non-zero.
- `qa-fix` **write behavior** — `stat` claim: **inserts** the tag after a unique anchor; `volatile-tag` claim: **replaces/re-stamps** the existing tag in place; **idempotent** on re-run; **skips + reports** a non-unique/absent anchor; ignores source-level findings; never writes to `output/` directly (re-render updates it); never touches `spine/sources.yaml`.

## 9. Acceptance criteria (from issue #28)

- Runs role-generically against any migrated role; given `spine/sources.yaml` + prose, emits a report with per-source live status + a flagged-claims list.
- Re-verifies the volatile categories (§4) and tags `[Volatile - verified <Month YYYY>, reverify before use]`; tags unverifiable claims `[UNVERIFIED - confirm before use]`.
- Does not fabricate confirmations; surfaces honest gaps.
- **Proven end-to-end against `ciso`** (it carries live-regulation citations — PCI DSS effective dates, NIST/ISO versions). Commit the deterministic `_qa-worklist.yaml`; commit the proving-run `_qa-research-report.md` as a clearly-dated snapshot evidence artifact (`_scratch/` is tracked). Later runs overwrite findings/report.
- Documented in `tools/README.md` + `CLAUDE.md` as the second QA component alongside `audit`.

## 10. Out of scope (named, deferred)

- **Adversarial / multi-agent QA** (brief §E line 90 / ultracode): single verification agent for v1; the work-list is chunkable so a future version can fan out per source-group, but no adversarial cross-checking now.
- **Auto-fixing dead/superseded sources** (URL/title edits): always human (§5.2).
- **Wiring into `validate`/`audit` or CI:** stays standalone — web + non-deterministic + slow.
- **caio authoring:** this issue builds and *proves* the QA agent on ciso; native caio consumes it later (stays with #9).
