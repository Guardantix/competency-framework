# Spine + contract authoring templates

How to author the structured spine a role renders from. The authoritative schema is
the design spec (`docs/superpowers/specs/2026-05-30-data-model-and-prompt-engine-design.md`
§3) and the capability-layer spec (§4/§5); this is the working skeleton. Validate with
`competency validate <role>` and `competency capabilities validate <role>`.

## `<role>-framework/role.yaml` (run-config + view chrome)

```yaml
id: <role>
title: The World-Class <ROLE> Competency Framework
version: v1.0
date: <YYYY-MM-DD>
citation_style: numeric            # render [n]
anchor: sfia-9                     # capability anchor; o*net fallback recorded per capability
kpi_range: { prefix: M, first: 1, last: <N> }    # contiguous M-01..M-NN
competency_range: { prefix: C, first: 1, last: <K> }
source_count: <S>                  # exact Section 14 entry count (audited)
forbidden_dashes: ["―", "‒", "−"]   # exotic codepoints only; em-dash and en-dash are allowed
dora_rule: true|false             # enforce DORA disambiguation
parts:                            # the three rendered board files + their prose slices
  - { file: <...>-part1-...md, banner_id: part1, prose: [...], normalize: [...] }
  - ...
banners: { part1: |- ..., part2: ..., part3: ... }   # verbatim part banners
contract_views:                   # non-spine chrome for the rendered _shared/*.md views
  competencies: { preamble: |- ..., orchestration: |- ... }
  kpi_registry: { preamble: |- ..., notes: |- ... }
  sources:      { preamble: |- ..., notes: |- ... }
```

## `spine/competencies.yaml`

```yaml
domains:    [ { id: A, name: ..., blurb: ... }, ... ]
competencies:
  - id: C-01
    name: ...
    domain: A
    definition: ...                  # terse; feeds the _shared view + capability extraction
    primary_kpi_refs: [M-01, ...]    # 3-5 ids, resolve to kpi-registry
    weighting: "..."                 # quote any value containing a leading '#'
    provenance: "Absorbs candidate #1."   # QUOTE: a bare '#' is a YAML comment
    maps_to: [CAP-...]               # binary capability tags; never rendered into output/ or _shared
```

## `spine/kpi-registry.yaml`

```yaml
dora_note: "M-15..M-18 are DORA (DevOps, Four Keys)."
metrics:
  - { id: M-01, name: ..., definition: ..., unit: "%", lead_lag: Lagging, primary_competency: C-02 }
worked_example_suggestions: [M-16, M-01, ...]
```

## `spine/sources.yaml` (the load-bearing citation contract)

Stable non-positional `key` is canonical; group order is preserved so render numbers
keys -> `[1]..[S]` and builds Section 14 from the same data.

```yaml
access_date: <YYYY-MM-DD>
intro: ...                          # the Section 14 lead paragraph
groups:
  - name: <group name>
    sources:
      - { key: itil-4, title: ITIL 4, publisher: ..., url: ..., ref_note: ..., confidence: High }
```

## `spine/crosswalks.yaml` (Section 4, rendered)

Section 4 is rendered from this file via the `§4:crosswalks` part token (sibling to
`§14:generated`), not from a prose slice. Structured cells carry the mapping; the
intro / integrity-protocol / closing / per-table preamble + load-bearing blocks are
author-voice chrome held next to the rows. Competency NAMES are not stored here —
render looks them up from `competencies.yaml`, so a row cannot drift from the spine.
Citation keys map to numbers at render time (like prose). `basis: none` is the honest
"no public basis" cell (Crosswalk Integrity Protocol); render emits its target,
confidence, and tag as the `no public basis` / `n/a` trio. `Medium` renders as `Med`.

```yaml
intro: |
  <Section 4 lead paragraph>
integrity_protocol: |
  <the gated-family protocol paragraph>
closing: |
  <the "how to read these crosswalks" paragraph>
tables:
  - id: korn-ferry
    title: "Table A: Competency to ..."     # rendered as "### {title}"
    target_header: Korn Ferry factor (public) # the second column header
    note_column: true                         # false for the open-standards table (no Note column)
    preamble: |
      <author paragraph; may cite [source-key]>
    load_bearing: |
      *Load-bearing citations:* [source-key] <publisher, year, access date>; ...
    cells:
      - { competency: C-01, target: "...", note: "...", confidence: High|Medium|Low,
          basis: public-documented|inferred, source_key: <key, optional>, basis_note: "<tag tail>" }
      - { competency: C-05, note: "<why it is a gap>", basis: none }   # "no public basis"
```

Tag rendering: `none` -> `no public basis`; `public-documented` -> `[Public-documented]`
(+ ` [source_key]` if set); `inferred` -> `[Inferred] {basis_note}`. Validate with
`competency validate <role>` (cells resolve to competencies, mapped cells carry
confidence + basis, source_keys/inline citations resolve, each table covers all
competencies once); the empty `output/` diff after `render` is the hard oracle.

## Prose (`prose/*.md`)

Manifest-free, citation-keyed (`[itil-4]`, mapped to numbers at render time), free
narrative. One file per `parts[].prose` id. No `=== MANIFEST ===` tail.
