# QA research report: ciso

- verified_at: 2026-06-01T07:16:41Z
- framework access_date: 2026-05-29
- sources: 36 | prose claims: 73
- status counts: changed=3, dead=1, ok=49, unverifiable=56

## Sources

| key | label | status | proposed tag | observed |
|---|---|---|---|---|
| nist-csf | [S1] | ok |  | NIST CSF 2.0 (Feb 2024) confirmed current; six functions including the new Govern (Identify, Protect, Detect, Respond, Recover, Govern). Blog post on page celebrates 'Two Years of CSF 2.0' dated Feb 24, 2026. |
| nist-800-37 | [S2] | ok |  | NIST SP 800-37 Rev. 2 confirmed, titled 'Risk Management Framework for Information Systems and Organizations: A System Life Cycle Approach for Security and Privacy', finalized December 2018. |
| nist-800-53 | [S3] | ok |  | NIST SP 800-53 Rev. 5 confirmed, titled 'Security and Privacy Controls for Information Systems and Organizations', published Sep 2020 with updates through Dec 2020; a minor release 5.2.0 issued Aug 2025 adds new controls but the revision number remains Rev. 5. |
| nist-800-61 | [S4] | ok |  | NIST SP 800-61 Rev. 3 confirmed, titled 'Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile', published April 2025. Explicitly described as a CSF 2.0 Community Profile. |
| nist-800-160 | [S5] | ok |  | NIST SP 800-160 Vol. 1 Rev. 1 confirmed, titled 'Engineering Trustworthy Secure Systems', published November 2022. |
| nist-800-171 | [S6] | ok |  | NIST SP 800-171 Rev. 3 confirmed, titled 'Protecting Controlled Unclassified Information in Nonfederal Systems and Organizations', published May 2024. |
| nist-ssdf | [S7] | ok |  | NIST SP 800-218 confirmed, titled 'Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities', published February 2022. |
| nist-ai-rmf | [S8] | ok |  | NIST AI RMF 1.0 (NIST.AI.100-1) confirmed, released January 26, 2023. Page also references a Generative AI Profile (AI 600-1, July 2024) and a Critical Infrastructure concept note (April 2026), but the foundational AI RMF 1.0 document is unchanged. |
| nist-nice | [S9] | ok |  | NIST SP 800-181 Rev. 1 confirmed, titled 'Workforce Framework for Cybersecurity (NICE Framework)', published November 2020. |
| iso-27001 | [S10] | ok |  | ISO/IEC 27001:2022 confirmed as current edition (Edition 3, October 2022). An Amendment 1:2024 for climate action changes was published but does not change the base edition year. The :2022 designation remains correct. |
| iso-27002 | [S11] | ok |  | ISO/IEC 27002:2022 confirmed with 93 controls reorganized into 4 themes (Organizational, People, Physical, Technological), consolidating the prior 114 controls. Edition is 2022. |
| iso-42001 | [S12] | ok |  | ISO/IEC 42001:2023 confirmed, titled 'Artificial Intelligence Management System', published December 2023. Described as the world's first certifiable management system standard for AI. |
| cobit | [S13] | ok |  | COBIT 2019 confirmed on page with 40 governance and management objectives. Five-domain structure is well-documented public knowledge (Evaluate/Direct/Monitor; Align/Plan/Organize; Build/Acquire/Implement; Deliver/Service/Support; Monitor/Evaluate/Assess) though not enumerated on the page itself. |
| cis-controls | [S14] | ok |  | CIS Controls v8.1 confirmed on page with the addition of the Govern security function from NIST CSF 2.0. The 18 Controls count is consistent with v8 lineage (v8 introduced 18 controls, v8.1 is an iterative update that does not change the count). |
| fair | [S15] | ok |  | Open FAIR Body of Knowledge confirmed at opengroup.org. The page describes the O-RA (Risk Analysis) and O-RT (Risk Taxonomy) standards under the Open FAIR brand. The claim correctly attributes it to the Open Group; the FAIR Institute is a separate promoting organization not directly featured on this URL but co-associated in the industry. |
| eu-nis2 | [S16] | ok |  | EU NIS2 Directive (Directive (EU) 2022/2555) confirmed. Transposition deadline was 17 October 2024 and most member states missed it, consistent with the 'largely missed' characterization. As of Jan 2026 the Commission proposed targeted amendments. |
| eu-dora | [S17] | ok |  | EU DORA (Regulation (EU) 2022/2554) confirmed. Application date of 17 January 2025 explicitly confirmed on ESMA page. |
| eu-ai-act | [S18] | changed | [Volatile - verified June 2026, reverify before use] | EU AI Act (Regulation (EU) 2024/1689) confirmed. Claim states 'phased application from 2 Feb 2025' — that date is correct for the first wave (prohibited AI practices, AI literacy). However, as of June 2026 the rollout has advanced significantly: governance rules applied Aug 2025; full applicability (with exceptions) is Aug 2026. The phased timeline is still active and the claim correctly describes the start of application, but the regulation is now substantially in force and the 'phased' characterization is date-sensitive. |
| gdpr | [S19] | ok |  | EU GDPR (Regulation (EU) 2016/679) confirmed applicable since 25 May 2018. URL itself returned empty/blank content but EUR-Lex search results confirm the regulation number, full title, and applicable date. |
| sec-cyber-disclosure | [S20] | ok |  | SEC Cybersecurity Disclosure Rules 2023 confirmed. Direct URL returned 403 but SEC search results confirm adoption on July 26, 2023, Form 8-K Item 1.05 for material incident disclosure, and Reg S-K Item 106 for annual risk management disclosures. |
| hipaa-security-rule | [S21] | ok |  | HIPAA Security Rule (45 CFR Part 164 Subpart C) confirmed current. HHS URL returned 403 but search confirms the rule is codified at 45 CFR Part 164 Subpart C. The Dec 2024 NPRM was published Dec 27, 2024 in the Federal Register and comments were due March 7, 2025; as of June 2026 it remains a proposed rule, not finalized — consistent with the claim. |
| pci-dss | [S22] | changed | [Volatile - verified June 2026, reverify before use] | PCI DSS v4.0.1 confirmed (blog post dated June 11, 2024). The claim states 'future-dated v4.x requirements effective 31 Mar 2025' — as of June 2026 that date has passed: all 51 future-dated requirements are now fully mandatory and in effect. The framework itself is unchanged (v4.0.1 remains current) but the 'future-dated' characterization is now stale; requirements that were future-dated are now present-dated and enforceable. |
| cisa-ztmm | [S23] | ok |  | CISA Zero Trust Maturity Model v2.0 confirmed, released April 2023, with five pillars (Identity, Devices, Networks, Applications and Workloads, Data). URL returned 403 but confirmed via CISA.gov search results including the direct PDF link. |
| cisa-cpg | [S24] | ok |  | CISA Cross-Sector Cybersecurity Performance Goals (CPGs) page confirmed live. A CPG 2.0 was released in late 2025, adding a Govern function and aligning with NIST CSF 2.0. The claim does not specify a version number, so the live page representing the current CPGs is accurate. |
| enisa-threat-landscape | [S25] | ok |  | ENISA Threat Landscape 2025 confirmed at the stated URL, published October 1, 2025, analyzing 4,875 incidents from July 2024 to June 2025. Version 1.2 (link fixes only) released January 9, 2026. |
| ncsc-board-toolkit | [S26] | ok |  | UK NCSC Cyber Security Toolkit for Boards confirmed at the stated URL. Page describes it as resources to help boards implement the Cyber Governance Code of Practice, organized around five core principles (Risk Management, Strategy, People, Incident Planning/Response/Recovery, Assurance/Oversight). |
| nacd-cyber-handbook | [S27] | dead | [UNVERIFIED - confirm before use] | The URL for the NACD Director's Handbook on Cyber-Risk Oversight (2023 edition) returned HTTP 404. The 2023 edition content (six principles, CISA/FBI foreword) is confirmed via search. A new 2026 fifth edition was published April 16, 2026 at a different URL (nacdonline.org/…/2026-cyber-risk-oversight/). The specific 2023-edition URL in the source list is no longer live. |
| mit-cisr | [S28] | changed | [Volatile - verified June 2026, reverify before use] | cisr.mit.edu is live (MIT Center for Information Systems Research) but the page content focuses on digital transformation and AI governance broadly; it does not prominently feature the CAMS (Cybersecurity at MIT Sloan) branding. CAMS is a distinct MIT initiative at cams.mit.edu that does board cyber-governance research. The claim bundles MIT CISR and CAMS under one URL but they are separate entities; the named CAMS research is accessible at cams.mit.edu, not the cited cisr.mit.edu. |
| wef-cyber-outlook | [S29] | ok |  | WEF Global Cybersecurity Outlook 2026 confirmed, published January 12, 2026, produced with Accenture. Key finding: 94% of survey respondents name AI as the most significant driver of cybersecurity change. URL itself returned 403 but publication confirmed via WEF website search results and the report PDF. |
| verizon-dbir | [S30] | ok |  | Verizon 2025 DBIR confirmed as 18th annual edition, analyzing 22,052 incidents including 12,195 confirmed breaches. Key figures: third-party involvement doubled to 30% of breaches; human element in 60% of breaches; stolen credentials in ~22% as initial access vector. |
| isc2-workforce | [S31] | ok |  | ISC2 Cybersecurity Workforce Study 2025 confirmed, published December 4, 2025, with skills-gap focus. Key figures: 95% report at least one skills need; 59% cite critical or significant shortages; AI is top skills priority at 41%. |
| ibm-breach-cost | [S35] | ok |  | IBM Cost of a Data Breach Report 2025 confirmed. Global average cost USD 4.44 million (down from USD 4.88M in 2024). Mean breach lifecycle of 241 days (nine-year low). URL returned 403 but confirmed via IBM.com search results and third-party summaries. |
| ians-budget-benchmark | [S36] | ok |  | IANS Research and Artico Search 2025 Security Budget Benchmark confirmed. Security budget as percentage of IT spend: 10.9% (declined from 11.9%). Survey of 587 CISOs conducted April 2025, released August 5, 2025. |
| korn-ferry | [S32] | ok |  | Korn Ferry Leadership Architect page confirmed live. Page explicitly references 38 competencies. The 4 Factors / 12 Clusters structure is not enumerated on this page but is consistently cited in public Korn Ferry materials and is part of the publicly documented framework structure. |
| spencer-stuart | [S33] | ok |  | Spencer Stuart CISO role page confirmed live. Page describes Spencer Stuart as 'a leader in helping corporate boards attract the cybersecurity expertise they need in the boardroom' with multiple CISO-role and board-readiness articles. |
| gartner-odm | [S34] | ok |  | Gartner Outcome-Driven Metrics (ODM) and Protection-Level Agreements (PLAs) confirmed as active public Gartner research. URL itself returned 403 (Gartner paywall) but the Gartner glossary entry and public articles confirm ODM and PLA are published public-facing concepts used in CISO-effectiveness research. |

## Flagged prose claims

- **PC-001** [unverifiable] [UNVERIFIED - confirm before use] — The tag 'Every KPI typical range marked [UNVERIFIED] is a local target to set, not a benchmark' is an intentional org-specific placeholder in limitations.md; no external basis to verify.
  - evidence: https://www.verizon.com/business/resources/reports/dbir/ (2026-06-01T06:16:41Z)
- **PC-013** [unverifiable] [UNVERIFIED - confirm before use] — The '69%' appears inside a crosswalk table cell (\| 69%) \| Medium \| [Inferred] \|) as an internal scoring value referencing the Gartner 69% stat. The table cell itself is an inferred framework alignment, not a directly verifiable external claim.
  - evidence: https://www.gartner.com/en/newsroom/press-releases/2023-08-28-gartner-survey-finds-69-percent-of-top-performing-cisos-dedicate-time-for-personal-professional-development (2026-06-01T06:16:41Z)
- **PC-014** [unverifiable] [UNVERIFIED - confirm before use] — The excerpt is crosswalk table metadata noting '69% reserve development time; ~3x non-IT stakeholder engagement' as the Gartner basis for a crosswalk cell annotation, plus '2026 access (sole public source for this crosswalk)'. The underlying Gartner statistics are individually confirmed, but this combined annotation as a crosswalk cell basis label cannot be externally verified.
  - evidence: https://www.gartner.com/en/newsroom/press-releases/2023-08-28-gartner-survey-finds-69-percent-of-top-performing-cisos-dedicate-time-for-personal-professional-development (2026-06-01T06:16:41Z)
- **PC-070** [unverifiable] [UNVERIFIED - confirm before use] — Tag in §9 of sections8-13.md explicitly labels spans-and-layers guidance as 'practitioner rules of thumb, not benchmarked figures'. This is an intentional org-context placeholder with no external source.
  - evidence: https://www.verizon.com/business/resources/reports/dbir/ (2026-06-01T06:16:41Z)
- **PC-071** [unverifiable] [UNVERIFIED - confirm before use] — Tag in §9 of sections8-13.md marks 'security spend as a share of revenue' as requiring confirmation against a sector-matched benchmark before publishing. This is an intentional sector/org-specific placeholder.
  - evidence: https://www.prnewswire.com/news-releases/ians-research-and-artico-search-release-security-budget-benchmark-report-302521455.html (2026-06-01T06:16:41Z)
- **PC-072** [unverifiable] [UNVERIFIED - confirm before use] — Tag in §9 marks a 'defensible team-size or analyst-per-asset ratio for a specific organization' as requiring derivation from that organization's own workload and risk profile. Explicitly org-specific; no universal public benchmark applies.
  - evidence: https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study (2026-06-01T06:16:41Z)
- **PC-073** [unverifiable] [UNVERIFIED - confirm before use] — Tag in §10 (APAC section) marks jurisdiction-specific obligations as requiring per-jurisdiction confirmation rather than assuming a single regional standard. This is an intentional legal-obligation placeholder across heterogeneous APAC jurisdictions.
  - evidence: https://digital-strategy.ec.europa.eu/en/policies/nis2-directive (2026-06-01T06:16:41Z)
- **PC-015** [unverifiable] [UNVERIFIED - confirm before use] — Internal framework domain weight (30% for Domain A: Business and Leadership); no universal external benchmark for domain weighting in a CISO competency rubric.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-016** [unverifiable] [UNVERIFIED - confirm before use] — Internal framework domain weight (25% for Domain B: Architecture and Technical); no universal external benchmark for domain weighting.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-017** [unverifiable] [UNVERIFIED - confirm before use] — Internal framework domain weight (25% for Domain C: Operations and Resilience); no universal external benchmark for domain weighting.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-018** [unverifiable] [UNVERIFIED - confirm before use] — Internal framework domain weight (20% for Domain D: Governance, Risk and Regulatory); no universal external benchmark for domain weighting.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-019** [unverifiable] [UNVERIFIED - confirm before use] — Illustrative worked-example arithmetic result (2.50/4 x 100 = 62.5%, displayed as 63%); not an external benchmark, purely internal calculation.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-020** [unverifiable] [UNVERIFIED - confirm before use] — Interview case question scenario (Board cuts proposed budget by 20%); purely illustrative framing, not an external statistic or benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-021** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder explanation; the passage acknowledges that no universal public target exists for CISO metrics and uses [UNVERIFIED] to flag org-set values.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-022** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-01 (MTTD); no universal public value exists — each org sets its own MTTD target based on risk appetite.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-023** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-02 (MTTC); no universal public value exists — each org sets its own MTTC target.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-024** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-03 (MTTRec); no universal public value exists — each org sets targets bound to declared RTO per service tier.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-025** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-04 (Critical/High Vulnerability SLA Compliance); SLA windows and targets are set per organization, not universal.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-026** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-05 (MTTR-vuln); no universal public value — target is driven by organization's own SLA window.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-027** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-06 (Patch/Update Coverage within SLA); no universal public target — each program sets its own SLA window and coverage target.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-028** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-07 (Control Coverage vs Target Framework); target is set by the program against the chosen framework baseline.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-030** [unverifiable] [UNVERIFIED - confirm before use] — Internal best-practice target recommendation (100% MFA coverage for privileged accounts); this is a program goal stated in the framework, not an externally published universal benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-031** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-08 (MFA/Phishing-Resistant Auth Coverage, workforce-wide); no universal public value — workforce-wide target is set per org.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-032** [unverifiable] [UNVERIFIED - confirm before use] — Internal best-practice target (100% privileged access review on-cycle completion); a program goal stated in the framework, not an externally published universal benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-033** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-09 (Privileged Access Review Completion); cycle and target are set per organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-036** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-11 (Security Training Completion); no universal public target — programs set their own completion targets.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-038** [unverifiable] [UNVERIFIED - confirm before use] — Internal best-practice target recommendation (100% assessment coverage of critical vendors); a program goal stated in the framework, not an externally published universal benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-039** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-13 (Third-Party Finding Closure); target is set against vendor remediation SLAs, not universally published.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-040** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-14 (SBOM Coverage for Critical Apps); programs set their own phased rollout targets, no universal published benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-041** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-15 (Cloud Critical Misconfiguration Rate); trend toward zero is the direction but no universal numeric target exists.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-042** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-16 IaC Policy-as-Code Pass Rate; no universal public benchmark exists.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-043** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-17 Detection Coverage vs MITRE ATT&CK; coverage is measured against a prioritized technique set, no universal public target.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-044** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-18 Exercise Cadence and Action Closure; cadence and closure target are set by each organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-045** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-19 Recovery Test Success; RTO/RPO values and targets are set per service tier by each organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-046** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-20 Data Classification Coverage; coverage target is set per organization's phased rollout plan.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-047** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI threshold placeholder for M-21 DLP/Sensitive-Data Egress Events; threshold is set based on each organization's risk tolerance.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-048** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-22 Sanctioned AI/Model Inventory Coverage; no universal public target value exists.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-049** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-23 AI Risk/Impact Assessment Completion; target completion rate is set per organization and risk tier.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-050** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-24 Security Program Maturity Score; target tier on the maturity roadmap is set by each organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-051** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-25 KRIs Within Risk Appetite; target share of KRIs within appetite is set per organization's risk statement.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-052** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-26 Audit/Regulatory Findings and Overdue Remediation; overdue target is set by each organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-053** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI benchmark placeholder for M-27 Security Spend Efficiency; benchmarks vary widely by sector and size and require a sector-matched source.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-054** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-28 Quantified Loss Exposure; ALE output is organization- and scenario-specific with no universal range.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-055** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder for M-29 Security Role Vacancy/Time-to-Hire; vacancy rate and time-to-fill targets are set per organization.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-057** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific KPI target placeholder embedded in M-29 worked-examples context; no universal public target for security role vacancy/time-to-hire.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-058** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (230/250 × 100 = 92%) from worked Example 3; this is an illustrative calculation chosen to demonstrate the formula, not an external benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-059** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (92%) from worked Example 3 interpretation; the document itself states these are illustrative inputs, not benchmarks.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-060** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific target placeholder in worked Example 3 (M-04 SLA compliance); program target is set locally, not an externally fixed constant.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-061** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (48/60 × 100 = 80%) from worked Example 4; illustrative calculation to demonstrate M-13 formula, not an external benchmark.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-062** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (80%) from worked Example 4 interpretation; the document explicitly notes numbers are illustrative inputs chosen to demonstrate the formula.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-064** [unverifiable] [UNVERIFIED - confirm before use] — The anchor centers on the 80% illustrative closure rate interpretation (a worked-example result, not an external benchmark). The document labels these as illustrative inputs not benchmarks. The 30% DBIR reference is confirmed separately (PC-063).
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-065** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific target placeholder in worked Example 4 (M-13 closure rate); closure-rate target is set against vendor SLAs, not a universally published constant.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-066** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (88/110 × 100 = 80%) from worked Example 5; illustrative calculation to demonstrate M-07 formula against a hypothetical 110-control scope.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-067** [unverifiable] [UNVERIFIED - confirm before use] — Internal formula arithmetic result (80%) from worked Example 5; the document states these are illustrative inputs not benchmarks. The CSF 2.0 baseline itself is real but the 80% coverage figure is the hypothetical example result.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-068** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific target placeholder in worked Example 5 (M-07 control coverage); roadmap target tier is set locally per each organization's maturity goals.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)
- **PC-069** [unverifiable] [UNVERIFIED - confirm before use] — Org-specific/illustrative placeholder in worked Example 6 (M-28 FAIR/ALE); the document explicitly labels all input values as illustrative and not benchmarks.
  - evidence: https://ciso-framework.local/internal-target-placeholder (2026-06-01T06:16:41Z)

## Most important to reverify

`eu-ai-act` is **changed** — EU AI Act (Regulation (EU) 2024/1689) confirmed. Claim states 'phased application from 2 Feb 2025' — that date is correct for the first wave (prohibited AI practices, AI literacy). However, as of June 2026 the rollout has advanced significantly: governance rules applied Aug 2025; full applicability (with exceptions) is Aug 2026. The phased timeline is still active and the claim correctly describes the start of application, but the regulation is now substantially in force and the 'phased' characterization is date-sensitive.
