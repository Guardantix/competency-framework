# 5) Assessment Rubric and Self-Diagnostics

This section gives you a portable way to score any of the fourteen competencies, re-weight by archetype, visualize the result, and turn gaps into a plan. It is calibrated to a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier (see Section 1).

## 5.1 The 0-4 proficiency scale (behavioral anchors)

Score each competency on a single 0-4 scale. The anchors below describe behavior, not credentials, and apply across all fourteen competencies. They map onto the Section 3 proficiency ladder so the two stay consistent: levels 2, 3, and 4 align to Advanced, Expert, and World-Class respectively.

- **0, Absent.** No evidence the competency is exercised. The work is delegated and unmonitored, avoided, or performed reactively with no deliberate method. The CTO cannot describe the current state in their own words and has no artifacts to point to.
- **1, Emerging (Practitioner).** Aware of the competency and acting on it case by case. Can name the relevant concepts and standards but applies them inconsistently and after the fact. Decisions are intuition-led, rarely documented, and not yet tied to outcomes. Roughly the Practitioner band in Section 3.
- **2, Established (Advanced).** A repeatable method is in place and used by default. The CTO produces the expected artifacts, references the right frameworks, and ties activity to leading indicators. Practice holds within their direct span but is not yet self-sustaining across the wider organization.
- **3, Strong (Expert).** The competency is systematized and measured. Leading and lagging metrics are tracked as a counterbalanced set, decision rights are clear, and the practice scales beyond the CTO's personal involvement. Outcomes are demonstrably improving and the CTO can explain trade-offs with evidence.
- **4, Exemplary (World-Class).** The competency is a durable organizational capability and, in several areas, a competitive advantage. It compounds without proportional cost, survives the CTO's absence, and can withstand external scrutiny (board, regulator, acquirer) with little scramble. The CTO sets practice others adopt.

Score against demonstrated behavior and artifacts, not aspiration. A half-step (for example 2.5) is acceptable when evidence is mixed; round down for board-facing summaries.

## 5.2 Weighted scoring and archetype re-weighting

Raw scores are not equally important. Weight each competency by how much it matters for the specific role, then compute a weighted average. Convert the archetypes.md emphasis bands to numeric weights:

| Emphasis (archetypes.md) | Weight |
|---|---|
| Very High | 1.00 |
| High | 0.75 |
| Medium | 0.50 |
| Low | 0.25 |

Procedure: (1) pick the archetype blend for the role (default: blended A-01 / A-02 / A-03, A-04 as modifier); (2) read each competency's emphasis from the archetypes.md weighting profile, blending across the chosen archetypes (average their weights); (3) multiply each 0-4 score by its weight; (4) divide the sum of weighted scores by the sum of weights. The result is a weighted proficiency on the same 0-4 scale, comparable across candidates or across time. Re-running the same scores under a different archetype blend (for example A-03-heavy for a technology-supports-the-business enterprise, or A-04-heavy for deep tech) re-ranks the gaps without re-scoring. Always state the blend used; the weights, not the scores, encode the calibration.

## 5.3 Heatmap template

Fill one row per competency. Weight comes from 5.2; Gap is Target minus Score.

| Competency | Score (0-4) | Weight | Weighted (Score x Weight) | Target | Gap |
|---|---|---|---|---|---|
| C-01 Technology Vision, Strategy and Bets | | | | | |
| C-02 R&D, Innovation and Emerging Tech | | | | | |
| C-03 Technology Economics and Build-vs-Buy | | | | | |
| C-04 Enterprise and Software Architecture | | | | | |
| C-05 Product Engineering Leadership | | | | | |
| C-06 Software Delivery Performance | | | | | |
| C-07 Data, AI/ML Engineering and Productization | | | | | |
| C-08 Platform and Infrastructure Engineering | | | | | |
| C-09 Technical Quality, Reliability, Security-by-Design | | | | | |
| C-10 Sourcing, Vendor, Open Source and Ecosystem | | | | | |
| C-11 Engineering Org Design and Operating Model | | | | | |
| C-12 Engineering Talent, Culture and Bench | | | | | |
| C-13 Technology Governance, Risk and Responsible AI | | | | | |
| C-14 Stakeholder Influence and Executive Communication | | | | | |
| **Weighted average** | | | | | |

Read the heatmap as a set, not a leaderboard. The priorities are the largest Gap times Weight cells, not the lowest raw scores.

## 5.4 Gap-to-goal plan template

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

## 5.5 Artifacts to review (evidence checklist)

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

Load-bearing S-IDs: [S-01], [S-02], [S-06], [S-19], [S-36].

# 6) Interview / Reflection Question Bank

*(competencies C-01 to C-07; C-08 to C-14 continue in the next file)*

Use these as an interview guide for hiring, a 360 prompt set, or a self-reflection log. Each competency carries five questions (behavioral, situational, and case prompts mixed), then what a great answer includes, red-flag answers, and the evidence portfolio to request. Listen for behavior and artifacts, not vocabulary.

### C-01 Technology Vision, Strategy and Bets

1. Walk me through a multi-horizon technology strategy you authored. How did you decide where to place bets and where to kill them? (behavioral)
2. Your CEO wants to commit publicly to a major platform direction next quarter; you think the evidence is thin. How do you handle it? (situational)
3. Case: a competitor ships a feature on an architecture you deliberately did not pursue. Walk me through your reassessment. (case)
4. Tell me about a bet you killed. What was the kill criterion, and who disagreed? (behavioral)
5. How do you fold differentiation and IP into strategy rather than treating it as a legal afterthought? (situational)

**What a great answer includes.** A defensible method for multi-horizon allocation; explicit, pre-committed kill criteria rather than sunk-cost persistence; a North-star architecture the strategy serves; build-vs-buy-vs-partner reasoning grounded in economics; differentiation framed as a moat. Strong answers cite leading signals (M-26 Innovation Portfolio Yield, leading) and tie bets to value (M-18 Technology-Bet ROI, lagging; M-15 R&D Spend as percent of Revenue, lagging) and to M-25 Time-to-Market (lagging).

**Red-flag answers.** Strategy as a tool list or a vendor roadmap; no bet ever killed; "we follow the market"; conflating a roadmap with a strategy; differentiation reduced to "we move fast." Inability to name a single explicit kill criterion is the strongest red flag.

**Evidence portfolio to request.** Technology radar, North-star architecture diagram, a bet ledger with stated hypotheses and kill criteria, and one post-mortem on a killed bet.

*Archetype note.* A-02 answers lead with narrative, ecosystem, and external signal; A-04 answers lead with TRL progression and IP defensibility; A-01 answers lead with how the strategy translates into shippable product.

### C-02 R&D, Innovation and Emerging-Technology Management

1. How do you run an innovation portfolio so experiments either graduate or die cleanly? (behavioral)
2. Describe your horizon-scanning process. How does a signal become a funded experiment? (situational)
3. Case: a promising prototype is at low technology readiness but sales is already selling it. What do you do? (case)
4. Tell me about an emerging technology you chose not to adopt, and how that aged. (behavioral)
5. How do you size and protect R&D investment when the business is under cost pressure? (situational)

**What a great answer includes.** A staged experimentation model with explicit graduation and exit gates; horizon scanning that feeds a managed pipeline rather than ad hoc enthusiasm; for deep tech, fluent use of Technology Readiness Levels and systems-engineering discipline; honest "no-go" decisions. Strong answers reference M-26 Innovation Portfolio Yield (leading and lagging) and M-27 AI/ML Model Lifecycle Velocity (leading), with M-15 and M-18 (both lagging) framing the investment case.

**Red-flag answers.** Innovation as a perpetual lab with no graduation path; chasing every trend; no method for retiring dead experiments; selling capability that is nowhere near production-ready without flagging the gap.

**Evidence portfolio to request.** An experiment or innovation pipeline with stage gates, a horizon-scanning artifact (radar or watchlist), TRL assessments where deep tech applies, and one example of a graduated experiment plus one retired cleanly.

*Archetype note.* A-04 weights this very high and should show TRL rigor and applied-science depth; A-02 should show ecosystem and trend synthesis; A-03 typically weights it lighter and should at least show disciplined evaluation of operational tech.

### C-03 Technology Economics and Build-vs-Buy

1. Walk me through a build-vs-buy decision you owned end to end. (behavioral)
2. How do you manage cloud unit economics with the CFO and the FinOps partnership? (situational)
3. Case: cloud spend is up forty percent year on year while revenue grew ten percent. Diagnose and act. (case)
4. How do you decide what engineering cost to capitalize versus expense, and why does it matter? (behavioral)
5. How do you express the ROI of a technology bet to a CFO who distrusts engineering estimates? (situational)

**What a great answer includes.** Total-cost-of-ownership reasoning including opportunity cost and switching cost, not just sticker price; cloud cost normalized to a business unit (M-14 Cloud Unit Cost, lagging); fluency on software capitalization (M-16, lagging) and its capex/opex consequences; technical-debt cost framed as a financial liability (M-17, lagging); R&D intensity benchmarking (M-15, lagging) and bet payoff (M-18, lagging). The best answers speak the CFO's language without losing engineering truth.

**Red-flag answers.** Build-everything or buy-everything as a reflex; cloud cost discussed only in absolute dollars with no unit denominator; no view on capitalization; treating technical debt as an engineering inconvenience rather than a balance-sheet item.

**Evidence portfolio to request.** A build-vs-buy memo, a cloud unit-economics dashboard, the capitalization policy and how it is applied, and a technical-debt register with cost estimates.

*Archetype note.* A-01 and A-03 weight this high and should show operational cost discipline; A-02 should at least connect economics to strategic narrative; the CFO partnership intensity rises at scaleup.

### C-04 Enterprise and Software Architecture

1. How do you keep architecture evolvable rather than letting it ossify? (behavioral)
2. Describe how you use fitness functions to govern architecture without slowing teams. (situational)
3. Case: a critical system is a monolith blocking delivery; the team wants a full rewrite. What is your move? (case)
4. Tell me about a time you let technical debt accumulate deliberately, and how you tracked the bill. (behavioral)
5. How do you decide what to standardize centrally versus leave to team autonomy? (situational)

**What a great answer includes.** Disambiguation of architecture senses (enterprise, solution, software) per house style; evolutionary architecture with automated fitness functions (M-19 Architecture Fitness-Function Pass Rate, leading); deliberate, tracked technical-debt management (M-17, lagging) tied to escaped-defect and rework signals (M-10, lagging) and reliability (M-09 SLO Attainment, leading and lagging); standards and interoperability framed as enablers. Strong answers reject reflexive rewrites in favor of incremental modernization with measurable gates.

**Red-flag answers.** Architecture as a static diagram or an ivory-tower review board; "rewrite it all" as the default; no fitness functions or any automated architectural guardrail; debt that is acknowledged but never quantified or scheduled.

**Evidence portfolio to request.** ADRs, a fitness-function report with pass rates, a technical-debt register with a modernization plan, and an architecture description consistent with a recognized notation (C4, arc42, or 42010).

*Archetype note.* A-01, A-03, and A-04 all weight this high; A-04 should show standards and safety-regime fluency where the domain demands it; A-03 should connect architecture to reliability and platform decisions.

### C-05 Product Engineering Leadership

1. Describe your working partnership with the CPO. Where does your authority end and theirs begin? (behavioral)
2. How do you balance shipping speed against product quality and craft? (situational)
3. Case: time-to-market is slipping and the CPO blames engineering; engineers blame shifting requirements. Diagnose. (case)
4. Tell me about a launch that taught you the most about product engineering. (behavioral)
5. How do you keep engineers connected to the customer and the "why" of the product? (situational)

**What a great answer includes.** A genuine CPO partnership with clear, non-defensive decision rights; speed and quality treated as joint outcomes, not a trade war; time-to-market (M-25, lagging) and delivery throughput (M-01 Deployment Frequency, leading; M-02 Lead Time for Changes, leading) read alongside developer experience (M-07 DXI, leading) and the share of time spent on new value (M-08 Percent Time on New Capabilities, lagging). The best answers show empowered teams owning outcomes, not feature factories shipping output.

**Red-flag answers.** Engineering as an order-taking function downstream of product; "quality versus speed" framed as a zero-sum fight; no shared metrics with product; customers and the product "why" absent from how engineers spend their week.

**Evidence portfolio to request.** A product operating-model description, shared product-and-engineering OKRs, a time-to-market trend, and a recent launch retrospective.

*Archetype note.* A-01 weights this very highest and should anchor the whole answer in product ownership; A-02 and A-03 weight it medium and should at least show a credible CPO partnership rather than ownership.

### C-06 Software Delivery Performance and Engineering Excellence

1. How do you measure delivery performance without inviting gaming? (behavioral)
2. Walk me through how you improved a struggling delivery pipeline. (situational)
3. Case: deployment frequency is high but change failure rate is climbing, and AI-assisted coding was just rolled out. Diagnose. (case)
4. Tell me about a quality or reliability regression you caught early because of how you instrument delivery. (behavioral)
5. How do you read developer-productivity metrics for a leadership audience without misleading them? (situational)

**What a great answer includes.** DORA (DevOps, Four Keys) and DX Core 4 used as a counterbalanced set with explicit Goodhart caution: M-01 Deployment Frequency (leading) and M-02 Lead Time for Changes (leading) read against M-03 Change Failure Rate (lagging) and M-04 Failed-Deployment Recovery Time (lagging), with M-06 Diffs per Engineer (leading) never read alone. Awareness of the 2025 DORA finding that AI amplifies throughput while correlating with more instability and rework is a strong positive signal.

**Red-flag answers.** A single "productivity number" (lines, diffs, or velocity points) used as a verdict; speed celebrated while failure rate and recovery time are ignored; metrics weaponized against individuals; no recognition that AI assistance can raise throughput and instability together.

**Evidence portfolio to request.** A DORA and DX Core 4 dashboard, a CI/CD and test-strategy overview, an example of a metric-driven improvement, and evidence the metrics are read as a set.

*Archetype note.* A-01 and A-03 weight this very high and high respectively and should own it directly; A-02 weights it low and should at minimum avoid metric naivety in front of the board.

### C-07 Data, AI/ML Engineering and Productization

1. How do you take a model from prototype to a reliable, monitored production capability? (behavioral)
2. Describe your data platform and MLOps approach and how it serves product teams. (situational)
3. Case: a generative-AI feature performs well in demos but hallucinates in production. Walk me through your response. (case)
4. Tell me about an AI product bet, including how you bounded model risk. (behavioral)
5. Where does your ownership stop and the CDO/CAIO partnership begin? (situational)

**What a great answer includes.** A real model lifecycle with evaluations, monitoring, and rollback (M-27 AI/ML Model Lifecycle Velocity, leading); a data platform that reduces friction for product teams; AI product strategy tied to value and unit cost (M-25 Time-to-Market, lagging; M-14 Cloud Unit Cost, lagging); model risk handled with evals and documented coverage (M-28 AI Governance Coverage, leading, with governance itself living in C-13). The best answers draw a clean boundary with the CDO/CAIO: the CTO owns engineering productization, the partner owns enterprise data and AI governance, and at seed stage the CTO absorbs both.

**Red-flag answers.** AI as demo-ware with no evaluation harness, monitoring, or rollback; no data-platform foundation under the models; model risk hand-waved; no clear CDO/CAIO boundary; chasing generative or agentic features with no view of unit cost or reliability.

**Evidence portfolio to request.** An MLOps pipeline description, model cards and evaluation reports, a data-platform architecture, and an AI product roadmap with risk tiers and the CDO/CAIO partnership boundary in writing.

*Archetype note.* A-01, A-02, and A-04 weight this high; A-04 should show research and model depth; A-02 should connect AI to strategy and narrative; all should keep governance referenced to C-13 rather than re-derived here.
