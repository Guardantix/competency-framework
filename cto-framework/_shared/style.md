# style.md — Binding Constraints (LOCKED CONTRACT)

All sub-agents inherit these rules. Reconciliation enforces them. Do not deviate.

## 1. Calibration (state once in Exec Summary; carry through Sections 3, 5, 6, 8)
This report is calibrated to a **blended A-01 / A-02 / A-03 CTO** (Product/Engineering + Visionary/Strategy + Infrastructure/Operations). A-04 (R&D/Deep-Tech) is covered as a **weighting modifier**, not the primary anchor.

**Scale/model in scope (treat equally):**
- Seed / early-stage, technology-is-the-product company.
- Growth-stage scaleup, technology-is-the-product company.
- Technology-supports-the-business enterprise (any size).

**Out of scope as a primary calibration target:** large/public technology-is-the-product companies (mature public SaaS / platform giants). Do not anchor benchmarks, behaviors, or plans to that profile. Where a behavior only appears at that scale, omit it or note it as out of scope.

**Peer scope:** separate CIO, CISO, and CDO/CAIO **exist**. Treat internal corporate IT (CIO), the broad security program (CISO), and enterprise data/AI governance (CDO/CAIO) as **partnerships** the CTO references but does not own. The CTO owns product technology, the engineering organization, security-by-design in the SDLC, and the engineering productization of data and AI. **Always note** that at the seed/early-stage end of scope the CTO commonly absorbs CIO/CISO/CDO scope.

## 2. Style rules
- **Standard dashes only.** The plain hyphen, em-dash (—), and en-dash (–) are all allowed. Only three exotic dash codepoints are banned: horizontal bar (U+2015), figure dash (U+2012), and minus sign (U+2212). (Reconciliation greps for those characters and fails the build if any are found.)
- Board-ready, concise, coaching-oriented, zero fluff. Senior-executive reading level. Use second person ("you") for coaching moments; otherwise neutral executive prose.
- Markdown tables must render cleanly (escape any literal pipe inside a cell).
- Timestamp key claims with year ("As of 2025, ...").
- Define jargon in the Glossary (Section 13). Consistent terminology throughout.

## 3. Citation rules (CRITICAL — Protocol 0.1)
- **Cite only from `_shared/sources.md` using the stable source key** (for example `[dora-2025]`). Do NOT invent inline `[1][2]` numbers; the renderer maps source keys to numbered `[n]` citations and builds the Section 14 endnotes.
- **Never fabricate** URLs, publication dates, access dates, or statistics.
- To add a source not already in `sources.md`: you MUST `WebFetch` the actual page, confirm the fact, record the real access date **2026-05-29**, then append a new source row to `sources.md` (do not cite ad hoc). Mark its Type as Primary or Secondary.
- If a fact cannot be verified live, write the claim and tag it `[UNVERIFIED - confirm before use]`. Never invent a source to fill a gap.
- After each table or metric block, list the **3-5 most load-bearing sources**.

## 4. KPI rules
- Every KPI is defined once in `_shared/kpi-registry.md` (expanded in Section 7). Reference KPIs by **M-ID only** (for example `M-12`); never redefine a KPI outside Section 7.
- Each competency must reference **3-5 metrics by M-ID**, tagged leading vs lagging.
- **Do NOT invent new M-IDs.** If you need a metric that is not in the registry, reference the closest existing M-ID and **flag the gap in your return manifest**. Reconciliation decides whether to add it.
- Include the Goodhart's Law caution wherever developer-productivity metrics appear: single numbers invite gaming; read them as counterbalanced sets.

## 5. Crosswalk Integrity Protocol (0.4)
- Map only to a framework's **publicly documented structure**; cite the public source.
- Do NOT reproduce proprietary definitions, full competency lists, scoring rubrics, datasets, or verbatim model text. Paraphrase public summaries only, within fair use; any quote must be short and attributed.
- Tag every mapping **Confidence: High / Medium / Low** plus one of `[Public-documented]` (structure is public and cited) or `[Inferred]` (reasoned alignment beyond explicit public text, with rationale).
- Where a framework's structure is not publicly verifiable, say so and skip rather than guess names or codes.

## 6. Terminology disambiguation (0.6) — never use the bare term
- **DORA:** write "DORA (DevOps, Four Keys)" for the delivery-performance metrics (deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability). Write "EU DORA (Digital Operational Resilience Act)" for the EU financial-sector regulation. The annual DORA report has evolved: cite the **2025 edition** framing (AI-assisted software development; seven team archetypes; the older Elite/High/Medium/Low tiers were dropped). See [dora-2025].
- **Platform:** qualify the sense, one of "platform engineering / internal developer platform", "platform business model / platform product", or "cloud platform" (IaaS/PaaS substrate).
- **Architecture:** qualify the sense, one of "enterprise architecture" (TOGAF, EA), "solution architecture", or "software/application architecture". Do not blur senses inside one claim.

## 7. Adjacent-role boundaries (reference, do not re-derive)
- Internal corporate IT / enterprise systems / ITSM = **CIO partnership**. Reference, do not re-derive. Note startup/scaleup absorption.
- Cybersecurity program = **CISO partnership**. CTO owns security-by-design in product/SDLC (NIST SSDF [nist-ssdf], SLSA [slsa], OpenSSF [openssf-scorecard]); partners on the broader program. Note early-stage absorption.
- Data and AI = co-owned with CDO/CAIO where they exist. CTO owns engineering productization (data platform, MLOps, AI in the product surface); governance is the partnership.

## 8. De-duplication by reference
- Failure modes: one-line mention in Exec Summary; full treatment only in Section 12.
- Operating model / Technology Economics / Regulatory: where a competency overlaps a later section, cross-reference (for example "see Section 9"), do not repeat.
