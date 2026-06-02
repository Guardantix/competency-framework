import re
from pathlib import Path

from competency_tools.render import render_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"

# A citation key that survived rendering: lowercase slug, >=2 chars (mirrors the
# audit's _UNRESOLVED_CITE; the single-char "[n]" convention placeholder and the
# uppercase tags like [Inferred]/[UNVERIFIED] are deliberately excluded).
_CITE_SHAPE = re.compile(r"\[[a-z][a-z0-9-]+\]")


def test_render_role_writes_three_parts():
    written = render_role(CIO / "role.yaml")
    assert {p.name for p in written} == {
        "cio-framework-part1-framework-and-crosswalks.md",
        "cio-framework-part2-assessment-and-metrics.md",
        "cio-framework-part3-plans-toolkits-references.md",
    }
    p1 = (CIO / "output" / "cio-framework-part1-framework-and-crosswalks.md").read_text()
    assert p1.count("\n# ") == 0 and p1.startswith("# The World-Class CIO Competency Framework")
    assert "## Section 4. Crosswalk Tables" in p1
    assert "CAP-" not in p1


def _render_one_part(tmp_path, *, piece_blanks=2, post_banner_blanks=1):
    """Render a minimal one-part, two-piece role; return the output text. Pins the
    config-driven section spacing (cio defaults; tighter for cto, wider banner for coo)."""
    import yaml

    role_dir = tmp_path / "r-framework"
    (role_dir / "spine").mkdir(parents=True)
    (role_dir / "prose").mkdir()
    (role_dir / "spine" / "sources.yaml").write_text(
        "access_date: 2026-05-29\nintro: x\ngroups: []\n", encoding="utf-8"
    )
    (role_dir / "prose" / "a.md").write_text("# A\n\nbody A", encoding="utf-8")
    (role_dir / "prose" / "b.md").write_text("# B\n\nbody B", encoding="utf-8")
    role = {
        "id": "r", "title": "R", "version": "v1", "date": "2026-05-29",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 0, "forbidden_dashes": ["—"],
        "parts": [{"file": "p.md", "banner_id": "bn", "prose": ["a", "b"],
                   "normalize": [], "piece_blanks": piece_blanks,
                   "post_banner_blanks": post_banner_blanks}],
        "banners": {"bn": "# R Banner"},
    }
    (role_dir / "role.yaml").write_text(yaml.safe_dump(role), encoding="utf-8")
    return render_role(role_dir / "role.yaml")[0].read_text(encoding="utf-8")


def test_piece_blanks_default_two_blank_lines_between_pieces(tmp_path):
    # cio convention (default): two blank lines between rendered pieces.
    out = _render_one_part(tmp_path)
    assert "body A\n\n\n# B" in out
    assert "body A\n\n\n\n# B" not in out


def test_piece_blanks_one_gives_single_blank_line(tmp_path):
    # Tighter oracles (cto) separate sections with a single blank line between pieces.
    out = _render_one_part(tmp_path, piece_blanks=1)
    assert "body A\n\n# B" in out
    assert "body A\n\n\n# B" not in out


def test_post_banner_blanks_default_one(tmp_path):
    # Default: one blank line after the part banner before the first piece (cio).
    assert _render_one_part(tmp_path).startswith("# R Banner\n\n# A")


def test_post_banner_blanks_two(tmp_path):
    # coo convention: two blank lines after the part banner.
    assert _render_one_part(tmp_path, post_banner_blanks=2).startswith("# R Banner\n\n\n# A")


def test_rendered_parts_have_no_unconverted_citation_keys():
    # Issue #10: every source-key token must be converted to its numeric [n]
    # citation at render time; an unconverted key must never reach a board part.
    written = render_role(CIO / "role.yaml")
    for p in written:
        leaked = _CITE_SHAPE.findall(p.read_text(encoding="utf-8"))
        assert leaked == [], f"{p.name} leaked unconverted citation keys: {leaked}"


def test_load_role_reads_crosswalks_block(tmp_path):
    """The optional crosswalks: format block loads as a dict; absent -> {}."""
    import yaml

    from competency_tools.config import load_role
    base = {
        "id": "r", "title": "R", "version": "v1", "date": "2026-05-29",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 0, "forbidden_dashes": ["—"],
        "parts": [{"file": "p.md", "banner_id": "bn", "prose": ["a"], "normalize": []}],
        "banners": {"bn": "# R"},
    }
    rd = tmp_path / "r-framework"
    rd.mkdir()
    (rd / "role.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
    assert load_role(rd / "role.yaml").crosswalks == {}

    base["crosswalks"] = {"section_heading": "## 4) Crosswalk Tables", "competency_cell": "{id}"}
    (rd / "role.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
    assert load_role(rd / "role.yaml").crosswalks["competency_cell"] == "{id}"


def test_part_tokens_match_any_section_number(tmp_path):
    # A role using §5:crosswalks / §15:generated must dispatch to the crosswalk and
    # references renderers, not be treated as a prose filename.
    import yaml

    from competency_tools.render import render_role
    role_dir = tmp_path / "x-framework"
    (role_dir / "spine").mkdir(parents=True)
    (role_dir / "prose").mkdir()
    (role_dir / "spine" / "sources.yaml").write_text(
        "access_date: 2026-06-01\nintro: intro line\n"
        "groups:\n  - name: G\n    sources:\n"
        "      - {key: s1, title: T1, publisher: P, url: https://e.com/1}\n",
        encoding="utf-8",
    )
    (role_dir / "spine" / "competencies.yaml").write_text(
        "domains:\n  - {id: A, name: D, blurb: b}\n"
        "competencies:\n  - {id: C-01, name: Alpha, domain: A, definition: d, primary_kpi_refs: [M-01]}\n",
        encoding="utf-8",
    )
    (role_dir / "spine" / "crosswalks.yaml").write_text(
        "intro: cw intro\nintegrity_protocol: ''\nclosing: ''\n"
        "tables:\n  - id: D\n    title: 'Table D'\n    target_header: Std\n"
        "    preamble: ''\n    load_bearing: ''\n    note_column: false\n"
        "    cells:\n      - {competency: C-01, target: NIST, confidence: High, basis: public-documented}\n",
        encoding="utf-8",
    )
    role = {
        "id": "x", "title": "X", "version": "v1", "date": "2026-06-01",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 1, "forbidden_dashes": ["—"],
        "crosswalks": {"section_heading": "## Section 5. Crosswalk Tables"},
        "references": {"section_heading": "## 15) References"},
        "parts": [{"file": "p1.md", "banner_id": "b", "prose": ["§5:crosswalks", "§15:generated"]}],
        "banners": {"b": "BANNER"},
    }
    (role_dir / "role.yaml").write_text(yaml.safe_dump(role), encoding="utf-8")
    render_role(role_dir / "role.yaml")
    out = (role_dir / "output" / "p1.md").read_text(encoding="utf-8")
    assert "## Section 5. Crosswalk Tables" in out  # crosswalk token dispatched
    assert "## 15) References" in out               # references token dispatched
    assert "§5:crosswalks" not in out and "§15:generated" not in out


def test_cto_section14_preserves_primary_secondary_markers():
    # The [P] (primary, x36) / [S] (secondary, x16) marker is a per-source datum that
    # survives the citation unification (spec section 5.3). Counting in the rendered
    # section 14 is a semantic guard independent of the byte oracle's exact positions.
    from competency_tools.audit import slice_section

    cto = Path(__file__).resolve().parents[2] / "cto-framework"
    written = render_role(cto / "role.yaml")
    part3 = next(p for p in written if "part3" in p.name).read_text(encoding="utf-8")
    sec14 = slice_section(14, [part3])
    assert sec14.count("[P]") == 36
    assert sec14.count("[S]") == 16
