# Regulatory Sources — Verification Log

Verified via live web research (WebSearch + WebFetch). Access date: 2026-05-29.
Format: Title | Issuing body | Official URL | Status + key date(s) | Confidence | Scope note

SKIPPED (already verified by orchestrator): EU AI Act dates; EU DORA (17 Jan 2025); US SEC cyber disclosure rules.

---

GDPR — Regulation (EU) 2016/679 | European Parliament & Council (EU) | https://eur-lex.europa.eu/eli/reg/2016/679/oj | In force; entered into force 24 Jun 2016 (20 days after 4 May 2016 OJ publication), applies since 25 May 2018 (Art. 99) | High | EU general data protection regulation governing processing of personal data; repealed Directive 95/46/EC.

EU NIS2 Directive — Directive (EU) 2022/2555 | European Parliament & Council (EU) | https://eur-lex.europa.eu/eli/dir/2022/2555/oj | In force (adopted 14 Dec 2022); transposition deadline 17 Oct 2024; transposition INCOMPLETE — Commission opened infringement proceedings against ~23 member states in 2025 for late/non-transposition | High | EU-wide cybersecurity baseline for essential/important entities; ENISA topic page: https://www.enisa.europa.eu/topics/cybersecurity-policy/nis-directive-new

HIPAA (Privacy/Security/Breach Rules) | US Dept. of Health & Human Services (HHS), Office for Civil Rights | https://www.hhs.gov/hipaa/for-professionals/index.html | In force; existing rules current. 2024-2025 UPDATE: HHS OCR published a HIPAA Security Rule NPRM 27 Dec 2024 (Fed. Reg. 6 Jan 2025) to strengthen ePHI cybersecurity — PROPOSED, not yet final | High | US health-data privacy/security framework for covered entities & business associates. NPRM source: https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information

US Health-Data Interoperability — Information Blocking & HTI-1 | ASTP/ONC (Assistant Secretary for Technology Policy / Office of the National Coordinator for Health IT), HHS | https://www.healthit.gov/topic/information-blocking | In force; HTI-1 Final Rule published 9 Jan 2024 (Fed. Reg.), effective 11 Mar 2024 | High | Info-blocking provisions + certification program/algorithm transparency. Rule: https://www.federalregister.gov/documents/2024/01/09/2023-28857/health-data-technology-and-interoperability-certification-program-updates-algorithm-transparency-and

US Health-Data Interoperability — TEFCA | ASTP/ONC, HHS | https://www.healthit.gov/topic/interoperability/policy/trusted-exchange-framework-and-common-agreement-tefca | Operational; Common Agreement in effect, Qualified Health Information Networks (QHINs) exchanging data | High | Nationwide framework for trusted health information exchange across networks.

PCI DSS v4.x | PCI Security Standards Council | https://www.pcisecuritystandards.org/standards/pci-dss/ | Current point release = v4.0.1 (confirmed on official page); the 51 future-dated v4.0 requirements became MANDATORY 31 Mar 2025 | High | Payment card data security standard for entities handling cardholder data.

EU Accessibility Act — Directive (EU) 2019/882 | European Parliament & Council (EU) | https://eur-lex.europa.eu/eli/dir/2019/882/oj | In force; transposition deadline 28 Jun 2022; application date 28 Jun 2025 | High | Accessibility requirements for products/services (e-commerce, banking, ICT, etc.) across the EU.

WCAG 2.1 | W3C (Web Accessibility Initiative) | https://www.w3.org/TR/WCAG21/ | W3C Recommendation (5 Jun 2018); still current/widely-referenced baseline (e.g., adopted by US ADA Title II rule, EN 301 549) | High | Web content accessibility success criteria; superseded by 2.2 but remains a normative reference in many laws.

WCAG 2.2 | W3C (Web Accessibility Initiative) | https://www.w3.org/TR/WCAG22/ | W3C Recommendation; became Recommendation 5 Oct 2023 (latest stable WCAG 2.x) | High | Current WCAG version; adds 9 new success criteria over 2.1.

US Section 508 | US Access Board / GSA (program) | https://www.section508.gov/ | In force; law = 29 U.S.C. 794d; technical standards harmonized to WCAG 2.0 Level AA via the 2017 ICT Refresh (effective 18 Jan 2018) | High | Requires US federal agencies' ICT to be accessible to people with disabilities. section508.gov = official GSA government-wide program site.

US ADA Title II Web/Mobile Accessibility Rule | US Dept. of Justice | https://www.ada.gov/resources/2024-03-08-web-rule/ | Final rule published 24 Apr 2024, effective 24 Jun 2024; requires WCAG 2.1 Level AA. Compliance dates EXTENDED by DOJ Interim Final Rule (effective 20 Apr 2026): large public entities (pop. ≥50,000 + all state govts) now by 26 Apr 2027 (was 24 Apr 2026); smaller entities (pop. <50,000 + special districts) now by 26 Apr 2028 (was 26 Apr 2027) | High | Web/mobile accessibility for state & local government services. Extension rule: https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web

FedRAMP | US GSA (FedRAMP PMO) | https://www.fedramp.gov/ | Operational program (authorizes cloud services for US federal use). 2024-2025 MODERNIZATION: "FedRAMP 20x" announced 24 Mar 2025 — automation-driven authorization model built on the 2022 FedRAMP Authorization Act + OMB M-24-15; pilot progressed through Phase 1 (Apr-Sep 2025) and Phase 2 (Moderate baseline; running through ~end of FY26 Q2), with Phase 3 (wide adoption) next | High | US gov cloud security assessment/authorization program. 20x page: https://www.fedramp.gov/20x/

Data Residency / Data Sovereignty | (no single official standard body) — OECD Privacy Guidelines (cross-border data flows) | https://www.oecd.org/digital/privacy/ | Concept, not a single regulation. Authoritative anchors: OECD Privacy Guidelines on transborder data flows; in the EU the binding mechanism is GDPR Chapter V (Arts. 44-50, transfers to third countries) | Med | "Data residency/sovereignty" lacks one canonical official definition source; OECD guidelines + GDPR Ch. V are the cleanest citable authorities. Supplementary: ENISA data-protection topic (https://www.enisa.europa.eu/topics/data-protection).

---

## NOTES

- All EUR-Lex URLs use the stable ELI (European Legislation Identifier) `/oj` form and were confirmed live; the GDPR ELI page title was verified directly via fetch.
- NIS2: the directive itself is in force, but national transposition is the gating issue — many member states missed the 17 Oct 2024 deadline and the European Commission opened infringement proceedings (reported against ~23 states) during 2025. Treat per-country obligations as "depends on national transposition status."
- HIPAA Security Rule overhaul (stronger cybersecurity requirements) is at the PROPOSED (NPRM) stage as of the access date — not yet a final rule. Do not cite as binding.
- ONC was renamed ASTP/ONC (Assistant Secretary for Technology Policy / Office of the National Coordinator for Health IT); healthit.gov is the official site. HTI-2 was a subsequent rulemaking but HTI-1 (effective 11 Mar 2024) is the cited interoperability/info-blocking anchor here.
- PCI DSS: v4.0.1 (Jun 2024) is a clarifying/errata release of v4.0 — there is no v4.1; the substantive deadline was the 31 Mar 2025 activation of future-dated requirements.
- ADA Title II: the original 2024 rule set compliance at 24 Apr 2026 (large) / 26 Apr 2027 (small), but DOJ's Interim Final Rule effective 20 Apr 2026 pushed both out one year to 26 Apr 2027 (large) / 26 Apr 2028 (small). The technical standard remains WCAG 2.1 AA. The /2024-03-08-web-rule/ fact-sheet URL is the canonical rule page; the extension is a separate Federal Register doc (linked).
- Section 508 has no single dated "rule" the way newer regs do; the operative modernization was the 2017 Access Board ICT Refresh harmonizing to WCAG 2.0 AA. Verified as established law, not flagged.
- Data residency/sovereignty is the only item without a single canonical official source; cited at Med confidence with OECD + GDPR Ch. V as the defensible authorities rather than tagging UNVERIFIED, since both anchors are primary/official and directly on point.
- FedRAMP 20x: announced 24 Mar 2025; as of the access date the program is past Phase 1 (the Apr-Sep 2025 Low-baseline pilot) and into the Phase 2 Moderate pilot, heading toward Phase 3 wide adoption. The fedramp.gov/20x landing page lists Phase 1/2 recaps + Phase 3 but does not state a single "current phase" inline.

Wrote 13 sources to /home/guardantix/workspace/vaults/competency-framework/cio-framework/_scratch/sources-regulators.md, 0 flagged UNVERIFIED.
