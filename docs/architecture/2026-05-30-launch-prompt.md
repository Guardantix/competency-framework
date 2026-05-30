# Launch prompt — data model & prompt engine re-architecture

> Copy everything in the fenced block below into a fresh Claude Code session in this repo.
> It is self-contained and points at the committed decisions brief.

```text
We are re-architecting this repo (an Obsidian vault that produces board-ready executive
competency frameworks). The big architectural forks are already decided. Your job is to do
the detailed design and build it, starting with a proof-slice.

FIRST, read these in full before doing anything else:
1. docs/architecture/2026-05-30-data-model-and-prompt-engine-brief.md  — the approved
   requirements + decisions brief. This is your source of truth. Honor its locked decisions
   (section A), its goal-driven requirements (B), and its tensions (H). Do NOT relitigate the
   decided forks (canonical form = hybrid spine + prose; competency model = lightweight
   versioned capability layer; stable non-positional IDs canonical; proof-slice before fan-out).
2. CLAUDE.md  — the repo's integrity rules, the contract-first/parallel-fan-out pipeline, and
   the "staleness is the branch's job" rule. These remain binding.

Then run a SPEC-DRIVEN flow: brainstorming -> writing-plans -> executing-plans. Because the
brief already pre-answers the major forks, move quickly to a plan. Use the brainstorming
phase ONLY to resolve the decisions the brief explicitly defers (its section G):
  - exact schema (fields, file layout) and SQLite vs flat YAML/JSON for the spine;
  - where the private personal layer lives (same repo gitignored / separate private repo /
    out-of-repo) — design must not assume co-location;
  - the capability-extraction validation bar (the brief proposes a starting bar in H);
  - how much per-role prose freedom the schema preserves;
  - the render toolchain.
Ask me about those; don't ask me to re-decide what section A already locked.

PHASE 1 — design + proof-slice (this is the load-bearing, human-checkpointed work):
  - Design the structured spine schema and the lightweight capability layer (extraction is
    bottom-up: cluster the ~70 existing role competencies into ~30–60 capabilities, validated
    top-down against an external anchor such as SFIA or O*NET; respect the validation bar in H).
  - Build the prompt engine: a shared methodology core + schema/contract templates + sub-agent
    dispatch templates + a per-role delta, so a role prompt becomes `core + delta`.
  - Build one top-level tools/ package: a single config-driven assemble + audit (reads a
    per-role config: KPI range, source count, citation style, section map) replacing the six
    hardcoded/absent copies. Add ruff + a pre-commit hook and a small CLI/Makefile.
  - Build the render pipeline (data + prose -> the three board-ready parts).
  - Migrate the cio role end-to-end into the new shape and render it.
  - MECHANICAL ORACLE (must pass before Phase 2): the rendered cio output diff-matches the
    existing committed cio output modulo declared normalizations (citation-style unification,
    heading normalization), AND the re-pointed cio audit scripts pass against the rendered
    result. Show me the diff and the audit result. STOP and checkpoint with me here.

PHASE 2 — fan-out (only after the oracle passes and I approve):
  - Migrate cto, cpo, ciso, coo into the schema; author caio natively in the new system to
    prove the generation path (not just migration).
  - Use plain parallel subagents (subagent-per-role). An ultracode workflow is optional — only
    if you want parallel migration plus independent adversarial QA and the role count grows.
  - Stand up the role authoring/QA pipeline described in the brief (section E): tailored prompt
    = core + new role-delta, run manually by me, outputs QA'd by independent agents (config-
    driven integrity audit + a follow-up-research agent that re-verifies sources/regs/benchmarks
    live and flags [UNVERIFIED]).

Constraints:
  - Integrity rules in CLAUDE.md / _shared/style.md are non-negotiable (never fabricate a
    citation; cite only from sources; locked IDs; DORA disambiguation; crosswalk confidence tags).
  - No Claude attribution in any git artifact.
  - Work on a branch; keep documentation (CLAUDE.md, orchestrator notes, run summaries, shared
    contracts) non-stale within the same branch, per the repo rule.
  - Keep the capability layer LIGHTWEIGHT (binary maps_to now; weights deferred). Don't let
    extraction drift into a full weighted ontology.

Start by reading the two files above, then confirm your understanding and your Phase-1 plan
before building.
```
