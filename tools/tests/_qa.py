# tools/tests/_qa.py
"""Shared QA test helpers (issue #89).

Extracted verbatim from the former monolithic `test_qa.py` when it was split into
`test_qa_scan.py` / `test_qa_validate.py` / `test_qa_fix.py` (mirroring the `qa` package).
All three need this QA-specific fixture layer, so — like `tests/_capabilities.py` — it lives
in one importable module rather than being duplicated three ways.
"""
from pathlib import Path

import yaml

from competency_tools import qa
from tests.conftest import make_role


def write_fixture_role(root: Path, *, prose: str | None = None,
                       qa_block: dict | None = None,
                       claim_anchors: set[str] | None = None) -> Path:
    """Write a minimal but complete role tree under `root`; return its role.yaml path. Wraps the
    shared `make_role` factory (issue #77), layering on the QA-specific spine sources + prose.
    `claim_anchors` is the set of source keys tagged `claim_anchor: true` (the QA `claim` gate
    fires only on these); defaults to {"pci-dss"} so the prose fixtures that cite [pci-dss]
    exercise the claim path. Pass an empty set to leave every source untagged."""
    anchors = {"pci-dss"} if claim_anchors is None else claim_anchors
    src_list: list[dict[str, object]] = [
        {"key": "pci-dss", "publisher": "", "url": "https://example.org/pci",
         "title": "PCI DSS v4.0.1, 2024; future-dated v4.x effective 31 Mar 2025."},
        {"key": "nist-csf", "publisher": "", "url": "https://example.org/csf",
         "title": "NIST CSF 2.0, 2024."},
    ]
    for s in src_list:
        if s["key"] in anchors:
            s["claim_anchor"] = True
    sources = {
        "access_date": "2026-05-29",
        "intro": "Sources.",
        "groups": [{"name": "Standards", "sources": src_list}],
    }
    default_prose = (
        "Adoption reached 30% of firms in 2025 [pci-dss].\n\n"
        "A prior gap remains here [UNVERIFIED - confirm before use].\n"
    )
    overrides: dict = {
        "source_count": 2,
        "forbidden_dashes": ["―"],
        "parts": [{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
    }
    if qa_block is not None:
        overrides["qa"] = qa_block
    return make_role(
        root,
        prose={"sec": default_prose if prose is None else prose},
        spine={"sources.yaml": sources},
        scratch=True,
        **overrides,
    )


def _write_findings(role_dir, sources, prose_claims, verified_at="2026-06-01T15:10:00Z"):
    fnd = {"role": "t", "verified_at": verified_at,
           "sources": sources, "prose_claims": prose_claims}
    (role_dir / "_scratch" / "_qa-findings.yaml").write_text(
        yaml.safe_dump(fnd, sort_keys=False), encoding="utf-8")


def _ev(at="2026-06-01T14:00:00Z"):
    return [{"url": "https://example.org/x", "quote": "q", "fetched_at": at}]


def ok_sources():
    """The two-source 'both verified ok' findings block inlined ~12x (issue #77): pci-dss +
    nist-csf, each status ok with one evidence row and no tag. Tests that need a source to
    fail/carry a tag keep an explicit inline list instead."""
    return [
        {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
    ]


def _clean_findings(role_dir):
    """Findings that pass the whole suite for the default fixture role."""
    _write_findings(
        role_dir,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "v4.x now effective",
             "evidence": _ev(), "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "current",
             "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            # PC-001 (the 30% stat) drifted -> gets a Volatile tag INSERTED after the stat
            # (distinct text from PC-002's UNVERIFIED, so the two never collide); this is the
            # real edit the apply_fix tests exercise.
            {"id": "PC-001", "status": "changed", "observed": "stat drifted", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]",
             "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "cannot confirm", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )


def _prep_clean_for_fix(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    return role_yaml


def _internal_findings(role_dir, *, status="ok", proposed_tag=None, observed="internal value",
                       evidence=None, claim_class="internal"):
    """Default-fixture findings where PC-001 (the 30% stat) is declared a non-web internal
    value; tweak one field per test to exercise each guard. PC-002 (an unverified-tag) is a
    normal re-stamp target with evidence so only the PC-001 knob under test is exercised."""
    pc1 = {"id": "PC-001", "status": status, "observed": observed,
           "evidence": [] if evidence is None else evidence,
           "proposed_tag": proposed_tag, "anchor": "30% of firms in 2025"}
    if claim_class is not None:
        pc1["claim_class"] = claim_class
    _write_findings(
        role_dir,
        sources=ok_sources(),
        prose_claims=[
            pc1,
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
