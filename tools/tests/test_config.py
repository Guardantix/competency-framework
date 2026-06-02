from pathlib import Path

from competency_tools.config import load_role

FIX = Path(__file__).parent / "fixtures"

def test_role_config_fields():
    rc = load_role(FIX / "mini_role.yaml")
    assert rc.id == "mini"
    assert rc.kpi_first == 1 and rc.kpi_last == 2 and rc.kpi_prefix == "M"
    assert rc.source_count == 2
    assert rc.parts[0].file == "mini-part1.md"
    assert rc.parts[0].prose == ["sectionA", "§14:generated"]
    assert rc.banners["part1"].startswith("# Mini")


def test_role_config_section_numbers_default_and_override(tmp_path):
    from competency_tools.config import load_role
    base = ("id: r\ntitle: R\nversion: v1\ndate: 2026-06-01\ncitation_style: numeric\n"
            "anchor: sfia-9\nkpi_range: {prefix: M, first: 1, last: 1}\n"
            "competency_range: {prefix: C, first: 1, last: 1}\nsource_count: 1\n"
            "forbidden_dashes: ['—']\nparts: [{file: p.md, banner_id: b, prose: [a]}]\n"
            "banners: {b: X}\n")
    d1 = tmp_path / "a"
    d1.mkdir()
    (d1 / "role.yaml").write_text(base, encoding="utf-8")
    rc = load_role(d1 / "role.yaml")
    assert rc.kpi_section == 7 and rc.references_section == 14
    d2 = tmp_path / "b"
    d2.mkdir()
    (d2 / "role.yaml").write_text(base + "kpi_section: 8\nreferences_section: 15\n", encoding="utf-8")
    rc2 = load_role(d2 / "role.yaml")
    assert rc2.kpi_section == 8 and rc2.references_section == 15
    # An explicit YAML null (e.g. `kpi_section:` with no value) must map to the default,
    # not None — the int hint is non-nullable and the audit slices these numbers.
    d3 = tmp_path / "c"
    d3.mkdir()
    (d3 / "role.yaml").write_text(base + "kpi_section:\nreferences_section:\n", encoding="utf-8")
    rc3 = load_role(d3 / "role.yaml")
    assert rc3.kpi_section == 7 and rc3.references_section == 14
