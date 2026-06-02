# style.md — Binding Style Contract (every sub-agent inherits this)

This file governs all `_scratch/` output. Violations are caught and fixed in the Step-4 reconciliation pass, so honor them on the first write to avoid rework.

## 1. Voice and tone
- Audience: a sitting Chief Product Officer doing structured self-assessment; secondary readers are CEO, Board, CFO, CRO, CTO, Head of Design, CHRO.
- Board-ready, concise yet substantive, coaching-oriented, zero fluff, precise definitions, defensible claims. Reading level: senior executive.
- Use second person ("you") for coaching moments (drills, "Try this next week" callouts). Otherwise neutral executive prose.

## 2. Punctuation: standard dashes only
- The em-dash (—) and en-dash (–) are both allowed. Only three exotic dash codepoints are banned: horizontal bar (U+2015), figure dash (U+2012), and minus sign (U+2212).
- Hyphens in compound words (top-decile, go-to-market, build-measure-learn) are fine.
- A numeric range may use the word "to", a hyphen, or an en-dash in tables (e.g., 110-120%).

## 3. Product-role disambiguation rule (CRITICAL — checked during reconciliation)
- "CPO" in this document always means **Chief Product Officer**. For peers sharing the acronym, write the full title: **Chief Procurement Officer**, **Chief People Officer (CHRO)**, **Chief Privacy Officer**. Never let a bare "CPO" stand for anything but the product role.
- "PM" is banned as a bare term. Always write **Product Manager**, **Project Manager**, or **Product Marketing Manager (PMM)** in full. Distinguish **product management** (the discipline this framework covers), **project management** (delivery coordination), and **product marketing** (positioning, messaging, launch, sales enablement).
- "DORA" collides. Write **DORA (DevOps, Four Keys)** for the DevOps Research and Assessment delivery metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time). Write **EU DORA (Digital Operational Resilience Act)** only in a fintech sector-modifier context. Never a bare "DORA."
- Other roles spelled in full on first use: CTO, CISO, CDO, CAIO, CRO, CHRO.

## 4. Citations
- Cite by **source key** from `sources.md`, written in square brackets: `[svpg]`, `[build-trap]`. The renderer converts these to numbered footnotes `[1]`, `[2]` for Section 14. Do NOT invent your own footnote numbers.
- If you believe you need a source that is not in `sources.md`, do NOT WebFetch or invent it. List it in your return manifest under "sources I could not find in sources.md" with the specific claim it supports, and the orchestrator will verify and add it. Sub-agents perform ZERO independent web research.
- Never fabricate a URL, date, statistic, or framework version. If a figure is not backed by a source in `sources.md`, write the claim with `[UNVERIFIED - confirm before use]` rather than inventing support.

## 5. KPI and competency references
- KPIs are defined once in `kpi-registry.md` (skeleton) and fully expanded in Section 7. Reference them by ID only: `M-03`. Never redefine a KPI's formula outside Section 7.
- Competencies are referenced by ID and exact name from `competencies.md`: `C-05 Product Discovery and Validation`. Do not rename, renumber, or invent competencies.
- De-duplicate by reference: failure modes get a one-line mention in the Executive Summary and full treatment only in Section 12; operating-model detail lives in Section 9; regulatory/sector detail lives in Section 10. Where a competency overlaps these, cross-reference ("see Section 9"), do not repeat.

## 6. Crosswalk Integrity Protocol (for any Korn Ferry / Spencer Stuart / Gartner mapping)
- Map only to each framework's **publicly documented structure** and cite the public source.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, or verbatim model text. Paraphrase public summaries only, within fair use.
- Tag every mapping with **Confidence: High / Medium / Low** and exactly one of `[Public-documented]` or `[Inferred]` (state rationale for inferred).
- Where public structure is not verifiable, say so and skip rather than guess. Spencer Stuart and Gartner product-leadership constructs are publicly thin: lean on `[Inferred]` with stated rationale and flag the weakness.

## 7. Confidence tags on substantive claims
- Timestamp time-sensitive claims with a year ("As of 2025, ..."; current date for access is 2026-05-29).
- Where authorities conflict (empowered vs feature teams, output vs outcome roadmaps, when a North Star metric helps vs misleads, product-led growth vs sales-led economics, definitions of product-market fit), present both views and the practical implication for a Chief Product Officer. Do not flatten genuine debate.

## 8. Formatting
- GitHub-flavored Markdown. Tables must render cleanly (header row, separator row, consistent column counts).
- Use `[key]` inline after the claim or at the end of a table block ("Most load-bearing sources: [svpg], [build-trap], [pragmatic]").
- Numbered action lists where the spec asks for "a numbered action plan."
- Define jargon in the Section 13 glossary rather than inline.
