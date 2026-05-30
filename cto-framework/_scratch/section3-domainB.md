## Domain B: Architecture and Engineering Excellence

This domain covers how the CTO sets architectural direction, leads the engineering of the product, drives delivery performance, and productizes data and AI. Calibration follows style.md §1: a blended A-01 / A-02 / A-03 CTO, with A-04 applied as a weighting modifier. Where these competencies overlap later sections they cross-reference rather than duplicate: platform and reliability engineering live in Domain C (C-08, C-09), AI and technology governance lives in C-13, and the CISO and CDO/CAIO partnerships are referenced per style.md §7, not re-derived here. At the seed end of scope a single CTO commonly absorbs these adjacent roles.

### C-04 Enterprise and Software Architecture

**1. Definition.** Sets and stewards architecture across senses: software and application architecture (the product's structure), solution architecture (a given system), and, where the company is enterprise-supporting, enterprise architecture (TOGAF, EA) in partnership with the CIO. Blends TOGAF-informed discipline with modern practice: evolutionary architecture, fitness functions, standards and interoperability, and deliberate technical-debt management.

**2. Archetype weighting.** Weighted High for A-01, A-03, and A-04 (per archetypes.md), Medium for A-02. Product CTOs own software architecture, infrastructure-operations CTOs own solution and platform shape, and deep-tech CTOs carry architecture under hard physical and systems constraints.

**3. Proficiency levels.**
- **Practitioner:** Documents the current architecture in a shared, navigable form (C4 model, arc42) [S-14]; can name the relevant architecture sense for a given decision and avoids blurring them [S-07].
- **Advanced:** Records significant decisions as ADRs against quality attributes; writes architecture descriptions consistent with ISO/IEC/IEEE 42010 [S-12]; introduces a first set of automated fitness functions for the constraints that matter most [S-13].
- **Expert:** Runs evolutionary architecture as a discipline: fitness functions gate the build, technical debt is tracked and serviced deliberately, and architecture decisions are traceable to business quality attributes [S-13]; applies TOGAF ADM selectively where enterprise alignment is needed rather than wholesale [S-11].
- **World-Class:** The architecture demonstrably evolves without large rewrites; fitness functions catch drift before it reaches production; debt is a managed line item, not a recurring crisis; the architecture is a recognized enabler of speed rather than a brake.

**4. Evidence signals.** A current, navigable architecture map and a living ADR log; a fitness-function suite running in CI with a tracked pass rate; a quantified technical-debt register tied to remediation plans; few architecture-caused incidents or rewrites; quality attributes (scalability, security, evolvability) stated and tested, not assumed.

**5. KPIs/OKRs (M-IDs only).** M-19 Architecture Fitness-Function Pass Rate (leading), M-17 Technical-Debt Ratio (lagging), M-10 Escaped Defect and Rework Rate (lagging), M-09 SLO Attainment / Error-Budget Burn (leading and lagging). Fitness-function pass rate leads, signaling drift early; debt ratio and escaped-defect rate lag, confirming whether the architecture actually held.

**6. Anti-patterns.** Big-design-up-front that freezes the architecture before the product is understood; ivory-tower diagrams no team follows or maintains; treating technical debt as invisible until it forces an emergency rewrite. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, pick the three architectural constraints whose violation would hurt most (a latency budget, a dependency rule, a security boundary), encode each as an automated fitness function in CI, and start tracking the pass rate. Pair this with a one-page debt register for the same area.

**8. Try this next week.** Draw your product's real architecture in one C4 container diagram, then mark every place the running system already diverges from it. Each divergence is either a fitness function you are missing or a diagram you need to fix.

Load-bearing S-IDs: [S-13], [S-12], [S-11], [S-07], [S-14].

### C-05 Product Engineering Leadership

**1. Definition.** Where technology is the product, leads the engineering of that product end to end: a tight partnership with the CPO, shipping cadence, time-to-market, and durable product quality and engineering craft. Owns how engineering converts product intent into shipped, reliable customer value, not the product strategy itself, which is co-owned with product.

**2. Archetype weighting.** Weighted Very High for A-01 (the product/engineering archetype, technology is the product), Medium for A-02 and A-03, Low for A-04 (per archetypes.md). This is the defining competency of the A-01 CTO and the one a deep-tech A-04 leans on least.

**3. Proficiency levels.**
- **Practitioner:** Ships agreed scope on a predictable cadence; works from a shared backlog with product; defines done to include basic quality, not just feature-complete.
- **Advanced:** Partners with the CPO on outcomes rather than feature lists; shortens time-to-market by removing handoffs and batch size; protects a meaningful share of capacity for new value rather than only maintenance [S-06][S-16].
- **Expert:** Runs an empowered product operating model where teams own outcomes and discovery happens continuously [S-16]; balances shipping speed with craft so quality is built in, not inspected in; deployment frequency and lead time are healthy without sacrificing the product surface, and developer flow and satisfaction are managed as first-class signals [S-06][S-04][S-05].
- **World-Class:** The organization ships frequently, with high craft, and converts a large share of engineering effort into new customer value; product and engineering operate as one motion; time-to-market is a durable competitive advantage rather than a quarterly scramble.

**4. Evidence signals.** A joint CPO/CTO operating rhythm with shared outcome metrics; shortening idea-to-production cycle time; a healthy split of time on new capabilities versus maintenance; low post-release defect and rework; engineers reporting low friction and high flow in experience surveys.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies, read as a counterbalanced set rather than single numbers).** M-01 Deployment Frequency (leading), M-02 Lead Time for Changes (leading), M-25 Time-to-Market (lagging), M-08 Percent Time on New Capabilities (lagging), M-07 Developer Experience Index (leading). Deployment frequency, lead time, and DXI lead; time-to-market and percent time on new capabilities confirm whether speed translated into delivered value.

**6. Anti-patterns.** Feature-factory delivery that ships output nobody measures for outcome; sacrificing craft for a date so quality debt compounds into slower future delivery; CPO and CTO running parallel plans that collide at the team level. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument idea-to-production cycle time for one product stream end to end, find the single largest wait state (approval, handoff, environment, review), and remove or shrink it. Re-measure lead time and time-to-market on that stream.

**8. Try this next week.** Take your last shipped feature and trace its full timeline from first commit to customer availability. Mark where time was spent waiting versus working. The biggest wait is your first time-to-market fix.

Load-bearing S-IDs: [S-16], [S-06], [S-04], [S-05].

### C-06 Software Delivery Performance and Engineering Excellence

**1. Definition.** Builds and sustains high software-delivery performance and engineering excellence: DORA (DevOps, Four Keys) delivery metrics plus reliability, the DX Core 4 unification of DORA, SPACE, and DevEx, and the CI/CD, testing, and feedback-loop practices underneath. Owns throughput and quality together, never one at the expense of the other.

**2. Archetype weighting.** Weighted Very High for A-01 and High for A-03 (per archetypes.md), Medium for A-04, Low for A-02. Delivery performance is core to product and infrastructure-operations CTOs and least central to the externally facing visionary.

**3. Proficiency levels.**
- **Practitioner:** Measures the four delivery metrics honestly [S-02]; has CI with automated tests; deploys without heroics for routine changes.
- **Advanced:** Reads delivery as a counterbalanced set (speed against stability) rather than chasing one number [S-01][S-03]; shortens feedback loops and reduces cognitive load using DevEx and SPACE lenses [S-05][S-04]; raises deployment frequency while holding change failure rate flat.
- **Expert:** Operates the DX Core 4 model across speed, effectiveness, quality, and impact, with the Developer Experience Index as the leading effectiveness signal [S-06]; treats AI-assisted development as an amplifier that can raise throughput while increasing instability and rework, and counterbalances accordingly [S-01].
- **World-Class:** Sustains top-tier throughput and stability simultaneously; deployment is boring and frequent; recovery is fast; AI assistance is governed so it adds speed without eroding quality; the metric set is trusted because it is never gamed.

**4. Evidence signals.** A published delivery-metric dashboard read as a set, not a leaderboard; trunk-based or short-lived-branch flow with automated testing gates; a DXI survey run on cadence with acted-on findings; falling change failure rate and recovery time as deployment frequency rises; AI-tooling adoption tracked against quality, not just volume.

**5. KPIs/OKRs (M-IDs only). Goodhart caution is central here: any single delivery number invites gaming, so read M-01 through M-06 as one counterbalanced set, pairing every speed metric with a stability metric.** M-01 Deployment Frequency (leading), M-02 Lead Time for Changes (leading), M-06 Diffs (PRs) per Engineer (leading), M-03 Change Failure Rate (lagging), M-04 Failed-Deployment Recovery Time (lagging). Deployment frequency, lead time, and diffs lead on speed; change failure rate and recovery time are the lagging stability counterweights that keep speed honest.

**6. Anti-patterns.** Optimizing a single metric (diffs per engineer, deployment frequency) into a target that teams game while quality quietly falls; using delivery metrics to rank or stack individuals rather than to improve the system; treating AI-assisted coding as pure throughput while change failure and rework climb unmeasured. (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, instrument all four delivery metrics plus reliability if you have not, then run them as a single dashboard with no individual rankings. Pick the one bottleneck that improves speed without hurting stability (test flakiness, deploy automation, review latency) and fix it.

**8. Try this next week.** Put your deployment frequency next to your change failure rate on one slide. If you only have one of the two, you cannot tell speed from recklessness. Closing that gap is the week's task.

Load-bearing S-IDs: [S-01], [S-02], [S-06], [S-03], [S-04].

### C-07 Data, AI/ML Engineering and Productization

**1. Definition.** Owns the engineering productization of data and AI: the data platform, MLOps and the model lifecycle, AI in the product surface, model risk in practice, and the adoption of generative and agentic capabilities. Data and AI governance is co-owned with the CDO/CAIO where they exist and lives as a competency in C-13; this competency owns the engineering, not the governance charter. At seed stage the CTO commonly absorbs the CDO scope (style.md §7).

**2. Archetype weighting.** Weighted High for A-01, A-02, and A-04 (per archetypes.md), Medium for A-03. Product CTOs ship AI into the product, visionaries set the AI bet, and deep-tech CTOs carry model and data work as core R&D.

**3. Proficiency levels.**
- **Practitioner:** Stands up a basic data pipeline and a reproducible path from data to a deployed model; tracks where models run and on what data.
- **Advanced:** Operates MLOps with versioned data, models, and evaluations; ships AI features behind evaluation gates rather than vibes; partners with the CDO/CAIO on governance and applies the secure-SDLC extension for generative AI [S-18][S-27].
- **Expert:** Runs a measured model lifecycle with eval-pass gates and a healthy deploy-to-production rate [S-26]; manages cloud unit economics of inference so AI features are economically viable at scale [S-20]; documents risk against the NIST AI RMF and, where adopted, ISO/IEC 42001 discipline [S-26][S-28].
- **World-Class:** AI and data are a durable product advantage; the model lifecycle is fast, evaluated, and cost-aware; generative and agentic capabilities ship responsibly and economically; engineering productization and the CDO/CAIO governance partnership reinforce rather than block each other.

**4. Evidence signals.** A versioned data and model registry with reproducible pipelines; documented evaluations and model cards for production AI (governance detail in C-13); inference cost tracked per unit and trending down; AI features behind eval gates; a clear, written CDO/CAIO partnership boundary.

**5. KPIs/OKRs (M-IDs only; Goodhart caution applies to velocity metrics, read alongside quality and cost).** M-27 AI/ML Model Lifecycle Velocity (leading), M-28 AI Governance Coverage (leading), M-25 Time-to-Market (lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Lifecycle velocity and governance coverage lead; time-to-market and cloud unit cost lag, confirming that AI shipped fast was also viable and value-positive.

**6. Anti-patterns.** Shipping models with no evaluation gate or rollback, so quality is discovered in production; ignoring inference unit economics until the cloud bill forces a retreat; treating governance as a blocker bolted on after the model is built rather than engineered into the lifecycle (partner the CDO/CAIO per C-13). (Full treatment in Section 12.)

**7. Practice drills.** Over 30 to 60 days, put one production AI capability behind a documented evaluation gate with a measured pass rate and a tracked per-inference cost, and confirm the governance boundary with the CDO/CAIO in writing. Use that capability as the template for the rest.

**8. Try this next week.** List every model or AI feature in production. For each, note whether an evaluation gate and a per-unit cost figure exist. The blanks are where you are shipping AI blind, and they are your backlog.

Load-bearing S-IDs: [S-26], [S-27], [S-28], [S-18], [S-20].
