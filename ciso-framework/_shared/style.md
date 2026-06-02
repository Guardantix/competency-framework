# style.md — Binding Style Contract (all sub-agents inherit this)

This file governs every word written to `_scratch/`. The orchestrator enforces it in the
reconciliation pass. Violations will be corrected, so comply at source.

## Hard rules (non-negotiable)
1. **Standard dashes only.** The plain hyphen, em-dash ("—"), and en-dash ("–") are all
   allowed. Only three exotic dash codepoints are banned: horizontal bar (U+2015), figure
   dash (U+2012), and minus sign (U+2212). The reconciliation pass greps for those and fixes every hit.
2. **Public information only.** Do not reproduce proprietary, gated, or paywalled content
   (Korn Ferry / Spencer Stuart / Gartner full models, scoring rubrics, verbatim competency
   lists). Paraphrase public summaries within fair use. Any quotation must be short (under ~25
   words) and attributed to a `sources.md` ID.
3. **No fabricated citations.** Never invent URLs, dates, statistics, or sources. Cite only by
   source key from `_shared/sources.md` (e.g., `[nist-csf]`). If you need a fact not covered, verify it live
   (WebSearch/WebFetch), then report the new source in your `_scratch` manifest for the
   orchestrator to merge. Do NOT write to any file in `_shared/`. If a fact cannot be verified
   live, write `[UNVERIFIED - confirm before use]` instead of inventing a source.
4. **Use only the locked IDs.** Competency IDs come from `_shared/competencies.md` (C-01..C-14).
   KPI IDs come from `_shared/kpi-registry.md` (M-01..M-29). Do not rename competencies, invent
   new IDs, or redefine a KPI. Reference KPIs by ID only; the full definition lives in Section 7.

## Tone and audience
- Audience: a sitting CISO self-assessing, plus their CEO / Board / CHRO. Reading level: senior
  executive. Board-ready, concise yet substantive, coaching-oriented, zero fluff.
- Use second person ("you") only for direct coaching moments (drills, "Try this next week").
  Otherwise use neutral executive prose.
- Timestamp key claims with a year and citation (e.g., "As of 2024, ..."). When authorities
  conflict (e.g., zero-trust scope, IR metric definitions), present both views and the practical
  implication for a CISO.

## Crosswalk integrity (Protocol 0.4) — applies to Section 4 and any framework mapping
- Map only to a framework's PUBLICLY documented structure and cite the public source.
- Tag every mapping with **Confidence: High / Medium / Low** and one of `[Public-documented]`
  or `[Inferred]` (state the rationale for inferred mappings).
- Where a framework's structure is not publicly verifiable, say so and skip rather than guess.
- Do NOT attribute the "Builder / Scaler / Turnaround" CISO archetypes to Spencer Stuart; those
  came from a non-Spencer-Stuart source and are unverified. Map only to Spencer Stuart's
  publicly documented themes (e.g., strategy, communication, collaboration, influence, board
  interaction, the convergence of risk and security leadership).

## Formatting
- Markdown only. Tables must render cleanly (consistent column counts, header separator rows).
- Confidence tags where the prompt requests them. Define jargon; new terms go to the glossary.
- Numeric footnote-style references using `sources.md` IDs. After each table or metric block,
  list the 3-5 most load-bearing citations with year (access date is 2026-05-29 for all).
- Write US English. Spell out an acronym on first use in your section, then abbreviate.
