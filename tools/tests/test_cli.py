from tests.conftest import cli_run, make_role


def test_cli_audit_cio_exit_zero():
    r = cli_run("audit", "cio")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PASS" in r.stdout


def test_validate_prose_citations_flags_positional_and_unknown(tmp_path):
    from competency_tools.cli import _validate_prose_citations
    from competency_tools.config import load_role

    role_yaml = make_role(
        tmp_path,
        prose={"sec": "Good [itil-4]. Stale [7] and [S-09]. Typo [foo]."},
        source_count=1,
        parts=[{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
    )
    rc = load_role(role_yaml)
    problems = _validate_prose_citations(rc, {"itil-4"})
    assert any("[7]" in p and "positional" in p for p in problems)
    assert any("[S-09]" in p and "positional" in p for p in problems)
    assert any("foo" in p and "unknown source" in p for p in problems)
    # the resolvable key produces no problem
    assert not any("itil-4" in p for p in problems)


def test_collect_validate_tolerates_missing_sources_on_failure(tmp_path, monkeypatch):
    # Regression (#74 review): `validate` must not crash when a role that already has problems
    # lacks spine/sources.yaml. claim_anchor_notices loads sources.yaml UNGUARDED, so it must stay
    # gated to the no-problems path — the original ran it only after the FAIL early-return. Here the
    # prose cites a missing key (a problem) and there is no sources.yaml; collecting must return the
    # problem cleanly, not FileNotFoundError, and surface no claim notices.
    import competency_tools.cli as cli
    monkeypatch.setattr(cli, "CAPS", tmp_path / "no-caps")  # skip the capability-library block
    role_yaml = make_role(
        tmp_path / "r",
        prose={"sec": "Cites a missing-source key [ghost]."},
        spine={
            "competencies.yaml": (
                "domains:\n  - id: A\n    name: A\n    blurb: b\n"
                "competencies:\n  - id: C-01\n    name: N\n    domain: A\n"
                "    definition: d\n    primary_kpi_refs: []\n    maps_to: []\n"
            ),
            "kpi-registry.yaml": "dora_note: d\nmetrics: []\n",
        },
        parts=[{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
    )
    report = cli._collect_validate(role_yaml, "r")
    assert any("ghost" in p and "unknown source" in p for p in report.problems)
    assert report.claim_notices == []   # gated off (problems present) -> no sources.yaml load


def test_kpi_maturity_problems_flags_unknown_and_accepts_valid():
    from competency_tools.cli import kpi_maturity_problems
    from competency_tools.models import Metric

    m_bogus = Metric("M-01", "One", "d", "u", "L", "C-01", maturity="Bogus")
    m_emerging = Metric("M-02", "Two", "d", "u", "L", "C-01", maturity="Emerging")
    m_empty = Metric("M-03", "Three", "d", "u", "L", "C-01")
    probs = kpi_maturity_problems([m_bogus, m_emerging, m_empty])
    assert len(probs) == 1
    assert "M-01" in probs[0]
    assert "Bogus" in probs[0]
    assert "maturity" in probs[0]
    assert kpi_maturity_problems([m_emerging, m_empty]) == []


def test_cli_publish_single_role_writes_file():
    r = cli_run("publish", "cio")
    assert r.returncode == 0, r.stderr
    assert "published cio-framework/published/cio-framework.html" in r.stdout


def test_cli_publish_all_publishes_six():
    r = cli_run("publish", "all")
    assert r.returncode == 0, r.stderr
    for role in ("cio", "cto", "cpo", "ciso", "coo", "caio"):
        assert f"{role}-framework.html" in r.stdout
