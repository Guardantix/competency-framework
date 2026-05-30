# Section 7. KPI/OKR and Formulas Library

These 31 metrics (M-01 through M-31) are the single source of truth for every measure referenced by ID in Section 3; that section names a metric and tags it leading or lagging, but never redefines a formula. Read them as a counterbalanced set, not as single numbers: most operating metrics are gameable in isolation (cost against quality, safety, and service), so a world-class operating scorecard pairs a cost or speed metric with a quality, safety, or service metric and reviews them together. Benchmarks vary widely by sector and scale; where no defensible cited range exists, the metric is stated qualitatively and tagged [UNVERIFIED - confirm before use] rather than given an invented number. The worked examples use illustrative numbers with stated assumptions; they demonstrate the arithmetic, not an industry benchmark.

## Domain A metrics: operating-P&L and plan delivery

### M-01 Operating Margin (EBIT margin)
- **Definition:** Operating profit as a share of revenue; the headline operating-P&L outcome the COO co-owns with the CFO.
- **Formula:** Operating margin = Operating profit (EBIT) / Revenue. Numerator = revenue minus cost of goods sold minus operating expense (operating expense, before interest and tax). Denominator = total revenue for the same period.
- **Unit:** percent.
- **Data source:** financial system / general ledger; management P&L. Benchmark database [42].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** highly sector-dependent (asset-heavy industrials run thin, software runs high); compare to sector peer quartiles rather than a single figure [42]. A specific cross-industry number is [UNVERIFIED - confirm before use].

### M-02 Operating Cost or SG&A as % of Revenue
- **Definition:** Run-rate operating expense (operating expense, OpEx) or selling, general and administrative cost over revenue; the cost line a COO is most often asked to reduce without harming capability.
- **Formula:** SG&A ratio = SG&A (or total operating expense) / Revenue. Numerator = the chosen cost base for the period. Denominator = revenue for the same period.
- **Unit:** percent.
- **Data source:** general ledger / cost-center reporting; process-cost benchmarking [43].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** top-quartile ("world-class") performers run materially lower SG&A and process cost than the median, per process-cost benchmarking [43][42]; the exact percentage is process- and sector-specific, so a single number is [UNVERIFIED - confirm before use].

### M-03 Cost-to-Serve
- **Definition:** Fully loaded cost to serve one unit, order, customer, channel, or transaction; exposes unprofitable segments that an average margin hides.
- **Formula:** Cost-to-serve (per unit) = Total fully loaded service cost for a segment / Number of units (orders, customers, transactions) served. Fully loaded means direct plus allocated supply-chain, fulfillment, service, and overhead cost.
- **Unit:** currency per unit (per order, per customer, per transaction).
- **Data source:** activity-based costing model; ERP / order and service systems; process benchmarking [42].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** no single cross-industry range; benchmark by activity against process peers [42]. A universal figure is [UNVERIFIED - confirm before use].

### M-04 Cash Conversion Cycle (CCC)
- **Definition:** The number of days cash is tied up between paying suppliers and collecting from customers; the core working-capital-operations efficiency measure.
- **Formula:** CCC = DIO + DSO - DPO [1], where DIO (Days Inventory Outstanding) = average inventory / cost of goods sold x 365; DSO (Days Sales Outstanding) = average accounts receivable / revenue x 365; DPO (Days Payables Outstanding) = average accounts payable / cost of goods sold x 365.
- **Unit:** days.
- **Data source:** balance sheet and P&L; supply-chain and order-to-cash systems [1].
- **Leading vs lagging:** lagging (DSO and DPO trends are leading indicators of it).
- **Typical range / benchmark:** lower is better and can be negative for businesses that collect before they pay; compare within sector and business model [1]. A universal target is [UNVERIFIED - confirm before use].

### M-05 Inventory Turns / Days Inventory Outstanding
- **Definition:** How many times inventory is sold and replaced in a period (turns), or its days equivalent (DIO); a working-capital and supply-chain efficiency measure.
- **Formula:** Inventory turns = Cost of goods sold / Average inventory. DIO = 365 / inventory turns, equivalently Average inventory / Cost of goods sold x 365.
- **Unit:** turns (per year) or days.
- **Data source:** ERP / inventory and finance systems [1].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** strongly sector-specific (grocery turns fast, heavy equipment slowly); benchmark within sector [1]. A cross-industry number is [UNVERIFIED - confirm before use].

### M-06 Benefits Realization Rate
- **Definition:** The share of business-case benefits actually realized versus the benefits approved at sanction; the truth test of transformation value.
- **Formula:** Benefits realization rate = Benefits actually realized (validated) / Benefits approved in the business case, for the same scope and period.
- **Unit:** percent.
- **Data source:** PMO / portfolio benefits register; finance validation [18].
- **Leading vs lagging:** lagging (in-flight forecast-to-complete is a leading proxy).
- **Typical range / benchmark:** disciplined portfolios validate benefits against the approved case rather than self-reporting [18]; a defensible universal percentage is [UNVERIFIED - confirm before use].

### M-07 Operating-Plan (AOP) Attainment
- **Definition:** Actual operating performance versus the approved annual operating plan; the headline measure of the say-do gap.
- **Formula:** AOP attainment = Actual result / AOP target, for the metric(s) in the plan (volume, output, cost, margin, service), reported as percent of plan; or, for a composite, the share of plan commitments met.
- **Unit:** percent.
- **Data source:** operating-review / monthly business review pack; financial and operational reporting [42].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** the target is reliable delivery on commitment; persistent over- or under-attainment signals a planning problem, not just performance [42]. A universal range is [UNVERIFIED - confirm before use].

Load-bearing citations for Domain A: [1], [42], [43], [18].

## Domain B metrics: Operational Excellence, quality, service, supply chain, automation

### M-08 Overall Equipment Effectiveness (OEE)
- **Definition:** The product of asset Availability, Performance, and Quality for a machine, line, or cell; the standard productivity measure for physical and industrial operations.
- **Formula:** OEE = Availability x Performance x Quality, where Availability = Run time / Planned production time; Performance = (Ideal cycle time x Total count) / Run time; Quality = Good count / Total count [11].
- **Unit:** percent.
- **Data source:** manufacturing execution system (MES) / machine data; production logs [11].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** an "85% OEE" world-class benchmark is widely cited in practitioner literature but is not anchored to a primary standards source here, so treat 85% as [UNVERIFIED - confirm before use]; the rigorous reading is to trend each of the three factors and attack the largest loss [11].

### M-09 First-Pass Yield / Rolled Throughput Yield
- **Definition:** First-pass yield is the share of units that pass without rework at a step; rolled throughput yield (RTY) compounds first-pass yield across all steps to show the true probability a unit passes the whole process untouched.
- **Formula:** First-pass yield (step) = Units passing first time / Units entering the step. RTY = product of the first-pass yields of every step (FPY_1 x FPY_2 x ... x FPY_n) [12].
- **Unit:** percent.
- **Data source:** quality / MES systems; process-step inspection data [12].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** higher is better; RTY falls sharply as steps multiply, which is why hidden rework is a Six Sigma focus [12]. A universal numeric target is [UNVERIFIED - confirm before use].

### M-10 Process Cycle Time / Throughput Time
- **Definition:** Elapsed time for an end-to-end process or order to complete, from trigger to delivery; a core speed and flow measure.
- **Formula:** Process cycle time = Completion timestamp - Start timestamp, averaged (mean or median) over the items processed in the period. (Reported as elapsed duration; the operator is a difference of timestamps, not a subtraction-sign metric.)
- **Unit:** time (hours, days).
- **Data source:** process-mining tools; workflow / ERP timestamps; APQC measures [2].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** process-specific; benchmark the same process against peers via a process taxonomy [2]. A cross-industry figure is [UNVERIFIED - confirm before use].

### M-11 Cost of Poor Quality (COPQ)
- **Definition:** The total cost of internal failure, external failure, appraisal, and prevention attributable to quality, expressed as a share of revenue; quantifies what poor quality actually costs.
- **Formula:** COPQ ratio = (Internal failure cost + External failure cost + Appraisal cost + Prevention cost) / Revenue, for the period.
- **Unit:** percent (of revenue).
- **Data source:** quality cost accounting; finance and quality systems [12].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** practitioner literature places COPQ in a meaningful multi-percent share of revenue at low maturity, falling with capability [12]; a precise universal percentage is [UNVERIFIED - confirm before use].

### M-12 Productivity / Continuous-Improvement Savings Rate
- **Definition:** Validated annual productivity or continuous-improvement savings as a share of the relevant cost base; the run-rate output of the Operational Excellence engine.
- **Formula:** CI savings rate = Validated annual savings (finance-signed) / Addressable cost base, for the period.
- **Unit:** percent.
- **Data source:** continuous-improvement / Operational Excellence program tracker; finance validation; benchmarking [42].
- **Leading vs lagging:** lagging (project pipeline value is the leading proxy).
- **Typical range / benchmark:** mature programs sustain a recurring validated savings rate; insist on finance validation rather than claimed savings [42]. A universal percentage is [UNVERIFIED - confirm before use].

### M-13 On-Time-In-Full (OTIF) / Perfect Order Rate
- **Definition:** The share of orders delivered on time and in full; the perfect-order variant adds damage-free and accurately documented, so it is the product of several order-quality conditions.
- **Formula:** OTIF = Orders delivered on time AND in full / Total orders. Perfect order rate = On-time rate x In-full rate x Damage-free rate x Correct-documentation rate (or, equivalently, orders meeting all conditions / total orders) [1].
- **Unit:** percent.
- **Data source:** ERP / transportation and warehouse management systems; supply-chain scorecard [1].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** because the perfect-order rate multiplies several near-perfect rates, it sits well below any single component; leading supply chains are recognized for sustained order reliability [1][44]. A universal numeric target is [UNVERIFIED - confirm before use].

### M-14 Net Promoter Score (NPS) / CSAT
- **Definition:** Customer advocacy (NPS) or satisfaction (CSAT) for the operation's outputs; the customer-felt outcome operations co-owns.
- **Formula:** NPS = % Promoters (score 9-10) - % Detractors (score 0-6), on the 0-10 "would you recommend" scale; reported as a number from -100 to +100. CSAT = Satisfied responses (for example 4-5 on a 5-point scale) / Total responses x 100.
- **Unit:** index (NPS, -100 to +100) or percent (CSAT).
- **Data source:** voice-of-customer surveys; service / CX platforms [46].
- **Leading vs lagging:** lagging (relationship NPS lags; transactional CSAT is a faster signal).
- **Typical range / benchmark:** benchmarks are sector- and methodology-specific and not standardized across providers, so a universal "good" NPS is [UNVERIFIED - confirm before use]; track trend and close the loop on detractors [46].

### M-15 Service-Level (SLA/XLA) Attainment
- **Definition:** The share of service-level targets met across services (SLA), or experience-level targets (XLA) where the operation manages to outcomes rather than ticket mechanics.
- **Formula:** SLA attainment = Service interactions (or services) meeting their SLA / Total in scope, for the period; XLA attainment uses experience-outcome targets in place of mechanical SLAs.
- **Unit:** percent.
- **Data source:** service-management / ITSM and shared-services platforms; GBS reporting [45].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** mature shared-services and Global Business Services operations report against committed SLAs and increasingly XLAs [45]; a single universal attainment target is [UNVERIFIED - confirm before use].

### M-16 Complaint / Escaped-Defect Rate
- **Definition:** Customer complaints, or defects that reach the customer, per unit of volume; the external-failure signal of the quality system.
- **Formula:** Escaped-defect (or complaint) rate = Defects (or complaints) reaching the customer / Units shipped or served, in the same period; often expressed per million (defects per million opportunities, DPMO) or per thousand orders.
- **Unit:** rate (for example per million, per thousand).
- **Data source:** complaint-management and quality systems; warranty and returns data [3].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** lower is better; a robust quality management system requires monitoring of nonconformity and customer feedback [3]. A universal numeric target is [UNVERIFIED - confirm before use].

### M-17 Forecast Accuracy and Schedule Adherence
- **Definition:** How accurate the S&OP/IBP demand forecast is (or its inverse, bias and MAPE) and how closely actual production or service execution follows the agreed schedule; the leading discipline behind reliable delivery.
- **Formula:** Forecast accuracy = 1 - MAPE, where MAPE (mean absolute percentage error) = average over items of |Actual - Forecast| / Actual. Schedule adherence = Scheduled units (or jobs) completed as planned / Total scheduled, for the period.
- **Unit:** percent.
- **Data source:** S&OP/IBP and demand-planning systems; MES / scheduling systems [14].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** accuracy is product-, horizon-, and granularity-specific (slow-moving stock-keeping units forecast worse than aggregates), so a single benchmark misleads; a mature integrated business planning process tracks accuracy and bias by segment [14]. A universal number is [UNVERIFIED - confirm before use].

### M-18 Supplier On-Time Delivery / Performance
- **Definition:** Supplier delivery reliability and overall supplier performance score; the inbound mirror of OTIF and a key supply-risk indicator.
- **Formula:** Supplier on-time delivery = Supplier deliveries received on time (and in full where measured) / Total supplier deliveries. Composite supplier performance score weights delivery, quality, cost, and responsiveness per the scorecard.
- **Unit:** percent (score for the composite).
- **Data source:** ERP / procurement and supplier-management systems; supplier scorecard [1].
- **Leading vs lagging:** lagging (a leading risk indicator for downstream OTIF).
- **Typical range / benchmark:** higher is better; reliability is a SCOR DS performance attribute benchmarked across the network [1]. A universal numeric target is [UNVERIFIED - confirm before use].

### M-19 Automation / Straight-Through-Processing Rate
- **Definition:** The share of transactions processed end to end without manual touch, including intelligent and agentic automation and AI-enabled processing; a leading indicator of digital-operations maturity and unit-cost trajectory.
- **Formula:** Straight-through-processing (STP) rate = Transactions completed with no manual intervention / Total transactions, for the period.
- **Unit:** percent.
- **Data source:** workflow / robotic and intelligent-automation platforms; service-management and GBS reporting [45].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** adoption of automation and generative AI in shared services and Global Business Services is rising rapidly, with a majority of organizations beginning or planning a generative-AI journey [45]; a universal STP-rate target is [UNVERIFIED - confirm before use].

Load-bearing citations for Domain B: [1], [11], [12], [14], [45].

## Domain C metrics: risk, control, resilience, continuity

### M-20 Operational Risk / Loss-Event Rate
- **Definition:** The frequency and severity of operational-risk events and the losses they cause; the core operational-risk outcome measure.
- **Formula:** Loss-event frequency = Number of operational-risk events / Exposure (period, volume, or unit). Loss severity = Total operational-loss amount / Number of loss events. Track both; aggregate annual operational loss is the headline currency figure.
- **Unit:** count (frequency) and currency (severity / total loss).
- **Data source:** operational-risk and loss-event database; incident management [19].
- **Leading vs lagging:** lagging (near-miss and key-risk-indicator trends are leading).
- **Typical range / benchmark:** read within an enterprise-risk-management appetite rather than against a universal external number [19]; a cross-industry benchmark is [UNVERIFIED - confirm before use].

### M-21 Control Effectiveness / Audit-Finding Closure
- **Definition:** The share of controls operating effectively, and on-time closure of audit and regulatory findings; the health of the internal-control system and the second and third lines.
- **Formula:** Control effectiveness = Controls tested and operating effectively / Controls tested. Audit-finding closure (on time) = Findings closed by due date / Findings due in the period.
- **Unit:** percent.
- **Data source:** governance-risk-compliance (GRC) and internal-audit systems; control-testing results [20].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** the goal is high and rising effectiveness with timely remediation, read against a control framework [20]; a universal numeric target is [UNVERIFIED - confirm before use].

### M-22 Impact-Tolerance Attainment
- **Definition:** The share of important business services able to remain within their defined impact tolerances under severe-but-plausible scenarios; the headline operational-resilience-regime measure (EU DORA, UK PS21/3).
- **Formula:** Impact-tolerance attainment = Important business services that stay within impact tolerance in tested severe-but-plausible scenarios / Total important business services in scope.
- **Unit:** percent.
- **Data source:** operational-resilience self-assessment; scenario-testing results; service mapping [23].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** UK firms were required to be able to remain within impact tolerances for important business services by 31 March 2025 [23]; the supervisory expectation is full attainment for in-scope services rather than a market average, so any "typical" percentage is [UNVERIFIED - confirm before use].

### M-23 Recovery Performance (RTO / RPO)
- **Definition:** Achieved recovery time (RTO, how fast a service is restored) and recovery point (RPO, how much data or work is lost) against targets after a disruption; the continuity-execution measure.
- **Formula:** RTO achieved = Time from disruption to service restoration; RPO achieved = Time between the last usable recovery point and the disruption (data/work lost). Report each as achieved-versus-target, and the share of services meeting target as (services meeting RTO and RPO targets / services tested or impacted).
- **Unit:** time (and percent meeting target).
- **Data source:** business-continuity / disaster-recovery exercises and incident records; recovery tooling [4].
- **Leading vs lagging:** lagging (achieved values are post-event; tested values inform readiness).
- **Typical range / benchmark:** targets are set per service by criticality under the continuity management system rather than a universal value [4]; a cross-industry RTO/RPO number is [UNVERIFIED - confirm before use].

### M-24 Business-Continuity Test Coverage and Pass Rate
- **Definition:** The share of critical services exercised in the period and the share of exercises that pass their objectives; the readiness measure behind continuity claims.
- **Formula:** Test coverage = Critical services exercised in the period / Total critical services. Test pass rate = Exercises meeting their objectives / Exercises run.
- **Unit:** percent.
- **Data source:** business-continuity management system; exercise and test records [4].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** a continuity management system expects a planned exercise programme with documented results [4]; a universal coverage or pass-rate target is [UNVERIFIED - confirm before use].

Load-bearing citations for Domain C: [4], [19], [20], [23].

## Domain D metrics: safety, sustainability, transformation, people, trust

### M-25 Total Recordable Incident Rate (TRIR)
- **Definition:** Recordable work-related injuries and illnesses normalized to a standard exposure of 200,000 hours worked (roughly 100 full-time workers for a year); the standard safety-outcome measure.
- **Formula:** TRIR = (Number of recordable cases x 200,000) / Total hours worked [35].
- **Unit:** rate (cases per 200,000 hours).
- **Data source:** OSHA 300 / safety incident log; payroll hours [35].
- **Leading vs lagging:** lagging (leading-indicator safety measures live in M-30).
- **Typical range / benchmark:** lower is better; published industry-average incidence rates exist by sector (US Bureau of Labor Statistics), so compare to your sector rather than a single number [35]. A specific cross-industry value is [UNVERIFIED - confirm before use].

### M-26 GHG Emissions Intensity / Decarbonization Progress
- **Definition:** Operational greenhouse-gas emissions (Scope 1 and Scope 2) per unit of output, and progress toward the reduction target; the operational decarbonization measure (the COO owns the operational data; the CFO/Chief Sustainability Officer owns the external report).
- **Formula:** GHG intensity = (Scope 1 + Scope 2 emissions, in tonnes CO2-equivalent) / Unit of output (production volume, revenue, or floor area). Progress to target = (Baseline intensity - Current intensity) / (Baseline intensity - Target intensity).
- **Unit:** tCO2e per unit of output (progress in percent).
- **Data source:** energy and emissions accounting per GHG Protocol; operational meters and utility data [34].
- **Leading vs lagging:** lagging.
- **Typical range / benchmark:** measured and reported per the GHG Protocol Corporate Standard [34]; intensity is sector- and output-specific, so a universal value is [UNVERIFIED - confirm before use].

### M-27 EHS / Product-Safety Compliance and Findings
- **Definition:** The compliance rate and count of open findings across environment, health and safety, product-safety, and supply-chain due-diligence obligations; the compliance-execution measure for the EHS and product domain.
- **Formula:** Compliance rate = Requirements met (or audits passed) / Requirements in scope (or audits conducted). Open-findings count = number of unresolved findings, tracked with ageing and severity.
- **Unit:** percent (and count of open findings).
- **Data source:** EHS management system; audit and inspection records; due-diligence systems [6].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** an occupational-health-and-safety management system drives toward full conformance with legal and other requirements and timely corrective action [6]; a universal numeric target is [UNVERIFIED - confirm before use].

### M-28 Transformation / Portfolio Health
- **Definition:** A composite of on-time, on-budget, and benefits delivery across the transformation portfolio; the single roll-up of program-portfolio status for the Board.
- **Formula:** Portfolio health = a weighted composite (or RAG roll-up) of three components: schedule adherence (milestones met / milestones due), budget adherence (programs within budget tolerance / total), and benefits delivery (links to M-06). Each component is a ratio; the composite weighting is set by the PMO.
- **Unit:** percent or RAG (red / amber / green).
- **Data source:** program / portfolio management office (PMO) reporting; portfolio dashboards [18].
- **Leading vs lagging:** leading and lagging (schedule and budget lead; benefits delivery lags).
- **Typical range / benchmark:** read against a program and portfolio management standard rather than a universal pass rate [18]; a cross-industry benchmark is [UNVERIFIED - confirm before use].

### M-29 Regretted Operational Attrition
- **Definition:** Annualized voluntary loss of operational and frontline talent the organization wanted to keep; the retention-of-critical-capability measure (distinct from total turnover).
- **Formula:** Regretted attrition rate = Regretted voluntary leavers in the period (annualized) / Average headcount in the relevant population.
- **Unit:** percent per year.
- **Data source:** human-resources information system; leaver classification and exit data [41].
- **Leading vs lagging:** lagging (engagement, M-30, is the leading indicator).
- **Typical range / benchmark:** interpret against your labor market and operating context; turnover and skills churn are rising structurally per workforce research [41]. A universal benchmark is [UNVERIFIED - confirm before use].

### M-30 Employee Engagement / Safety-Culture Index
- **Definition:** Survey-based engagement and safety-culture score for the operational workforce; a leading indicator of both retention (ahead of M-29) and safety outcomes (ahead of M-25).
- **Formula:** Engagement / safety-culture index = composite survey score, typically the percent favorable across the relevant item set (favorable responses / total responses), or a normalized index; safety-culture items are scored separately and tracked as a leading safety measure.
- **Unit:** index (commonly percent favorable).
- **Data source:** engagement and safety-climate surveys; consultation and participation processes [6].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** an occupational-health-and-safety management system emphasises worker participation and a positive safety culture as leading indicators [6]; survey norms are provider-specific, so a universal score is [UNVERIFIED - confirm before use].

### M-31 Executive / Board Operating Confidence Index
- **Definition:** A structured Board, CEO, and CFO pulse on operating delivery and trust in the COO; the relationship and credibility measure for the COO-distinctive mandate.
- **Formula:** Operating confidence index = average of structured pulse-survey ratings from Board, CEO, and CFO respondents on defined dimensions (delivery reliability, candor, risk transparency, trust), normalized to a 0-100 scale.
- **Unit:** index, 0-100.
- **Data source:** structured Board / CEO / CFO pulse survey; governance feedback aligned to board-oversight guidance [39].
- **Leading vs lagging:** leading.
- **Typical range / benchmark:** no external benchmark exists for this internal instrument; track trend and the spread across respondents, informed by director risk-oversight guidance [39]. Any external comparison is [UNVERIFIED - confirm before use].

Load-bearing citations for Domain D: [6], [18], [34], [35], [39], [41].

## Worked examples (illustrative numbers; assumptions stated)

The following ten worked calculations use illustrative figures with explicit assumptions to demonstrate the arithmetic. They are not benchmarks.

**Example 1, OEE (M-08).** Assume a line with planned production time of 8 hours (480 minutes); 60 minutes lost to changeovers and breakdowns, so run time = 420 minutes. Ideal cycle time = 1.0 minute per unit; total count produced = 380 units; good count = 361 units.
- Availability = 420 / 480 = 0.875 (87.5%).
- Performance = (1.0 x 380) / 420 = 0.905 (90.5%).
- Quality = 361 / 380 = 0.950 (95.0%).
- OEE = 0.875 x 0.905 x 0.950 = 0.752, i.e. **75.2%**. The largest loss is availability, so changeover and breakdown reduction is the priority.

**Example 2, Cash Conversion Cycle (M-04).** Assume average inventory = 50 currency units, average accounts receivable = 40, average accounts payable = 30; cost of goods sold = 365 and revenue = 500 for the year.
- DIO = 50 / 365 x 365 = 50.0 days.
- DSO = 40 / 500 x 365 = 29.2 days.
- DPO = 30 / 365 x 365 = 30.0 days.
- CCC = 50.0 + 29.2 - 30.0 = **49.2 days** [1]. Cutting DIO by improving inventory turns is the fastest lever here.

**Example 3, OTIF and Perfect Order Rate (M-13).** Assume 10,000 orders: 9,400 on time, 9,600 in full, 9,300 both on time and in full; among those, 99% damage-free and 98% documented correctly.
- OTIF = 9,300 / 10,000 = **93.0%**.
- Perfect order rate (multiplicative) approximates 0.93 x 0.99 x 0.98 = 0.902, i.e. about **90.2%**. The perfect-order rate sits below OTIF because each added condition can only reduce it [1].

**Example 4, Rolled Throughput Yield (M-09).** Assume a four-step process with first-pass yields of 99%, 98%, 97%, and 95%.
- RTY = 0.99 x 0.98 x 0.97 x 0.95 = 0.894, i.e. **89.4%** [12]. Although each step looks healthy, only about 89 of every 100 units pass all four untouched, exposing hidden rework.

**Example 5, Cost-to-Serve (M-03).** Assume a customer segment incurs 1,200,000 currency units of fully loaded supply-chain, fulfillment, service, and allocated overhead cost and receives 80,000 orders in the year.
- Cost-to-serve per order = 1,200,000 / 80,000 = **15.0 currency units per order**. If that segment's average order margin is below 15.0, it is unprofitable to serve despite positive gross margin [42].

**Example 6, TRIR (M-25).** Assume 5 OSHA-recordable cases and 1,000,000 total hours worked in the year.
- TRIR = (5 x 200,000) / 1,000,000 = **1.0** recordable case per 200,000 hours [35]. Compare to the sector incidence rate, not a single universal target.

**Example 7, Benefits Realization Rate (M-06).** Assume a program's approved business case promised 20,000,000 currency units of annual benefit; finance validated 14,000,000 of realized benefit for the same scope.
- Benefits realization rate = 14,000,000 / 20,000,000 = **70.0%** [18]. The 30% shortfall is the gap between sanctioned and delivered value to investigate.

**Example 8, SG&A as % of Revenue (M-02).** Assume SG&A (operating expense, OpEx) of 90,000,000 currency units on revenue of 600,000,000.
- SG&A ratio = 90,000,000 / 600,000,000 = **15.0%** [43]. Read it against the process-cost peer quartile, and never cut it in a way that degrades quality (M-11, M-16) or safety (M-25).

**Example 9, Forecast Accuracy (M-17).** Assume three products with actuals of 100, 200, and 300 units and forecasts of 90, 210, and 330 units.
- Absolute percentage errors = |100-90|/100 = 10%; |200-210|/200 = 5%; |300-330|/300 = 10%.
- MAPE = (10% + 5% + 10%) / 3 = 8.33%; forecast accuracy = 1 - 0.0833 = **91.7%** [14]. Track bias separately, since the second and third items over-forecast.

**Example 10, Impact-Tolerance Attainment and RTO/RPO (M-22 / M-23).** Assume 12 important business services; under severe-but-plausible scenario testing, 10 stayed within their defined impact tolerances.
- Impact-tolerance attainment = 10 / 12 = **83.3%** [23]. For one failing service, RTO target = 4 hours but achieved restoration took 7 hours, and RPO target = 15 minutes but 60 minutes of data was lost (M-23) [4]; both gaps feed the remediation plan toward full attainment for in-scope services.

Load-bearing citations for the worked examples: [1], [11], [12], [14], [18], [23], [35], [42], [43].

=== MANIFEST ===
File: /home/guardantix/workspace/vaults/competency-framework/coo-framework/_scratch/section7.md
Sections covered: Section 7 (KPI/OKR and Formulas Library)
Competency IDs used: none (metrics referenced by competencies are mapped via kpi-registry.md; no C-IDs cited in this section)
KPI IDs referenced: M-01, M-02, M-03, M-04, M-05, M-06, M-07, M-08, M-09, M-10, M-11, M-12, M-13, M-14, M-15, M-16, M-17, M-18, M-19, M-20, M-21, M-22, M-23, M-24, M-25, M-26, M-27, M-28, M-29, M-30, M-31 (all 31)
New sources (cited inline as [NEW-n]; full entry Title | Publisher | URL | date | access 2026-05-30, or "none"): none
[UNVERIFIED] items: M-01 cross-industry operating-margin figure; M-02 single SG&A/process-cost percentage; M-03 universal cost-to-serve range; M-04 universal CCC target; M-05 cross-industry inventory-turns number; M-06 universal benefits-realization percentage; M-07 universal AOP-attainment range; M-08 the "85%" world-class OEE figure; M-09 universal first-pass/RTY target; M-10 cross-industry cycle-time figure; M-11 precise universal COPQ percentage; M-12 universal CI-savings percentage; M-13 universal OTIF/perfect-order target; M-14 universal "good" NPS/CSAT; M-15 universal SLA/XLA attainment target; M-16 universal complaint/escaped-defect target; M-17 universal forecast-accuracy number; M-18 universal supplier on-time target; M-19 universal straight-through-processing target; M-20 cross-industry loss-event benchmark; M-21 universal control-effectiveness target; M-22 "typical" impact-tolerance percentage; M-23 cross-industry RTO/RPO values; M-24 universal continuity test coverage/pass-rate target; M-25 specific cross-industry TRIR value; M-26 universal GHG-intensity value; M-27 universal EHS/product-safety compliance target; M-28 cross-industry portfolio-health benchmark; M-29 universal regretted-attrition benchmark; M-30 universal engagement/safety-culture score; M-31 external benchmark for the internal confidence index
Approx word count: 2450
