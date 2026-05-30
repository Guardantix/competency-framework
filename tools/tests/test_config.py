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
