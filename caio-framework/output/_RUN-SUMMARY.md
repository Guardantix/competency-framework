# CAIO Competency Framework — Run Summary (2026-06-01)

caio (Chief AI Officer) is the **first role authored natively** in the spine + prose + `role.yaml` data shape (the other five roles were migrated from prior output), and the **second role on the prompt engine** after cio. It is the most structurally divergent of the six: 15 output sections (a §2 Role Definition is locked before competencies), competency tables at §4, crosswalks at §5, the KPI/OKR library at §8, References at §15, a 6th `_shared/` contract (`role-definition.md`), and per-metric maturity tags.

## Deliverables (3 files, one report)
- `caio-framework/output/caio-framework-part1-role-framework-and-crosswalks.md` — Sections 1-5 — ~16,000 words
- `caio-framework/output/caio-framework-part2-assessment-and-metrics.md` — Sections 6-8 — ~11,900 words
- `caio-framework/output/caio-framework-part3-plans-toolkits-references.md` — Sections 9-15 + Limitations — ~9,800 words
- Total: ~37,700 words

## Structure
- 14 competencies (C-01..C-14) in 4 domains; 24 metrics (M-01..M-24), each carrying a maturity tag (Established / Emerging / Proxy — most are Emerging or Proxy because AI value metrics are immature); 4 archetypes (A-01 Governance-and-Risk-Led, A-02 Value-and-Transformation-Led, A-03 Build-and-Technical-Led, A-04 Consolidated Chief Data and AI Officer); 4 crosswalk tables.
- The role is generated from the spine (`spine/{sources,kpi-registry,competencies,archetypes,crosswalks}.yaml`) + manifest-free prose (`prose/*.md`) via `tools/competency_tools`. Citations are keyed in prose by source key and numbered `[1]..[48]` at render time.

## Sources
- 48 sources, with the baseline checked on 2026-06-01 and the supplemental bank guidance checked on 2026-12-02, grouped by type (AI standards; AI security; regulation and law; public-sector/federal AI policy; governance/board/global research; benchmarks and market; profession and credentials; executive-search and leadership). The large majority are primary/official (NIST, ISO/IEC, OWASP, MITRE, the EU AI Office, OMB/White House, OECD, UNESCO) or recognized research bodies.

## Integrity checks (all PASS)
- `render caio`, `audit caio`, `validate caio` clean; `capabilities validate` passes Tier B with caio included (the library stays `stable`; the corpus is now 84 competencies across 6 roles, A9 coverage extended to caio); `prompt caio` assembles the 15-section research prompt with no unresolved placeholders.
- No forbidden dash codepoints (horizontal bar, figure dash, minus sign).
- Disambiguation applied: never bare "CAIO" without an anchored archetype/scope; "AI governance (enterprise)" kept distinct from "model governance / MLOps"; data foundations framed as a CDO/CDAO partnership (C-07), AI security as a CISO partnership (C-11); EU DORA (Digital Operational Resilience Act) distinguished from DORA (DevOps, Four Keys).
- Crosswalk Integrity Protocol honored: the AI-standards table (Table A) carries the weight; the search-firm tables (Korn Ferry, Spencer Stuart / Russell Reynolds / Heidrick, Gartner) are mapped to public structure only, mostly `[Inferred]`, with 12 honest "no public basis" cells; no proprietary content reproduced.

## [Volatile] / [UNVERIFIED] items to confirm before Board / CEO use (the load-bearing ones)
1. **EU AI Act high-risk timeline.** The enacted Digital Omnibus (Regulation (EU) 2026/1744) entered into force on 27 July 2026. Under amended Article 113(c), Chapter III, Sections 1, 2 and 3, except Article 6(5), apply from 2 December 2027 for Article 6(2)/Annex III and 2 August 2028 for Article 6(1)/Annex I. Check scope and the separate Annex I, Section B limitation before board use.
2. **US federal AI policy.** OMB M-25-21 is the operative federal CAIO authority (CAIO within 60 days, AI Governance Board within 90 days, public AI inventory, CAIO Council); the federal posture is volatile.
3. **CAIO prevalence.** IBM's figures must be cited with sample + date: 76% (2026 CEO study, n=2,000) vs 26% (2025 CAIO study, n=600+); never bare. Gartner's "50% improvement by 2026" is an analyst forecast, not a measurement — never presented as a benchmark.
4. **Sectoral.** FDA's AI-enabled-device guidance is still **draft**; NAIC AI bulletin adoption is growing state by state; Colorado's law is **SB 26-189** (the 2026 replacement of the superseded SB 24-205), effective 1 Jan 2027 with AG rulemaking pending.
5. **Security versions.** OWASP LLM Top 10 (2025) and Agentic Top 10 (2026), MITRE ATLAS, and NIST AI 100-2 change frequently; never cite a MITRE ATLAS tactic/technique count.
6. **Credentials.** IAPP AIGP body of knowledge (no prerequisite), ISACA AAISM (requires active CISM or CISSP), AAIA (requires CISA), ISO/IEC 42001 tracks (PECB), and the ISC2 AI security certificate should be confirmed with each body.
7. **Crosswalks.** The search-firm tables (B-D) are inherently weaker for an emergent role; validate against the licensed instruments before quoting. The four archetypes are this framework's own construct, grounded in adjacent-role evidence.

## Capability-layer integration
- caio's 14 competencies map into the existing 31 capabilities (no new `CAP-*` was required); each competency carries a binary `maps_to` in the spine (the inverse of the library `seeded_by`). caio was folded into `seeded_by` for 24 capabilities, added to the corpus (`ROLES`) and the role-maps gate, and Tier B re-run — it passes with caio included, so the library remains `stable`.

## Tooling note
- caio is the first role to cite the US federal OMB AI memoranda (`M-25-21`, `M-25-22`, `M-24-10`), whose `M-YY-NN` identifiers collided with the audit's `M-NN` KPI-reference scan. The audit's KPI-ref regex was tightened with a negative lookahead so a memorandum number is not read as a KPI id; a regression test pins the behavior. No other tooling change was needed — caio's structural divergences (the 15-section/§2 structure, the maturity tag, the 6th `_shared` view, the §N part tokens, the configurable audit section numbers, and the prompt-engine generalization) were delivered in the foundation PR.
