# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)

The single source of truth for metric identity. **24 metrics, IDs M-01 to M-24, contiguous,
no gaps.** Section 4 competency tables reference these by ID only and never redefine a
formula. **Section 8 (Agent E) expands each row** into full formula (numerator/denominator),
data source, typical range with citation where one exists, and at least five worked examples.
Each metric carries a maturity tag (Established / Emerging / Proxy): AI value metrics are
immature, so most are Emerging or Proxy. Do NOT invent new M-IDs; if a needed metric is
missing, flag it in the manifest.

| ID | Metric | One-line definition | Unit | Lead/Lag | Maturity | Primary competency |
|----|--------|---------------------|------|----------|----------|--------------------|
| M-01 | AI use-case-to-production conversion rate | Share of initiated AI use cases that reach sustained production (the anti-pilot-purgatory metric) | % | Leading | Emerging | C-02 |
| M-02 | AI value realized vs approved business cases | Realized AI benefits as a share of the benefits promised in approved business cases (benefits realization) | % | Lagging | Emerging | C-02 |
| M-03 | AI-attributable revenue or cost impact | Revenue uplift or cost reduction attributable to AI, net of run cost, against a stated baseline | currency | Lagging | Proxy | C-02 |
| M-04 | AI portfolio return / payback | Risk-adjusted return or payback period of the active AI investment book | ratio or months | Lagging | Proxy | C-02 |
| M-05 | AI adoption / active-usage rate | Share of target users actively using a deployed AI capability over a defined period | % | Leading | Emerging | C-13 |
| M-06 | Workflow integration depth | Share of targeted business workflows with AI embedded in production (not pilot) | % | Leading | Proxy | C-03 |
| M-07 | Eval pass rate against acceptance thresholds | Share of model or agent evaluations meeting the pre-set quality, safety and grounding thresholds | % | Leading | Emerging | C-05 |
| M-08 | Time-to-production for AI use cases | Elapsed time from approved AI use case to sustained production deployment | days | Leading | Emerging | C-06 |
| M-09 | Inference unit cost / cost-per-task | Fully loaded cost of AI per unit of business work (per task, per query, per resolved case); FinOps for AI | currency/task | Leading | Emerging | C-06 |
| M-10 | AI service availability and latency SLO attainment | Share of period in which AI services met their availability and latency service-level objectives | % | Lagging | Established | C-06 |
| M-11 | AI incident rate | Count of AI incidents (harmful or non-compliant outputs, model failures, safety events) per unit of usage or period | count/period | Lagging | Emerging | C-10 |
| M-12 | Data readiness score for AI | Composite readiness of data for targeted AI use cases (quality, lineage, access, labeling, unstructured-data readiness) | index 0-100 | Leading | Proxy | C-07 |
| M-13 | AI inventory coverage | Share of AI systems in use that are registered in the enterprise AI inventory/registry | % | Leading | Emerging | C-09 |
| M-14 | High-risk AI impact-assessment coverage | Share of high-risk AI systems with a completed and current impact assessment | % | Leading | Emerging | C-09 |
| M-15 | Model risk coverage | Share of in-scope models that are validated and under active monitoring | % | Leading | Emerging | C-10 |
| M-16 | Drift detection and remediation rate | Share of monitored models where performance drift is detected and remediated within target time | % | Leading | Emerging | C-10 |
| M-17 | Control conformance to AI framework | Share of applicable NIST AI RMF / ISO 42001 controls implemented and evidenced | % | Lagging | Emerging | C-09 |
| M-18 | Regulatory readiness coverage | Share of in-scope AI systems meeting their mapped regulatory obligations (e.g. EU AI Act provider/deployer duties) | % | Lagging | Emerging | C-09 |
| M-19 | AI security test coverage | Share of AI systems with current red-team / adversarial testing against the AI threat model | % | Leading | Emerging | C-11 |
| M-20 | AI security incident response time | Mean time to detect and respond to AI-specific security incidents (prompt injection, data poisoning, model exfiltration) | hours | Lagging | Proxy | C-11 |
| M-21 | AI literacy coverage | Share of the in-scope workforce that has completed role-appropriate AI literacy training (supports EU AI Act Article 4) | % | Leading | Emerging | C-12 |
| M-22 | AI talent fill and retention rate | Combined fill rate of priority AI roles and retention of critical AI talent over the period | % | Lagging | Proxy | C-12 |
| M-23 | AI tool user satisfaction | User-reported satisfaction or trust with deployed AI tools (survey index) | index 0-100 | Lagging | Proxy | C-13 |
| M-24 | Board and CEO confidence in the AI program | Board/CEO-reported confidence in AI governance and value delivery (a maturity signal, surveyed periodically) | index 0-100 | Lagging | Proxy | C-04 |

## Coverage check (every competency references >= 3 metrics; every metric is referenced)
C-01: M-01,02,03,04 | C-02: M-01,02,03,04 | C-03: M-05,06,07,08 | C-04: M-24,02,05,23 | C-05: M-07,08,10 | C-06: M-08,09,10,11 | C-07: M-12,13,14 | C-08: M-11,14,17 | C-09: M-13,14,17,18 | C-10: M-15,16,11 | C-11: M-19,20,11 | C-12: M-21,22,23 | C-13: M-05,23,21 | C-14: M-09,04,13,01.

## Suggested worked examples for Section 8 (Agent E picks at least 5)
M-01 use-case-to-production conversion (anti-pilot-purgatory); M-02 value realized vs business cases; M-05 adoption / active-usage; M-09 inference unit cost (FinOps for AI); M-14 high-risk AI impact-assessment coverage.
