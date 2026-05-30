# Launch prompt — Plan 1b: capability layer

> Copy everything in the fenced block below into a fresh Claude Code session in this repo.
> It is self-contained and points at the committed design spec (§3.6, §3.8), GitHub issue #5,
> and the Plan 1a implementation plan. It assumes Plan 1a's spine + `tools/` exist (branch on
> top of them: off `main` if PR #4 is merged, else off `arch/data-model-and-prompt-engine-build`).

```text
We are continuing the data-model & prompt-engine re-architecture of this repo (an Obsidian
vault that produces board-ready executive competency frameworks). Phase 1a is DONE and in
PR #4: the cio framework is migrated to a config-driven YAML spine + render pipeline
(tools/competency_tools) with a passing mechanical oracle. You are now building
**Plan 1b: the capability layer.**

FIRST, read these in full before doing anything else:
1. docs/superpowers/specs/2026-05-30-data-model-and-prompt-engine-design.md — the approved
   design. The capability layer is specified in §3.6 (schema) and §3.8 (the two-tier
   validation contract); the locked decisions are in §1 and the tensions in §H. Honor them.
2. GitHub issue #5 (`gh issue view 5`) — the Plan 1b scope + acceptance criteria. (It blocks #9.)
3. docs/superpowers/plans/2026-05-30-phase1a-tools-spine-render-oracle.md — so you match the
   existing tools/competency_tools package shape, the cio spine layout, and the test/commit
   conventions. Tooling: run the package via `python3 -m competency_tools.cli` from tools/;
   the active python3 (3.14 devenv) already has pytest, ruff, and PyYAML.
4. CLAUDE.md — integrity rules, the contract-first pipeline, and "staleness is the branch's job."

LOCKED for 1b (do NOT relitigate):
- Lightweight, versioned capability layer: ~30–60 role-agnostic capabilities; each role
  competency tags capabilities via BINARY maps_to (weights deferred to v2).
- Anchor = SFIA 9 primary; O*NET only for non-IT/operations capabilities (COO) SFIA covers poorly.
- Section-H bar via the TWO-TIER contract (§3.8): Tier A (provable now from clustering
  provenance — each capability seeded_by ≥2 roles, ~30–60 total, anchored, no 1:1 rename,
  cio maps to ≥5) is enforced this plan; Tier B (per-role authored-maps_to counts + the
  provisional→stable promotion) is gated to Phase 2 / issue #9.
- CAP-* IDs are immutable from creation (append-only). A rejected/split/merged capability is
  SUPERSEDED (state: superseded + superseded_by) with an entry in the append-only `migrations`
  log — never renumbered. Library ships status: provisional. The personal layer is NOT built
  here and must bind only to a stable library.

Then run a SPEC-DRIVEN flow: brainstorming → writing-plans → executing-plans (subagent-driven).
The design is largely pre-decided, so move quickly to a plan. Use brainstorming ONLY for the
genuinely-open 1b decisions:
  - the clustering methodology (how to derive ~30–60 capabilities from the ~70 competencies,
    and how rigorously to validate top-down against SFIA 9);
  - SFIA anchoring depth (one vs. several SFIA skills per capability; how to handle
    leadership/ops capabilities SFIA covers poorly — O*NET fallback vs. an explicit
    "no clean anchor" tag);
  - how to read the FIVE non-cio roles' competency lists for clustering — they live in
    <role>-framework/_shared/competencies.md with heterogeneous formats (cto has separate
    archetypes; coo embeds them) — WITHOUT migrating those roles into spine form (Phase 2, #9);
  - operationalizing the "no 1:1 rename" rule.
Ask me about those; don't ask me to re-decide what §1/§3.8/§H already locked.

SCOPE (this plan):
  - Cluster all six roles' competencies (cio from cio-framework/spine/competencies.yaml; the
    other five from <role>-framework/_shared/competencies.md) into
    capabilities/capability-library.yaml per the §3.6 schema (status: provisional; each
    capability = id/state/name/definition/anchor/seeded_by).
  - Author cio's competency maps_to in cio-framework/spine/competencies.yaml (binary; cio maps
    to ≥5; every target an active CAP-*).
  - Extend tools/competency_tools with a capability model + a status-aware `capabilities
    validate` command (Tier A enforced; Tier B listed as deferred, never silently passed), and
    wire it into the CLI/Makefile.
  - Do NOT migrate cto/cpo/ciso/coo into spine form, do NOT author their maps_to, do NOT build
    the personal layer (all Phase 2 / later).

INTEGRITY (non-negotiable, per CLAUDE.md / _shared/style.md):
  - NEVER invent a SFIA skill code or O*NET element. Verify each anchor live against SFIA 9
    (sfia-online.org) or O*NET; if you cannot verify, tag the anchor [UNVERIFIED - confirm
    before use] rather than fabricating. A tagged gap is the rewarded outcome.
  - Locked identifiers (C-, M-, CAP-, source keys) are never renamed/renumbered.
  - No Claude attribution in any git artifact.
  - Work on a branch (off main if PR #4 is merged, else off arch/data-model-and-prompt-engine-build).
    Keep documentation non-stale in the same branch (CLAUDE.md, the role's _scratch notes,
    output/_RUN-SUMMARY.md, and the spec if you refine §3.x).

GATE (must hold before you call 1b done; STOP and checkpoint with me):
  - capability-library.yaml: ~30–60 capabilities, status: provisional, every capability
    seeded_by ≥2 roles, every capability anchored (or explicitly [UNVERIFIED]), no 1:1 rename.
  - cio maps_to authored (≥5), every target resolves to an active CAP-*.
  - `capabilities validate cio` passes Tier A AND explicitly lists the deferred Tier-B
    invariants (neither blocks forever nor silently accepts).
  - No regression: the cio render oracle still byte-matches committed output, `audit cio` still
    PASS (incl. CAP-* containment — no CAP-* in board docs), full test suite + ruff still green.

Start by reading the files above, then confirm your understanding and your Plan-1b approach
before building.
```
