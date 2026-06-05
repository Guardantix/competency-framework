# tools/tests/test_qa.py
from pathlib import Path

import yaml

from competency_tools import qa


def write_fixture_role(root: Path, *, prose: str | None = None,
                       qa_block: dict | None = None,
                       claim_anchors: set[str] | None = None) -> Path:
    """Write a minimal but complete role tree under `root`; return its role.yaml path.
    `claim_anchors` is the set of source keys tagged `claim_anchor: true` (the QA `claim`
    gate fires only on these); defaults to {"pci-dss"} so the prose fixtures that cite
    [pci-dss] exercise the claim path. Pass an empty set to leave every source untagged."""
    (root / "spine").mkdir(parents=True, exist_ok=True)
    (root / "prose").mkdir(parents=True, exist_ok=True)
    (root / "_scratch").mkdir(parents=True, exist_ok=True)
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
        "anchor": "sfia-9",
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


def test_manifest_hashes_crosswalks_for_prose_scopes(tmp_path):
    # Issue #35 gap (a): spine/crosswalks.yaml (the §4 source after PR #34) must participate
    # in the QA input manifest for prose-inclusive scopes, so a post-qa-prep crosswalk-cell
    # edit trips validate_run's input-freshness check. It is omitted for scope == "sources"
    # (which renders/scans no §4), mirroring the prose glob; and it is hashed only when present
    # (a role/fixture without a crosswalks file must not crash — see the all-inputs test, which
    # writes none and still asserts the 3-file set).
    from competency_tools.config import load_role
    role_yaml = write_fixture_role(tmp_path)
    (tmp_path / "spine" / "crosswalks.yaml").write_text("tables: []\n", encoding="utf-8")
    rc = load_role(role_yaml)

    tiered = qa.build_manifest(rc)["files"]
    assert "spine/crosswalks.yaml" in tiered
    assert tiered["spine/crosswalks.yaml"].startswith("sha256:")
    # a source-only run skips §4 just as it skips prose
    assert "spine/crosswalks.yaml" not in qa.build_manifest(rc, scope="sources")["files"]

    # editing a crosswalk cell changes the hash -> the freshness check would reject the run
    before = tiered["spine/crosswalks.yaml"]
    (tmp_path / "spine" / "crosswalks.yaml").write_text("tables: [{id: x}]\n", encoding="utf-8")
    after = qa.build_manifest(rc)["files"]["spine/crosswalks.yaml"]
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


def test_scan_suppresses_stat_adjacent_to_tag(tmp_path):
    # Repeat-cycle case (Codex PR #30 review): a stat that already carries a freshness
    # tag must yield ONLY the tag claim, not a separate `stat` claim — otherwise qa-fix
    # would append a second tag in front of the existing one.
    from competency_tools.config import load_role
    prose = "Adoption hit 30% [Volatile - verified March 2026, reverify before use] in 2025.\n"
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    assert [c.kind for c in qa.scan_prose_claims(rc)] == ["volatile-tag"]
    # but a stat terminated by a *citation* (not a freshness tag) still yields a stat claim
    rc2 = load_role(write_fixture_role(tmp_path / "r2", prose="Adoption hit 30% [pci-dss] in 2025.\n"))
    assert "stat" in {c.kind for c in qa.scan_prose_claims(rc2)}


def test_scan_excludes_inline_arithmetic_stats(tmp_path):
    # Codex PR #30 review: a % that is an inline-arithmetic result (worked example / KPI
    # formula calc) is internal, not a live web claim — qa-fix must never stamp [UNVERIFIED]
    # onto illustrative arithmetic. Only the externally cited benchmark % survives.
    from competency_tools.config import load_role
    prose = (
        "- Calculation: Compliance % = (230 / 250) x 100 = 92%.\n"
        "- Result: SLA compliance = 92%. Interpretation: compare against a local target.\n"
        "Third-party involvement in roughly 30% of breaches per the 2025 DBIR [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    stats = [c for c in qa.scan_prose_claims(rc) if c.kind == "stat"]
    # both 92% computed results are excluded; only the cited 30% benchmark becomes a claim
    assert [c.anchor[:3] for c in stats] == ["30%"]
    # _is_computed_stat: RHS of an '=' that is pure arithmetic is computed; a cited
    # benchmark has prose between any '=' and the % so it is not
    assert qa._is_computed_stat("x 100 = 92%", len("x 100 = ")) is True
    assert qa._is_computed_stat("hit 30% of firms", len("hit ")) is False


def test_scan_excludes_table_cell_stats(tmp_path):
    # Codex PR #30 review (comment 12, "locally defined KPI targets"): a % inside a markdown
    # table cell is an internal framework value (domain weight, crosswalk scoring cell), not
    # an external web claim. Exclude it so qa-fix never tags a table cell (which also breaks
    # the row's column structure). A % in running prose is unaffected.
    from competency_tools.config import load_role
    prose = (
        "| Domain | Competencies | Weight |\n"
        "| A. Business and Leadership | C-01 to C-04 | 30% |\n\n"
        "Stolen credentials drove 22% of breaches in 2025 [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    stats = [c for c in qa.scan_prose_claims(rc) if c.kind == "stat"]
    assert [c.anchor[:3] for c in stats] == ["22%"]  # only the running-prose benchmark survives
    assert qa._in_table_row("| x | 30% |", len("| x | ")) is True
    assert qa._in_table_row("hit 30% today", len("hit ")) is False


def test_scan_finds_cited_dated_numbered_claims(tmp_path):
    # Issue #31: dated/numbered claims restated in prose with no `%`-glyph and no tag —
    # SEC "four business days", IBM "241 days", the spelled-out IANS "N percent" — must
    # become verifiable `kind: claim` prose claims. Each shares the stat insertion path
    # (insert_at set), so qa-fix splices the tag at the claim's clause end.
    from competency_tools.config import load_role
    prose = (
        "Filers must report within four business days of the determination [pci-dss].\n\n"
        "The mean breach lifecycle was 241 days last year [pci-dss].\n\n"
        "Budgets fell to 10.9 percent of IT spend, down from 11.9 percent [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    claims = [c for c in qa.scan_prose_claims(rc) if c.kind == "claim"]
    # the anchor is the feature's full clause span (number -> terminating citation),
    # exactly as a `stat` anchor is (e.g. "30% of breaches in 2025"), not the bare number
    excerpts = sorted(c.anchor for c in claims)
    assert excerpts == [
        "10.9 percent of IT spend, down from 11.9 percent",
        "11.9 percent",
        "241 days last year",
        "four business days of the determination",
    ]
    for c in claims:
        assert c.insert_at is not None  # shares the stat insertion path
        text = (tmp_path / c.file).read_text(encoding="utf-8")
        assert text.count(c.anchor) == 1  # exact, unique anchor


def test_scan_excludes_uncited_and_internal_numbered(tmp_path):
    # Codex PR #31 review (Risk 1): do NOT run volatility patterns unfiltered over prose —
    # internal methodology cadences ("60/90-day plan") and worked-example day-counts have no
    # source citation in their clause, so they must NOT become claims. The citation-adjacency
    # gate is the external-attribution signal.
    from competency_tools.config import load_role
    prose = (
        "The 90-day onboarding plan sets a 60-day checkpoint and a 30-day baseline.\n\n"
        "Worked example: detection averaged 1.5 days for the quarter.\n\n"
        "Validate that coverage is at or near 100 percent; close the gaps first. See data [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    assert [c for c in qa.scan_prose_claims(rc) if c.kind == "claim"] == []


def test_scan_claim_requires_citation_in_clause(tmp_path):
    # Regression guard for the sections5-7 worked-example line: an internal day-count whose
    # clause ends on a sentence boundary ("1.5 days ...; ... (see M-17).") is excluded, while
    # the externally-attributed figure in the next sentence ("241-day ... [src]") fires —
    # even though both share the line. The discriminator is the terminating citation, not
    # mere proximity.
    from competency_tools.config import load_role
    prose = (
        "Interpretation: detection averages 1.5 days for the quarter. "
        "Context: IBM reports a 241-day mean breach lifecycle on monitored surfaces [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    claims = [c for c in qa.scan_prose_claims(rc) if c.kind == "claim"]
    assert [c.anchor for c in claims] == ["241-day mean breach lifecycle on monitored surfaces"]


def test_scan_claim_gated_on_claim_anchor_source(tmp_path):
    # PR #33 review: bare citation-adjacency over-fired on internal cadences whose clause ends
    # on a framework/standard citation ("Practice drill (30-60 days) [wcag]"). The fix also
    # requires the cited source to be a claim_anchor benchmark. Same prose, two source taggings:
    # the day-count cadence citing the UNtagged nist-csf is suppressed; flip nist-csf to a
    # claim_anchor and it fires — proving the discriminator is the source, not the number shape.
    from competency_tools.config import load_role
    prose = (
        "Practice drill (30 to 60 days): map the controls to the framework [nist-csf].\n\n"
        "The mean breach lifecycle was 241 days last year [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path / "default", prose=prose))  # only pci-dss anchored
    assert [c.anchor for c in qa.scan_prose_claims(rc) if c.kind == "claim"] == ["241 days last year"]

    rc2 = load_role(write_fixture_role(
        tmp_path / "both", prose=prose, claim_anchors={"pci-dss", "nist-csf"}))
    assert sorted(c.anchor for c in qa.scan_prose_claims(rc2) if c.kind == "claim") == [
        "241 days last year",
        "60 days): map the controls to the framework",  # _CLAIM_RE matches "60 days" in the range
    ]


def test_scan_claim_hyphenated_spelled_number_not_suffix_matched(tmp_path):
    # gemini PR #33 review: a spelled-out day-count must not match as the suffix of a larger
    # hyphenated number — "twenty-four days" must NOT fire as "four days". The (?<![\w-])
    # lookbehind enforces this even though the cited source is an anchored benchmark.
    from competency_tools.config import load_role
    prose = "The outage lasted twenty-four days last quarter [pci-dss].\n"
    rc = load_role(write_fixture_role(tmp_path, prose=prose))  # pci-dss anchored
    assert [c for c in qa.scan_prose_claims(rc) if c.kind == "claim"] == []


def test_claim_anchor_notice_flags_untagged_candidate(tmp_path):
    # validate's fail-closed safety net: a claim-shaped figure citing a source with NO
    # claim_anchor setting is surfaced as a possible missed external claim, so a benchmark left
    # untagged does not drift silently. The same figure citing an anchored source is silent.
    from competency_tools.config import load_role
    prose = "Spend fell to 10.9 percent of the IT budget [nist-csf].\n"
    rc = load_role(write_fixture_role(tmp_path / "untagged", prose=prose, claim_anchors=set()))
    notices = qa.claim_anchor_notices(rc)
    assert len(notices) == 1 and "[nist-csf]" in notices[0]
    rc2 = load_role(write_fixture_role(
        tmp_path / "tagged", prose=prose, claim_anchors={"nist-csf"}))
    assert qa.claim_anchor_notices(rc2) == []


def test_apply_fix_inserts_claim_tag_at_clause_end(tmp_path, monkeypatch):
    # The new `claim` kind shares the `stat` insertion path: qa-fix splices the freshness
    # tag at the claim's clause end (before the terminating citation), never as a tag
    # replacement.
    prose = "Filers must report within four business days of the determination [pci-dss].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert [p.kind for p in wl.prose_claims] == ["claim"]
    pc = wl.prose_claims[0]
    assert pc.insert_at is not None
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": pc.id, "status": "changed", "observed": "window changed", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]", "anchor": pc.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert ("four business days of the determination "
            "[Volatile - verified June 2026, reverify before use] [pci-dss].") in text
    assert pc.id in result["applied"]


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
    assert by_key["pci-dss"].citation_label == "[1]"  # numeric, position 1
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
    assert srcs.inputs["scope"] == "sources"
    assert "prose/sec.md" not in srcs.inputs["files"]  # source-only manifest omits prose
    all_ = qa.build_worklist(role_yaml, scope="all")
    assert all(s.tier == "deep" for s in all_.sources)  # everything forced deep
    assert all_.inputs["scope"] == "all"
    assert "prose/sec.md" in all_.inputs["files"]  # prose-inclusive scope still tracks prose


def _write_findings(role_dir, sources, prose_claims, verified_at="2026-06-01T15:10:00Z"):
    fnd = {"role": "t", "verified_at": verified_at,
           "sources": sources, "prose_claims": prose_claims}
    (role_dir / "_scratch" / "_qa-findings.yaml").write_text(
        yaml.safe_dump(fnd, sort_keys=False), encoding="utf-8")


def _ev(at="2026-06-01T14:00:00Z"):
    return [{"url": "https://example.org/x", "quote": "q", "fetched_at": at}]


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


def test_validate_run_passes_clean(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    # freeze "now" so the future-check is stable
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert qa.validate_run(role_yaml) == []


def test_validate_run_input_freshness_catches_prose_edit(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    (tmp_path / "prose" / "sec.md").write_text("totally different\n", encoding="utf-8")
    problems = qa.validate_run(role_yaml)
    assert any("prose/sec.md changed" in p for p in problems)


def test_validate_run_source_scope_ignores_prose_edit(tmp_path, monkeypatch):
    # A --scope sources run never scans prose, so its manifest omits prose; editing
    # unrelated prose between qa-prep and qa-report must NOT reject the run (the inverse
    # of the tiered-scope freshness check above).
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml, scope="sources"),
                      tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "v4.x now effective",
             "evidence": _ev(), "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "current",
             "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[],  # source-only worklist has no prose claims
    )
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    (tmp_path / "prose" / "sec.md").write_text("totally different\n", encoding="utf-8")
    assert qa.validate_run(role_yaml) == []


def test_validate_run_completeness_and_fabrication(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # drop nist-csf (incomplete), duplicate pci-dss, add a fabricated key
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "ghost", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
        ],
        prose_claims=[],
    )
    problems = qa.validate_run(role_yaml)
    assert any("nist-csf missing" in p for p in problems)
    assert any("pci-dss" in p and "duplicated" in p for p in problems)
    assert any("ghost" in p and "unknown source" in p for p in problems)
    assert any("PC-001 missing" in p for p in problems)


def test_check_evidence_and_tag_shape(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # pci-dss is deep+ok but has NO evidence; nist-csf has a malformed tag
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": [], "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[Volatile - June 2026]"},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("pci-dss" in p and "no evidence" in p for p in problems)       # deep ok needs evidence
    assert any("nist-csf" in p and "malformed proposed_tag" in p for p in problems)


def test_check_date_consistency(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # tag says June 2026 but verified_at is May 2026 -> month mismatch;
    # also an evidence fetched_at AFTER verified_at
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T23:00:00Z"),
             "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "",
             "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
        verified_at="2026-05-10T12:00:00Z",
    )
    problems = qa.validate_run(role_yaml)
    assert any("Volatile tag month" in p and "pci-dss" in p for p in problems)
    assert any("after verified_at" in p and "nist-csf" in p for p in problems)


def test_check_status_tag_binding_rejects_null_on_failed_verification(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            # PC-002 is an existing UNVERIFIED tag the agent now finds 'changed' but proposes no tag
            {"id": "PC-002", "status": "changed", "observed": "drifted", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("PC-002" in p and "status changed requires" in p for p in problems)


def test_check_date_consistency_rejects_naive_timestamps(tmp_path, monkeypatch):
    # A timestamp without a timezone parses to a naive datetime; comparing it to the
    # tz-aware `now`/verified_at would raise TypeError (not ValueError) and crash qa-report.
    # validate_run must instead fail closed with a clean schema problem.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # naive verified_at (no trailing Z) -> caught early, no crash
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
        verified_at="2026-06-01T15:10:00",  # <- no timezone
    )
    problems = qa.validate_run(role_yaml)
    assert any("verified_at" in p and "timezone-aware" in p for p in problems)
    # a naive evidence fetched_at is likewise a clean problem, not a crash
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "",
             "evidence": [{"url": "https://example.org/x", "quote": "q",
                           "fetched_at": "2026-06-01T14:00:00"}],  # <- no timezone
             "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("pci-dss" in p and "fetched_at" in p and "timezone-aware" in p for p in problems)


def test_check_status_tag_binding_rejects_tag_on_verified_ok(tmp_path, monkeypatch):
    # A claim the agent confirmed as ok must carry no proposed_tag (the only exception is a
    # volatile-tag re-stamp). Otherwise qa-fix would stamp a false warning onto a held claim.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            # an ok source wrongly carrying a tag
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]"},
        ],
        prose_claims=[
            # an ok stat wrongly carrying a tag
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]", "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("nist-csf" in p and "requires no proposed_tag" in p for p in problems)
    assert any("PC-001" in p and "requires no proposed_tag" in p for p in problems)


def test_loaders_tolerate_explicit_yaml_nulls(tmp_path, monkeypatch):
    # The findings file is agent-authored: explicit nulls (proposed_tag, evidence, observed,
    # fetched_at) must load without a TypeError and surface as clean validation problems.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    fnd = {
        "role": "t", "verified_at": "2026-06-01T15:10:00Z",
        "sources": [
            # evidence explicitly null -> [] -> "no evidence", not a crash
            {"key": "pci-dss", "status": "ok", "observed": None, "evidence": None, "proposed_tag": None},
            # a null fetched_at -> "" -> "missing url/fetched_at", not the truthy literal "None"
            {"key": "nist-csf", "status": "ok", "observed": None,
             "evidence": [{"url": "https://example.org/x", "quote": "q", "fetched_at": None}],
             "proposed_tag": None},
        ],
        "prose_claims": None,  # explicit null list -> [] -> completeness flags both PC ids missing
    }
    (tmp_path / "_scratch" / qa.FINDINGS_NAME).write_text(
        yaml.safe_dump(fnd, sort_keys=False), encoding="utf-8")
    problems = qa.validate_run(role_yaml)  # must not raise
    assert any("pci-dss" in p and "no evidence" in p for p in problems)
    assert any("nist-csf" in p and "missing url/fetched_at" in p for p in problems)
    assert any("PC-001 missing" in p for p in problems)


def test_render_report_summarizes(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    fnd = qa.load_findings(tmp_path / "_scratch" / qa.FINDINGS_NAME)
    report = qa.render_report(wl, fnd)
    assert "# QA research report: t" in report
    assert "pci-dss" in report and "[1]" in report            # source row with label
    assert "changed" in report                                # status surfaced
    assert "PC-002" in report                                 # flagged prose claim listed
    assert "Most important to reverify" in report


def test_top_reverify_surfaces_redirected_source():
    # Codex PR #30 review: `redirected` is a non-ok source status that check_status_tag_binding
    # requires a tag for, so the one-screen "Most important to reverify" summary must surface
    # it rather than fall through to "nothing flagged".
    fnd = qa.Findings(
        role="t", verified_at="2026-06-01T15:10:00Z",
        sources=[qa.SourceFinding(key="nist-csf", status="redirected",
                                  observed="301 to a new path", evidence=[],
                                  proposed_tag=qa.UNVERIFIED_TAG)],
        prose_claims=[])
    line = qa._top_reverify(fnd)
    assert "nist-csf" in line and "redirected" in line and "nothing flagged" not in line


def _prep_clean_for_fix(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    return role_yaml


def test_apply_fix_inserts_stat_tag_and_rerenders(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    # PC-001 (changed stat) -> Volatile tag inserted right after the stat anchor
    assert "30% of firms in 2025 [Volatile - verified June 2026, reverify before use]" in text
    assert "PC-001" in result["applied"]
    # PC-002 proposes the same UNVERIFIED tag it already has -> no-op skip
    assert "PC-002" in result["skipped"]
    # output was re-rendered from the mutated prose
    assert (tmp_path / "output" / "p.md").exists()


def test_apply_fix_restamps_volatile_tag(tmp_path, monkeypatch):
    prose = "AI Act timeline [Volatile - verified March 2026, reverify before use].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "still holds", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]",
             "anchor": "[Volatile - verified March 2026, reverify before use]"},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert "verified June 2026" in text and "March 2026" not in text  # re-stamped in place
    assert "PC-001" in result["applied"]


def test_apply_no_double_tag_on_changed_stat(tmp_path, monkeypatch):
    # End-to-end repeat-cycle guard (Codex PR #30 review): an already-tagged stat must end
    # up with exactly ONE freshness tag after qa-fix, never two adjacent ones. The stat is
    # subsumed by its adjacent tag at scan time, so the lone prose claim is the tag re-stamp.
    prose = "Adoption hit 30% [Volatile - verified March 2026, reverify before use] in 2025.\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert [p.kind for p in wl.prose_claims] == ["volatile-tag"]  # the stat is subsumed
    pc = wl.prose_claims[0]
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": pc.id, "status": "ok", "observed": "still holds", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]", "anchor": pc.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert text.count("[Volatile") == 1  # one freshness tag, never two adjacent ones
    assert "verified June 2026" in text and "March 2026" not in text


def test_apply_fix_stat_tag_lands_at_clause_end_not_in_grown_anchor(tmp_path, monkeypatch):
    # Codex PR #30 review: when a repeated stat forces unique_anchor to grow rightward past
    # the claim, the tag must still splice at the stat's clause end (insert_at), never at
    # the grown anchor end — otherwise qa-fix lands mid-word in the disambiguation context.
    prose = (
        "Closure rate hit 80%.\n\n    - Result: Alpha follows here.\n"
        "Closure rate hit 80%.\n\n    - Result: Beta follows here.\n"
    )
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    first, second = wl.prose_claims  # two stat claims, one per repeated 80%
    assert first.kind == "stat" and first.insert_at is not None
    assert first.insert_at < len(first.anchor)  # anchor grew right past the clause
    tag = "[Volatile - verified June 2026, reverify before use]"
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": first.id, "status": "changed", "observed": "drifted", "evidence": _ev(),
             "proposed_tag": tag, "anchor": first.anchor},
            {"id": second.id, "status": "ok", "observed": "holds", "evidence": _ev(),
             "proposed_tag": None, "anchor": second.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert first.id in result["applied"]
    assert f"Closure rate hit 80%. {tag}\n\n    - Result: Alpha follows here." in text  # at clause end
    assert "Result: A [Volatile" not in text  # the bug: tag appended after the grown 'A'


def test_apply_fix_fails_closed_on_stale_inputs(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    (tmp_path / "prose" / "sec.md").write_text(
        "Adoption reached 30% of firms in 2025 [pci-dss]. extra\n", encoding="utf-8")
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("changed since qa-prep" in p for p in problems)
    # nothing was written
    assert not (tmp_path / "output" / "p.md").exists()


def test_apply_fix_rolls_back_on_render_failure(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    before_prose = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")

    def boom(*_):
        raise RuntimeError("render exploded")

    monkeypatch.setattr(qa, "render_role", boom)
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("rolled back" in p for p in problems)
    # prose restored byte-for-byte; no output left behind
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before_prose
    assert not (tmp_path / "output" / "p.md").exists()


def test_apply_fix_rolls_back_shared_views_on_render_failure(tmp_path, monkeypatch):
    # render_role also re-renders _shared/*.md (for roles with contract_views). A render
    # that mutates a shared view and THEN fails must have that view restored by rollback.
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    shared = tmp_path / "_shared"
    shared.mkdir(exist_ok=True)
    (shared / "competencies.md").write_text("ORIGINAL VIEW\n", encoding="utf-8")
    before_prose = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")

    def boom_after_shared(*_):
        (shared / "competencies.md").write_text("MUTATED BY RENDER\n", encoding="utf-8")
        raise RuntimeError("render exploded after writing a shared view")

    monkeypatch.setattr(qa, "render_role", boom_after_shared)
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("rolled back" in p for p in problems)
    # the mutated _shared view is restored byte-for-byte, not left half-written
    assert (shared / "competencies.md").read_text(encoding="utf-8") == "ORIGINAL VIEW\n"
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before_prose


def test_cli_qa_prep_then_report(tmp_path, monkeypatch):
    # Build a role tree the CLI can resolve as REPO/<id>-framework/role.yaml by
    # pointing REPO at tmp_path via the package's module global.
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    assert cli.main(["qa-prep", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-worklist.yaml").exists()
    # craft passing findings, freeze clock, run qa-report
    _clean_findings(role_dir)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert cli.main(["qa-report", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-research-report.md").exists()


def test_cli_qa_report_fails_on_stale(tmp_path, monkeypatch):
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    cli.main(["qa-prep", "t"])
    _clean_findings(role_dir)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    (role_dir / "prose" / "sec.md").write_text("changed\n", encoding="utf-8")
    assert cli.main(["qa-report", "t"]) == 1


# --- claim_class: external | internal (issue #32) -------------------------------------
# A prose `stat`/`claim` may be an EXTERNAL benchmark (verify live) or an INTERNAL,
# non-web framework value — a target the framework sets ("target 100% for privileged
# accounts"), a worked-example result ("63%"), or an illustrative/hypothetical figure
# ("the Board cuts the budget by 20%"). The scanner cannot tell them apart syntactically
# (an external 22% and an internal 100% can share one sentence), so the agent declares it
# via `claim_class` and validate_run enforces the consequences: an `internal` value must
# carry status ok, proposed_tag null, and NO web evidence (so qa-fix can never stamp a
# freshness/[UNVERIFIED] tag into canonical prose, and the agent never improvises a quote).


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
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            pc1,
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )


def test_findings_loader_parses_claim_class(tmp_path):
    fnd_yaml = {
        "role": "t", "verified_at": "2026-06-01T15:10:00Z", "sources": [],
        "prose_claims": [
            {"id": "PC-001", "status": "ok", "observed": "x", "evidence": [],
             "proposed_tag": None, "anchor": "a", "claim_class": "internal"},
            {"id": "PC-002", "status": "ok", "observed": "y", "evidence": [],
             "proposed_tag": None, "anchor": "b"},  # absent -> None (default external)
        ],
    }
    p = tmp_path / "_qa-findings.yaml"
    p.write_text(yaml.safe_dump(fnd_yaml, sort_keys=False), encoding="utf-8")
    fnd = qa.load_findings(p)
    assert fnd.prose_claims[0].claim_class == "internal"
    assert fnd.prose_claims[1].claim_class is None


def test_internal_claim_passes_clean_without_evidence(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # internal value: ok + null tag + NO evidence + an observed note -> clean run, and the
    # deep-tier evidence requirement does NOT apply (it is a non-web claim).
    _internal_findings(tmp_path, observed="internal worked-example result for M-08")
    assert qa.validate_run(role_yaml) == []


def test_internal_claim_requires_null_tag(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, proposed_tag="[UNVERIFIED - confirm before use]")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "proposed_tag null" in p for p in problems)


def test_internal_claim_requires_ok_status(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # status unverifiable + [UNVERIFIED] would satisfy the status<->tag binding, but an
    # internal value is never a failed web verification -> claim_class guard rejects it.
    _internal_findings(tmp_path, status="unverifiable",
                       proposed_tag="[UNVERIFIED - confirm before use]")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "status ok" in p for p in problems)


def test_internal_claim_forbids_evidence(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # attaching a web quote to an internal value is exactly the improvised-evidence
    # anti-pattern this guard exists to stop.
    _internal_findings(tmp_path, evidence=_ev())
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "evidence" in p for p in problems)


def test_internal_claim_requires_observed(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, observed="")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "observed" in p for p in problems)


def test_claim_class_not_allowed_on_tag_kind(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # PC-002 is an unverified-tag (a re-stamp), not a web/internal-value distinction.
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]",
             "claim_class": "internal"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("PC-002" in p and "claim_class" in p and "unverified-tag" in p for p in problems)


def test_unknown_claim_class_rejected(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, claim_class="bogus")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "claim_class" in p and "bogus" in p for p in problems)


def test_internal_class_rejected_on_claim_kind(tmp_path, monkeypatch):
    # codex PR #36 review: a `claim` is external by construction (scan_prose_claims emits it
    # only when the clause cites a claim_anchor source), so it must not be markable `internal`
    # — that would exempt a dated SEC/IBM-style figure from live verification. Only a `stat`
    # may be internal. Here PC-001 is a `claim` (a regulatory window citing pci-dss); marking
    # it internal is rejected, even though it satisfies the status/tag/evidence shape.
    prose = "Filers must report within four business days of the determination [pci-dss].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert [p.kind for p in wl.prose_claims] == ["claim"]  # PC-001 is a claim, not a stat
    pc = wl.prose_claims[0]
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": pc.id, "status": "ok", "observed": "internal window", "evidence": [],
             "proposed_tag": None, "anchor": pc.anchor, "claim_class": "internal"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any(pc.id in p and "internal" in p and "claim" in p for p in problems)


def test_apply_fix_never_tags_internal_claim(tmp_path, monkeypatch):
    # End-to-end safety: an internal value whose anchor still matches uniquely is left
    # byte-for-byte untouched by qa-fix (proposed_tag null is enforced for internal, so no
    # freshness/[UNVERIFIED] tag is ever spliced into canonical prose).
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, observed="hypothetical interview-case figure")
    before = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before  # untouched
    assert "PC-001" not in result["applied"]


def test_external_claim_class_still_requires_evidence(tmp_path, monkeypatch):
    # The check_evidence exemption is internal-ONLY: an explicit `claim_class: external` is a
    # web-verifiable benchmark, so a deep-tier external stat with no evidence must still fail.
    # This locks the exemption boundary — broadening the qa.py guard from `== "internal"` to
    # set-membership (or adding `external` to it) would let this finding skip live verification,
    # and that regression must break a test rather than pass silently.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, claim_class="external", observed="external benchmark")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "no evidence" in p for p in problems)


def test_external_claim_class_passes_with_evidence(tmp_path, monkeypatch):
    # The valid external path: an explicit `claim_class: external` stat verified live (status
    # ok + evidence + null tag) passes clean, exactly like the default (absent) behavior.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _internal_findings(tmp_path, claim_class="external", evidence=_ev(),
                       observed="external benchmark verified live")
    assert qa.validate_run(role_yaml) == []
