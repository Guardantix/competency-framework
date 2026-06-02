## 5) Assessment Rubric and Self-Diagnostics

This section gives you a portable way to score any of the fourteen competencies, re-weight by archetype, visualize the result, and turn gaps into a plan. It is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see Section 1).

### 5.1 The 0-4 proficiency scale (behavioral anchors)

Score each competency on a single 0-4 scale. The anchors below describe behavior, not credentials, and apply across all fourteen competencies. They map onto the Section 3 proficiency ladder so the two stay consistent: levels 2, 3, and 4 align to Advanced, Expert, and World-Class respectively.

- **0, Absent.** No evidence the competency is exercised. The work is delegated and unmonitored, avoided, or performed reactively with no deliberate method. The CTO cannot describe the current state in their own words and has no artifacts to point to.
- **1, Emerging (Practitioner).** Aware of the competency and acting on it case by case. Can name the relevant concepts and standards but applies them inconsistently and after the fact. Decisions are intuition-led, rarely documented, and not yet tied to outcomes. Roughly the Practitioner band in Section 3.
- **2, Established (Advanced).** A repeatable method is in place and used by default. The CTO produces the expected artifacts, references the right frameworks, and ties activity to leading indicators. Practice holds within their direct span but is not yet self-sustaining across the wider organization.
- **3, Strong (Expert).** The competency is systematized and measured. Leading and lagging metrics are tracked as a counterbalanced set, decision rights are clear, and the practice scales beyond the CTO's personal involvement. Outcomes are demonstrably improving and the CTO can explain trade-offs with evidence.
- **4, Exemplary (World-Class).** The competency is a durable organizational capability and, in several areas, a competitive advantage. It compounds without proportional cost, survives the CTO's absence, and can withstand external scrutiny (board, regulator, acquirer) with little scramble. The CTO sets practice others adopt.

Score against demonstrated behavior and artifacts, not aspiration. A half-step (for example 2.5) is acceptable when evidence is mixed; round down for board-facing summaries.

### 5.2 Weighted scoring and archetype re-weighting

Raw scores are not equally important. Weight each competency by how much it matters for the specific role, then compute a weighted average. Convert the archetypes.md emphasis bands to numeric weights:

| Emphasis (archetypes.md) | Weight |
|---|---|
| Very High | 1.00 |
| High | 0.75 |
| Medium | 0.50 |
| Low | 0.25 |

Procedure: (1) pick the archetype blend for the role (default: blended A-01 / A-02 / A-03, A-04 as modifier); (2) read each competency's emphasis from the archetypes.md weighting profile, blending across the chosen archetypes (average their weights); (3) multiply each 0-4 score by its weight; (4) divide the sum of weighted scores by the sum of weights. The result is a weighted proficiency on the same 0-4 scale, comparable across candidates or across time. Re-running the same scores under a different archetype blend (for example A-03-heavy for a technology-supports-the-business enterprise, or A-04-heavy for deep tech) re-ranks the gaps without re-scoring. Always state the blend used; the weights, not the scores, encode the calibration.

### 5.3 Heatmap template

Fill one row per competency. Weight comes from 5.2; Gap is Target minus Score.

| Competency | Score (0-4) | Weight | Weighted (Score x Weight) | Target | Gap |
|---|---|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | | | | | |
| C-02 R&D, Innovation and Emerging-Technology Management | | | | | |
| C-03 Technology Economics and Build-vs-Buy | | | | | |
| C-04 Enterprise and Software Architecture | | | | | |
| C-05 Product Engineering Leadership | | | | | |
| C-06 Software Delivery Performance and Engineering Excellence | | | | | |
| C-07 Data, AI/ML Engineering and Productization | | | | | |
| C-08 Platform and Infrastructure Engineering | | | | | |
| C-09 Technical Quality, Reliability and Security-by-Design | | | | | |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | | | | | |
| C-11 Engineering Organization Design and Operating Model | | | | | |
| C-12 Engineering Talent, Culture and Leadership Bench | | | | | |
| C-13 Technology Governance, Risk and Responsible AI | | | | | |
| C-14 Stakeholder Influence and Executive Communication | | | | | |
| **Weighted average** | | | | | |

Read the heatmap as a set, not a leaderboard. The priorities are the largest Gap times Weight cells, not the lowest raw scores.

### 5.4 Gap-to-goal plan template

For each high-priority gap, complete one block:

| Field | Entry |
|---|---|
| Competency (C-ID) | |
| Current level (0-4) and evidence | |
| Target level (0-4) and why this role needs it (archetype weight) | |
| One level-up behavior to install | |
| 30-60 day practice drill (from Section 3) | |
| Leading metric to move (M-ID) | |
| Lagging metric to confirm (M-ID) | |
| Owner, partner (CIO/CISO/CDO where relevant), review date | |

Sequence by weighted gap, cap work in progress at two or three competencies at once, and re-score on a fixed cadence (quarterly is typical at scaleup).

### 5.5 Artifacts to review (evidence checklist)

Scores are only as credible as the artifacts behind them. Request and inspect:

- **Technology strategy and multi-horizon roadmap** (technology radar, North-star architecture, bet ledger with kill criteria).
- **Architecture decision records (ADRs) and fitness-function reports** (architecture pass rates, technical-debt and modernization plans).
- **Delivery and reliability dashboards** (DORA (DevOps, Four Keys) metrics, DX Core 4, SLO and error-budget reports).
- **Technical-debt and modernization plans** (debt ratio trend, remediation roadmap, decommissioning schedule).
- **Platform adoption reports** (internal developer platform adoption, CNCF platform-maturity self-assessment).
- **Board and CEO/CPO decks** (technology narrative tied to business outcomes; roadmap say-do tracking).
- **Talent and skills plans** (leveling matrix, SFIA-informed skills coverage, succession and bench map).
- **Build-vs-buy and technology due-diligence memos** (economics, supply-chain and IP posture, vendor and open-source decisions).

Cross-check what the artifacts claim against the heatmap scores; unsupported scores drop a level.

Load-bearing sources: [dora-2025], [dora-dev], [dx-core-4], [google-sre], [sfia-9].

## 6) Interview / Reflection Question Bank

*(competencies C-01 to C-07; C-08 to C-14 continue in the next file)*

Use these as an interview guide for hiring, a 360 prompt set, or a self-reflection log. Each competency carries five questions (behavioral, situational, and case prompts mixed), then what a great answer includes, red-flag answers, and the evidence portfolio to request. Listen for behavior and artifacts, not vocabulary.

#### C-01 Technology Vision, Strategy and Bets

1. Walk me through a multi-horizon technology strategy you authored. How did you decide where to place bets and where to kill them? (behavioral)
2. Your CEO wants to commit publicly to a major platform direction next quarter; you think the evidence is thin. How do you handle it? (situational)
3. Case: a competitor ships a feature on an architecture you deliberately did not pursue. Walk me through your reassessment. (case)
4. Tell me about a bet you killed. What was the kill criterion, and who disagreed? (behavioral)
5. How do you fold differentiation and IP into strategy rather than treating it as a legal afterthought? (situational)

**What a great answer includes.** A defensible method for multi-horizon allocation; explicit, pre-committed kill criteria rather than sunk-cost persistence; a North-star architecture the strategy serves; build-vs-buy-vs-partner reasoning grounded in economics; differentiation framed as a moat. Strong answers cite leading signals (M-26 Innovation Portfolio Yield, leading) and tie bets to value (M-18 Technology-Bet ROI, lagging; M-15 R&D Spend as percent of Revenue, lagging) and to M-25 Time-to-Market (lagging).

**Red-flag answers.** Strategy as a tool list or a vendor roadmap; no bet ever killed; "we follow the market"; conflating a roadmap with a strategy; differentiation reduced to "we move fast." Inability to name a single explicit kill criterion is the strongest red flag.

**Evidence portfolio to request.** Technology radar, North-star architecture diagram, a bet ledger with stated hypotheses and kill criteria, and one post-mortem on a killed bet.

*Archetype note.* A-02 answers lead with narrative, ecosystem, and external signal; A-04 answers lead with TRL progression and IP defensibility; A-01 answers lead with how the strategy translates into shippable product.

#### C-02 R&D, Innovation and Emerging-Technology Management

1. How do you run an innovation portfolio so experiments either graduate or die cleanly? (behavioral)
2. Describe your horizon-scanning process. How does a signal become a funded experiment? (situational)
3. Case: a promising prototype is at low technology readiness but sales is already selling it. What do you do? (case)
4. Tell me about an emerging technology you chose not to adopt, and how that aged. (behavioral)
5. How do you size and protect R&D investment when the business is under cost pressure? (situational)

**What a great answer includes.** A staged experimentation model with explicit graduation and exit gates; horizon scanning that feeds a managed pipeline rather than ad hoc enthusiasm; for deep tech, fluent use of Technology Readiness Levels and systems-engineering discipline; honest "no-go" decisions. Strong answers reference M-26 Innovation Portfolio Yield (leading and lagging) and M-27 AI/ML Model Lifecycle Velocity (leading), with M-15 and M-18 (both lagging) framing the investment case.

**Red-flag answers.** Innovation as a perpetual lab with no graduation path; chasing every trend; no method for retiring dead experiments; selling capability that is nowhere near production-ready without flagging the gap.

**Evidence portfolio to request.** An experiment or innovation pipeline with stage gates, a horizon-scanning artifact (radar or watchlist), TRL assessments where deep tech applies, and one example of a graduated experiment plus one retired cleanly.

*Archetype note.* A-04 weights this very high and should show TRL rigor and applied-science depth; A-02 should show ecosystem and trend synthesis; A-03 typically weights it lighter and should at least show disciplined evaluation of operational tech.

#### C-03 Technology Economics and Build-vs-Buy

1. Walk me through a build-vs-buy decision you owned end to end. (behavioral)
2. How do you manage cloud unit economics with the CFO and the FinOps partnership? (situational)
3. Case: cloud spend is up forty percent year on year while revenue grew ten percent. Diagnose and act. (case)
4. How do you decide what engineering cost to capitalize versus expense, and why does it matter? (behavioral)
5. How do you express the ROI of a technology bet to a CFO who distrusts engineering estimates? (situational)

**What a great answer includes.** Total-cost-of-ownership reasoning including opportunity cost and switching cost, not just sticker price; cloud cost normalized to a business unit (M-14 Cloud Unit Cost, lagging); fluency on software capitalization (M-16, lagging) and its capex/opex consequences; technical-debt cost framed as a financial liability (M-17, lagging); R&D intensity benchmarking (M-15, lagging) and bet payoff (M-18, lagging). The best answers speak the CFO's language without losing engineering truth.

**Red-flag answers.** Build-everything or buy-everything as a reflex; cloud cost discussed only in absolute dollars with no unit denominator; no view on capitalization; treating technical debt as an engineering inconvenience rather than a balance-sheet item.

**Evidence portfolio to request.** A build-vs-buy memo, a cloud unit-economics dashboard, the capitalization policy and how it is applied, and a technical-debt register with cost estimates.

*Archetype note.* A-01 and A-03 weight this high and should show operational cost discipline; A-02 should at least connect economics to strategic narrative; the CFO partnership intensity rises at scaleup.

#### C-04 Enterprise and Software Architecture

1. How do you keep architecture evolvable rather than letting it ossify? (behavioral)
2. Describe how you use fitness functions to govern architecture without slowing teams. (situational)
3. Case: a critical system is a monolith blocking delivery; the team wants a full rewrite. What is your move? (case)
4. Tell me about a time you let technical debt accumulate deliberately, and how you tracked the bill. (behavioral)
5. How do you decide what to standardize centrally versus leave to team autonomy? (situational)

**What a great answer includes.** Disambiguation of architecture senses (enterprise, solution, software) per house style; evolutionary architecture with automated fitness functions (M-19 Architecture Fitness-Function Pass Rate, leading); deliberate, tracked technical-debt management (M-17, lagging) tied to escaped-defect and rework signals (M-10, lagging) and reliability (M-09 SLO Attainment, leading and lagging); standards and interoperability framed as enablers. Strong answers reject reflexive rewrites in favor of incremental modernization with measurable gates.

**Red-flag answers.** Architecture as a static diagram or an ivory-tower review board; "rewrite it all" as the default; no fitness functions or any automated architectural guardrail; debt that is acknowledged but never quantified or scheduled.

**Evidence portfolio to request.** ADRs, a fitness-function report with pass rates, a technical-debt register with a modernization plan, and an architecture description consistent with a recognized notation (C4, arc42, or 42010).

*Archetype note.* A-01, A-03, and A-04 all weight this high; A-04 should show standards and safety-regime fluency where the domain demands it; A-03 should connect architecture to reliability and platform decisions.

#### C-05 Product Engineering Leadership

1. Describe your working partnership with the CPO. Where does your authority end and theirs begin? (behavioral)
2. How do you balance shipping speed against product quality and craft? (situational)
3. Case: time-to-market is slipping and the CPO blames engineering; engineers blame shifting requirements. Diagnose. (case)
4. Tell me about a launch that taught you the most about product engineering. (behavioral)
5. How do you keep engineers connected to the customer and the "why" of the product? (situational)

**What a great answer includes.** A genuine CPO partnership with clear, non-defensive decision rights; speed and quality treated as joint outcomes, not a trade war; time-to-market (M-25, lagging) and delivery throughput (M-01 Deployment Frequency, leading; M-02 Lead Time for Changes, leading) read alongside developer experience (M-07 DXI, leading) and the share of time spent on new value (M-08 Percent Time on New Capabilities, lagging). The best answers show empowered teams owning outcomes, not feature factories shipping output.

**Red-flag answers.** Engineering as an order-taking function downstream of product; "quality versus speed" framed as a zero-sum fight; no shared metrics with product; customers and the product "why" absent from how engineers spend their week.

**Evidence portfolio to request.** A product operating-model description, shared product-and-engineering OKRs, a time-to-market trend, and a recent launch retrospective.

*Archetype note.* A-01 weights this very highest and should anchor the whole answer in product ownership; A-02 and A-03 weight it medium and should at least show a credible CPO partnership rather than ownership.

#### C-06 Software Delivery Performance and Engineering Excellence

1. How do you measure delivery performance without inviting gaming? (behavioral)
2. Walk me through how you improved a struggling delivery pipeline. (situational)
3. Case: deployment frequency is high but change failure rate is climbing, and AI-assisted coding was just rolled out. Diagnose. (case)
4. Tell me about a quality or reliability regression you caught early because of how you instrument delivery. (behavioral)
5. How do you read developer-productivity metrics for a leadership audience without misleading them? (situational)

**What a great answer includes.** DORA (DevOps, Four Keys) and DX Core 4 used as a counterbalanced set with explicit Goodhart caution: M-01 Deployment Frequency (leading) and M-02 Lead Time for Changes (leading) read against M-03 Change Failure Rate (lagging) and M-04 Failed-Deployment Recovery Time (lagging), with M-06 Diffs per Engineer (leading) never read alone. Awareness of the 2025 DORA finding that AI amplifies throughput while correlating with more instability and rework is a strong positive signal.

**Red-flag answers.** A single "productivity number" (lines, diffs, or velocity points) used as a verdict; speed celebrated while failure rate and recovery time are ignored; metrics weaponized against individuals; no recognition that AI assistance can raise throughput and instability together.

**Evidence portfolio to request.** A DORA and DX Core 4 dashboard, a CI/CD and test-strategy overview, an example of a metric-driven improvement, and evidence the metrics are read as a set.

*Archetype note.* A-01 and A-03 weight this very high and high respectively and should own it directly; A-02 weights it low and should at minimum avoid metric naivety in front of the board.

#### C-07 Data, AI/ML Engineering and Productization

1. How do you take a model from prototype to a reliable, monitored production capability? (behavioral)
2. Describe your data platform and MLOps approach and how it serves product teams. (situational)
3. Case: a generative-AI feature performs well in demos but hallucinates in production. Walk me through your response. (case)
4. Tell me about an AI product bet, including how you bounded model risk. (behavioral)
5. Where does your ownership stop and the CDO/CAIO partnership begin? (situational)

**What a great answer includes.** A real model lifecycle with evaluations, monitoring, and rollback (M-27 AI/ML Model Lifecycle Velocity, leading); a data platform that reduces friction for product teams; AI product strategy tied to value and unit cost (M-25 Time-to-Market, lagging; M-14 Cloud Unit Cost, lagging); model risk handled with evals and documented coverage (M-28 AI Governance Coverage, leading, with governance itself living in C-13). The best answers draw a clean boundary with the CDO/CAIO: the CTO owns engineering productization, the partner owns enterprise data and AI governance, and at seed stage the CTO absorbs both.

**Red-flag answers.** AI as demo-ware with no evaluation harness, monitoring, or rollback; no data-platform foundation under the models; model risk hand-waved; no clear CDO/CAIO boundary; chasing generative or agentic features with no view of unit cost or reliability.

**Evidence portfolio to request.** An MLOps pipeline description, model cards and evaluation reports, a data-platform architecture, and an AI product roadmap with risk tiers and the CDO/CAIO partnership boundary in writing.

*Archetype note.* A-01, A-02, and A-04 weight this high; A-04 should show research and model depth; A-02 should connect AI to strategy and narrative; all should keep governance referenced to C-13 rather than re-derived here.

#### C-08 Platform and Infrastructure Engineering

1. (Behavioral) Walk me through a time you stood up or overhauled an internal developer platform. What did adoption look like 90 days in, and how did you measure it?
2. (Situational) Three teams each run their own bespoke deployment pipeline. You want a paved road without grinding delivery to a halt. What is your sequence?
3. (Case) We are single-cloud today and the board is asking about resilience and lock-in. Sketch how you would decide whether multi-cloud or hybrid is worth the cost.
4. (Behavioral) Describe a reliability or capacity failure you owned. What did the infrastructure-as-code and SRE posture look like before versus after?
5. (Situational) Cloud spend is rising faster than revenue. Where do you look first, and what do you change without hurting reliability?

**What a great answer includes.** Treats the platform as a product with internal customers, an explicit service posture, and an adoption mandate rather than a mandate to migrate (Team Topologies platform team, X-as-a-Service [team-topologies]). References CNCF platform maturity aspects and levels [cncf-platform-maturity], infrastructure as code, and SRE primitives (SLOs, error budgets, toil [google-sre]). Connects to M-20 platform adoption rate (leading) and M-21 onboarding time-to-first-commit (leading) as evidence the road is paved, and M-09 SLO attainment (leading and lagging) plus M-14 cloud unit cost (lagging) as the reliability and economics counterweights. On cost, names FinOps as a partnership and normalizes spend to a business unit, not absolute dollars [finops-framework].

**Red-flag answers.** Platform as a top-down rewrite with no adoption measure; multi-cloud chosen for resume value rather than a named risk; cost cut by throttling reliability; "platform" used as a bare term across cloud substrate, internal developer platform, and platform business model without distinguishing them (style.md jargon discipline).

**Evidence portfolio to request.** Platform maturity self-assessment, adoption curve by eligible team, IaC coverage, SLO dashboards with error-budget burn, and a cloud unit-economics trend.

*Archetype note.* This is the home competency for A-03 (Very High); A-01 cares about it as a delivery multiplier (Medium); A-02 weights it lightly and should be able to delegate convincingly.

#### C-09 Technical Quality, Reliability and Security-by-Design

1. (Behavioral) Tell me about a major production incident on your watch. What did the blameless postmortem change, structurally, not just the one fix?
2. (Situational) Security wants a hard gate in the pipeline; product wants to ship Friday. How do you resolve it without theater on either side?
3. (Case) You inherit a codebase with no SLOs, sporadic testing, and an unknown dependency tree. What are your first three reliability and security moves?
4. (Behavioral) Describe how you embedded security into the SDLC rather than bolting it on. What did developers actually do differently?
5. (Situational) A critical vulnerability lands in a widely used dependency. Walk me through the first 24 hours.

**What a great answer includes.** Reliability framed as engineered, not heroic: SLOs and error budgets governing release pace [google-sre], M-09 SLO attainment and M-04 failed-deployment recovery time as the operational pair, M-11 incident frequency and M-10 escaped-defect and rework rate as quality lag. Security-by-design owned in the product and SDLC (NIST SSDF practice groups [nist-ssdf], SLSA build provenance [slsa], OpenSSF Scorecard [openssf-scorecard]) with the broad security program named as a CISO partnership. Tracks M-12 critical-vulnerability remediation time (leading) and M-13 supply-chain integrity (leading: SBOM coverage, SLSA level, Scorecard). A strong vulnerability answer assumes an SBOM already exists [sbom-standards] so blast radius is known in minutes, not days.

**Red-flag answers.** MTTR worship with no error-budget discipline; security gates that the team routes around; postmortems that name a person, not a system; claiming to own the whole security program rather than security-by-design plus a CISO partnership (calibration boundary).

**Evidence portfolio to request.** SLO and error-budget reports, incident and postmortem records with structural actions closed, secure-pipeline configuration, SBOM and Scorecard outputs, and a remediation-SLA attainment trend.

*Archetype note.* Very High for A-03, High for A-01 and A-04; A-02 weights it Low and should partner rather than perform here.

#### C-10 Sourcing, Vendor, Open Source and Ecosystem

1. (Behavioral) Describe your most consequential build-versus-buy-versus-partner decision. What did you get right, and what would you redo?
2. (Situational) Engineering wants to adopt a fast-moving open-source project at the core of the product. How do you decide, and how do you de-risk it?
3. (Case) Run me through technology due diligence on a target you would acquire: what would make you walk away?
4. (Behavioral) Tell me about a vendor relationship you renegotiated or exited. What leverage did you build beforehand?
5. (Situational) Legal flags license risk in your dependency tree the week before a fundraise. What do you do?

**What a great answer includes.** Sourcing as portfolio economics, not procurement: M-18 technology-bet ROI and M-14 cloud unit cost (both lagging) framing the decision, M-13 supply-chain integrity (leading) governing what enters the estate. Open-source strategy with an OSPO posture, contribution as well as consumption, and supply-chain integrity via SBOM, SLSA, and Scorecard [slsa][openssf-scorecard][sbom-standards]. Due diligence that probes architecture debt, key-person risk, license exposure, and security posture, not just feature lists. License risk handled as a continuous engineered control, not a fire drill.

**Red-flag answers.** Buy decisions justified only by upfront price with no exit cost or lock-in analysis; open source treated as free with no provenance or maintenance plan; vendor lock-in entered with no leverage or exit; license risk discovered, not monitored.

**Evidence portfolio to request.** A build-versus-buy decision log with stated assumptions and outcomes, an OSPO policy and contribution record, SBOM and license-scan coverage, vendor scorecards, and a due-diligence template with go and no-go criteria.

*Archetype note.* High for A-02 (ecosystem) and A-03 (vendor and operations); Medium for A-01 and A-04. Deep-tech A-04 leans on the IP and partner-ecosystem angle.

#### C-11 Engineering Organization Design and Operating Model

1. (Behavioral) Describe a reorganization you led. Did you start from the org chart or the architecture, and what happened?
2. (Situational) Cross-team dependencies are throttling delivery. How do you redraw boundaries without a disruptive big-bang reorg?
3. (Case) We are going from 30 to 120 engineers in a year. Design the operating model you would grow into.
4. (Behavioral) Tell me about a stream-aligned team you overloaded. How did you detect the cognitive-load ceiling and recover?
5. (Situational) Two senior leaders both claim ownership of a critical platform. How do you resolve decision rights?

**What a great answer includes.** Conway's Law used deliberately as a design lever (inverse Conway maneuver) [conways-law], boundaries set by Team Topologies team types and interaction modes with explicit cognitive-load limits [team-topologies], and a product operating model where teams own outcomes [product-operating-model]. Reorgs sequenced to architecture seams. Metrics: M-07 DXI and M-20 platform adoption (leading), M-25 time-to-market and M-22 regretted attrition (lagging) as the counterbalanced confirmation that the design compounds. Operating-model patterns cross-reference Section 9 rather than being recited.

**Red-flag answers.** Reorg on the chart while ignoring architecture seams; standing up a platform team with no service posture; overloading stream-aligned teams; ownership disputes resolved by politics rather than written decision rights.

**Evidence portfolio to request.** A team-topology map with ownership and interaction modes, a written operating-model definition (decision rights, funding, planning cadence), dependency-count trends, and DXI by team through a growth period.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04.

#### C-12 Engineering Talent, Culture and Leadership Bench

1. (Behavioral) Tell me about your strongest engineer who did not want to manage. How did you grow and retain them?
2. (Situational) Regretted attrition just spiked in one group. Diagnose it: where do you look first?
3. (Case) Map the critical skills you would need 12 months out and how you would close the largest gap.
4. (Behavioral) Describe building a leadership bench. Who did you develop, and how deep was your succession when you left?
5. (Situational) You must cut hiring 30 percent but protect growth. What do you protect, and what do you cut?

**What a great answer includes.** Parallel staff-plus and management tracks so senior individual contributors advance without managing [larson-staff-engineer][fournier-managers-path], calibrated leveling, and an SFIA-informed critical-skills map [sfia-9]. Developer experience treated as a retention lever, not only a delivery lever [dx-core-4]. Metrics: M-24 succession and bench coverage, M-21 onboarding time-to-first-commit, and M-07 DXI (leading); M-22 regretted attrition and M-23 talent density and critical-skills coverage (lagging). Attrition diagnosed as a leadership and DevEx problem, with named causes, not blamed on the market.

**Red-flag answers.** A management-only ladder; hero dependence with no successor; attrition explained away by "the market"; hiring cuts that gut the bench or the platform that protects everyone else's velocity.

**Evidence portfolio to request.** A calibrated leveling matrix and published staff-plus track, an SFIA-mapped skills inventory with named gaps, a succession map with ready-now and ready-later successors, and attrition-by-cause and onboarding-time trends.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04. At seed stage the CTO hires personally and the bench is thin.

#### C-13 Technology Governance, Risk and Responsible AI

1. (Behavioral) Describe a governance forum you built that engineers respected rather than routed around. What gave it teeth?
2. (Situational) Sales wants to ship an AI feature that makes high-stakes decisions about customers. What must be true first?
3. (Case) An enterprise buyer demands evidence of responsible-AI and supply-chain controls. What can you show today, and what is missing?
4. (Behavioral) Tell me about a technical risk you escalated to the board. How did you frame it?
5. (Situational) New regulation lands with phased deadlines. How do you turn it into an engineered control set, not a legal sign-off?

**What a great answer includes.** A control backbone (NIST CSF 2.0 with the Govern function [nist-csf-2]) and the NIST AI RMF functions applied to AI systems with model cards and evals for generative AI [nist-ai-rmf][nist-ai-rmf-genai], ideally with ISO/IEC 42001 management-system discipline [iso-42001] and a control map against applicable regimes (EU AI Act phased obligations [eu-ai-act]). Metrics: M-28 AI governance coverage, M-29 regulatory and compliance readiness, M-12 vulnerability remediation time, and M-13 supply-chain integrity, all leading. Governance that accelerates delivery, with CIO, CISO, and CAIO partnership boundaries named in writing.

**Red-flag answers.** Governance theater with forums but no decision rights; bolt-on AI governance with no evals or model cards; regulation treated as one-time legal sign-off; claiming sole ownership of enterprise AI and security governance rather than the partnership model.

**Evidence portfolio to request.** A governance charter with decision rights and escalation, an AI system inventory with risk tiers, model cards, and evals, a control-coverage map against applicable regimes, and remediation-SLA attainment.

*Archetype note.* High for A-02, A-03, and A-04; Medium for A-01. Exposure rises for regulated-sector and EU-facing companies regardless of archetype.

#### C-14 Stakeholder Influence and Executive Communication

1. (Behavioral) Tell me about a time you changed the board's mind on a technology bet. What evidence moved them?
2. (Situational) The CFO sees engineering as a cost center. How do you reframe the conversation in one meeting?
3. (Case) Translate your current platform reliability work into a board narrative the CEO can carry to investors.
4. (Behavioral) Describe a roadmap commitment you had to renegotiate. How did you protect your say-do ratio?
5. (Situational) A flagship launch will slip a quarter. How and when do you tell the board?

**What a great answer includes.** Technology framed as business outcomes for the CEO, board, CPO, and CFO, with a defensible roadmap say-do ratio. Metrics: M-30 executive technology confidence index and M-31 roadmap commitment reliability (leading), M-32 external technology influence and DevRel reach and M-26 innovation portfolio yield (lagging and leading) as confirmation influence converts to outcomes [spencer-stuart-tech-board-index]. For A-02, a deliberate external-influence and developer-relations posture (community, standards, field engagement) [github-octoverse]; for A-04, an IP and differentiation narrative usable in diligence [ip-strategy].

**Red-flag answers.** Board updates in engineering detail rather than business outcomes; over-committing the roadmap to please peers, then eroding say-do; chasing external visibility while internal delivery confidence falls; surfacing a slip late rather than early.

**Evidence portfolio to request.** A board-ready technology narrative tied to outcomes, a tracked say-do ratio, an executive technology confidence pulse trend, external-reach evidence (talks, contributions, standards roles, references), and a written differentiation and IP story.

*Archetype note.* Very High for A-02 (owns the narrative and ecosystem), High for A-01 and A-04, Medium for A-03. External-influence modifier weights Very High for A-02; the IP narrative weights Very High for A-04.

---

## 7) KPI/OKR and Formulas Library

This section is the single source of truth for every metric ID (M-ID) referenced anywhere in this report. Section 3 references metrics by M-ID only and never redefines them. Each M-ID below carries a stable identifier, name, definition, formula, unit, operational data source, a leading-versus-lagging tag, and a typical range with citation where one exists. The leading/lagging tags are carried verbatim from the locked kpi-registry; some metrics legitimately serve as both (for example M-09 and M-26).

A note on the "Typical range" column. The master source registry documents the structure of recognized frameworks (DORA, SPACE, DevEx, DX Core 4, SRE, FinOps, NIST, and others); it does not contain numeric benchmark thresholds. The widely quoted DORA Elite/High/Medium/Low performance tiers (for example "lead time under one hour") were dropped in the 2025 DORA edition, which reframed around AI-assisted software development and seven team archetypes ([dora-2025]). For that reason most ranges below are tagged [UNVERIFIED - confirm before use]: state your own current, locally relevant target at cite-time rather than importing a remembered industry number. The exceptions are the few metrics backed by the DX Core 4 2024 benchmark release (M-03, M-06, M-08), which carry verified 2024 figures ([dx-core-4-benchmarks]). Definitions and formulas, by contrast, trace cleanly to the framework sources.

### Goodhart's Law caution (read before using any single metric)

When a measure becomes a target, it ceases to be a good measure. This applies most sharply to the developer-productivity and delivery metrics (M-01 through M-08). A single number such as deploys per week, diffs per engineer, or change failure rate invites gaming: engineers optimize the metric rather than the outcome the metric was meant to approximate. The discipline is to read these as a counterbalanced set, never as isolated targets. Pair throughput (M-01, M-06) with quality (M-03, M-10) and experience (M-07); pair speed (M-02, M-25) with stability (M-04, M-09). The DX Core 4 model is explicitly constructed this way, unifying DORA, SPACE, and DevEx so that speed, quality, effectiveness, and impact are read together ([dx-core-4][space-framework]). Treat any single-number developer-productivity claim, especially one used for individual performance management, as a misuse.

### Delivery (DORA (DevOps, Four Keys) plus DX Core 4 throughput)

These are DORA (DevOps, Four Keys) delivery metrics and DX Core 4 throughput proxies. Read as a counterbalanced set per the Goodhart caution above.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-01 | Deployment Frequency | How often the org successfully releases to production ([dora-dev]). | Count of successful production deployments / time window | deploys / time | CI/CD pipeline plus deployment/release tooling | L | [UNVERIFIED - confirm before use]; 2025 DORA dropped the Elite/High tiers ([dora-2025]) |
| M-02 | Lead Time for Changes | Time from code committed to that change running in production ([dora-dev]). | Median or P50 of (production-release timestamp - commit timestamp) across changes in window | hours / days | VCS commit data joined to CI/CD deploy events | L | [UNVERIFIED - confirm before use] ([dora-2025]) |
| M-03 | Change Failure Rate | Share of deployments that cause a production failure requiring remediation (hotfix, rollback, patch) ([dora-dev][dx-core-4]). | Failed deployments / total deployments x 100 | % | CI/CD deploy log joined to incident/rollback tracker | Lag | Mean 2.8% to 4.6% across demographic groups, 2024 ([dx-core-4-benchmarks]); 2025 DORA dropped the Elite/High tiers ([dora-2025]) |
| M-04 | Failed-Deployment Recovery Time | Time to restore service after a failed deployment (formerly MTTR) ([dora-dev]). | Median of (service-restored timestamp - failure-detected timestamp) across failed deployments | hours | Incident tracker plus deploy log | Lag | [UNVERIFIED - confirm before use] ([dora-2025]) |
| M-05 | Reliability / Operational Performance | Degree to which the service meets its reliability targets; the DORA fifth metric ([dora-dev]). | Composite of SLO attainment (see M-09) and availability against target | % / composite | SLO/monitoring platform | Lag | [UNVERIFIED - confirm before use] |
| M-06 | Diffs (PRs) per Engineer | Throughput proxy: merged changes per engineer per period; DX Core 4 speed dimension ([dx-core-4]). | Merged pull requests in window / active engineers / weeks | diffs / eng / wk | VCS / code-review platform plus HRIS headcount | L | Top quartile 4.3 (small/medium tech) and 3.3 (large non-tech) per eng per week, 2024; use P75 as target ([dx-core-4-benchmarks]) |
| M-25 | Time-to-Market | Idea-to-production cycle time for a meaningful capability ([dx-core-4]). | Production-launch date - idea/commit-to-build date, for a defined capability | days / weeks | Product/portfolio tracker joined to release tooling | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [dora-dev], [dx-core-4], [dora-2025], [space-framework].

### Reliability and Quality

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-07 | Developer Experience Index (DXI) | 14-item survey score of friction and experience; DX Core 4 effectiveness, SPACE satisfaction, DevEx ([dx-core-4][space-framework][devex-framework]). | Normalized aggregate of 14 survey items rescaled to 0-100 | index 0-100 | Developer survey instrument (DXI) | L | [UNVERIFIED - confirm before use] |
| M-08 | Percent Time on New Capabilities | Share of engineering time on new value versus maintenance; DX Core 4 impact ([dx-core-4]). | Hours (or capacity) on new-capability work / total engineering hours x 100 | % | Work-tracking / time-allocation system | Lag | No single benchmark; DX Core 4 2024 reports company-type spreads of roughly 2.5 hours per developer per week ([dx-core-4-benchmarks]) |
| M-09 | SLO Attainment / Error-Budget Burn | Attainment of service-level objectives and the rate at which the error budget is consumed ([google-sre]). | Attainment = good events / valid events x 100. Error budget = (1 - SLO target). Burn rate = observed error rate / (1 - SLO target) | % / burn rate | SLO/observability platform (SLI time series) | L & Lag | [UNVERIFIED - confirm before use] |
| M-10 | Escaped Defect and Rework Rate | Defects found after release; share of effort that is rework ([accelerate]). | Escaped defects / KLOC (or per release); rework = rework hours / total hours x 100 | defects/KLOC; % | Defect/issue tracker plus VCS churn analysis | Lag | [UNVERIFIED - confirm before use] |
| M-11 | Incident Frequency / MTBF | Rate of production incidents; mean time between failures ([google-sre]). | Incident count / period; MTBF = total operating time / number of failures | count/period; hrs | Incident-management / on-call platform | Lag | [UNVERIFIED - confirm before use] |
| M-19 | Architecture Fitness-Function Pass Rate | Share of automated architecture fitness functions passing ([evolutionary-architecture]). | Passing fitness functions / total fitness functions x 100 | % | CI pipeline fitness-function test results | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [google-sre], [dx-core-4], [accelerate], [evolutionary-architecture], [devex-framework].

### Security and Supply Chain

CTO ownership here is security-by-design in the product and SDLC, partnering with the CISO on the broader program. EU DORA (Digital Operational Resilience Act) regulatory readiness is tracked separately under M-29 in Governance.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-12 | Critical Vulnerability Remediation Time | Time to remediate critical/high vulnerabilities in the product and SDLC ([nist-ssdf]). | Median of (remediation/patch timestamp - vulnerability-disclosure timestamp) for critical/high findings | hours / days | Vulnerability scanner / SCA plus ticketing | L | [UNVERIFIED - confirm before use] |
| M-13 | Software Supply-Chain Integrity | Composite of SBOM coverage, SLSA build level, and OpenSSF Scorecard ([slsa][openssf-scorecard][sbom-standards]). | Composite: SBOM coverage = artifacts with SBOM / total artifacts x 100; SLSA build level (L1-L3); Scorecard score 0-10 | % / level / 0-10 | Build/CI provenance, SBOM tooling, Scorecard | L | [UNVERIFIED - confirm before use]; Scorecard checks scored 0-10 ([openssf-scorecard]) |

Load-bearing sources: [nist-ssdf], [slsa], [openssf-scorecard], [sbom-standards].

### Economics

CTO owns technology economics in partnership with the CFO and the FinOps practice ([finops-framework]). Cross-reference Section 9 for benchmark detail.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-14 | Cloud Unit Cost / Cost-per-Transaction | Cloud cost normalized to a business unit such as a transaction, customer, or request ([finops-framework]). | Total attributed cloud cost in window / count of business units (transactions, customers, requests) | $ / unit | Cloud billing/cost-management API plus business-volume metric | Lag | [UNVERIFIED - confirm before use] |
| M-15 | R&D Spend as % of Revenue | Engineering/R&D spend over revenue ([flexera-cloud]). | Total R&D (engineering) spend in period / total revenue in period x 100 | % | Finance/ERP (cost ledger) joined to revenue | Lag | [UNVERIFIED - confirm before use] ([flexera-cloud]) |
| M-16 | Software Capitalization Ratio | Share of engineering cost capitalized versus expensed (capex/opex split). | Capitalized software development cost / total software development cost x 100 | % | Finance/ERP capitalization ledger plus timesheet allocation | Lag | [UNVERIFIED - confirm before use] [confirm authority at cite-time] |
| M-17 | Technical-Debt Ratio | Remediation cost over development cost, or debt as a share of the estate ([evolutionary-architecture]). | Estimated remediation cost / estimated development (rebuild) cost x 100 | % / ratio | Static-analysis / code-quality platform estimates | Lag | [UNVERIFIED - confirm before use] |
| M-18 | Technology-Bet ROI / Engineering Cost-to-Value | Value delivered per unit of engineering investment; bet payoff ([mit-cisr]). | Value attributed to the bet (revenue, cost saved, risk reduced) / engineering investment in the bet | ratio / $ | Finance plus product-analytics value attribution | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [finops-framework], [flexera-cloud], [evolutionary-architecture], [mit-cisr].

### Platform and Talent

"Platform" here means an internal developer platform (platform engineering sense), not a platform business model or a cloud platform.

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-20 | Platform Adoption Rate | Share of eligible teams or services using the internal developer platform ([cncf-platform-maturity]). | Eligible teams/services using the platform / total eligible teams/services x 100 | % | Platform telemetry / service catalog | L | [UNVERIFIED - confirm before use] |
| M-21 | Developer Onboarding Time-to-First-Commit | Time for a new engineer to ship their first production change ([dx-core-4]). | Median of (first merged-to-production commit date - start date) across new hires | days | HRIS start dates joined to VCS/deploy events | L | [UNVERIFIED - confirm before use] |
| M-22 | Regretted Engineering Attrition | Annualized voluntary loss of engineers the org wanted to keep ([stack-overflow-survey]). | Regretted voluntary leavers in period / average headcount, annualized x 100 | % / yr | HRIS plus manager-flagged regret coding | Lag | [UNVERIFIED - confirm before use] |
| M-23 | Talent Density and Critical-Skills Coverage | Coverage of critical skills versus demand, SFIA-informed ([sfia-9]). | Critical-skill positions adequately covered / critical-skill positions required x 100 | % / index | Skills inventory mapped to SFIA 9 (147 skills, 7 levels) ([sfia-9]) | Lag | [UNVERIFIED - confirm before use] |
| M-24 | Succession / Bench Coverage | Share of critical roles with a ready successor ([sfia-9]). | Critical roles with a ready-now/ready-later successor / total critical roles x 100 | % | Succession plan / talent-review records | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [cncf-platform-maturity], [dx-core-4], [stack-overflow-survey], [sfia-9].

### Strategy, Innovation and AI

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-26 | Innovation Portfolio Yield | Revenue from new bets; horizon mix; TRL progression for deep tech ([trl][mckinsey-cto]). | New-bet revenue / total revenue x 100; plus horizon-mix split and count of TRL-stage advances | % / mix | Product-analytics, finance, portfolio/TRL tracker | Lag & L | [UNVERIFIED - confirm before use]; TRL is a 1-9 scale ([trl]) |
| M-27 | AI/ML Model Lifecycle Velocity | Model evaluation pass rate; deploy-to-production rate for ML/AI ([nist-ai-rmf]). | Models passing eval gate / models evaluated x 100; deploy rate = models promoted to prod / models trained x 100 | % / rate | MLOps/model registry plus evaluation harness | L | [UNVERIFIED - confirm before use] |
| M-28 | AI Governance Coverage | Share of AI systems with documented risk assessment, model cards, and evals ([nist-ai-rmf-genai][iso-42001]). | AI systems with risk assessment + model card + evals / total AI systems x 100 | % | AI system inventory / governance register | L | [UNVERIFIED - confirm before use] |

Load-bearing sources: [nist-ai-rmf], [nist-ai-rmf-genai], [iso-42001], [trl], [mckinsey-cto].

### Governance and Influence

| M-ID | Name | Definition | Formula | Unit | Data source | L/Lag | Typical range (cite) |
|---|---|---|---|---|---|---|---|
| M-29 | Regulatory and Compliance Readiness | Control coverage against applicable regimes including EU AI Act, EU DORA (Digital Operational Resilience Act), the EU Cyber Resilience Act, and sector regimes ([eu-ai-act][eu-dora][eu-cra]). | Controls implemented and evidenced / controls required by applicable regimes x 100 | % | GRC / control-management platform | L | [UNVERIFIED - confirm before use] |
| M-30 | Executive Technology Confidence Index | Structured board/CEO/CPO/CFO pulse on technology trust and delivery confidence ([spencer-stuart-tech-board-index]). | Normalized aggregate of structured pulse-survey responses rescaled to 0-100 | index 0-100 | Executive/board pulse-survey instrument | L | [UNVERIFIED - confirm before use] |
| M-31 | Roadmap Commitment Reliability | Say-do ratio: committed roadmap outcomes delivered on time ([product-operating-model]). | Committed outcomes delivered on time / committed outcomes x 100 | % | Roadmap/portfolio tracker | L | [UNVERIFIED - confirm before use] |
| M-32 | External Technology Influence / DevRel Reach | Technical brand reach: community contribution, standards participation, field and customer engagement ([github-octoverse]). | Composite of contribution counts, standards-body roles, talks, and reference engagements | composite | DevRel analytics, contribution and event records | Lag | [UNVERIFIED - confirm before use] |

Load-bearing sources: [eu-ai-act], [eu-dora], [eu-cra], [spencer-stuart-tech-board-index], [product-operating-model], [github-octoverse].

### Worked Examples

All inputs below are stated assumptions, not benchmark claims. All outputs are illustrative computations to show method and units, not target values.

#### Example 1: M-02 Lead Time for Changes

Assume a two-week window with five changes reaching production. The elapsed time from commit to production for each: 3.0, 5.5, 9.0, 14.0, and 40.0 hours. Lead time is reported as the median (P50) to resist skew from the one long tail.

Sorted: 3.0, 5.5, 9.0, 14.0, 40.0 hours. The median is the middle value: 9.0 hours.

Result: median lead time for changes = 9.0 hours (illustrative). Note that the arithmetic mean would be (3.0 + 5.5 + 9.0 + 14.0 + 40.0) / 5 = 14.3 hours, inflated by the 40-hour outlier. This is why the median is the preferred reporting statistic.

#### Example 2: M-03 Change Failure Rate

Assume 50 production deployments in a month. Of these, 4 required remediation (a rollback, hotfix, or patch) to recover from a production failure.

Change failure rate = failed deployments / total deployments x 100 = 4 / 50 x 100 = 8.0%.

Result: change failure rate = 8.0% (illustrative). Read alongside M-01 deployment frequency: a low failure rate achieved by deploying rarely is not an improvement, which is why this metric must travel with throughput per the Goodhart caution.

#### Example 3: M-09 SLO Error-Budget Burn

Assume an availability SLO of 99.9% over a 30-day window. The error budget is the allowed unavailability: 1 - 0.999 = 0.001, or 0.1% of the window.

Total minutes in 30 days = 30 x 24 x 60 = 43,200 minutes. Error budget in minutes = 0.001 x 43,200 = 43.2 minutes of allowed downtime for the month.

Now assume that 8 days (a little over one quarter) into the window, the service has already accumulated 30 minutes of downtime. Budget consumed = 30 / 43.2 = 69.4% of the monthly budget used in roughly 27% of the window.

Burn rate (normalized) = (fraction of budget consumed) / (fraction of window elapsed) = 0.694 / 0.267 = 2.6x. A sustained burn rate above 1.0x means the budget will be exhausted before the window closes; at 2.6x it will exhaust at roughly day 11.5 of 30.

Result: 69.4% of the error budget consumed, burn rate 2.6x (illustrative). Action: a burn rate well above 1.0x triggers a freeze on risky changes and a shift of effort to reliability, per error-budget policy ([google-sre]).

#### Example 4: M-04 Failed-Deployment Recovery Time

Assume 3 failed deployments in a quarter, with recovery durations (failure detected to service restored) of 0.5, 2.0, and 6.0 hours.

Reported as the median: sorted values 0.5, 2.0, 6.0 hours; median = 2.0 hours.

Result: failed-deployment recovery time (median) = 2.0 hours (illustrative). Read with M-03: a higher change failure rate is more tolerable when recovery is fast and automated, so these two lagging metrics are interpreted together.

#### Example 5: M-14 Cloud Unit Cost / Cost-per-Transaction

Assume a monthly cloud bill, attributed to one service, of $48,000. That service processed 12,000,000 billable transactions in the month.

Cost per transaction = total attributed cloud cost / transactions = $48,000 / 12,000,000 = $0.004 per transaction (0.4 cents).

Result: cloud unit cost = $0.004 per transaction (illustrative). The value of this metric is the trend: if transaction volume grows 25% next month to 15,000,000 while the bill rises only to $52,000, unit cost falls to $52,000 / 15,000,000 = $0.00347, evidence of improving cloud efficiency at scale ([finops-framework]). Absolute spend rising while unit cost falls is a healthy pattern that a raw bill alone would hide.

#### Example 6: M-17 Technical-Debt Ratio

Assume a static-analysis platform estimates the cost to remediate all outstanding maintainability issues in a codebase at 90 engineer-days, and estimates the cost to develop (rebuild) the affected codebase at 1,500 engineer-days.

Technical-debt ratio = remediation cost / development cost x 100 = 90 / 1,500 x 100 = 6.0%.

Result: technical-debt ratio = 6.0% (illustrative). Interpreted as a trend rather than an absolute: a ratio that climbs release over release signals that debt is accruing faster than it is being paid down, which is the leading-versus-lagging insight that pairs M-17 with M-19 architecture fitness-function pass rate.

#### Bonus check: M-15 R&D Spend as % of Revenue

Assume annual R&D (fully loaded engineering) spend of $9.0M and annual revenue of $30.0M.

R&D as % of revenue = R&D spend / revenue x 100 = 9.0 / 30.0 x 100 = 30.0%.

Result: R&D intensity = 30.0% of revenue (illustrative). This figure is meaningful only against a peer cohort at comparable stage and model; do not import a remembered cross-industry benchmark. State the locally relevant comparator at cite-time ([flexera-cloud]).
