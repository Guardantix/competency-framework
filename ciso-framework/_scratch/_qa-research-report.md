# QA research report: ciso

- verified_at: 2026-06-01T15:00:00Z
- framework access_date: 2026-05-29
- sources: 36 | prose claims: 69
- status counts: changed=3, ok=77, unverifiable=25

## Sources

| key | label | status | proposed tag | observed |
|---|---|---|---|---|
| nist-csf | [S1] | ok |  | The NIST Cybersecurity Framework page confirms CSF 2.0 (finalized February 2024) and the six-function structure including the new Govern function. |
| nist-800-37 | [S2] | ok |  | The CSRC page confirms NIST SP 800-37 Rev. 2, Risk Management Framework, published December 2018. |
| nist-800-53 | [S3] | ok |  | The CSRC page confirms NIST SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations. |
| nist-800-61 | [S4] | ok |  | The CSRC page confirms NIST SP 800-61 Rev. 3, a CSF 2.0 Community Profile, published April 2025. |
| nist-800-160 | [S5] | ok |  | The CSRC page confirms NIST SP 800-160 Vol. 1 Rev. 1, Engineering Trustworthy Secure Systems, published November 2022. |
| nist-800-171 | [S6] | ok |  | The CSRC page confirms NIST SP 800-171 Rev. 3, Protecting Controlled Unclassified Information in Nonfederal Systems and Organizations, published May 2024. |
| nist-ssdf | [S7] | ok |  | The CSRC page confirms NIST SP 800-218, Secure Software Development Framework (SSDF) Version 1.1, published February 2022. |
| nist-ai-rmf | [S8] | ok |  | The NIST page confirms the AI Risk Management Framework (AI RMF 1.0, NIST.AI.100-1), released January 26, 2023. |
| nist-nice | [S9] | ok |  | The CSRC page confirms NIST SP 800-181 Rev. 1, Workforce Framework for Cybersecurity (NICE Framework), published November 2020. |
| iso-27001 | [S10] | ok |  | ISO.org blocked direct fetch (403); web search confirms ISO/IEC 27001:2022 Information security management systems is the current edition listed at the iso.org/standard/27001 URL. |
| iso-27002 | [S11] | ok |  | ISO.org blocked direct fetch (403); web search confirms ISO/IEC 27002:2022 Information security controls, consolidating into 93 controls across 4 themes. |
| iso-42001 | [S12] | ok |  | ISO.org blocked direct fetch (403); web search confirms ISO/IEC 42001:2023, the AI management system standard introduced December 2023. |
| cobit | [S13] | ok |  | The ISACA COBIT page confirms COBIT 2019 with the Core Model and its 40 governance/management objectives. |
| cis-controls | [S14] | ok |  | The CIS page confirms CIS Critical Security Controls Version 8.1 (released June 2024), 18 controls with the added Govern security function aligned to NIST CSF 2.0. |
| fair | [S15] | ok |  | The Open Group page confirms the Open FAIR (Factor Analysis of Information Risk) Body of Knowledge, comprising the O-RA and O-RT standards. |
| eu-nis2 | [S16] | ok |  | Page is the EU NIS2 Directive (Directive (EU) 2022/2555) and states the 17 Oct 2024 transposition deadline. |
| eu-dora | [S17] | ok |  | ESMA page confirms EU DORA (Regulation (EU) 2022/2554) applies as of 17 January 2025. |
| eu-ai-act | [S18] | ok |  | Commission page confirms the EU AI Act (Regulation (EU) 2024/1689) with phased application; prohibited-practices and AI-literacy obligations apply from 2 February 2025. |
| gdpr | [S19] | ok |  | EUR-Lex shows Regulation (EU) 2016/679 (GDPR) in force; the 25 May 2018 applicability date is fixed by Article 99 (well-established). |
| sec-cyber-disclosure | [S20] | ok |  | SEC.gov press release blocks automated fetch (403); search confirms the 2023 rules, Form 8-K Item 1.05 due four business days after a materiality determination, and Reg S-K Item 106. |
| hipaa-security-rule | [S21] | ok |  | HHS page blocks automated fetch (403); search confirms the HIPAA Security Rule (45 CFR Part 164 Subpart C) and that the Dec 2024 NPRM is proposed (comments due 7 Mar 2025), not final. |
| pci-dss | [S22] | ok |  | PCI SSC blog confirms PCI DSS v4.0.1 (June 2024) and that the limited revision does not change the 31 March 2025 effective date for the future-dated v4.x new requirements. |
| cisa-ztmm | [S23] | ok |  | CISA page blocks automated fetch (403); search confirms CISA Zero Trust Maturity Model Version 2.0 (April 2023) with five pillars (Identity, Devices, Networks, Applications and Workloads, Data). |
| cisa-cpg | [S24] | ok |  | CISA page blocks automated fetch (403); search confirms the CISA Cross-Sector Cybersecurity Performance Goals (CPGs) at the cited URL (a CPG 2.0 was released Dec 2025, but the page still names the CPGs). |
| enisa-threat-landscape | [S25] | ok |  | ENISA page confirms the ENISA Threat Landscape 2025 with a publication date of 1 October 2025. |
| ncsc-board-toolkit | [S26] | ok |  | NCSC page confirms the UK NCSC Cyber Security Toolkit for Boards (Board Toolkit). |
| nacd-cyber-handbook | [S27] | ok |  | NACD site serves a 404 to automated fetch, but search confirms the cited URL is live and names the NACD/ISA Director's Handbook on Cyber-Risk Oversight (2023 edition), which adds a sixth core principle to the prior five. |
| mit-cisr | [S28] | ok |  | Site confirms MIT CISR (Center for Information Systems Research) at MIT Sloan, the cited governance/digital research center. |
| wef-cyber-outlook | [S29] | ok |  | WEF page blocks automated fetch (403); search confirms the WEF Global Cybersecurity Outlook 2026 (with Accenture) and the 94%-of-leaders-name-AI-as-the-most-significant-driver statistic. |
| verizon-dbir | [S30] | changed | [Volatile - verified June 2026, reverify before use] | The DBIR landing URL now serves the 2026 Data Breach Investigations Report; the cited 2025 (18th annual) edition has rolled over to the next year's report at the same URL. |
| isc2-workforce | [S31] | ok |  | ISC2 page confirms the 2025 ISC2 Cybersecurity Workforce Study, published 4 December 2025, with a skills-gap focus. |
| ibm-breach-cost | [S35] | ok |  | IBM page blocks automated fetch (403); search confirms the IBM Cost of a Data Breach Report 2025 with a USD 4.44M global average and a 241-day mean breach lifecycle. |
| ians-budget-benchmark | [S36] | ok |  | PR Newswire release confirms the IANS Research / Artico Search 2025 Security Budget Benchmark report and the security-as-10.9%-of-IT-spend figure (down from 11.9%). |
| korn-ferry | [S32] | ok |  | Korn Ferry page confirms the Leadership Architect instrument and its 38 competencies (the public 4 Factors / 12 Clusters / 38 Competencies structure); page resolves and names the same instrument. |
| spencer-stuart | [S33] | ok |  | Spencer Stuart page confirms the public CISO-role / board-readiness content the source cites. |
| gartner-odm | [S34] | ok |  | Gartner page blocks automated fetch (403); search confirms the Gartner IT glossary entry for Outcome-Driven Metrics (ODM). |

## Flagged prose claims

- **PC-016** [changed] [Volatile - verified June 2026, reverify before use] — IBM Cost of a Data Breach Report 2025 confirms a 241-day mean breach lifecycle with identify the larger share (158 days identify vs 83 contain); the figure is an annually-republished benchmark.
  - evidence: https://www.ibm.com/think/x-force/2025-cost-of-a-data-breach-navigating-ai (2026-06-01 10:32:00+00:00)
  - evidence: https://www.bluefin.com/bluefin-news/ibms-2025-data-breach-report-key-findings-and-the-years-biggest-attacks/ (2026-06-01 10:32:30+00:00)
- **PC-018** [changed] [Volatile - verified June 2026, reverify before use] — IBM 2025 confirms a 241-day breach lifecycle for 2025 with contain the smaller share (~83 days) and the component most reduced by automation; an annually-republished benchmark.
  - evidence: https://www.ibm.com/think/x-force/2025-cost-of-a-data-breach-navigating-ai (2026-06-01 10:36:00+00:00)
  - evidence: https://www.bluefin.com/bluefin-news/ibms-2025-data-breach-report-key-findings-and-the-years-biggest-attacks/ (2026-06-01 10:36:30+00:00)
- **PC-036** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-14 SBOM Coverage org-specific target; this is a deliberately local/org-set target with no external primary source to confirm.
  - evidence: https://csrc.nist.gov/pubs/sp/800/218/final (2026-06-01T10:05:00Z)
- **PC-037** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-15 Cloud Critical org-specific target; an organization-set local target with no external benchmark to verify.
  - evidence: https://www.cisecurity.org/controls/v8-1 (2026-06-01T10:06:00Z)
- **PC-038** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-16 IaC Policy org-specific target; a locally set target with no external primary source to confirm.
  - evidence: https://www.cisecurity.org/controls/v8-1 (2026-06-01T10:07:00Z)
- **PC-039** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-17 Detection org-specific target; a local target value with no external primary source to verify.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:08:00Z)
- **PC-040** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-18 Exercise org-specific target; a locally set target with no external benchmark to confirm.
  - evidence: https://csrc.nist.gov/pubs/sp/800/61/r3/final (2026-06-01T10:09:00Z)
- **PC-041** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-19 Recovery cadence and target; an org-specific local value with no external primary source to verify.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:10:00Z)
- **PC-042** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-20 Data Classification RTO/RPO target; an organization-set local target with no external benchmark to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:11:00Z)
- **PC-043** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-21 DLP / Sensitive org-specific target; a local target value with no external primary source to verify.
  - evidence: https://www.cisecurity.org/controls/v8-1 (2026-06-01T10:12:00Z)
- **PC-044** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-22 Sanctioned org-specific threshold; a locally set threshold with no external benchmark to confirm.
  - evidence: https://www.cisecurity.org/controls/v8-1 (2026-06-01T10:13:00Z)
- **PC-045** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-23 AI Risk/Inventory org-specific target; a local target with no external primary source to verify.
  - evidence: https://www.nist.gov/itl/ai-risk-management-framework (2026-06-01T10:14:00Z)
- **PC-046** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-24 Security Program Maturity org-specific target; a locally set target with no external primary source to confirm.
  - evidence: https://www.cisa.gov/resources-tools/resources/zero-trust-maturity-model (2026-06-01T10:15:00Z)
- **PC-047** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-25 KRIs With... org-specific target tier; a locally set tier with no external benchmark to verify.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:16:00Z)
- **PC-048** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-26 Audit/Reg org-specific target; a local target value with no external primary source to confirm.
  - evidence: https://www.iso.org/standard/27001 (2026-06-01T10:17:00Z)
- **PC-049** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-27 Security org-specific target; a locally set target with no external primary source to verify.
  - evidence: https://www.iso.org/standard/27001 (2026-06-01T10:18:00Z)
- **PC-050** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-28 Quantified org-specific benchmark; a locally set benchmark with no external primary source to confirm.
  - evidence: https://www.opengroup.org/open-fair (2026-06-01T10:19:00Z)
- **PC-051** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on the M-29 Security org-specific target; a locally set target with no external primary source to verify.
  - evidence: https://www.iso.org/standard/27001 (2026-06-01T10:20:00Z)
- **PC-053** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on an org-specific target preceding the load-bearing-citation note; a locally set target with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:22:00Z)
- **PC-055** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on an org-specific comparison value preceding Example 4; a locally set value with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:24:00Z)
- **PC-058** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on an org-specific vendor-SLA comparison preceding Example 5; a locally set value with no external primary source to confirm.
  - evidence: https://www.iso.org/standard/27001 (2026-06-01T10:27:00Z)
- **PC-059** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on a locally-set tier value preceding Example 6; an org-specific value with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:28:00Z)
- **PC-060** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag marking illustrative example figures; these are stated as illustrative and have no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:29:00Z)
- **PC-061** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on org-specific benchmarked figures in Section 8-13; locally derived figures with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:30:00Z)
- **PC-065** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on an org-specific figure to be derived before publishing; a locally derived value with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:34:00Z)
- **PC-066** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag noting the value for a specific organization is unverified and should be derived; an org-specific value with no external primary source to confirm.
  - evidence: https://www.nist.gov/cyberframework (2026-06-01T10:35:00Z)
- **PC-068** [unverifiable] [UNVERIFIED - confirm before use] — Existing [UNVERIFIED] tag on an org/regional-standard value preceding the Section 11 heading; a locally set value with no external primary source to confirm.
  - evidence: https://digital-strategy.ec.europa.eu/en/policies/nis2-directive (2026-06-01T10:37:00Z)

## Most important to reverify

`verizon-dbir` is **changed** — The DBIR landing URL now serves the 2026 Data Breach Investigations Report; the cited 2025 (18th annual) edition has rolled over to the next year's report at the same URL.
