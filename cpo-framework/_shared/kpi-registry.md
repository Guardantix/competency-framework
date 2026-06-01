# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)

The single source of truth for metric identity. **30 metrics, IDs M-01 to M-30, contiguous, no gaps.** Section 3 competency tables reference these by ID only and never redefine a formula. **Section 7 (Agent E) expands each row** into full formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with citation, plus at least 5 worked examples. Do not redefine formulas outside Section 7; do not invent or renumber M-IDs.

Tags: L = leading, Lg = lagging, B = bridge/composite, S = structural benchmark.

DORA disambiguation: M-27 is **DORA (DevOps, Four Keys)** (the delivery metric set), not EU DORA the regulation. Never write the bare term "DORA".

| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |
|----|--------|---------------------|------|----------|--------------------|
| M-01 | Net Revenue Retention (NRR) | Revenue retained and expanded from an existing cohort over a period, including upgrades, downgrades, churn. | % | Lg | C-01 |
| M-02 | Gross Revenue Retention (GRR) | Revenue retained from an existing cohort excluding expansion (caps at 100%). | % | Lg | C-03 |
| M-03 | LTV:CAC ratio | Lifetime gross-margin value of a customer divided by fully loaded acquisition cost. | ratio | Lg | C-03 |
| M-04 | CAC Payback Period | Months of gross margin needed to recover customer acquisition cost. | months | Lg | C-03 |
| M-05 | ARPA / ARPU | Average recurring revenue per account or per user in a period. | currency | Lg | C-03 |
| M-06 | Product Gross Margin | Revenue minus cost of delivering the product, over revenue. | % | Lg | C-03 |
| M-07 | Product-led / product-driven revenue contribution | Share of new and expansion revenue attributable to product-led motions or self-serve. | % of ARR | Lg | C-01 |
| M-08 | Expansion revenue share | Share of new ARR sourced from existing customers (upsell, cross-sell, seat expansion). | % of new ARR | Lg | C-03 |
| M-09 | Discovery cadence | Customer/user touchpoints (interviews) per product team per week. | interviews/team/week | L | C-05 |
| M-10 | Bet hit-rate | Share of funded initiatives that meet their pre-stated success metric. | % | Lg | C-05 |
| M-11 | Experiment velocity | Experiments designed and shipped per product team per quarter. | experiments/team/qtr | L | C-09 |
| M-12 | Risky-assumption test coverage | Share of an initiative's highest-risk assumptions validated before build. | % | L | C-05 |
| M-13 | Roadmap outcome attainment | Share of committed product outcomes / OKR key results achieved in a period. | % | Lg | C-08 |
| M-14 | Outcome-framing ratio | Share of roadmap items expressed as measurable outcomes rather than features. | % | L | C-08 |
| M-15 | North Star Metric and inputs | The single value-capturing metric plus its 3-5 input metrics (a metric tree). | composite | B | C-09 |
| M-16 | A/B test MDE and observed lift | Minimum detectable effect, required sample, and observed lift at a stated significance. | % (and n) | L | C-09 |
| M-17 | Experiment win rate | Share of experiments producing a positive, statistically significant result. | % | Lg | C-09 |
| M-18 | Activation rate | Share of new users/accounts reaching the defined activation (first-value) event. | % | L | C-10 |
| M-19 | Time-to-Value (TTV) | Elapsed time from signup/onboarding to first realized value (aha moment). | time | L | C-10 |
| M-20 | Retention rate / retention curve | Share of a cohort still active at N days/months; the shape of the curve. | % | Lg | C-10 |
| M-21 | DAU/MAU stickiness | Daily active over monthly active users, a frequency/habit proxy. | % (ratio) | L | C-10 |
| M-22 | Churn rate | Customer logo churn and revenue churn over a period. | % | Lg | C-10 |
| M-23 | Feature adoption rate | Share of target users adopting a specific feature within a window. | % | L | C-06 |
| M-24 | Product-Qualified Lead (PQL) conversion | Share of product-qualified leads converting to paid (or to sales-accepted). | % | L | C-10 |
| M-25 | Net Promoter Score (NPS) | Promoters minus detractors from the likelihood-to-recommend question (CSAT noted as companion; both have stated limitations). | index (-100 to 100) | Lg | C-02 |
| M-26 | Cycle time / time-to-market | Time from idea committed to value in users' hands (product view of flow). | days | L | C-11 |
| M-27 | DORA (DevOps, Four Keys) | Deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time; the delivery-partnership view (cross-ref C-11). | composite | B | C-11 |
| M-28 | Product/R&D spend as % of revenue | Product and R&D investment as a share of revenue (investment-intensity benchmark). | % | S | C-04 |
| M-29 | Product team ratios | Product-Manager-to-engineer, designer-to-Product-Manager, researcher-to-Product-Manager ratios (org-design benchmark). | ratio | S | C-11 |
| M-30 | Accessibility conformance and trust/quality incident rate | WCAG 2.1 AA success-criteria conformance, plus escaped critical-defect or trust-incident rate (a product-trust signal). | % / count | Lg | C-06 |

## Suggested per-competency KPI references (Section 3 agents pick 3-5; adjust if research warrants)
C-01: M-07, M-01, M-15, M-10 | C-02: M-10, M-25, M-08, M-15 | C-03: M-03, M-04, M-05, M-06, M-08 | C-04: M-07, M-28, M-06, M-13 | C-05: M-09, M-12, M-10, M-11 | C-06: M-30, M-18, M-25, M-23 | C-07: M-16, M-23, M-10, M-30 | C-08: M-13, M-14, M-26, M-10 | C-09: M-15, M-16, M-17, M-11 | C-10: M-18, M-19, M-20, M-22, M-24 | C-11: M-26, M-27, M-29, M-13 | C-12: M-29, M-28, M-13, M-10 | C-13: M-13, M-07, M-01, M-25 | C-14: M-30, M-25, M-08.

## Worked-example targets for Section 7 (need at least 5)
NRR and GRR (M-01/M-02); LTV:CAC and CAC payback (M-03/M-04); activation rate and time-to-value (M-18/M-19); retention curve and DAU/MAU stickiness (M-20/M-21); A/B test MDE, sample size, observed lift with significance (M-16); NPS with limitations (M-25); feature adoption (M-23); PQL conversion (M-24); roadmap outcome attainment (M-13); cycle time and time-to-market cross-referencing DORA (DevOps, Four Keys) (M-26/M-27).
