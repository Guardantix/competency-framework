# sources.md — Master Source Registry (LOCKED CONTRACT)

Every citation anywhere must trace to an S-ID here. Cite by S-ID; reconciliation renumbers to Section 14 endnotes.
**Access date for all entries: 2026-05-29** unless noted. Type = Primary/Official (P) or Secondary (S).
To append: WebFetch the page, confirm the fact, add a row with a new S-ID, set Type, record access date 2026-05-29.

## A. Developer-productivity & delivery research
| S-ID | Source | Type | Verified fact (2026-05-29) | URL |
|---|---|---|---|---|
| S-01 | DORA 2025 State of DevOps / State of AI-Assisted Software Development (Google Cloud / DORA) | P | 2025 edition reframed around AI-assisted software development; introduced **seven team archetypes** (incl. Harmonious High-Achievers, Pragmatic Performers, Stable and Methodical, Constrained by Process, Legacy Bottleneck, Foundational Challenges); **dropped** the Elite/High/Medium/Low ranking; ~5,000 responses; finds AI is an amplifier, raising throughput but correlating with more instability/rework. | https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report |
| S-02 | DORA core program (dora.dev) | P | The five delivery metrics: deployment frequency, lead time for changes, change failure rate, failed-deployment recovery time, plus reliability. | https://dora.dev/ |
| S-03 | Accelerate (Forsgren, Humble, Kim, 2018, IT Revolution) | P | Foundational research establishing the four key delivery metrics and their link to organizational performance. [confirm edition/page at cite-time] | https://itrevolution.com/product/accelerate/ |
| S-04 | SPACE framework (Forsgren, Storey, Maddila, Zimmermann, Houck, Butler, 2021) | P | Five dimensions: Satisfaction & well-being, Performance, Activity, Communication & collaboration, Efficiency & flow. Published ACM Queue / CACM. | https://cacm.acm.org/practice/the-space-of-developer-productivity/ |
| S-05 | DevEx framework (Noda, Storey, Forsgren, Butler, 2023, ACM Queue) | P | Three dimensions of developer experience: feedback loops, cognitive load, flow state. [confirm at cite-time] | https://queue.acm.org/detail.cfm?id=3595878 |
| S-06 | DX Core 4 (DX; Tacho, Noda, with DORA/SPACE/DevEx authors, 2024) | P | Unifies DORA/SPACE/DevEx; four dimensions: speed, effectiveness (Developer Experience Index, 14-item DXI), quality (e.g., change failure rate), impact (% time on new capabilities). Speed/quality/impact are lagging; DXI is leading. | https://getdx.com/research/measuring-developer-productivity-with-the-dx-core-4/ |
| S-54 | DX Core 4 2024 Benchmarks (DX / getdx) | P | 2024 benchmarks (verified 2026-05-29): top-quartile diffs per engineer per week 4.3 (small/medium tech), 3.3 (large non-tech); change failure rate mean 2.8% to 4.6% across demographic groups; recommends using P75 values as targets. | https://newsletter.getdx.com/p/2024-benchmarks-for-the-dx-core-4 |

## B. Software/systems engineering bodies of knowledge
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-07 | SWEBOK Guide v4.0 (IEEE Computer Society, 2024) | P | Released 15 Oct 2024; 18 knowledge areas; three new KAs: Software Architecture, Software Engineering Operations, Software Security; Agile/DevOps integrated. | https://www.computer.org/education/bodies-of-knowledge/software-engineering |
| S-08 | INCOSE Systems Engineering Handbook, 5th ed. (2023) | P | 5th edition (2023), consistent with and elaborating ISO/IEC/IEEE 15288:2023 system life-cycle processes. | https://www.incose.org/products-and-publications/se-handbook |
| S-09 | ISO/IEC/IEEE 15288:2023 (system life-cycle processes) | P | 2023 revision; system life-cycle process outcomes, activities, tasks. | https://www.iso.org/standard/81702.html |
| S-10 | Technology Readiness Levels (NASA / US DoD; ISO 16290 for space) | P | TRL 1-9 maturity scale. [confirm specific scale/source at cite-time] | https://www.nasa.gov/directorates/heo/scan/engineering/technology/technology_readiness_level |

## C. Architecture
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-11 | TOGAF Standard, 10th Edition (The Open Group, 2022; 2025 Update exists) | P | 10th Edition describes the Architecture Development Method (ADM); modular structure; removed ADM arrowheads (phases not strictly sequential). Confirm whether to cite the 2025 Update. | https://pubs.opengroup.org/togaf-standard/ |
| S-12 | ISO/IEC/IEEE 42010 (architecture description) | P | Standard for architecture description (revised 2022). [confirm year at cite-time] | https://www.iso.org/standard/74393.html |
| S-13 | Building Evolutionary Architectures (Ford, Parsons, Kua; practitioner reference) | S | Fitness functions; evolutionary architecture. Practitioner reference, not a standard. | https://www.thoughtworks.com/insights/books/building-evolutionary-architectures |
| S-14 | C4 model (Brown) & arc42 (community/practitioner references) | S | Architecture visualization (C4) and documentation template (arc42). Community references, not standards. | https://c4model.com/ |

## D. Engineering org & operating model
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-15 | Team Topologies (Skelton & Pais, 2019, IT Revolution) | P | Four team types: stream-aligned, enabling, complicated-subsystem, platform. Three interaction modes: collaboration, X-as-a-Service, facilitating. Cognitive load; Conway's Law as design constraint. | https://teamtopologies.com/key-concepts |
| S-16 | Product operating model (Cagan / SVPG: INSPIRED, EMPOWERED, TRANSFORMED) | S | Product operating model literature. [confirm specific claim at cite-time] | https://www.svpg.com/books/ |
| S-17 | Conway's Law (Conway, 1968) | S | Organizations design systems that mirror their communication structures. | https://www.melconway.com/Home/Conways_Law.html |

## E. Cloud, reliability, security-by-design, supply chain
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-18 | NIST SSDF, SP 800-218 v1.1 (2022); SP 800-218A (2024, GenAI) | P | Four practice groups (PO, PS, PW, RV), 19 practices, 42 tasks; SP 800-218A extends to generative AI / foundation models. | https://csrc.nist.gov/pubs/sp/800/218/final |
| S-19 | Google SRE Book & SRE Workbook (O'Reilly / sre.google) | P | SLOs, error budgets, toil. | https://sre.google/books/ |
| S-20 | FinOps Framework (FinOps Foundation) | P | Principles; four domains (Understand usage & cost; Optimize; Quantify/Plan & manage; Continuous improvement); Scopes added in the 2025 Framework. | https://www.finops.org/framework/ |
| S-21 | SLSA — Supply-chain Levels for Software Artifacts (OpenSSF) | P | Build-provenance assurance levels (v1.0, 2023, Build track L1-L3; older material references up to L4 — confirm current level set at cite-time). | https://slsa.dev/ |
| S-22 | OpenSSF Scorecard (OpenSSF) | P | Automated security-practice checks (18+ checks; each scored 0-10). | https://openssf.org/projects/scorecard/ |
| S-23 | NIST CSF 2.0 (2024) | P | Released Feb 2024; added the **Govern** function; six functions (Govern, Identify, Protect, Detect, Respond, Recover); applies to all organizations. | https://www.nist.gov/cyberframework |
| S-24 | SBOM standards: SPDX (ISO/IEC 5962:2021) & CycloneDX (OWASP) | P | Software bill of materials formats. [confirm at cite-time] | https://spdx.dev/ |
| S-25 | Cloud Well-Architected Frameworks (AWS, Azure, Google Cloud) | P | Vendor well-architected pillars. [confirm specific pillar at cite-time] | https://aws.amazon.com/architecture/well-architected/ |

## F. Data, AI/ML governance
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-26 | NIST AI RMF (AI 100-1, Jan 2023) | P | Four functions: Govern, Map, Measure, Manage. | https://www.nist.gov/itl/ai-risk-management-framework |
| S-27 | NIST AI RMF Generative AI Profile (NIST-AI-600-1, Jul 2024) | P | Released 26 Jul 2024; 12 generative-AI risk categories; suggested actions against the RMF Core. | https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence |
| S-28 | ISO/IEC 42001:2023 (AI management system) | P | First AI management system standard (AIMS); published Dec 2023; risk management, impact assessment, lifecycle, supplier oversight. | https://www.iso.org/standard/42001 |

## G. Regulators / authorities (CTO awareness/partnership)
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-29 | EU AI Act (Regulation (EU) 2024/1689) | P | In force 1 Aug 2024; prohibited practices + AI literacy from **2 Feb 2025**; GPAI rules from **2 Aug 2025**; high-risk (Annex III) + transparency from **2 Aug 2026**; full application (incl. AI in regulated products) **2 Aug 2027**. A simplification/possible-delay discussion was ongoing in 2025 — confirm current dates at cite-time. | https://artificialintelligenceact.eu/implementation-timeline/ |
| S-30 | EU DORA — Digital Operational Resilience Act (Reg (EU) 2022/2554) | P | In force 16 Jan 2023; **applies from 17 Jan 2025**; no grace period; covers EU financial entities. | https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/digital-operational-resilience-act-dora |
| S-31 | EU Cyber Resilience Act (Reg (EU) 2024/2847) | P | In force 10 Dec 2024; conformity-assessment-body notification from 11 Jun 2026; vulnerability/incident reporting from **11 Sep 2026**; main obligations from **11 Dec 2027** for products with digital elements. | https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act |
| S-32 | GDPR (Regulation (EU) 2016/679) | P | EU data protection regulation. [confirm specific article at cite-time] | https://gdpr.eu/ |
| S-33 | Sector software-safety regimes: IEC 62304 (medical device SW); ISO 26262 (automotive functional safety); ISO/SAE 21434 (automotive cybersecurity) | P | Safety/cybersecurity standards by sector. [confirm specific clause at cite-time] | https://www.iso.org/standard/68383.html |
| S-34 | Digital accessibility: WCAG (W3C); EU Accessibility Act; US Section 508/ADA | P | Accessibility requirements. [confirm at cite-time] | https://www.w3.org/WAI/standards-guidelines/wcag/ |
| S-35 | Export controls: US EAR / ITAR | P | Export-control regimes relevant to deep-tech/hardware. [confirm at cite-time] | https://www.bis.doc.gov/ |

## H. Skills, workforce, market benchmarks
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-36 | SFIA 9 (SFIA Foundation, 2024) | P | Published 30 Oct 2024; 147 skills (up from 121 in SFIA 8); 7 levels of responsibility; behavioural factors expanded. | https://sfia-online.org/en/sfia-9 |
| S-37 | Stack Overflow Developer Survey | S | Annual developer survey (tools, compensation, sentiment). [confirm year/figure at cite-time] | https://survey.stackoverflow.co/ |
| S-38 | GitHub Octoverse | S | Annual report on open-source/developer activity. [confirm year/figure at cite-time] | https://octoverse.github.com/ |
| S-39 | Flexera State of the Cloud | S | Annual cloud-cost and adoption benchmarks. [confirm year/figure at cite-time] | https://www.flexera.com/about-us/press-center |

## I. Governance / board
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-40 | NACD Director's Handbook material (technology & digital oversight) | S | Board technology/digital oversight guidance. [confirm specific item at cite-time] | https://www.nacdonline.org/ |
| S-41 | MIT CISR research (operating-model archetypes; digitally savvy boards/executives) | S | Operating-model archetypes; digital savviness research. [confirm specific finding at cite-time] | https://cisr.mit.edu/ |
| S-42 | WEF technology & digital outlooks | S | World Economic Forum technology outlooks. [confirm specific report at cite-time] | https://www.weforum.org/ |

## J. Platform engineering maturity
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-43 | CNCF Platform Engineering Maturity Model (2023) | P | Published Nov 2023 (KubeCon Chicago); five aspects (Investment, Adoption, Interfaces, Operations, Measurement) across four levels (Provisional, Operational, Scalable, Optimizing). | https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/ |

## K. Executive-search / leadership & CTO archetype taxonomies (handle per Protocol 0.4)
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-44 | Korn Ferry Leadership Architect (public structure) | S | Publicly described structure: 38 competencies, 12 clusters, 4 factors (Thought, Results, People, Self), plus career stallers/stoppers. Model content itself is proprietary/gated; map only to public structure. | https://www.kornferry.com/capabilities/talent-suite/korn-ferry-assess/leadership-architect |
| S-45 | Spencer Stuart — Chief Technology Officer practice (public) | S | Public framing: "no one-size-fits-all" for engineering/technology leadership as functional lines blur. | https://www.spencerstuart.com/what-we-do/functional-roles/technology-officer/chief-technology-officer |
| S-46 | Spencer Stuart 2025 U.S. Technology Board Index | P | Annual report on board composition/governance for U.S. technology companies. | https://www.spencerstuart.com/research-and-insight/tech-board-index |
| S-47 | Heidrick & Struggles — Technology & AI Officers practice (public) | S | Public material on technology and AI officer roles. [confirm specific claim at cite-time] | https://www.heidrick.com/en/expertise/technology-officers |
| S-48 | McKinsey — CTO archetypes & "A new dawn for the technology officer" | S | Public CTO archetypes (Challenger, Owner, Influencer, Enabler) tied to control/resource environment; technology-officer role evolution. | https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/a-new-dawn-for-the-technology-officer |
| S-49 | Gartner — public CTO & engineering-leadership research/press | S | Public CTO and software-engineering-leadership research. [confirm specific claim at cite-time] | https://www.gartner.com/en/information-technology |
| S-50 | Common editorial CTO archetype groupings (Visionary / Product / Infrastructure-Operational / Big-Thinker) | S | Widely used editorial groupings of CTO types. Editorial, not authoritative; tag [Inferred] where used. | https://www.codemotion.com/magazine/dev-life/cto/different-types-cto/ |

## L. Engineering-leadership practitioner references
| S-ID | Source | Type | Verified fact | URL |
|---|---|---|---|---|
| S-51 | Larson — An Elegant Puzzle; Staff Engineer | S | Engineering-leadership and staff-plus career references. | https://lethain.com/ |
| S-52 | Fournier — The Manager's Path | S | Engineering management career-stage reference. | https://www.oreilly.com/library/view/the-managers-path/9781491973882/ |
| S-53 | IP strategy: USPTO & WIPO public guidance | P | Patent/IP public guidance. [confirm specific item at cite-time] | https://www.uspto.gov/ |

**Notes:** Entries tagged "[confirm ... at cite-time]" were not individually WebFetched this session; the cited domain is canonical and confident, but any specific figure, date, clause, or page taken from them must be WebFetch-verified before stating, per style.md §3. If verification fails, tag the claim `[UNVERIFIED]`.
