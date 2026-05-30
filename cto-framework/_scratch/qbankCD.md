### C-08 Platform and Infrastructure Engineering

1. (Behavioral) Walk me through a time you stood up or overhauled an internal developer platform. What did adoption look like 90 days in, and how did you measure it?
2. (Situational) Three teams each run their own bespoke deployment pipeline. You want a paved road without grinding delivery to a halt. What is your sequence?
3. (Case) We are single-cloud today and the board is asking about resilience and lock-in. Sketch how you would decide whether multi-cloud or hybrid is worth the cost.
4. (Behavioral) Describe a reliability or capacity failure you owned. What did the infrastructure-as-code and SRE posture look like before versus after?
5. (Situational) Cloud spend is rising faster than revenue. Where do you look first, and what do you change without hurting reliability?

**What a great answer includes.** Treats the platform as a product with internal customers, an explicit service posture, and an adoption mandate rather than a mandate to migrate (Team Topologies platform team, X-as-a-Service [S-15]). References CNCF platform maturity aspects and levels [S-43], infrastructure as code, and SRE primitives (SLOs, error budgets, toil [S-19]). Connects to M-20 platform adoption rate (leading) and M-21 onboarding time-to-first-commit (leading) as evidence the road is paved, and M-09 SLO attainment (leading and lagging) plus M-14 cloud unit cost (lagging) as the reliability and economics counterweights. On cost, names FinOps as a partnership and normalizes spend to a business unit, not absolute dollars [S-20].

**Red-flag answers.** Platform as a top-down rewrite with no adoption measure; multi-cloud chosen for resume value rather than a named risk; cost cut by throttling reliability; "platform" used as a bare term across cloud substrate, internal developer platform, and platform business model without distinguishing them (style.md jargon discipline).

**Evidence portfolio to request.** Platform maturity self-assessment, adoption curve by eligible team, IaC coverage, SLO dashboards with error-budget burn, and a cloud unit-economics trend.

*Archetype note.* This is the home competency for A-03 (Very High); A-01 cares about it as a delivery multiplier (Medium); A-02 weights it lightly and should be able to delegate convincingly.

### C-09 Technical Quality, Reliability and Security-by-Design

1. (Behavioral) Tell me about a major production incident on your watch. What did the blameless postmortem change, structurally, not just the one fix?
2. (Situational) Security wants a hard gate in the pipeline; product wants to ship Friday. How do you resolve it without theater on either side?
3. (Case) You inherit a codebase with no SLOs, sporadic testing, and an unknown dependency tree. What are your first three reliability and security moves?
4. (Behavioral) Describe how you embedded security into the SDLC rather than bolting it on. What did developers actually do differently?
5. (Situational) A critical vulnerability lands in a widely used dependency. Walk me through the first 24 hours.

**What a great answer includes.** Reliability framed as engineered, not heroic: SLOs and error budgets governing release pace [S-19], M-09 SLO attainment and M-04 failed-deployment recovery time as the operational pair, M-11 incident frequency and M-10 escaped-defect and rework rate as quality lag. Security-by-design owned in the product and SDLC (NIST SSDF practice groups [S-18], SLSA build provenance [S-21], OpenSSF Scorecard [S-22]) with the broad security program named as a CISO partnership. Tracks M-12 critical-vulnerability remediation time (leading) and M-13 supply-chain integrity (leading: SBOM coverage, SLSA level, Scorecard). A strong vulnerability answer assumes an SBOM already exists [S-24] so blast radius is known in minutes, not days.

**Red-flag answers.** MTTR worship with no error-budget discipline; security gates that the team routes around; postmortems that name a person, not a system; claiming to own the whole security program rather than security-by-design plus a CISO partnership (calibration boundary).

**Evidence portfolio to request.** SLO and error-budget reports, incident and postmortem records with structural actions closed, secure-pipeline configuration, SBOM and Scorecard outputs, and a remediation-SLA attainment trend.

*Archetype note.* Very High for A-03, High for A-01 and A-04; A-02 weights it Low and should partner rather than perform here.

### C-10 Sourcing, Vendor, Open Source and Ecosystem

1. (Behavioral) Describe your most consequential build-versus-buy-versus-partner decision. What did you get right, and what would you redo?
2. (Situational) Engineering wants to adopt a fast-moving open-source project at the core of the product. How do you decide, and how do you de-risk it?
3. (Case) Run me through technology due diligence on a target you would acquire: what would make you walk away?
4. (Behavioral) Tell me about a vendor relationship you renegotiated or exited. What leverage did you build beforehand?
5. (Situational) Legal flags license risk in your dependency tree the week before a fundraise. What do you do?

**What a great answer includes.** Sourcing as portfolio economics, not procurement: M-18 technology-bet ROI and M-14 cloud unit cost (both lagging) framing the decision, M-13 supply-chain integrity (leading) governing what enters the estate. Open-source strategy with an OSPO posture, contribution as well as consumption, and supply-chain integrity via SBOM, SLSA, and Scorecard [S-21][S-22][S-24]. Due diligence that probes architecture debt, key-person risk, license exposure, and security posture, not just feature lists. License risk handled as a continuous engineered control, not a fire drill.

**Red-flag answers.** Buy decisions justified only by upfront price with no exit cost or lock-in analysis; open source treated as free with no provenance or maintenance plan; vendor lock-in entered with no leverage or exit; license risk discovered, not monitored.

**Evidence portfolio to request.** A build-versus-buy decision log with stated assumptions and outcomes, an OSPO policy and contribution record, SBOM and license-scan coverage, vendor scorecards, and a due-diligence template with go and no-go criteria.

*Archetype note.* High for A-02 (ecosystem) and A-03 (vendor and operations); Medium for A-01 and A-04. Deep-tech A-04 leans on the IP and partner-ecosystem angle.

### C-11 Engineering Organization Design and Operating Model

1. (Behavioral) Describe a reorganization you led. Did you start from the org chart or the architecture, and what happened?
2. (Situational) Cross-team dependencies are throttling delivery. How do you redraw boundaries without a disruptive big-bang reorg?
3. (Case) We are going from 30 to 120 engineers in a year. Design the operating model you would grow into.
4. (Behavioral) Tell me about a stream-aligned team you overloaded. How did you detect the cognitive-load ceiling and recover?
5. (Situational) Two senior leaders both claim ownership of a critical platform. How do you resolve decision rights?

**What a great answer includes.** Conway's Law used deliberately as a design lever (inverse Conway maneuver) [S-17], boundaries set by Team Topologies team types and interaction modes with explicit cognitive-load limits [S-15], and a product operating model where teams own outcomes [S-16]. Reorgs sequenced to architecture seams. Metrics: M-07 DXI and M-20 platform adoption (leading), M-25 time-to-market and M-22 regretted attrition (lagging) as the counterbalanced confirmation that the design compounds. Operating-model patterns cross-reference Section 9 rather than being recited.

**Red-flag answers.** Reorg on the chart while ignoring architecture seams; standing up a platform team with no service posture; overloading stream-aligned teams; ownership disputes resolved by politics rather than written decision rights.

**Evidence portfolio to request.** A team-topology map with ownership and interaction modes, a written operating-model definition (decision rights, funding, planning cadence), dependency-count trends, and DXI by team through a growth period.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04.

### C-12 Engineering Talent, Culture and Leadership Bench

1. (Behavioral) Tell me about your strongest engineer who did not want to manage. How did you grow and retain them?
2. (Situational) Regretted attrition just spiked in one group. Diagnose it: where do you look first?
3. (Case) Map the critical skills you would need 12 months out and how you would close the largest gap.
4. (Behavioral) Describe building a leadership bench. Who did you develop, and how deep was your succession when you left?
5. (Situational) You must cut hiring 30 percent but protect growth. What do you protect, and what do you cut?

**What a great answer includes.** Parallel staff-plus and management tracks so senior individual contributors advance without managing [S-51][S-52], calibrated leveling, and an SFIA-informed critical-skills map [S-36]. Developer experience treated as a retention lever, not only a delivery lever [S-06]. Metrics: M-24 succession and bench coverage, M-21 onboarding time-to-first-commit, and M-07 DXI (leading); M-22 regretted attrition and M-23 talent density and critical-skills coverage (lagging). Attrition diagnosed as a leadership and DevEx problem, with named causes, not blamed on the market.

**Red-flag answers.** A management-only ladder; hero dependence with no successor; attrition explained away by "the market"; hiring cuts that gut the bench or the platform that protects everyone else's velocity.

**Evidence portfolio to request.** A calibrated leveling matrix and published staff-plus track, an SFIA-mapped skills inventory with named gaps, a succession map with ready-now and ready-later successors, and attrition-by-cause and onboarding-time trends.

*Archetype note.* High for A-01 and A-03; Medium for A-02 and A-04. At seed stage the CTO hires personally and the bench is thin.

### C-13 Technology Governance, Risk and Responsible AI

1. (Behavioral) Describe a governance forum you built that engineers respected rather than routed around. What gave it teeth?
2. (Situational) Sales wants to ship an AI feature that makes high-stakes decisions about customers. What must be true first?
3. (Case) An enterprise buyer demands evidence of responsible-AI and supply-chain controls. What can you show today, and what is missing?
4. (Behavioral) Tell me about a technical risk you escalated to the board. How did you frame it?
5. (Situational) New regulation lands with phased deadlines. How do you turn it into an engineered control set, not a legal sign-off?

**What a great answer includes.** A control backbone (NIST CSF 2.0 with the Govern function [S-23]) and the NIST AI RMF functions applied to AI systems with model cards and evals for generative AI [S-26][S-27], ideally with ISO/IEC 42001 management-system discipline [S-28] and a control map against applicable regimes (EU AI Act phased obligations [S-29]). Metrics: M-28 AI governance coverage, M-29 regulatory and compliance readiness, M-12 vulnerability remediation time, and M-13 supply-chain integrity, all leading. Governance that accelerates delivery, with CIO, CISO, and CAIO partnership boundaries named in writing.

**Red-flag answers.** Governance theater with forums but no decision rights; bolt-on AI governance with no evals or model cards; regulation treated as one-time legal sign-off; claiming sole ownership of enterprise AI and security governance rather than the partnership model.

**Evidence portfolio to request.** A governance charter with decision rights and escalation, an AI system inventory with risk tiers, model cards, and evals, a control-coverage map against applicable regimes, and remediation-SLA attainment.

*Archetype note.* High for A-02, A-03, and A-04; Medium for A-01. Exposure rises for regulated-sector and EU-facing companies regardless of archetype.

### C-14 Stakeholder Influence and Executive Communication

1. (Behavioral) Tell me about a time you changed the board's mind on a technology bet. What evidence moved them?
2. (Situational) The CFO sees engineering as a cost center. How do you reframe the conversation in one meeting?
3. (Case) Translate your current platform reliability work into a board narrative the CEO can carry to investors.
4. (Behavioral) Describe a roadmap commitment you had to renegotiate. How did you protect your say-do ratio?
5. (Situational) A flagship launch will slip a quarter. How and when do you tell the board?

**What a great answer includes.** Technology framed as business outcomes for the CEO, board, CPO, and CFO, with a defensible roadmap say-do ratio. Metrics: M-30 executive technology confidence index and M-31 roadmap commitment reliability (leading), M-32 external technology influence and DevRel reach and M-26 innovation portfolio yield (lagging and leading) as confirmation influence converts to outcomes [S-46]. For A-02, a deliberate external-influence and developer-relations posture (community, standards, field engagement) [S-38]; for A-04, an IP and differentiation narrative usable in diligence [S-53].

**Red-flag answers.** Board updates in engineering detail rather than business outcomes; over-committing the roadmap to please peers, then eroding say-do; chasing external visibility while internal delivery confidence falls; surfacing a slip late rather than early.

**Evidence portfolio to request.** A board-ready technology narrative tied to outcomes, a tracked say-do ratio, an executive technology confidence pulse trend, external-reach evidence (talks, contributions, standards roles, references), and a written differentiation and IP story.

*Archetype note.* Very High for A-02 (owns the narrative and ecosystem), High for A-01 and A-04, Medium for A-03. External-influence modifier weights Very High for A-02; the IP narrative weights Very High for A-04.
