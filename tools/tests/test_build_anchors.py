import shutil
from pathlib import Path

import yaml

from competency_tools.build_anchors import (
    build_onet_elements,
    generate,
    regenerate_matches,
    render_onet_registry,
    sha256_file,
    verify_manifest,
)

FIX = Path(__file__).parent / "fixtures"


def test_build_onet_elements_filters_to_used_ids():
    elements = build_onet_elements(
        FIX / "mini_onet.tsv", used_ids={"4.A.4.b.4", "4.A.4.c.1"},
        id_col="Element ID", name_col="Element Name",
    )
    assert elements == {
        "4.A.4.b.4": "Establishing and Maintaining Interpersonal Relationships",
        "4.A.4.c.1": "Coordinating the Work and Activities of Others",
    }  # 4.A.2.a.1 excluded (not used)


def test_render_onet_registry_is_sorted_and_round_trips():
    out = render_onet_registry({"4.A.4.c.1": "Coordinating", "4.A.4.b.4": "Relationships"})
    parsed = yaml.safe_load(out)["elements"]
    assert [e["id"] for e in parsed] == ["4.A.4.b.4", "4.A.4.c.1"]  # sorted by id
    assert parsed[0]["title"] == "Relationships"


def test_sha256_file_is_hex():
    h = sha256_file(FIX / "mini_onet.tsv")
    assert len(h) == 64 and all(ch in "0123456789abcdef" for ch in h)


def _make_caps(tmp_path):
    caps = tmp_path / "capabilities"
    (caps / "_sources" / "onet").mkdir(parents=True)
    src = caps / "_sources" / "onet" / "onet.tsv"
    shutil.copy(FIX / "mini_onet.tsv", src)
    (caps / "capability-library.yaml").write_text(
        "status: provisional\n"
        "capabilities:\n"
        "  - id: CAP-x\n    state: active\n    name: X\n    definition: d\n"
        "    anchor: { sfia9: [], onet: ['4.A.4.b.4'], status: anchored, note: n }\n"
        "    seeded_by:\n"
        "      - { role: coo, competency: C-09, name: A }\n"
        "      - { role: ciso, competency: C-13, name: B }\n",
        encoding="utf-8",
    )
    manifest = {"sources": [{
        "id": "onet", "source_url": "u", "version": "1", "accessed": "2026-05-30",
        "raw": "_sources/onet/onet.tsv", "sha256": sha256_file(src),
        "generated": "anchors-onet.yaml", "id_col": "Element ID", "name_col": "Element Name",
    }]}
    (caps / "anchors-manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    return caps, src


def test_generate_and_provenance_helpers(tmp_path):
    caps, src = _make_caps(tmp_path)
    out = generate(caps)
    assert out is not None and out.name == "anchors-onet.yaml"
    assert yaml.safe_load(out.read_text())["elements"] == [
        {"id": "4.A.4.b.4", "title": "Establishing and Maintaining Interpersonal Relationships"}
    ]
    assert verify_manifest(caps) == []
    assert regenerate_matches(caps) == []
    # regeneration drift is caught
    out.write_text("elements: []\n", encoding="utf-8")
    assert regenerate_matches(caps) != []
    # checksum mismatch is caught
    src.write_text(src.read_text() + "9.9.9\tExtra\tx\n", encoding="utf-8")
    assert verify_manifest(caps) != []


def test_build_onet_elements_strips_utf8_bom(tmp_path):
    # Some O*NET exports ship a UTF-8 BOM; it must not corrupt the first header (Element ID)
    # and silently drop every row. utf-8-sig handles it.
    bom_tsv = tmp_path / "bom_onet.tsv"
    bom_tsv.write_text("Element ID\tElement Name\n4.A.4.b.4\tRelationships\n", encoding="utf-8-sig")
    assert bom_tsv.read_bytes()[:3] == b"\xef\xbb\xbf"  # BOM really present
    elements = build_onet_elements(bom_tsv, used_ids={"4.A.4.b.4"},
                                   id_col="Element ID", name_col="Element Name")
    assert elements == {"4.A.4.b.4": "Relationships"}
