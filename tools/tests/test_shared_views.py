from pathlib import Path

import pytest

from competency_tools.shared_views import render_shared_views

CIO = Path(__file__).resolve().parents[2] / "cio-framework"
FIX = Path(__file__).parent / "fixtures"


def test_render_shared_views_writes_three_contract_files():
    written = render_shared_views(CIO / "role.yaml")
    assert {p.name for p in written} == {"competencies.md", "kpi-registry.md", "sources.md"}


def test_competencies_view_has_every_id_and_orchestration_metadata():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "competencies.md").read_text(encoding="utf-8")
    # every locked competency id + name resolves
    for n in range(1, 15):
        assert f"### C-{n:02d} " in txt, f"missing C-{n:02d} heading"
    # four domain blurbs
    for d in ("Domain A", "Domain B", "Domain C", "Domain D"):
        assert d in txt
    # orchestration metadata the issue requires we not lose
    assert "Domain-to-agent assignment" in txt
    assert "Overlap-resolution summary" in txt
    # capability ids are an internal spine concern; never surfaced on the contract view
    assert "CAP-" not in txt


def test_competency_provenance_candidate_numbers_survive():
    # provenance carries the originating candidate number; an unquoted "#N" in the
    # spine YAML would be parsed as a comment and silently dropped from the view.
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "competencies.md").read_text(encoding="utf-8")
    assert "Absorbs candidate #1." in txt
    assert "Absorbs candidate #9." in txt


def test_kpi_view_has_every_metric_and_dora_and_worked_examples():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "kpi-registry.md").read_text(encoding="utf-8")
    for n in range(1, 32):
        assert f"| M-{n:02d} |" in txt, f"missing M-{n:02d} row"
    assert "DORA (DevOps, Four Keys)" in txt
    assert "Suggested worked examples" in txt
    assert "CAP-" not in txt


def test_sources_view_numbers_every_source_and_keeps_orchestrator_notes():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "sources.md").read_text(encoding="utf-8")
    # contiguous [1]..[49] numbered entries, reproducing the committed numerals
    for n in (1, 9, 25, 49):
        assert f"\n{n}. " in txt, f"missing source entry {n}"
    # DORA disambiguation pins the two collision sources by number
    assert "source [9] is" in txt
    assert "source [25] is" in txt
    # orchestrator hand-off metadata preserved
    assert "NOTES (orchestrator" in txt
    assert "CAP-" not in txt


def test_sources_view_renders_sid_and_marker_as_bold_label_bullets_when_decoupled():
    # When a group carries a sid decoupled from its list position (cto's 54 at position 1),
    # the WHOLE list renders as bold-label bullets ("- **{num}.** **{title}** ...") so the
    # literal sid shows in reading view instead of a renumbered ordered-list marker
    # (issue #21). Both entry branches are pinned independently of the cto/cio byte-oracles:
    #  - cto-shaped: explicit decoupled sid + a [P]/[S] marker and no publisher ->
    #    "- **{sid}.** **{title}** {url} {marker}" (no "— publisher." segment).
    #  - cio/coo-shaped: a publisher and no marker -> numbered by position (sid absent),
    #    "- **{n}.** **{title}** — {publisher}. {url}" (still a bullet — the whole list
    #    switches together so a decoupled entry can't fold into a numbered neighbor).
    from competency_tools.models import Source, SourceGroup, Sources
    from competency_tools.shared_views import render_sources_view

    cto_src = Source(key="dx", title="DX Bench", publisher="", url="https://ex.com/dx", sid=54, marker="[P]")
    cio_src = Source(key="itil", title="ITIL 4", publisher="PeopleCert", url="https://ex.com/itil")
    out = render_sources_view(
        Sources("2026-05-29", "intro", [SourceGroup("G", [cto_src, cio_src])]),
        {"preamble": "p", "notes": "n"},
    )
    assert "- **54.** **DX Bench** https://ex.com/dx [P]" in out
    assert "- **2.** **ITIL 4** — PeopleCert. https://ex.com/itil" in out


def test_sources_view_keeps_numbered_form_when_no_sid_is_decoupled():
    # A fully-coupled role (every sid == its list position, or sid absent) must keep the
    # plain numbered head and NOT switch to bullets, so cio/cpo render byte-identically.
    from competency_tools.models import Source, SourceGroup, Sources
    from competency_tools.shared_views import render_sources_view

    s1 = Source(key="a", title="Alpha", publisher="Pub", url="https://ex.com/a", sid=1)
    s2 = Source(key="b", title="Beta", publisher="Pub", url="https://ex.com/b", sid=2)
    out = render_sources_view(
        Sources("2026-05-29", "intro", [SourceGroup("G", [s1, s2])]),
        {"preamble": "p", "notes": "n"},
    )
    assert "1. **Alpha** — Pub. https://ex.com/a" in out
    assert "2. **Beta** — Pub. https://ex.com/b" in out
    assert "- **" not in out  # no bullet markers when nothing is decoupled


def test_shared_views_are_idempotent():
    first = (CIO / "_shared" / "sources.md")
    render_shared_views(CIO / "role.yaml")
    a = first.read_text(encoding="utf-8")
    render_shared_views(CIO / "role.yaml")
    b = first.read_text(encoding="utf-8")
    assert a == b


def test_render_archetypes_view_lists_every_id_and_model():
    from competency_tools.models import load_archetypes
    from competency_tools.shared_views import render_archetypes_view

    fix = Path(__file__).parent / "fixtures"
    arch = load_archetypes(fix / "mini_archetypes.yaml")
    out = render_archetypes_view(arch, {"preamble": "Two archetypes."})
    assert "Two archetypes." in out
    assert "Mini Archetypes" in out
    assert "### A-01 The Builder" in out and "### A-02 The Scaler" in out
    assert "CAP-" not in out
    assert "A small archetype set for tests." in out  # intro now rendered


def _write_archetype_role(root: Path, view: str) -> Path:
    """Build a minimal role tree that declares an archetypes spine but OMITS the
    optional contract_views.archetypes chrome — the gating case the fix guards."""
    spine = root / "spine"
    spine.mkdir()
    (spine / "competencies.yaml").write_text(
        "domains:\n  - {id: A, name: First, blurb: first domain}\n"
        "competencies:\n  - {id: C-01, name: Alpha, domain: A, definition: does alpha,"
        " primary_kpi_refs: [M-01]}\n",
        encoding="utf-8",
    )
    (spine / "kpi-registry.yaml").write_text(
        "metrics:\n  - {id: M-01, name: One, definition: counts, unit: count,"
        " lead_lag: Lag, primary_competency: C-01}\n",
        encoding="utf-8",
    )
    (spine / "sources.yaml").write_text(
        "access_date: 2026-05-31\nintro: test sources\n"
        "groups:\n  - name: Group One\n    sources:\n"
        "      - {key: src-1, title: One, publisher: Pub, url: https://example.com, ref_note: note}\n",
        encoding="utf-8",
    )
    (spine / "archetypes.yaml").write_text(
        (FIX / "mini_archetypes.yaml").read_text(encoding="utf-8"), encoding="utf-8"
    )
    (root / "role.yaml").write_text(
        f"id: minit\ntitle: Mini Tmp\nversion: v1.0\ndate: 2026-05-31\n"
        f"citation_style: numeric\nanchor: sfia-9\n"
        f"kpi_range: {{prefix: M, first: 1, last: 1}}\n"
        f"competency_range: {{prefix: C, first: 1, last: 1}}\n"
        f"source_count: 1\nforbidden_dashes: ['—']\n"
        f"parts:\n  - {{file: part1.md, banner_id: part1, prose: [a]}}\n"
        f"banners: {{part1: 'X'}}\n"
        f"archetypes: {{view: {view}}}\n"
        f"contract_views:\n"
        f"  competencies: {{preamble: comp-pre, orchestration: comp-orch}}\n"
        f"  kpi_registry: {{preamble: kpi-pre, notes: kpi-notes}}\n"
        f"  sources: {{preamble: src-pre, notes: src-notes}}\n",
        encoding="utf-8",
    )
    return root / "role.yaml"


def test_kpi_view_adds_maturity_column_only_when_present():
    from competency_tools.models import KpiRegistry, Metric
    from competency_tools.shared_views import render_kpi_view

    chrome = {"preamble": "p", "notes": "n"}
    plain = KpiRegistry("", [Metric("M-01", "One", "d", "u", "L", "C-01")])
    out_plain = render_kpi_view(plain, chrome)
    assert "Maturity" not in out_plain
    assert "| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |" in out_plain
    tagged = KpiRegistry("", [Metric("M-01", "One", "d", "u", "L", "C-01", maturity="Proxy")])
    out_tagged = render_kpi_view(tagged, chrome)
    assert "| Maturity |" in out_tagged
    assert "| Proxy |" in out_tagged


def test_role_definition_view_binds_narrative_and_archetype_roster(tmp_path):
    # A role declaring contract_views.role_definition + archetypes:{view: role_definition}
    # emits _shared/role-definition.md with the narrative AND the A-id roster, and does
    # NOT emit a standalone archetypes.md.
    from competency_tools.shared_views import render_shared_views
    role_yaml = _write_role_definition_role(tmp_path)   # helper below
    written = render_shared_views(role_yaml)
    names = {p.name for p in written}
    assert "role-definition.md" in names
    assert "archetypes.md" not in names
    txt = (tmp_path / "_shared" / "role-definition.md").read_text(encoding="utf-8")
    assert "Locked Role Definition" in txt
    assert "the CAIO is" in txt                    # narrative from chrome.definition
    assert "### A-01 The Builder" in txt and "### A-02 The Scaler" in txt  # roster
    assert "CAP-" not in txt


def test_role_definition_renders_even_without_contract_views_chrome(tmp_path):
    # Regression: a role declaring archetypes:{view: role_definition} but missing
    # (or misspelling) the contract_views.role_definition chrome must still emit
    # role-definition.md with the roster — the view: role_definition branch skips
    # archetypes.md, so without this the locked A-ids silently vanish from _shared.
    from competency_tools.shared_views import render_shared_views
    role_yaml = _write_role_definition_role(tmp_path, with_chrome=False)
    written = render_shared_views(role_yaml)
    names = {p.name for p in written}
    assert "role-definition.md" in names
    assert "archetypes.md" not in names
    txt = (tmp_path / "_shared" / "role-definition.md").read_text(encoding="utf-8")
    assert "### A-01 The Builder" in txt and "### A-02 The Scaler" in txt


def _write_role_definition_role(root, with_chrome=True):
    # Mirror _write_archetype_role, but add contract_views.role_definition and
    # archetypes:{view: role_definition}.
    from pathlib import Path
    spine = root / "spine"
    spine.mkdir()
    (spine / "competencies.yaml").write_text(
        "domains:\n  - {id: A, name: First, blurb: first}\n"
        "competencies:\n  - {id: C-01, name: Alpha, domain: A, definition: d, primary_kpi_refs: [M-01]}\n",
        encoding="utf-8")
    (spine / "kpi-registry.yaml").write_text(
        "metrics:\n  - {id: M-01, name: One, definition: d, unit: u, "
        "lead_lag: L, primary_competency: C-01}\n",
        encoding="utf-8")
    (spine / "sources.yaml").write_text(
        "access_date: 2026-06-01\nintro: i\ngroups:\n  - name: G\n    sources:\n"
        "      - {key: s1, title: T, publisher: P, url: https://e.com}\n", encoding="utf-8")
    (spine / "archetypes.yaml").write_text(
        (Path(__file__).parent / "fixtures" / "mini_archetypes.yaml").read_text(encoding="utf-8"),
        encoding="utf-8")
    (root / "role.yaml").write_text(
        "id: minrd\ntitle: Mini RD\nversion: v1.0\ndate: 2026-06-01\ncitation_style: numeric\n"
        "anchor: sfia-9\nkpi_range: {prefix: M, first: 1, last: 1}\n"
        "competency_range: {prefix: C, first: 1, last: 1}\nsource_count: 1\nforbidden_dashes: ['—']\n"
        "parts:\n  - {file: p1.md, banner_id: b, prose: [a]}\nbanners: {b: X}\n"
        "archetypes: {view: role_definition}\n"
        "contract_views:\n"
        "  competencies: {preamble: cp, orchestration: co}\n"
        "  kpi_registry: {preamble: kp, notes: kn}\n"
        "  sources: {preamble: sp, notes: sn}\n"
        + ("  role_definition: {definition: 'the CAIO is the senior-most AI leader', notes: ''}\n"
           if with_chrome else ""),
        encoding="utf-8")
    return root / "role.yaml"


@pytest.mark.parametrize("view", ["separate", "embedded"])
def test_archetypes_render_even_without_contract_views_chrome(tmp_path, view):
    # Regression: a role declaring `archetypes:` but missing the optional
    # contract_views.archetypes chrome must still emit the roster (and its locked
    # A-ids) — previously this silently dropped it from _shared with no error.
    role_yaml = _write_archetype_role(tmp_path, view)
    render_shared_views(role_yaml)
    shared = tmp_path / "_shared"
    target = "competencies.md" if view == "embedded" else "archetypes.md"
    txt = (shared / target).read_text(encoding="utf-8")
    assert "### A-01 The Builder" in txt and "### A-02 The Scaler" in txt
    if view == "separate":
        assert (shared / "archetypes.md").exists()
    else:
        assert not (shared / "archetypes.md").exists()
