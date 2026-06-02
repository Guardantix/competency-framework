# competency_tools

Config-driven render/audit for the competency frameworks. Run-config lives in each
`<role>-framework/role.yaml`; the spine lives in `<role>-framework/spine/*.yaml`; canonical
prose in `<role>-framework/prose/*.md`; rendered board docs in `<role>-framework/output/`.

- `python3 -m competency_tools.cli render <role>` — spine + prose -> the three output parts, and (from the same spine + `role.yaml` `contract_views` chrome) regenerates the `_shared/*.md` contract views so they cannot drift from the YAML.
- `python3 -m competency_tools.cli prompt <role>` — assemble `prompts/<role>-framework.md` from `prompts/_engine/core.md` (shared methodology) + `prompts/_deltas/<role>.md` (role seeds) + `role.yaml` run-config.
- `python3 -m competency_tools.cli audit <role>` — integrity audit (dashes, DORA, KPI/competency IDs, citations, CAP containment in `output/` and `_shared/*.md`).
- `python3 -m competency_tools.cli validate <role>` — spine loads + counts.
- `make render ROLE=cio` / `make prompt ROLE=cio` / `make audit ROLE=cio` / `make check ROLE=cio`.
- `python3 -m competency_tools.cli qa-prep <role>` — build the deterministic live-verification work-list (`<role>-framework/_scratch/_qa-worklist.yaml`) from `spine/sources.yaml` + `prose/*.md`. `--scope tiered|all|volatile|sources` (default `tiered`).
- `python3 -m competency_tools.cli qa-report <role>` — validate the agent's `_qa-findings.yaml` (input-freshness, completeness, evidence, dates, status↔tag, `claim_class`) and render `_qa-research-report.md`. The second QA component beside `audit` — **live/semantic**, not static. Run the `/research-qa` skill to drive prep → web verification → report. Each prose `stat`/`claim` finding carries a `claim_class`: `external` (default — a web-verifiable benchmark) or `internal` (a non-web framework value — a target, worked-example result, or illustrative figure; issue #32). An `internal` finding must be `status: ok` + `proposed_tag: null` + no evidence, so `qa-fix` never tags a canonical internal value.
- `python3 -m competency_tools.cli qa-fix <role>` — opt-in, fail-closed, transactional: apply proposed `[Volatile]`/`[UNVERIFIED]` tags into `prose/*.md` and re-render.
- `make qa-prep ROLE=ciso` / `make qa-report ROLE=ciso` / `make qa-fix ROLE=ciso`.

## Prompt engine (Plan 1c)

A role research prompt = `core + delta`, assembled by the CLI:

- `prompts/_engine/core.md` — role-agnostic methodology (orchestration pipeline, integrity
  rules, dispatch preamble, the 14-section OUTPUT SPEC frame) with `{{cfg.*}}` (from `role.yaml`)
  and `{{delta.*}}` (from the role delta) placeholders.
- `prompts/_engine/templates/` — spine/contract authoring templates + the sub-agent dispatch skeleton.
- `prompts/_deltas/<role>.md` — role seeds in `<!-- BLOCK: name -->...<!-- END -->` spans
  (persona, competency candidates, regulatory landscape, benchmark sources, role integrity rules).
- The assembler fails loudly on any unresolved placeholder. The engine proof is structural
  (the assembled prompt is equivalent in intent to the prior monolithic prompt), not a byte oracle.

## Capability layer (Plan 1b)

- `python3 -m competency_tools.cli capabilities validate [cio] [--promote]` — status-aware capability
  validation. Provisional (default): enforces Tier A (A1–A9) and lists the deferred Tier-B invariants.
  `--promote`: also enforces Tier B (B1–B4, incl. no unverified anchor) for `provisional -> stable`.
  Reads only committed artifacts; no SFIA license needed.
- `python3 -m competency_tools.cli capabilities build-anchors` — regenerate `anchors-onet.yaml` from the
  pinned public-domain O*NET export under `capabilities/_sources/` (deterministic; A8 checks it).
- `python3 -m competency_tools.cli capabilities verify-anchors` — LICENSE-GATED, run locally only.
  Checks the library's SFIA codes + the attestation against the licensed SFIA export in
  `capabilities/_sfia-licensed/` (gitignored). Use `--refresh` to rewrite the attestation. Never in CI.
- `make capabilities ROLE=cio`.

## Per-role configuration (role.yaml)

- `references`: `{ grouped: bool, entry_template: "<str.format template>", section_heading: "<str>", group_heading: "<str, takes {name}>", group_heading_blanks: <int>, entry_id_regex: "<§14 entry-id regex>" }`. Absent = the default numbered, grouped cio format (`## Section 14. References`, `### {name}` group labels, one blank line after each group heading). Inline citations are always `[n]`; `sid` remains a per-source field for decoupled numbering (e.g. coo's source at list position 30 carries `sid: 53`, so both the inline token and the §14 bold-label entry emit `53`); `marker` remains a per-source field for §14 entry labels (cto's `[P]`/`[S]`). `entry_template` fields available: `{n}` (positional §14 list numeral), `{sid}` (the source's explicit citation id — `Source.sid` when set, decoupled from list position; defaults to `{n}`), `{marker}` (the source's per-entry label such as cto's `[P]`/`[S]`; `Source.marker`, default empty so roles that omit it stay byte-identical), `{title}`, `{publisher}`, `{url}`, `{date}` — a field name not in that set raises `KeyError` at render (caught by the byte-oracle). `group_heading_blanks` (default `1`) is the blank lines after each group heading before its entries; set `0` where entries butt directly against the heading (coo). `entry_id_regex` (default `^(\d+)\.\s`) tells `audit` which id each §14 entry *defines*; the dangling + range checks compare inline citations against that captured set, and the range upper bound is `max` of it (so sparse ids are allowed). Override it when the citation id is NOT the leading list ordinal (e.g. a non-numbered list or a bold-label `**{sid}.**` template whose id is not the leading numeral).
- `term_rules`: list of `{ label, banned: "<regex>", allow_when: ["<allowed form>", ...] }` — a banned bare term not in an allowed disambiguated form fails `audit`. NOTE: `banned` is a RAW REGEX. Anchor word-boundary-sensitive terms or they over-match: cpo's "PM" rule must be `banned: "\\bPM\\b"`, not `"PM"` (which would match inside `PMM`, `CPM`). A bare match is excused only when its span is *contained within* an `allow_when` occurrence (not a fixed proximity window) — exact for any prefix length, so a long form like `Operational Excellence (OpEx)` works without false-passing a genuinely bare term nearby.
- `archetypes`: `{ view: separate | embedded }` (omit for roles without archetypes). The roster lives in `spine/archetypes.yaml`; render emits `_shared/archetypes.md` (separate) or folds the roster into the competencies view (embedded).
- `parts[].piece_blanks` / `parts[].post_banner_blanks`: per-part section spacing, defaulting to cio (`2` blank lines between rendered pieces; `1` after the part banner). Set `piece_blanks: 1` for oracles that separate sections with a single blank (cto), and `post_banner_blanks: 2` where the banner is followed by two blank lines (coo). Defaults keep every existing role byte-identical.
- `crosswalks`: Section 4 chrome (absent = cio defaults, so a new role sets nothing). Knobs: `section_heading` (`## Section 4. Crosswalk Tables`), `table_heading_prefix` (`###`), `competency_header` (`Competency`), `tag_header` (`Tag`), `competency_cell` (`{id} {name}` — the rendered first-column label, the name looked up from `spine/competencies.yaml`; `{id}` for a bare-id role like ciso), `confidence_display` (a FULL `{High, Medium, Low}` map; default abbreviates `Medium`→`Med` — the merge is shallow, so a partial override silently drops the omitted keys to their raw enum string), and `separator_style` (`compact` = `|---|` per column, default; `padded` = each column's dash run is the header cell's inner width `len(header)+2`, reproducing cpo/ciso's hand-formatted legacy separators). Section 4 renders from `spine/crosswalks.yaml` via the `§4:crosswalks` part token; a role whose §4 was inline prose splits §1-3 into its own prose piece and sets `piece_blanks: 1` on that part. Spine fields: cell `tag` (a literal author-written Provenance/Tag string that overrides the generated `[Public-documented]`/`[Inferred]` builder — `validate` checks it still contains its `basis` label), `source_key`/`basis_note` (fold a single source ref / rationale into the *generated* tag), per-table `note_header` (the Note-column header, default `Note`; coo uses `Alignment note` / `How it re-weights`), `full_coverage` (default `true`; `false` lets one table map a subset — cpo Table C — so `validate` skips the all-competencies check but still flags duplicates), and `postamble` (chrome between the table and its load-bearing line). The block and these fields are a bounded legacy-override bridge frozen by the five committed outputs; new roles inherit the cio shape.

`audit` counts a §7 metric as "defined" when its `M-NN` appears bolded (`**M-NN`, cio), as a leading registry-table cell (`| M-NN |`, cto), or as a heading (`#### M-NN`, coo) — all three §7 conventions are accepted. `capabilities validate <role>` works for any role whose `spine/competencies.yaml` carries authored `maps_to` (cio, plus each role as it migrates), reading competencies from the spine rather than the rendered `_shared` view; a role with no migrated spine is refused (exit 2).

`validate <role>` also enforces the canonical-input citation gate: every inline citation in `prose/*.md` must be a `sources.yaml` key — no positional `[S-NN]`/`[S#]`/`[n]` token survives (and render's `apply_citations` raises on one too).
