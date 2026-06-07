# tools/tests/test_qa_scan.py
import pytest
import yaml

from competency_tools import qa
from competency_tools.config import load_role
from tests._qa import write_fixture_role


@pytest.fixture(autouse=True)
def _frozen_clock(frozen_now):
    """Freeze qa's clock (the shared conftest `frozen_now`) for every test in this module.
    Originally one autouse opt-in atop the monolithic test_qa.py (issue #77); re-declared
    verbatim in each file by the #89 split. Inert for tests that never resolve qa.checks._now;
    load-bearing wherever a test drives validate_run / apply_fix, since the date-window,
    future-date, and verified-month checks all read the frozen 2026-06-02."""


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
    assert qa.scan._is_computed_stat("x 100 = 92%", len("x 100 = ")) is True
    assert qa.scan._is_computed_stat("hit 30% of firms", len("hit ")) is False


def test_scan_excludes_table_cell_stats(tmp_path):
    # Codex PR #30 review (comment 12, "locally defined KPI targets"): a % inside a markdown
    # table cell is an internal framework value (domain weight, crosswalk scoring cell), not
    # an external web claim. Exclude it so qa-fix never tags a table cell (which also breaks
    # the row's column structure). A % in running prose is unaffected.
    prose = (
        "| Domain | Competencies | Weight |\n"
        "| A. Business and Leadership | C-01 to C-04 | 30% |\n\n"
        "Stolen credentials drove 22% of breaches in 2025 [pci-dss].\n"
    )
    rc = load_role(write_fixture_role(tmp_path, prose=prose))
    stats = [c for c in qa.scan_prose_claims(rc) if c.kind == "stat"]
    assert [c.anchor[:3] for c in stats] == ["22%"]  # only the running-prose benchmark survives
    assert qa.scan._in_table_row("| x | 30% |", len("| x | ")) is True
    assert qa.scan._in_table_row("hit 30% today", len("hit ")) is False


def test_scan_finds_cited_dated_numbered_claims(tmp_path):
    # Issue #31: dated/numbered claims restated in prose with no `%`-glyph and no tag —
    # SEC "four business days", IBM "241 days", the spelled-out IANS "N percent" — must
    # become verifiable `kind: claim` prose claims. Each shares the stat insertion path
    # (insert_at set), so qa-fix splices the tag at the claim's clause end.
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
    prose = "The outage lasted twenty-four days last quarter [pci-dss].\n"
    rc = load_role(write_fixture_role(tmp_path, prose=prose))  # pci-dss anchored
    assert [c for c in qa.scan_prose_claims(rc) if c.kind == "claim"] == []


def test_claim_anchor_notice_flags_untagged_candidate(tmp_path):
    # validate's fail-closed safety net: a claim-shaped figure citing a source with NO
    # claim_anchor setting is surfaced as a possible missed external claim, so a benchmark left
    # untagged does not drift silently. The same figure citing an anchored source is silent.
    prose = "Spend fell to 10.9 percent of the IT budget [nist-csf].\n"
    rc = load_role(write_fixture_role(tmp_path / "untagged", prose=prose, claim_anchors=set()))
    notices = qa.claim_anchor_notices(rc)
    assert len(notices) == 1 and "[nist-csf]" in notices[0]
    rc2 = load_role(write_fixture_role(
        tmp_path / "tagged", prose=prose, claim_anchors={"nist-csf"}))
    assert qa.claim_anchor_notices(rc2) == []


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


def test_loaders_tolerate_explicit_yaml_nulls(tmp_path):
    # The findings file is agent-authored: explicit nulls (proposed_tag, evidence, observed,
    # fetched_at) must load without a TypeError and surface as clean validation problems.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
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
