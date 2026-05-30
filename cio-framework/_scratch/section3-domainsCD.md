### Domains C and D: Delivery, Operations, Sourcing, Governance, Risk and People

Domain C (Delivery, Operations and Sourcing) covers how technology actually ships, runs,
and is supplied: the delivery engine and engineering culture (C-09), the service that
keeps the enterprise running (C-10), and the partner ecosystem that extends internal
capacity (C-11). Domain D (Risk, Governance and People) covers the guardrails and the
human system: protecting and steadying the enterprise (C-12), holding decision rights and
regulatory posture (C-13), and building the workforce that delivers everything else
(C-14). Together these six competencies turn strategy and architecture into dependable,
governed, well-staffed execution.

KPIs are referenced by ID with a leading or lagging note; formulas live in Section 7 and
are never restated here. Operating-model pattern detail, spans, layers, and benchmarks
live in Section 9; the regulation catalogue lives in Section 10; both are cross-referenced
rather than repeated.

---

#### C-09 Delivery Operating Model and Engineering Culture

Definition: shape how IT is organized and delivers (the shift from project and
plan-build-run toward product and platform), agile and DevOps practice, and the
engineering culture that lifts throughput and quality. Two views coexist and a world-class
CIO chooses by context rather than dogma: the project and plan-build-run view (temporary
funding, fixed scope, work handed across plan, build, and run teams) and the product
operating model view (durable, funded teams that plan, build, and run their own slice).
State both, and the practical implication: projects suit bounded, one-time change, while a
product model suits long-lived capabilities where flow and ownership compound. Scaled-delivery
frameworks such as SAFe [12] and PMI Disciplined Agile [13] offer portfolio and product
structures to adapt selectively rather than adopt wholesale.

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs team-level agile or Kanban with visible work-in-progress limits; reports the DORA (DevOps, Four Keys) metrics [9] for owned teams and can state each definition; removes obvious bottlenecks in a single team's flow. |
| Advanced | Stands up durable product teams with stable funding and explicit ownership; introduces trunk-based development and CI/CD; uses DORA (DevOps, Four Keys) trends [9] to target the next constraint and retires at least one cross-team handoff per quarter. |
| Expert | Migrates the parts of the estate that fit from a project to a product operating model; aligns funding, architecture, and team topology (stream-aligned and platform teams); stands up platform engineering that measurably lowers team cognitive load; sustains elite DORA (DevOps, Four Keys) bands [9] across portfolios. |
| World-Class | The operating model is a stated competitive advantage and a talent draw; teams self-improve without central push; funding is governed by outcomes rather than output; the project versus product choice is made deliberately per initiative with evidence. Pattern trade-offs and benchmarks: see Section 9. |

Evidence signals: team-topology map, funding-model documentation, CI/CD adoption rate, a
working internal developer platform, value-stream maps, and live DORA (DevOps, Four Keys)
dashboards [9].

KPIs/OKRs: M-15 deployment frequency (leading), M-16 lead time for changes (leading), M-19
flow efficiency and throughput (leading), M-17 change failure rate (lagging), M-18
failed-deployment recovery time (lagging). An OKR pattern: raise M-15 and M-16 while
holding M-17 inside target, so speed does not buy instability.
Load-bearing citations: DORA (DevOps, Four Keys) Accelerate State of DevOps 2024, Google
Cloud, 2024, accessed 2026-05-29 [9].

Anti-patterns: relabeling projects as "products" while leaving funding and ownership
unchanged; using the DORA (DevOps, Four Keys) metrics [9] as individual performance
targets, which invites gaming; running a permanent "transformation" with no defined end
state.

Practice drill (30 to 60 days): pick one value stream, instrument the four keys weekly,
hold a fortnightly flow review, and remove one handoff per cycle.

Try this next week: trace one product's funding to a business outcome and pick a single
approval gate you can remove.

---

#### C-10 IT Service Management and Operational Excellence

Definition: run services reliably at a defined experience level (ITIL incident, problem,
and change practices [1], aligned to ISO/IEC 20000-1 [4]) with strong availability, fast
recovery, and both service-level and experience-level agreements. This competency weights
heavily toward run-the-business.

| Level | Observable behaviors |
|---|---|
| Practitioner | Operates incident, request, and change practices per ITIL 4 [1]; meets baseline SLAs; maintains a configuration record for critical services. |
| Advanced | Uses problem management to retire recurring incidents; adds experience-level agreements alongside SLAs; raises change success through change enablement; introduces service-level objectives and error-budget thinking (the SRE bridge to C-09). |
| Expert | Runs a service management system aligned to ISO/IEC 20000-1 [4]; operates proactively with observability and selective automation of detection and remediation; rehearses major-incident command; a continual-improvement register drives measurable availability and recovery gains. |
| World-Class | Services anticipate demand; self-healing and automated remediation are routine; experience-led agreements tie to business outcomes; unit cost of operations falls while availability holds top-quartile, evidenced in a board-visible reliability report. |

Evidence signals: service catalog, SLA and experience-level reports, problem records with
confirmed elimination, configuration accuracy checks, blameless post-incident reviews, and
availability and recovery trend lines.

KPIs/OKRs: M-20 service availability (lagging), M-21 SLA and XLA attainment (lagging), M-22
major incident rate and MTTR (lagging), M-23 ITSM change success rate (lagging). Because
all four are lagging, pair them with a leading operational counter (for example detection
lead time) inside the team's own OKRs.
Load-bearing citations: ITIL 4, PeopleCert (Axelos), current generation, accessed
2026-05-29 [1]; ISO/IEC 20000-1:2018, ISO/IEC, accessed 2026-05-29 [4].

Anti-patterns: SLA theater, where dashboards are green while users are unhappy;
blame-driven postmortems that suppress learning; a configuration database that is a stale
system of record rather than a trusted source.

Practice drill (30 to 60 days): hold blameless post-incident reviews for every SEV1 and
SEV2 for 60 days and track action-item closure to completion.

Try this next week: take the top recurring incident and open a problem record with a named
elimination owner.

---

#### C-11 Sourcing, Vendor and Ecosystem Management

Definition: architect and govern the sourcing mix (employees, managed services,
automation) and the partner ecosystem to realize contracted value and to manage
concentration and lock-in risk. Cost discipline weights toward run-the-business; ecosystem
partnering weights toward transform-the-business. Market and benchmark intelligence is
drawn from advisory sources such as the ISG Index [41].

| Level | Observable behaviors |
|---|---|
| Practitioner | Runs RFx and contracting to policy; tracks spend and baseline vendor SLAs; maintains a current vendor inventory. |
| Advanced | Builds category strategies; runs structured quarterly business reviews; writes contracts with service credits and outcome terms; manages renewals ahead of expiry; gains basic fourth-party visibility. |
| Expert | Forms strategic partnerships with co-innovation; balances the sourcing mix deliberately across employees, managed services, and automation; tracks realized value against the contracted case; actively manages concentration and lock-in (linked to C-12 resilience); calibrates against benchmarks such as the ISG Index [41]. |
| World-Class | The ecosystem is a source of speed and differentiation; vendors compete to bring innovation; the portfolio is resilient by provider and geographic diversity; exit and step-in rights are tested, not merely contracted. |

Evidence signals: vendor segmentation, a contract and obligations register, QBR records,
benchmark reports, documented realized value, and tested exit plans.

KPIs/OKRs: M-25 sourcing mix ratio (leading), M-06 cloud cost efficiency or waste percent
(leading), M-24 vendor performance attainment (lagging), M-01 IT spend as a percent of
revenue (lagging, shared with C-02 as a cost-intensity anchor).
Load-bearing citations: ISG Index, ISG (Information Services Group), quarterly, accessed
2026-05-29 [41].

Anti-patterns: awarding on lowest price while lifecycle cost rises; single-vendor lock-in
with no exit plan; "set and forget" contracts with no QBR governance.

Practice drill (30 to 60 days): take the top five vendors by spend and complete a one-page
risk and exit-readiness sheet for each.

Try this next week: identify your single largest concentration risk and write down its exit
trigger.

---

#### C-12 Cybersecurity, Technology Risk and Resilience

Definition: govern technology and cyber risk in partnership with the CISO (peer or report),
own business continuity and disaster recovery, and build operational resilience. This is a
governance and partnership competency referenced through NIST CSF 2.0 [17] and ISO/IEC
27001:2022 [18], not a security program re-derived here. It weights toward
run-the-business, while resilience is a board-level concern for both mandates. EU DORA
(Digital Operational Resilience Act) [25] obligations cross-reference C-13 and Section 10.

| Level | Observable behaviors |
|---|---|
| Practitioner | Understands the NIST CSF 2.0 functions including GOVERN [17]; supports the CISO; tracks coverage of key controls; holds a tested recovery runbook for critical services. |
| Advanced | Maintains a risk register tied to business impact; defines the ISO/IEC 27001:2022 ISMS scope with the CISO [18]; runs tabletop exercises; sets and tests RTO and RPO for tier-1 services; co-owns board risk reporting. |
| Expert | Runs an enterprise resilience program spanning continuity, recovery, and cyber, with scenario-based testing that includes third parties; quantifies risk in business terms; maps EU DORA [25] and other obligations (see Section 10); recovers tier-1 services within target under live test. |
| World-Class | Resilience is designed in, with continuity and failure testing run routinely; the board is risk-fluent; security enables speed through paved-road controls (linked to C-09); recovery from real disruption is demonstrated with minimal business impact. |

Evidence signals: risk register, CSF and ISMS posture reports, RTO and RPO test results,
tabletop and red-team findings, third-party resilience attestations, and a board risk pack.

KPIs/OKRs: M-28 security posture, cyber maturity plus critical-vulnerability remediation
time (leading), M-27 operational resilience, RTO and RPO attainment (lagging), M-26 audit
and regulatory findings (lagging, shared with C-13), M-20 service availability (lagging,
shared with C-10 as the reliability anchor).
Load-bearing citations: NIST CSF 2.0, NIST, 2024, accessed 2026-05-29 [17]; ISO/IEC
27001:2022, ISO/IEC, accessed 2026-05-29 [18]; EU DORA (Digital Operational Resilience
Act, Regulation (EU) 2022/2554), European Union, applies since 2025, accessed 2026-05-29
[25].

Anti-patterns: treating security as a CISO-only silo with no CIO ownership of risk
acceptance; recovery plans that are never tested under load; compliance-as-security, where
controls exist on paper only.

Practice drill (30 to 60 days): run one cross-functional tabletop covering a cyber event
and an outage, then convert findings into a tracked remediation list.

Try this next week: confirm the RTO and RPO for your single most critical service and the
date it was last tested.

---

#### C-13 Governance, Compliance and Regulatory Fluency

Definition: set IT governance, decision rights, and investment and portfolio
prioritization (informed by COBIT 2019 [2] and ISO/IEC 38500:2024 [3]), and stay fluent in
the regulations the CIO must operate under. Compliance weights toward run-the-business. The
specific regulations (EU AI Act, GDPR, EU DORA, NIS2, SEC, accessibility, residency) get
full sector and geography treatment in Section 10 and are cross-referenced here, not
catalogued.

| Level | Observable behaviors |
|---|---|
| Practitioner | Works within governance forums and policies; keeps decision logs; understands applicable obligations at a high level (see Section 10). |
| Advanced | Sets clear decision rights and investment governance per COBIT 2019 [2]; applies the ISO/IEC 38500:2024 Evaluate, Direct, Monitor principles to board oversight [3]; keeps the policy framework current; maintains audit-ready evidence. |
| Expert | Runs governance that accelerates rather than blocks, with risk-based tiered approvals; monitors regulatory change and maps it to controls (see Section 10); delivers clean audits; balances conformance and performance in the COBIT 2019 sense [2]. |
| World-Class | Governance is lightweight and trusted; the organization self-governs to principles; auditors and regulators treat the function as a reference; decisions are fast, transparent, and defensible. |

Evidence signals: enterprise-level decision rights and RACI (structural patterns sit in
C-09 and Section 9), investment-governance records, a policy register, audit results, and a
regulatory-change log mapped to controls.

KPIs/OKRs: M-14 AI governance coverage (leading, shared with C-08), M-26 audit and
regulatory findings (lagging), M-03 benefits realization rate (lagging, the value side of
investment governance), M-04 portfolio ROI or NPV (lagging).
Load-bearing citations: ISACA COBIT 2019, ISACA, current generation, accessed 2026-05-29
[2]; ISO/IEC 38500:2024, ISO/IEC, 3rd edition 2024, accessed 2026-05-29 [3].

Anti-patterns: governance theater, where forums rubber-stamp; shadow IT created by
approvals that are too slow; treating compliance as a one-time project rather than a
standing capability.

Practice drill (30 to 60 days): risk-tier and time-box your approval gates for 60 days and
measure decision latency before and after.

Try this next week: pick one slow approval path and define a delegated, risk-based fast lane
for it.

---

#### C-14 Talent, Culture and Org Design

Definition: build the workforce, skills, leadership bench, and culture (a SFIA 9 informed
skills strategy [6], plus succession, hiring, and engagement), and design the organization
to deliver the operating model. This competency is foundational to both mandates.
Structural operating-model patterns sit in C-09 and Section 9 and are cross-referenced
here.

| Level | Observable behaviors |
|---|---|
| Practitioner | Fills roles to job descriptions; tracks attrition and engagement; uses SFIA 9 [6] to define roles consistently. |
| Advanced | Maintains a skills inventory and gap analysis via SFIA 9 [6]; runs targeted hiring and upskilling; publishes career paths; manages engagement actively; plans succession for key roles. |
| Expert | Ties a workforce plan to strategy across build, buy, and borrow (linked to C-11 sourcing); shapes and measures culture deliberately; holds a deep leadership bench; aligns org design to the operating model (C-09) with healthy spans and layers (see Section 9). |
| World-Class | The function is a talent magnet with a strong, adaptive culture; internal mobility and reskilling run at scale; org redesigns are smooth and frequent; the leadership pipeline is self-sustaining. |

Evidence signals: a SFIA 9 based skills matrix [6], workforce and succession plans,
engagement and attrition trends, internal-mobility rate, representation data, and
leadership-bench depth.

KPIs/OKRs: M-30 critical-skills and succession coverage (leading), M-19 flow efficiency and
throughput (leading, shared with C-09 as the people-to-output link), M-29 engagement and
regretted attrition (lagging), M-24 vendor performance attainment (lagging, the borrow side
of the workforce mix, shared with C-11).
Load-bearing citations: SFIA 9, SFIA Foundation, October 2024, accessed 2026-05-29 [6].

Anti-patterns: hiring for headcount rather than capability; culture as a poster, where
stated values are not the lived behaviors; using reorganizations as a substitute for fixing
the operating model.

Practice drill (30 to 60 days): build a SFIA 9 skills heatmap [6] for one critical team,
then identify the top two gaps and a closure plan.

Try this next week: name your top single-point-of-failure role and start a succession
conversation.

=== MANIFEST ===
File: /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/section3-domainsCD.md
Sections covered: Section 3 Domains C+D (C-09..C-14)
Competency IDs used: C-09, C-10, C-11, C-12, C-13, C-14
KPI IDs referenced: M-15, M-16, M-17, M-18, M-19 (C-09); M-20, M-21, M-22, M-23 (C-10); M-25, M-06, M-24, M-01 (C-11); M-28, M-27, M-26, M-20 (C-12); M-14, M-26, M-03, M-04 (C-13); M-30, M-19, M-29, M-24 (C-14). All taken from each competency's "Primary KPI refs" line in competencies.md; none invented; no formulas redefined (Section 7 owns formulas).
New sources (cited [NEW-n]; full entry, or "none"): none. Cited only from sources.md within range [1] to [49]: ITIL 4 [1], COBIT 2019 [2], ISO/IEC 38500:2024 [3], ISO/IEC 20000-1 [4], SFIA 9 [6], DORA (DevOps, Four Keys) 2024 [9], NIST CSF 2.0 [17], ISO/IEC 27001:2022 [18], EU DORA [25], ISG Index [41].
[UNVERIFIED] items: none.
Approx word count: ~2,375 (Section 3 body, excluding this manifest)
