from competency_tools.audit import audit_role
from tests.conftest import REPO

CIO = REPO / "cio-framework"

# DECISION (issue #87): the tmp_path tests below build role.yaml as raw YAML *text* on purpose and
# edit it with `.replace()`. They pin the audit's section-slicing across the role's default-vs-
# override section numbers — the first uses explicit `kpi_section: 8`/`references_section: 15`, the
# second strips those exact lines to prove the 7/14 defaults engage. The shared `make_role`/
# `role_dict` factory always serializes a fully-populated mapping, so it can model neither a
# *field-absent* role nor the `.replace()` surgery; a dict factory is the wrong abstraction here,
# so these deliberately stay text (the same call recorded in test_config.py / tests/_fit.py).


def test_cio_audit_passes_on_rendered_output():
    failures = audit_role(CIO / "role.yaml")
    assert failures == [], "\n".join(failures)


def test_audit_slices_configured_kpi_and_references_sections(tmp_path):
    # Build a minimal role whose single output part has KPI defs in §8 and
    # References in §15 (not §7/§14). With kpi_section:8 / references_section:15
    # the audit must pass. With defaults (7/14) it would fail because §7/§14
    # are absent from the output.
    role_dir = tmp_path / "caio-framework"
    role_dir.mkdir()
    (role_dir / "output").mkdir()
    (role_dir / "spine").mkdir()

    # Single output part: C-01 heading, §8 KPI definition, [1] citation, §15 refs.
    output_text = (
        "### C-01 The Competency\n\n"
        "Some content with a citation [1].\n\n"
        "## Section 8. KPI Library\n\n"
        "**M-01 Metric One** — definition goes here.\n\n"
        "## 15) References\n\n"
        "1. Source Title. Publisher, 2026.\n"
    )
    (role_dir / "output" / "part1.md").write_text(output_text, encoding="utf-8")

    role_yaml_text = (
        "id: caio\ntitle: CAIO Framework\nversion: v1\ndate: 2026-06-01\n"
        "anchor: sfia-9\n"
        "kpi_range: {prefix: M, first: 1, last: 1}\n"
        "competency_range: {prefix: C, first: 1, last: 1}\n"
        "source_count: 1\nforbidden_dashes: []\n"
        "kpi_section: 8\nreferences_section: 15\n"
        "parts:\n  - {file: part1.md, banner_id: b, prose: [dummy]}\n"
        "banners: {b: BANNER}\n"
    )
    role_yaml = role_dir / "role.yaml"
    role_yaml.write_text(role_yaml_text, encoding="utf-8")

    failures = audit_role(role_yaml)
    assert failures == [], "\n".join(failures)

    # Confirm that with default section numbers (7/14) the SAME output would fail:
    # §7 doesn't exist (M-01 undefined) and §14 doesn't exist (source count mismatch).
    default_yaml_text = role_yaml_text.replace(
        "kpi_section: 8\nreferences_section: 15\n", ""
    )
    default_yaml = tmp_path / "default_role.yaml"
    (tmp_path / "default-framework").mkdir()
    (tmp_path / "default-framework" / "output").mkdir()
    (tmp_path / "default-framework" / "spine").mkdir()
    (tmp_path / "default-framework" / "output" / "part1.md").write_text(output_text, encoding="utf-8")
    default_yaml = tmp_path / "default-framework" / "role.yaml"
    default_yaml.write_text(default_yaml_text, encoding="utf-8")
    default_failures = audit_role(default_yaml)
    assert default_failures != [], "expected failures with default 7/14 on §8/§15 output"


def test_audit_does_not_read_omb_memo_numbers_as_kpi_refs(tmp_path):
    # "OMB M-25-21" / "M-25-22" / "M-24-10" are memorandum identifiers (M-YY-NN), not KPI
    # ids (M-NN). The KPI-ref scan must not read "M-25"/"M-24" out of them and flag them
    # out of range — caio is the first role to cite the federal OMB AI memos.
    role_dir = tmp_path / "caio-framework"
    role_dir.mkdir()
    (role_dir / "output").mkdir()
    (role_dir / "spine").mkdir()
    output_text = (
        "### C-01 The Competency\n\n"
        "Federal CAIOs follow OMB M-25-21 and M-25-22; the prior baseline was M-24-10. "
        "This competency references M-01 and M-02.\n\n"
        "## Section 8. KPI Library\n\n"
        "#### M-01 Metric One\nDefinition.\n\n"
        "#### M-02 Metric Two\nDefinition.\n\n"
        "## 15) References\n\n1. Source. Publisher, 2026.\n"
    )
    (role_dir / "output" / "part1.md").write_text(output_text, encoding="utf-8")
    role_yaml = role_dir / "role.yaml"
    role_yaml.write_text(
        "id: caio\ntitle: T\nversion: v1\ndate: 2026-06-01\nanchor: sfia-9\n"
        "kpi_range: {prefix: M, first: 1, last: 2}\n"
        "competency_range: {prefix: C, first: 1, last: 1}\n"
        "source_count: 1\nforbidden_dashes: []\nkpi_section: 8\nreferences_section: 15\n"
        "parts:\n  - {file: part1.md, banner_id: b, prose: [dummy]}\nbanners: {b: BANNER}\n",
        encoding="utf-8",
    )
    failures = audit_role(role_yaml)
    assert not any("out of range" in f for f in failures), failures
