---
name: research-qa
description: Live follow-up-research QA for a competency role framework. Re-verifies sources/regulations/benchmarks on the web and flags drift [Volatile]/unverifiable [UNVERIFIED]. Use when asked to QA, re-verify, or freshness-check a role's external claims (e.g. "research-QA ciso").
---

# research-qa <role>

Standalone, web-enabled QA pass over a role framework's external claims. Complements the
static `competency audit`. Human-in-the-loop: it proposes tags; it does not silently
mutate the framework.

## Steps

1. **Prep (deterministic).** From `tools/`, run:
   `python3 -m competency_tools.cli qa-prep <role>`
   This writes `<role>-framework/_scratch/_qa-worklist.yaml`. (Reuse an existing
   work-list only if it is still fresh — `qa-report` will fail loudly if inputs changed
   since prep, so when in doubt re-run prep.)

2. **Verify (web).** Dispatch ONE web-enabled subagent (Task tool, general-purpose,
   opus) with the contents of `prompts/_qa/research-qa.md` plus the path to the
   work-list. It must WebFetch/WebSearch each item per its tier and write
   `<role>-framework/_scratch/_qa-findings.yaml` exactly per that prompt's schema.
   For a large work-list you may split into a few subagents by source `group`, each
   writing a fragment, then concatenate the `sources:`/`prose_claims:` lists into one
   findings file. Never fabricate a confirmation.

3. **Report (deterministic).** From `tools/`, run:
   `python3 -m competency_tools.cli qa-report <role>`
   This runs the full validation suite (input-freshness, completeness/exactly-once,
   evidence incl. deep `ok`, anchor uniqueness, date-consistency, status↔tag binding)
   and writes `<role>-framework/_scratch/_qa-research-report.md`. If it FAILS, fix the
   findings file (or re-prep) and re-run — do not hand-edit the report.

4. **Offer to apply.** Show the report's flagged claims. Offer the optional, opt-in
   writer: `python3 -m competency_tools.cli qa-fix <role>`. It is fail-closed (re-runs
   the full suite first) and transactional (prose, output, and the rendered `_shared/*.md`
   views are restored on any failure).
   It applies proposed tags only to prose-anchored claims; dead/changed sources remain
   human action items.

## Notes

- Never edit `output/` directly; `qa-fix` writes prose and re-renders.
- An honest "could not verify" (`[UNVERIFIED]`) is the rewarded outcome, not a failure.
