import pytest
import yaml

from competency_tools.capabilities import (
    load_anchor_manifest,
    load_attestation,
    load_library,
    load_onet_registry,
)
from tests.conftest import FIXTURES


def test_load_library_null_status_defaults_provisional(tmp_path):
    # An explicit YAML null status (`status:`) parses to Python None; load_library must coerce
    # it to the "provisional" default so the str-typed .status never leaks None — matching the
    # loader's own `... or <default>` idiom for sfia9/note/superseded_by. (A *missing* status now
    # fails loud — see test_load_library_missing_required_keys_fail_loud; this is the present-but-
    # null case the `or` idiom still coerces.)
    p = tmp_path / "lib.yaml"
    p.write_text("status:\ncapabilities: []\n", encoding="utf-8")
    assert load_library(p).status == "provisional"


def test_load_library_explicit_null_scalar_fields(tmp_path):
    # A capability's display `definition` used `.get(k, default)`, which leaks None on an explicit
    # null (issue #83); it must fall back to "" (not None), and null `seeded_by` must read as [],
    # not crash `for ... in None`. (`state`/`anchor.status` are deliberately excluded — see
    # test_load_library_state_falsy_is_preserved_not_coerced.)
    p = tmp_path / "lib.yaml"
    p.write_text(
        "status: provisional\n"
        "capabilities:\n"
        "  - id: CAP-x\n"
        "    name: X\n"
        "    definition:\n"
        "    seeded_by:\n",
        encoding="utf-8",
    )
    cap = load_library(p).capabilities[0]
    assert cap.definition == ""            # explicit null -> default, not None
    assert cap.seeded_by == []             # explicit null -> [], not None


def test_load_library_state_falsy_is_preserved_not_coerced(tmp_path):
    # `state` is a validated enum matched with `== "active"` / `== "superseded"` and has NO enum
    # guard, so a non-null falsy ("" / false) must be PRESERVED (and stay out of `.active`) rather
    # than coerced to "active" — otherwise a malformed capability would slip past the active/Tier
    # gates (Codex review). Only display strings/lists get the `or default` null-coercion.
    p = tmp_path / "lib.yaml"
    p.write_text(
        "status: provisional\n"
        "capabilities:\n"
        '  - {id: CAP-blank, name: A, state: "", seeded_by: []}\n'
        "  - {id: CAP-null, name: B, state: null, seeded_by: []}\n"
        "  - {id: CAP-ok, name: C, seeded_by: []}\n",   # state omitted -> default "active"
        encoding="utf-8",
    )
    lib = load_library(p)
    by_id = {c.id: c for c in lib.capabilities}
    assert by_id["CAP-blank"].state == ""      # non-null falsy preserved, NOT "active"
    assert by_id["CAP-null"].state is None     # explicit null preserved, NOT "active"
    assert by_id["CAP-ok"].state == "active"   # missing key -> default
    assert [c.id for c in lib.active] == ["CAP-ok"]  # malformed states excluded from .active


def test_load_library_explicit_null_top_level_lists(tmp_path):
    # The top-level `capabilities`/`migrations`/`coverage_exclusions` reads used `.get(k, [])`,
    # which returns None on an explicit null and crashes the comprehension's `for ... in None`
    # (issue #83). Each must read as [].
    p = tmp_path / "lib.yaml"
    p.write_text(
        "status: provisional\ncapabilities:\nmigrations:\ncoverage_exclusions:\n",
        encoding="utf-8",
    )
    lib = load_library(p)
    assert lib.capabilities == []
    assert lib.migrations == []
    assert lib.coverage_exclusions == []


def test_load_onet_registry_explicit_null_elements(tmp_path):
    # `elements:` as an explicit null used `.get("elements", [])`, returning None and crashing
    # the dict comprehension's `for e in None` (issue #83). It must read as an empty registry.
    p = tmp_path / "onet.yaml"
    p.write_text("elements:\n", encoding="utf-8")
    assert load_onet_registry(p).elements == {}


def test_load_anchor_manifest_explicit_null_fields(tmp_path):
    # Every per-source scalar read must fall back to its default on an explicit null: the
    # str()-coerced version/accessed via _str (str(None) == "None" is truthy), the plain strings
    # via `or ""`, and the non-empty id_col/name_col defaults via `or <default>` (issue #83).
    p = tmp_path / "manifest.yaml"
    p.write_text(
        "sources:\n"
        "  - id: onet\n"
        "    source_url:\n"
        "    version:\n"
        "    accessed:\n"
        "    raw:\n"
        "    sha256:\n"
        "    generated:\n"
        "    id_col:\n"
        "    name_col:\n",
        encoding="utf-8",
    )
    src = load_anchor_manifest(p)[0]
    assert src.source_url == "" and src.raw == "" and src.sha256 == "" and src.generated == ""
    assert src.version == "" and src.accessed == ""   # _str: null -> "", not "None"
    assert src.id_col == "Element ID" and src.name_col == "Element Name"


def test_load_anchor_manifest_explicit_null_sources_list(tmp_path):
    # `sources:` as an explicit null must read as [] (not crash `for s in None`) — the same
    # list-read class as load_onet_registry's `elements` and load_library's top-level lists.
    p = tmp_path / "manifest.yaml"
    p.write_text("sources:\n", encoding="utf-8")
    assert load_anchor_manifest(p) == []


def test_load_library_shapes():
    lib = load_library(FIXTURES / "mini_library.yaml")
    assert lib.status == "provisional"
    assert [c.id for c in lib.capabilities] == ["CAP-strategy-translation", "CAP-ops-risk"]
    assert [c.id for c in lib.active] == ["CAP-strategy-translation", "CAP-ops-risk"]
    cap = lib.by_id["CAP-strategy-translation"]
    assert cap.anchor.sfia9 == ["ITSP"]
    assert cap.anchor.onet == []          # null normalizes to []
    assert cap.anchor.status == "anchored"
    assert [s.role for s in cap.seeded_by] == ["cio", "cto"]
    assert cap.seeded_by[0].name == "Enterprise Technology Strategy and Roadmapping"
    assert lib.by_id["CAP-ops-risk"].anchor.onet == ["4.A.4.b.4"]
    assert lib.migrations == [] and lib.coverage_exclusions == []


def test_load_library_missing_required_keys_fail_loud(tmp_path):
    # Required fields (no dataclass default) fail loud on a *missing* key (issue #98): the top-level
    # `status`/`capabilities`, and each capability's `id`/`name`/`seeded_by`. (`id`/`name` already
    # read direct pre-#98; pinned here so the whole required-field contract is covered.) `.get` is
    # reserved for optional fields (definition, superseded_by, migrations, coverage_exclusions, ...).
    # The trailing `or default` still coerces an explicit YAML null — see the explicit-null tests.
    cases = {
        "status": "capabilities: []\n",                                              # top-level
        "capabilities": "status: provisional\n",                                     # top-level
        "id": "status: provisional\ncapabilities:\n  - {name: X, seeded_by: []}\n",      # per-cap
        "name": "status: provisional\ncapabilities:\n  - {id: CAP-x, seeded_by: []}\n",  # per-cap
        "seeded_by": "status: provisional\ncapabilities:\n  - {id: CAP-x, name: X}\n",   # per-cap
    }
    for missing, body in cases.items():
        p = tmp_path / "lib.yaml"
        p.write_text(body, encoding="utf-8")
        with pytest.raises(KeyError, match=missing):
            load_library(p)


def test_load_attestation_missing_required_keys_fail_loud(tmp_path):
    # Required fields (no dataclass default) fail loud on a *missing* key (issue #98):
    # version/export/export_sha256/verified_on/skill_codes. `verified_by` (dataclass default) and
    # the `or default` / `_str` null-coercion of present-but-null values are unaffected.
    base = {"version": "9", "export": "x", "export_sha256": "y",
            "verified_on": "2026-05-30", "skill_codes": []}
    for missing in ("version", "export", "export_sha256", "verified_on", "skill_codes"):
        incomplete = {k: v for k, v in base.items() if k != missing}
        p = tmp_path / "att.yaml"
        p.write_text(yaml.safe_dump({"sfia": incomplete}), encoding="utf-8")
        with pytest.raises(KeyError, match=missing):
            load_attestation(p)


def test_load_anchor_manifest_missing_required_field_fails_loud(tmp_path):
    # Each per-source required field (no dataclass default) fails loud on a *missing* key (#98):
    # id/source_url/version/accessed/raw/sha256/generated. (`id` already read direct pre-#98; pinned
    # here for the same contract.) `id_col`/`name_col` (dataclass defaults) stay optional.
    base = {"id": "onet", "source_url": "u", "version": "1", "accessed": "2026-05-30",
            "raw": "r", "sha256": "s", "generated": "g"}
    for missing in ("id", "source_url", "version", "accessed", "raw", "sha256", "generated"):
        incomplete = {k: v for k, v in base.items() if k != missing}
        p = tmp_path / "manifest.yaml"
        p.write_text(yaml.safe_dump({"sources": [incomplete]}), encoding="utf-8")
        with pytest.raises(KeyError, match=missing):
            load_anchor_manifest(p)
