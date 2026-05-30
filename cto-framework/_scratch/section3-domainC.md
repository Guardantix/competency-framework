## Domain C: Delivery, Platform and Operations

### C-08 Platform and Infrastructure Engineering

**Definition.** Owns the substrate that engineering builds on: hybrid/multi-cloud (cloud platform, the IaaS/PaaS layer), infrastructure as code, site reliability engineering, and the internal developer platform (platform engineering sense, an internal developer platform that paves a golden path for stream-aligned teams [S-15]). The goal is to lower cognitive load and shorten the path from commit to production.

**Archetype weighting.** Heaviest for A-03 (Infrastructure/Operations, Very High); Medium for A-01 and A-04; lightest for A-02. At seed stage the A-01/A-04 CTO often owns this personally and absorbs CIO scope; the dedicated platform investment is a scaleup signal.

**Proficiency levels.**
- **Practitioner.** Runs cloud and CI/CD reliably; provisions most infrastructure as code; can point to a shared toolchain even if it is a wiki of conventions rather than a product.
- **Advanced.** Treats the platform as a product with a roadmap and named owners; standardizes a golden path that a majority of teams adopt; maps to CNCF maturity (Operational to Scalable) and self-service provisioning is the default, not the exception.
- **Expert.** Platform measurably reduces lead time and onboarding friction across the org; capacity, cost, and reliability are engineered together (FinOps and SRE practices embedded); team interactions follow X-as-a-Service rather than ticket queues.
- **World-Class.** Platform is a durable competitive advantage: new teams reach production in days, adoption is near-universal because the paved road is the easiest road, and platform investment is justified to the board in unit-economics terms.

**Evidence signals.** Internal developer platform with a published catalog and SLAs; IaC coverage and drift reports; CNCF maturity self-assessment ([S-43]); Well-Architected reviews ([S-25]); platform adoption dashboards; cloud cost allocation by team and service.

**KPIs/OKRs (reference only; see Section 7).** M-20 Platform Adoption Rate (leading), M-21 Developer Onboarding Time-to-First-Commit (leading), M-09 SLO Attainment / Error-Budget Burn (leading and lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Read M-20 and M-21 as a counterbalanced pair: high adoption with rising onboarding time signals a heavy, not a helpful, platform.

**Anti-patterns.** Building a platform nobody adopts (a resume-driven internal product with no customer). Ticket-driven ops dressed up as a platform team. Multi-cloud as a slogan with no portability and double the operational toil.

**Practice drills (30 to 60 days).** Pick one painful workflow (new service bootstrap, secret rotation) and turn it into a self-service paved-path template; instrument adoption weekly. Stand up a thin platform-as-product feedback loop: a backlog, two named internal customers, and a satisfaction pulse.

**Try this next week.** Time how long it takes a brand-new engineer to ship a one-line production change end to end, then publish that number to your leadership team as the platform's headline metric.

Load-bearing sources: [S-43], [S-19], [S-20], [S-25], [S-15].

### C-09 Technical Quality, Reliability and Security-by-Design

**Definition.** Owns engineered quality and resilience and security-by-design inside the product and SDLC: SLOs and error budgets, incident discipline, and a secure software lifecycle built on NIST SSDF ([S-18]), SLSA build provenance ([S-21]), and OpenSSF practices ([S-22]). The broad cybersecurity program (identity, GRC, SOC) is the CISO partnership; the CTO owns making quality and security a property of how software is built, not a gate bolted on afterward.

**Archetype weighting.** Heaviest for A-03 (Very High) with A-01 and A-04 High; lightest for A-02. At seed stage the CTO commonly absorbs CISO scope and must still meet a credible security-by-design bar for enterprise buyers and diligence.

**Proficiency levels.**
- **Practitioner.** Has SLOs for top services and runs blameless postmortems; security scanning (SAST/dependency) is in CI; critical vulnerabilities get fixed, if reactively.
- **Advanced.** Error budgets govern release decisions, not just dashboards; SSDF practice groups (PO, PS, PW, RV) are mapped to real controls; secure defaults and threat modeling are part of design review.
- **Expert.** Reliability and security are leading indicators that change behavior: error-budget burn pauses feature work, build provenance is attested (SLSA), and remediation SLAs for critical vulnerabilities are met consistently and measured.
- **World-Class.** Quality and security are an org-wide reflex and a sales asset: resilience is tested by design (chaos and game days), supply-chain integrity is continuously verified, and the CTO can evidence the posture to regulators, auditors, and the board on demand.

**Evidence signals.** SLO and error-budget policy; incident reviews with action-item closure; SSDF control mapping ([S-18]); SLSA attestations and OpenSSF Scorecard runs ([S-21], [S-22]); SBOMs per release ([S-24]); vulnerability remediation SLA reporting; chaos/game-day records.

**KPIs/OKRs (reference only; see Section 7).** M-09 SLO Attainment / Error-Budget Burn (leading and lagging), M-04 Failed-Deployment Recovery Time (lagging), M-10 Escaped Defect & Rework Rate (lagging), M-11 Incident Frequency / MTBF (lagging), M-12 Critical Vulnerability Remediation Time (leading), M-13 Software Supply-Chain Integrity (leading). Apply the Goodhart caution: never reward a single number such as low incident count, which invites under-reporting; read reliability and security as a counterbalanced set.

**Anti-patterns.** SLOs that exist on a wiki but never block a release. Security as a pre-launch gate rather than a design property (the "left of the gate is someone else's problem" trap). Heroic MTTR that masks chronic fragility nobody is funded to fix.

**Practice drills (30 to 60 days).** Adopt an error-budget policy for one tier-1 service and actually enforce one freeze when it burns. Map your SDLC to the four SSDF practice groups and close the single biggest gap (often provenance or third-party vulnerability SLAs).

**Try this next week.** Pull the current remediation time for your open critical and high vulnerabilities, set a written SLA, and put the breach count on the next engineering review agenda.

Load-bearing sources: [S-18], [S-19], [S-21], [S-22], [S-24].

### C-10 Sourcing, Vendor, Open Source and Ecosystem

**Definition.** Owns strategic technology sourcing: vendor selection and management, open-source strategy and the OSPO (open-source program office), software-supply-chain integrity (SBOM, provenance), partner and ecosystem relationships, and technology due diligence on what the org buys, consumes, or acquires.

**Archetype weighting.** Heaviest for A-02 and A-03 (both High), with A-01 and A-04 Medium. Ecosystem and partner leverage skews A-02 (external/strategy); vendor and supply-chain operations skew A-03 (operations). Early-stage CTOs make these calls personally with little procurement support.

**Proficiency levels.**
- **Practitioner.** Tracks major vendors and renewals; consumes open source pragmatically; maintains at least a dependency inventory and license awareness.
- **Advanced.** Build-vs-buy-vs-partner decisions are framed with explicit total-cost and exit criteria; an OSPO or equivalent policy governs OSS consumption and contribution; SBOMs are produced for shipped software ([S-24]).
- **Expert.** Supply-chain integrity is continuously verified (SLSA build levels, OpenSSF Scorecard on key dependencies); vendor concentration and lock-in are managed risks with quantified exit paths; ecosystem partnerships create measurable distribution or capability leverage.
- **World-Class.** Sourcing is a strategic moat: the org shapes ecosystems it depends on (upstream contribution, standards influence), supply-chain assurance is a differentiator in enterprise sales, and bet-level ROI is evidenced rather than asserted.

**Evidence signals.** Vendor register with concentration and exit analysis; OSPO charter and contribution policy; SBOM coverage and SLSA/Scorecard reports ([S-21], [S-22], [S-24]); technology due-diligence playbook; cloud and license cost benchmarks against market ([S-39]); documented build-vs-buy decisions.

**KPIs/OKRs (reference only; see Section 7).** M-13 Software Supply-Chain Integrity (leading), M-18 Technology-Bet ROI / Engineering Cost-to-Value (lagging), M-14 Cloud Unit Cost / Cost-per-Transaction (lagging). Read M-13 alongside M-18: tightening supply-chain assurance has a cost that must be justified against the value and risk it offsets.

**Anti-patterns.** Single-vendor lock-in with no costed exit (discovered only at renewal leverage time). Open-source consumption with no provenance or license hygiene until a CVE or audit forces it. "Strategic partnerships" that generate logos and press but no measurable leverage.

**Practice drills (30 to 60 days).** Run an SBOM and Scorecard sweep on your top ten production dependencies and triage the riskiest. Take your two largest vendors and write a one-page costed exit scenario for each.

**Try this next week.** List your top five technology vendors by spend and by criticality, and flag any that score high on both with no documented alternative.

Load-bearing sources: [S-21], [S-22], [S-24], [S-39], [S-18].
