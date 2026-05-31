# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)

The single source of truth for metric IDs. Section 3 references metrics **by M-ID only** (with a leading/lagging note); it never redefines a formula. **Section 7 (Agent E) expands every row** into full definition, formula (numerator/denominator), unit, data source, leading-vs-lagging tag, and typical range with a citation `[n]` where one exists (else `[UNVERIFIED - confirm before use]`), plus at least five worked examples. Do NOT invent new M-IDs; if a needed metric is missing, reference the closest existing M-ID and flag the gap in your manifest.

L = leading, Lag = lagging. Many operating metrics are gameable in isolation: read them as a counterbalanced set (for example cost against quality, safety and service), never as single numbers.

| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |
|----|--------|---------------------|------|----------|--------------------|
| M-01 | Operating Margin (EBIT margin) | Operating profit as a share of revenue; the headline operating-P&L outcome the COO co-owns. | % | Lag | C-03 |
| M-02 | Operating Cost or SG&A as % of Revenue | Run-rate operating expense (operating expense, OpEx) or SG&A over revenue; the cost line a COO is often asked to reduce. | % | Lag | C-03 |
| M-03 | Cost-to-Serve | Fully loaded cost to serve a unit, order, customer, or transaction. | currency/unit | Lag | C-03 |
| M-04 | Cash Conversion Cycle (CCC) | Days Inventory Outstanding + Days Sales Outstanding - Days Payables Outstanding; working-capital efficiency. | days | Lag | C-03 |
| M-05 | Inventory Turns / Days Inventory Outstanding | Cost of goods sold / average inventory (turns), or its days equivalent. | turns or days | Lag | C-07 |
| M-06 | Benefits Realization Rate | Benefits actually realized versus benefits approved in the business case. | % | Lag | C-13 |
| M-07 | Operating-Plan (AOP) Attainment | Actual operating performance versus the approved annual operating plan. | % | Lag | C-01 |
| M-08 | Overall Equipment Effectiveness (OEE) | Availability x Performance x Quality for an asset, line, or cell. | % | Lag | C-05 |
| M-09 | First-Pass Yield / Rolled Throughput Yield | Share of units passing without rework (first-pass), compounded across steps (rolled throughput). | % | Lag | C-05 |
| M-10 | Process Cycle Time / Throughput Time | Elapsed time for an end-to-end process or order to complete. | time | Lag | C-05 |
| M-11 | Cost of Poor Quality (COPQ) | Cost of internal and external failure, appraisal, and prevention, as a share of revenue. | % | Lag | C-05 |
| M-12 | Productivity / Continuous-Improvement Savings Rate | Validated annual productivity or CI savings as a share of cost base. | % | Lag | C-05 |
| M-13 | On-Time-In-Full (OTIF) / Perfect Order Rate | Share of orders delivered on time, in full, and (perfect order) damage-free and accurately documented. | % | Lag | C-06 |
| M-14 | Net Promoter Score (NPS) / CSAT | Customer advocacy (NPS) or satisfaction (CSAT) for the operation's outputs. | index or % | Lag | C-06 |
| M-15 | Service-Level (SLA/XLA) Attainment | Share of service-level (or experience-level) targets met across services. | % | Lag | C-06 |
| M-16 | Complaint / Escaped-Defect Rate | Customer complaints or defects reaching the customer per unit of volume. | rate | Lag | C-06 |
| M-17 | Forecast Accuracy and Schedule Adherence | S&OP/IBP forecast accuracy (or its inverse, bias/MAPE) and adherence to the production or service schedule. | % | L | C-07 |
| M-18 | Supplier On-Time Delivery / Performance | Supplier delivery reliability and overall supplier performance score. | % | Lag | C-07 |
| M-19 | Automation / Straight-Through-Processing Rate | Share of transactions processed without manual touch (includes intelligent and agentic automation and AI-enabled adoption). | % | L | C-08 |
| M-20 | Operational Risk / Loss-Event Rate | Frequency and severity of operational risk events and losses. | count and currency | Lag | C-09 |
| M-21 | Control Effectiveness / Audit-Finding Closure | Share of controls operating effectively; on-time closure of audit and regulatory findings. | % | L | C-09 |
| M-22 | Impact-Tolerance Attainment | Share of important business services able to stay within defined impact tolerances under severe-but-plausible scenarios. | % | L | C-10 |
| M-23 | Recovery Performance (RTO / RPO) | Achieved recovery time and recovery point against targets after disruption. | time | Lag | C-10 |
| M-24 | Business-Continuity Test Coverage and Pass Rate | Share of critical services exercised and the share of exercises passing objectives. | % | L | C-10 |
| M-25 | Total Recordable Incident Rate (TRIR) | Recordable injuries and illnesses normalized to 200,000 hours worked. | rate | Lag | C-11 |
| M-26 | GHG Emissions Intensity / Decarbonization Progress | Operational greenhouse-gas emissions (Scope 1 and 2) per unit of output, and progress to target. | tCO2e/unit | Lag | C-11 |
| M-27 | EHS / Product-Safety Compliance and Findings | Compliance rate and open findings across EHS, product-safety, and due-diligence obligations. | % and count | L | C-11 |
| M-28 | Transformation / Portfolio Health | Composite of on-time, on-budget, and benefits delivery across the transformation portfolio. | % or RAG | L & Lag | C-13 |
| M-29 | Regretted Operational Attrition | Annualized voluntary loss of operational and frontline talent the organization wanted to keep. | %/yr | Lag | C-14 |
| M-30 | Employee Engagement / Safety-Culture Index | Survey-based engagement and safety-culture (leading-indicator) score for the operational workforce. | index | L | C-14 |
| M-31 | Executive / Board Operating Confidence Index | Structured Board, CEO, and CFO pulse on operating delivery and trust in the COO. | index 0-100 | L | C-02 |

**Coverage check (every competency references >= 3; every metric is referenced somewhere):** C-01: M-07,06,01,28 | C-02: M-31,07,28 | C-03: M-01,02,03,04,05 | C-04: M-31,06,14 | C-05: M-08,09,10,11,12 | C-06: M-09,13,14,15,16 | C-07: M-13,17,18,05,04 | C-08: M-19,10,15,03 | C-09: M-20,21,22,29 | C-10: M-22,23,24,20 | C-11: M-25,26,27,30 | C-12: M-02,03,15,19 | C-13: M-28,06,07,12 | C-14: M-29,30,25,12.

**Recommended worked examples for Section 7 (at least five, with units and stated assumptions):** OEE (M-08); Cash Conversion Cycle (M-04); OTIF or Perfect Order Rate (M-13); First-Pass / Rolled Throughput Yield (M-09); Cost-to-Serve (M-03); TRIR (M-25); Benefits Realization Rate (M-06); Operating cost or SG&A as % of revenue (M-02); Forecast accuracy or schedule adherence (M-17); Impact-tolerance attainment or RTO/RPO (M-22 / M-23).
