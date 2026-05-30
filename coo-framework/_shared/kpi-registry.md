# kpi-registry.md — KPI/OKR Registry Skeleton (LOCKED CONTRACT)

The single source of truth for metric IDs. Section 3 references metrics **by M-ID only** (with a leading/lagging note); it never redefines a formula. **Section 7 (Agent E) expands every row** into full definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with a citation `[n]` where one exists (else `[UNVERIFIED - confirm before use]`), plus at least five worked examples. Do NOT invent new M-IDs; if a needed metric is missing, reference the closest existing M-ID and flag the gap in your manifest.

L = leading, Lag = lagging. Many operating metrics are gameable in isolation: read them as a counterbalanced set (for example cost against quality, safety and service), never as single numbers.

| M-ID | Name | One-line definition | Unit | L/Lag | Primary source |
|---|---|---|---|---|---|
| M-01 | Operating Margin (EBIT margin) | Operating profit as a share of revenue; the headline operating-P&L outcome the COO co-owns. | % | Lag | [42] |
| M-02 | Operating Cost or SG&A as % of Revenue | Run-rate operating expense (operating expense, OpEx) or SG&A over revenue; the cost line a COO is often asked to reduce. | % | Lag | [43] |
| M-03 | Cost-to-Serve | Fully loaded cost to serve a unit, order, customer, or transaction. | currency/unit | Lag | [42] |
| M-04 | Cash Conversion Cycle (CCC) | Days Inventory Outstanding + Days Sales Outstanding - Days Payables Outstanding; working-capital efficiency. | days | Lag | [1] |
| M-05 | Inventory Turns / Days Inventory Outstanding | Cost of goods sold / average inventory (turns), or its days equivalent. | turns or days | Lag | [1] |
| M-06 | Benefits Realization Rate | Benefits actually realized versus benefits approved in the business case. | % | Lag | [18] |
| M-07 | Operating-Plan (AOP) Attainment | Actual operating performance versus the approved annual operating plan. | % | Lag | [42] |
| M-08 | Overall Equipment Effectiveness (OEE) | Availability x Performance x Quality for an asset, line, or cell. | % | Lag | [11] |
| M-09 | First-Pass Yield / Rolled Throughput Yield | Share of units passing without rework (first-pass), compounded across steps (rolled throughput). | % | Lag | [12] |
| M-10 | Process Cycle Time / Throughput Time | Elapsed time for an end-to-end process or order to complete. | time | Lag | [2] |
| M-11 | Cost of Poor Quality (COPQ) | Cost of internal and external failure, appraisal, and prevention, as a share of revenue. | % | Lag | [12] |
| M-12 | Productivity / Continuous-Improvement Savings Rate | Validated annual productivity or CI savings as a share of cost base. | % | Lag | [42] |
| M-13 | On-Time-In-Full (OTIF) / Perfect Order Rate | Share of orders delivered on time, in full, and (perfect order) damage-free and accurately documented. | % | Lag | [1] |
| M-14 | Net Promoter Score (NPS) / CSAT | Customer advocacy (NPS) or satisfaction (CSAT) for the operation's outputs. | index or % | Lag | [46] |
| M-15 | Service-Level (SLA/XLA) Attainment | Share of service-level (or experience-level) targets met across services. | % | Lag | [45] |
| M-16 | Complaint / Escaped-Defect Rate | Customer complaints or defects reaching the customer per unit of volume. | rate | Lag | [3] |
| M-17 | Forecast Accuracy and Schedule Adherence | S&OP/IBP forecast accuracy (or its inverse, bias/MAPE) and adherence to the production or service schedule. | % | L | [14] |
| M-18 | Supplier On-Time Delivery / Performance | Supplier delivery reliability and overall supplier performance score. | % | Lag | [1] |
| M-19 | Automation / Straight-Through-Processing Rate | Share of transactions processed without manual touch (includes intelligent and agentic automation and AI-enabled adoption). | % | L | [45] |
| M-20 | Operational Risk / Loss-Event Rate | Frequency and severity of operational risk events and losses. | count and currency | Lag | [19] |
| M-21 | Control Effectiveness / Audit-Finding Closure | Share of controls operating effectively; on-time closure of audit and regulatory findings. | % | L | [20] |
| M-22 | Impact-Tolerance Attainment | Share of important business services able to stay within defined impact tolerances under severe-but-plausible scenarios. | % | L | [23] |
| M-23 | Recovery Performance (RTO / RPO) | Achieved recovery time and recovery point against targets after disruption. | time | Lag | [4] |
| M-24 | Business-Continuity Test Coverage and Pass Rate | Share of critical services exercised and the share of exercises passing objectives. | % | L | [4] |
| M-25 | Total Recordable Incident Rate (TRIR) | Recordable injuries and illnesses normalized to 200,000 hours worked. | rate | Lag | [35] |
| M-26 | GHG Emissions Intensity / Decarbonization Progress | Operational greenhouse-gas emissions (Scope 1 and 2) per unit of output, and progress to target. | tCO2e/unit | Lag | [34] |
| M-27 | EHS / Product-Safety Compliance and Findings | Compliance rate and open findings across EHS, product-safety, and due-diligence obligations. | % and count | L | [6] |
| M-28 | Transformation / Portfolio Health | Composite of on-time, on-budget, and benefits delivery across the transformation portfolio. | % or RAG | L & Lag | [18] |
| M-29 | Regretted Operational Attrition | Annualized voluntary loss of operational and frontline talent the organization wanted to keep. | %/yr | Lag | [41] |
| M-30 | Employee Engagement / Safety-Culture Index | Survey-based engagement and safety-culture (leading-indicator) score for the operational workforce. | index | L | [6] |
| M-31 | Executive / Board Operating Confidence Index | Structured Board, CEO, and CFO pulse on operating delivery and trust in the COO. | index 0-100 | L | [39] |

**Coverage check (every competency references >= 3; every metric is referenced somewhere):** C-01: M-07,06,01,28 | C-02: M-31,07,28 | C-03: M-01,02,03,04,05 | C-04: M-31,06,14 | C-05: M-08,09,10,11,12 | C-06: M-09,13,14,15,16 | C-07: M-13,17,18,05,04 | C-08: M-19,10,15,03 | C-09: M-20,21,22,29 | C-10: M-22,23,24,20 | C-11: M-25,26,27,30 | C-12: M-02,03,15,19 | C-13: M-28,06,07,12 | C-14: M-29,30,25,12.

**Recommended worked examples for Section 7 (at least five, with units and stated assumptions):** OEE (M-08); Cash Conversion Cycle (M-04); OTIF or Perfect Order Rate (M-13); First-Pass / Rolled Throughput Yield (M-09); Cost-to-Serve (M-03); TRIR (M-25); Benefits Realization Rate (M-06); Operating cost or SG&A as % of revenue (M-02); Forecast accuracy or schedule adherence (M-17); Impact-tolerance attainment or RTO/RPO (M-22 / M-23).
