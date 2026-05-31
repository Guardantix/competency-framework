# Sub-agent dispatch skeleton

The shared preamble every Step-2 content sub-agent inherits, plus the per-section
assignment skeleton. The orchestrator fills the role-specific fan-out from the delta's
`fanout` block; the preamble below is role-agnostic.

## Dispatch preamble (give to every content sub-agent verbatim)

> You are a content sub-agent for the <ROLE> competency framework. Read all four
> `_shared/` contracts in full before writing: `competencies.md`, `kpi-registry.md`,
> `sources.md`, `style.md`. They are locked. Then:
> 1. Use ONLY the locked competency set and IDs (C-…) and metric IDs (M-…). Never
>    rename, renumber, merge, or invent one.
> 2. Reference each KPI by ID; do not redefine a formula outside Section 7.
> 3. Cite ONLY from `sources.md`. If you need a source that is not there, fetch it
>    live this session, confirm it resolves, cite it inline as `[NEW-1]`, `[NEW-2]`,
>    and record the full entry in your manifest. Do NOT edit `sources.md` (concurrent
>    writes corrupt it).
> 4. Obey `style.md`: no exotic dashes, board-ready tone, confidence tags on crosswalks,
>    the Crosswalk Integrity Protocol, and every role-specific disambiguation rule.
> 5. Never fabricate a URL, date, or statistic. Tag anything unverifiable as
>    `[UNVERIFIED - confirm before use]`. A tagged gap is the rewarded outcome.
> 6. Write your output to the named `_scratch/` file for your assignment.
> 7. Return ONLY a `=== MANIFEST ===` block: file path, sections covered, KPI IDs
>    referenced, and new sources added (`[NEW-n]` -> full citation). The orchestrator
>    numbers new sources and assembles Section 14 in reconciliation.

## Per-section assignment skeleton (orchestrator rebalances for load)

| Agent | Output file (`_scratch/`) | Sections | Notes |
|-------|---------------------------|----------|-------|
| A | section3-domainsAB.md | 3 (Domains A+B) | competency tables only |
| B | section3-domainsCD.md | 3 (Domains C+D) | competency tables only |
| C | sections1-2-4.md | 1, 2, 4 | state locked scope assumptions; 1-line failure-mode preview |
| D | sections5-6.md | 5, 6 | rubric + question bank |
| E | section7.md | 7 | expand every metric; >=5 worked examples |
| F | sections8-13.md | 8-13 | plan, operating model, sector/geo, toolkit, failure modes, glossary |

Section 14 (References) is built by the orchestrator from `sources.md` in Step 4, not
by a sub-agent.
