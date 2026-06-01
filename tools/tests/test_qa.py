# tools/tests/test_qa.py
from pathlib import Path

import yaml

from competency_tools import qa


def write_fixture_role(root: Path, *, prose: str | None = None,
                       qa_block: dict | None = None) -> Path:
    """Write a minimal but complete role tree under `root`; return its role.yaml path."""
    (root / "spine").mkdir(parents=True, exist_ok=True)
    (root / "prose").mkdir(parents=True, exist_ok=True)
    (root / "_scratch").mkdir(parents=True, exist_ok=True)
    sources = {
        "access_date": "2026-05-29",
        "intro": "Sources.",
        "groups": [{
            "name": "Standards",
            "sources": [
                {"key": "pci-dss", "publisher": "", "url": "https://example.org/pci",
                 "title": "PCI DSS v4.0.1, 2024; future-dated v4.x effective 31 Mar 2025."},
                {"key": "nist-csf", "publisher": "", "url": "https://example.org/csf",
                 "title": "NIST CSF 2.0, 2024."},
            ],
        }],
    }
    (root / "spine" / "sources.yaml").write_text(
        yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
    default_prose = (
        "Adoption reached 30% of firms in 2025 [pci-dss].\n\n"
        "A prior gap remains here [UNVERIFIED - confirm before use].\n"
    )
    (root / "prose" / "sec.md").write_text(
        default_prose if prose is None else prose, encoding="utf-8")
    role = {
        "id": "t", "title": "T", "version": "v1", "date": "2026-05-29",
        "citation_style": "s-id-bare", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 2, "forbidden_dashes": ["―"], "term_rules": [],
        "parts": [{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
        "banners": {"b": "# T\n"},
    }
    if qa_block is not None:
        role["qa"] = qa_block
    (root / "role.yaml").write_text(yaml.safe_dump(role, sort_keys=False), encoding="utf-8")
    return root / "role.yaml"


def test_findings_loader_roundtrip(tmp_path):
    fnd_yaml = {
        "role": "t", "verified_at": "2026-06-01T15:10:00Z",
        "sources": [{"key": "nist-csf", "status": "ok", "observed": "current",
                     "evidence": [{"url": "u", "quote": "q", "fetched_at": "2026-06-01T14:00:00Z"}],
                     "proposed_tag": None}],
        "prose_claims": [],
    }
    p = tmp_path / "_qa-findings.yaml"
    p.write_text(yaml.safe_dump(fnd_yaml, sort_keys=False), encoding="utf-8")
    fnd = qa.load_findings(p)
    assert fnd.role == "t"
    assert fnd.sources[0].evidence[0].quote == "q"
    assert fnd.sources[0].proposed_tag is None


def test_build_manifest_hashes_all_inputs(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    from competency_tools.config import load_role
    rc = load_role(role_yaml)
    m = qa.build_manifest(rc)
    assert m["qa_prep_version"] == qa.QA_PREP_VERSION
    assert set(m["files"]) == {"role.yaml", "spine/sources.yaml", "prose/sec.md"}
    assert all(v.startswith("sha256:") for v in m["files"].values())
    # editing prose changes its hash
    before = m["files"]["prose/sec.md"]
    (tmp_path / "prose" / "sec.md").write_text("changed\n", encoding="utf-8")
    after = qa.build_manifest(rc)["files"]["prose/sec.md"]
    assert before != after


def test_classify_volatility_defaults_and_extra():
    # adoption % is a default volatile category
    assert qa.classify_volatility("Adoption reached 30% of firms") == "adoption-stat"
    # EU AI Act is a default category
    assert qa.classify_volatility("Under the EU AI Act high-risk rules") == "eu-ai-act"
    # a plain stable standard matches nothing by default
    assert qa.classify_volatility("ISO 9000 quality basics") is None
    # a role can extend with its own pattern, which takes precedence (first match)
    extra = [{"class": "pci", "match": r"PCI DSS"}]
    assert qa.classify_volatility("PCI DSS v4.0.1 effective date", extra) == "pci"


def test_load_qa_config_defaults_and_override(tmp_path):
    base = write_fixture_role(tmp_path)
    cfg = qa.load_qa_config(base)
    assert cfg["run_window_hours"] == qa.DEFAULT_RUN_WINDOW_HOURS
    assert cfg["volatility_patterns"] == []
    over = write_fixture_role(
        tmp_path / "r2",
        qa_block={"run_window_hours": 12, "volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]},
    )
    cfg2 = qa.load_qa_config(over)
    assert cfg2["run_window_hours"] == 12
    assert cfg2["volatility_patterns"][0]["class"] == "pci"


def test_scan_prose_claims_finds_stat_and_tag_with_unique_anchors(tmp_path):
    from competency_tools.config import load_role
    rc = load_role(write_fixture_role(tmp_path))
    claims = qa.scan_prose_claims(rc)
    kinds = {c.kind for c in claims}
    assert kinds == {"stat", "unverified-tag"}
    for c in claims:
        assert c.id.startswith("PC-")
        assert c.tier == "deep"
        assert c.file == "prose/sec.md"
        # every anchor is an exact, unique substring of its prose file
        text = (tmp_path / c.file).read_text(encoding="utf-8")
        assert text.count(c.anchor) == 1
    # ids are stable and ordered by position in file
    assert [c.id for c in claims] == ["PC-001", "PC-002"]
    assert claims[0].kind == "stat"  # the 30% stat appears first in the file


def test_build_worklist_tiers_and_is_deterministic(tmp_path):
    role_yaml = write_fixture_role(
        tmp_path, qa_block={"volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]})
    wl1 = qa.build_worklist(role_yaml)
    by_key = {s.key: s for s in wl1.sources}
    # pci-dss matches the role's extra pattern -> deep; nist-csf matches a default
    # (a "2024" date alone does not, but the title has no volatile cue) -> cheap
    assert by_key["pci-dss"].tier == "deep"
    assert by_key["pci-dss"].volatility_class == "pci"
    assert by_key["nist-csf"].tier == "cheap"
    assert by_key["pci-dss"].citation_label == "[S1]"  # s-id-bare, position 1
    assert wl1.inputs["qa_prep_version"] == qa.QA_PREP_VERSION
    assert len(wl1.prose_claims) == 2
    # determinism: serialize twice -> byte-identical
    a, b = tmp_path / "a.yaml", tmp_path / "b.yaml"
    qa.write_worklist(wl1, a)
    qa.write_worklist(qa.build_worklist(role_yaml), b)
    assert a.read_text() == b.read_text()


def test_build_worklist_scopes(tmp_path):
    role_yaml = write_fixture_role(
        tmp_path, qa_block={"volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]})
    vol = qa.build_worklist(role_yaml, scope="volatile")
    assert {s.key for s in vol.sources} == {"pci-dss"}  # stable source dropped
    srcs = qa.build_worklist(role_yaml, scope="sources")
    assert srcs.prose_claims == []  # prose scanning skipped
    all_ = qa.build_worklist(role_yaml, scope="all")
    assert all(s.tier == "deep" for s in all_.sources)  # everything forced deep
