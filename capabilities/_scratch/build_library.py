"""Authoring aid (NOT the runtime tool): generate capability-library.yaml from a curated
capability design, pulling EXACT competency names from competency_sources so A7 (seed-name
re-verification) can never drift. Run from tools/:  python3 ../capabilities/_scratch/build_library.py
Review the emitted YAML, then it is the committed artifact. SFIA codes are verified separately by
`capabilities verify-anchors`; O*NET ids by `capabilities build-anchors` + A8.
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools"))

# competency_tools resolves only via the sys.path.insert above, which static analysis can't
# see; the import is real and is also type-checked in tools/tests/test_competency_sources.py.
from competency_tools.competency_sources import (  # noqa: E402  # pyright: ignore[reportMissingImports]
    ROLES,
    CompetencySources,
)

# Each capability: (id, name, definition, sfia[list], onet[list|None], status, note, seeds[(role,cid)])
# Seeds reference (role, C-id); names are filled from the live sources (A7-safe).
DESIGN = [
    ("CAP-strategy-roadmapping", "Strategy translation and roadmapping",
     "Convert enterprise or functional strategy into a sequenced, owned roadmap and set of bets.",
     ["ITSP"], None, "anchored", "",
     [("cio", "C-01"), ("cto", "C-01"), ("cpo", "C-01"), ("ciso", "C-01"), ("coo", "C-01"),
      ("caio", "C-01")]),

    ("CAP-financial-value", "Financial management and value realization",
     "Run the function's economics: budgets, unit costs, investment cases, and realized value.",
     ["FMIT", "INVA", "BENM"], None, "anchored", "",
     [("cio", "C-02"), ("cto", "C-03"), ("cpo", "C-03"), ("ciso", "C-02"), ("coo", "C-03"),
      ("caio", "C-02")]),

    ("CAP-commercial-monetization", "Commercial models and monetization",
     "Shape pricing, packaging, build-vs-buy, and growth models that turn capability into commercial value.",
     ["PROD", "SALE", "MKTG"], None, "anchored", "",
     [("cpo", "C-03"), ("cpo", "C-10"), ("cto", "C-03")]),

    ("CAP-stakeholder-influence", "Executive presence and stakeholder alignment",
     "Build trust and drive decisions with the board, peers, and the wider organization.",
     ["RLMT"], None, "anchored", "",
     [("cio", "C-04"), ("cto", "C-14"), ("cpo", "C-13"), ("ciso", "C-03"), ("coo", "C-04"),
      ("coo", "C-02"), ("caio", "C-04")]),

    ("CAP-talent-workforce", "Talent, workforce and people leadership",
     "Attract, develop, and lead the people of the function; shape its culture and leadership bench.",
     ["WFPL", "RESC", "PEMT"], None, "anchored", "",
     [("cio", "C-14"), ("cto", "C-12"), ("cpo", "C-12"), ("ciso", "C-04"), ("coo", "C-14"),
      ("caio", "C-12")]),

    ("CAP-operating-model-org", "Operating model and organization design",
     "Design the operating model, structure, and shared-services shape the function runs on.",
     ["ORDI", "OCDV"], None, "anchored", "",
     [("cto", "C-11"), ("coo", "C-12"), ("cio", "C-09"), ("caio", "C-14")]),

    ("CAP-governance-compliance", "Governance and regulatory compliance",
     "Establish governance and meet regulatory, policy, and sustainability obligations.",
     ["GOVN", "PEDP", "SUST"], None, "anchored", "",
     [("cio", "C-13"), ("cto", "C-13"), ("cpo", "C-14"), ("ciso", "C-13"), ("coo", "C-11"),
      ("caio", "C-09")]),

    ("CAP-risk-internal-control", "Enterprise and operational risk management",
     "Identify, treat, and control enterprise, technology, and operational risk and internal controls.",
     ["BURM", "AUDT"], None, "anchored", "",
     [("coo", "C-09"), ("ciso", "C-13"), ("cto", "C-13"), ("cio", "C-12"), ("ciso", "C-14"),
      ("caio", "C-10")]),

    ("CAP-responsible-ai-ethics", "Responsible AI, data ethics and digital trust",
     "Govern the ethical, fair, and trustworthy use of AI and data across products and operations.",
     ["AIDE"], None, "anchored", "",
     [("cto", "C-13"), ("cpo", "C-14"), ("ciso", "C-09"), ("caio", "C-08")]),

    ("CAP-data-management", "Data management and engineering",
     "Treat data as a managed asset: pipelines, quality, governance, and engineering foundations.",
     ["DATM", "DENG"], None, "anchored", "",
     [("cio", "C-08"), ("cto", "C-07"), ("ciso", "C-08"), ("caio", "C-07")]),

    ("CAP-ai-ml-productization", "AI/ML productization",
     "Turn machine learning and AI into reliable, productized capabilities and offerings.",
     ["MLNG", "DATS"], None, "anchored", "",
     [("cpo", "C-07"), ("cto", "C-07"), ("cio", "C-08"), ("caio", "C-03"), ("caio", "C-05")]),

    ("CAP-analytics-experimentation", "Analytics, measurement and experimentation",
     "Instrument outcomes and run analytics and experiments to steer decisions.",
     ["DAAN", "MEAS"], None, "anchored", "",
     [("cpo", "C-09"), ("cio", "C-08"), ("caio", "C-03")]),

    ("CAP-architecture", "Architecture and technical standards",
     "Shape enterprise, solution, and security architecture and the standards that bind them.",
     ["ARCH", "STPL"], None, "anchored", "",
     [("cio", "C-05"), ("cto", "C-04"), ("ciso", "C-05"), ("caio", "C-05")]),

    ("CAP-platform-infrastructure", "Cloud, platform and infrastructure engineering",
     "Build and run the cloud, platform, and infrastructure foundation, securely by default.",
     ["IFDN", "ITOP"], None, "anchored", "",
     [("cio", "C-06"), ("cto", "C-08"), ("ciso", "C-06"), ("caio", "C-06")]),

    ("CAP-software-delivery", "Engineering delivery and flow",
     "Drive high-performing software delivery and the operating model that sustains engineering flow.",
     ["DLMG", "RELM"], None, "anchored", "",
     [("cto", "C-06"), ("cio", "C-09"), ("cpo", "C-11"), ("cto", "C-05"), ("caio", "C-06")]),

    ("CAP-quality-reliability", "Quality assurance and reliability engineering",
     "Sustain the quality, reliability, and standards that delivery and operations depend on.",
     ["QUMG", "QUAS"], None, "anchored", "",
     [("cto", "C-09"), ("coo", "C-06"), ("caio", "C-06")]),

    ("CAP-customer-market-insight", "Customer, market and competitive insight",
     "Understand markets, customers, and competitors well enough to place informed bets.",
     ["MRCH", "URCH"], None, "anchored", "",
     [("cpo", "C-02"), ("cpo", "C-05"), ("coo", "C-06")]),

    ("CAP-experience-design", "Customer and user experience design",
     "Design products and services around the experience customers and users actually have.",
     ["CEXP", "HCEV"], None, "anchored", "",
     [("cpo", "C-06"), ("coo", "C-06")]),

    ("CAP-discovery-validation", "Opportunity discovery and validation",
     "Discover and validate what is worth building before committing scarce delivery capacity.",
     ["BUSA", "FEAS"], None, "anchored", "",
     [("cpo", "C-05"), ("cto", "C-02"), ("caio", "C-03")]),

    ("CAP-portfolio-lifecycle", "Portfolio stewardship across the lifecycle",
     "Govern a portfolio across its lifecycle: what to fund, sustain, modernize, or retire.",
     ["POMG"], None, "anchored", "",
     [("cpo", "C-04"), ("cpo", "C-08"), ("cio", "C-07"), ("coo", "C-13"), ("caio", "C-02")]),

    ("CAP-roadmap-prioritization", "Outcome-driven sequencing and prioritization",
     "Sequence work against outcomes and ruthlessly prioritize under constraint.",
     ["DEMM", "BENM"], None, "anchored", "",
     [("cpo", "C-08"), ("cio", "C-01"), ("coo", "C-01"), ("caio", "C-01")]),

    ("CAP-operational-excellence", "Process excellence and continuous improvement",
     "Architect and continuously improve the processes the operation runs on.",
     ["BPRE"], None, "anchored", "",
     [("coo", "C-05"), ("cio", "C-10")]),

    ("CAP-service-management", "Service management and operational delivery",
     "Run services to agreed levels: incidents, problems, changes, and continual improvement.",
     ["ITMG", "SLMO"], None, "anchored", "",
     [("cio", "C-10"), ("coo", "C-06")]),

    ("CAP-digital-operations-automation", "Digital operations and automation",
     "Apply automation, digitization, and AI to run operations more effectively.",
     ["BPRE", "BSMO"], None, "anchored", "",
     [("coo", "C-08"), ("cio", "C-03")]),

    ("CAP-sourcing-vendor", "Sourcing, supply chain and vendor management",
     "Source and manage suppliers, contracts, and the supply chain, including physical procurement "
     "and logistics, across the technology and operations estate.",
     ["SORC", "SUPP", "ITCM"], ["4.A.3.a.2", "4.A.4.c.3"], "anchored",
     "SFIA covers sourcing/vendor/contract management; the physical procurement and logistics "
     "dimension is anchored to O*NET generalized work activities.",
     [("cio", "C-11"), ("cto", "C-10"), ("ciso", "C-12"), ("coo", "C-07"), ("caio", "C-14")]),

    ("CAP-transformation-change", "Transformation and change leadership",
     "Lead enterprise transformation and the organizational change that makes it stick.",
     ["CIPM", "PGMG"], None, "anchored", "",
     [("cio", "C-03"), ("coo", "C-13"), ("caio", "C-13")]),

    ("CAP-innovation-emerging-tech", "Innovation and emerging-technology management",
     "Scout, evaluate, and harness R&D and emerging technology for advantage.",
     ["INOV", "EMRG"], None, "anchored", "",
     [("cto", "C-02"), ("ciso", "C-09"), ("cio", "C-03"), ("caio", "C-05")]),

    ("CAP-application-security", "Application and product security",
     "Build security into the SDLC and into products by design.",
     ["SCTY", "INAS"], None, "anchored", "",
     [("ciso", "C-07"), ("cto", "C-09"), ("caio", "C-11")]),

    ("CAP-data-security-privacy", "Data protection and privacy by design",
     "Protect data and engineer privacy across its lifecycle.",
     ["PEDP", "INAS"], None, "anchored", "",
     [("ciso", "C-08"), ("cpo", "C-14"), ("cio", "C-12"), ("caio", "C-11")]),

    ("CAP-threat-security-operations", "Threat management and security operations",
     "Detect, hunt, and respond to threats through engineered security operations.",
     ["SCAD", "THIN"], None, "anchored", "",
     [("ciso", "C-10"), ("cio", "C-12"), ("cto", "C-09"), ("caio", "C-11")]),

    ("CAP-incident-resilience", "Incident response and operational resilience",
     "Respond to incidents and crises and keep critical operations running through disruption.",
     ["USUP", "COPL"], None, "anchored", "",
     [("ciso", "C-11"), ("coo", "C-10"), ("cio", "C-12"), ("caio", "C-11")]),
]


def main() -> int:
    cs = CompetencySources(REPO)
    name = {(r, c.id): c.name for r in ROLES for c in cs.iter_competencies(r)}
    lines = ["status: provisional", "capabilities:"]
    for cap_id, cname, cdef, sfia, onet, status, note, seeds in DESIGN:
        sfia_s = "[" + ", ".join(sfia) + "]"
        onet_s = "[" + ", ".join(f"'{o}'" for o in onet) + "]" if onet else "null"
        lines.append(f"  - id: {cap_id}")
        lines.append("    state: active")
        lines.append(f"    name: {_q(cname)}")
        lines.append(f"    definition: {_q(cdef)}")
        lines.append(f"    anchor: {{ sfia9: {sfia_s}, onet: {onet_s}, status: {status}, "
                     f"note: {_q(note)} }}")
        lines.append("    seeded_by:")
        for role, cid in seeds:
            n = name[(role, cid)]
            lines.append(f"      - {{ role: {role}, competency: {cid}, name: {_q(n)} }}")
    lines += ["migrations: []", "coverage_exclusions: []", ""]
    out = REPO / "capabilities" / "capability-library.yaml"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} ({len(DESIGN)} capabilities)")
    return 0


def _q(s: str) -> str:
    # always double-quote so commas/colons in names/notes are safe in flow context
    return '"' + s.replace('"', '\\"') + '"'


if __name__ == "__main__":
    raise SystemExit(main())
