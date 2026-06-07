"""_role_maps gates on an authored maps_to target, not merely spine.exists().

Regression for the migration-safety gap: a role can commit its competency spine before
authoring maps_to (all empty). If inclusion were keyed on file existence alone, that role
would drop out of the `capabilities validate <role>` "no authored maps_to yet" refusal and
— Tier B being deferred in provisional — validate an all-empty map and PASS. The existing
CLI test only covers a role with NO spine; this covers the spine-exists-but-empty case.
"""

import competency_tools.cli as cli
from competency_tools.cli import _role_maps


def _write_spine(root, role, maps):
    """Write a minimal competency spine. `maps`: c_id -> list of CAP targets (may be empty)."""
    d = root / f"{role}-framework" / "spine"
    d.mkdir(parents=True)
    comps = "".join(
        f"  - id: {cid}\n"
        f"    name: N {cid}\n"
        f"    domain: A\n"
        f"    definition: d\n"
        f"    primary_kpi_refs: [M-01]\n"
        f"    maps_to: {targets}\n"
        for cid, targets in maps.items()
    )
    (d / "competencies.yaml").write_text(
        "domains:\n  - id: A\n    name: A\n    blurb: b\n"
        "competencies:\n" + comps,
        encoding="utf-8",
    )


def test_role_maps_excludes_spine_with_no_authored_maps(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "REPO", tmp_path)
    # spine exists but every maps_to is empty -> excluded (role is still "unmigrated").
    _write_spine(tmp_path, "cto", {"C-01": [], "C-02": []})
    # spine exists with at least one authored target -> included.
    _write_spine(tmp_path, "coo", {"C-01": ["CAP-x"], "C-02": []})

    out = _role_maps()

    assert "cto" not in out, "empty-maps spine must not count as migrated"
    assert "coo" in out
    assert out["coo"]["C-01"] == ["CAP-x"]


def test_roles_is_single_source_of_truth():
    """One definition in models, re-exported everywhere: every consumer is the SAME tuple object.
    Guards issue #68's core fix — a missed copy (the old private literal in cli._role_maps) would
    no longer be `is` models.ROLES."""
    import competency_tools.competency_sources as csrc
    import competency_tools.facts as facts
    import competency_tools.models as models

    assert cli.ROLES is models.ROLES
    assert facts.ROLES is models.ROLES
    assert csrc.ROLES is models.ROLES


def test_role_maps_follows_shared_roles_constant(tmp_path, monkeypatch):
    """The CLI validator's role set IS the shared ROLES — change the one constant and _role_maps
    follows. Regression for issue #68: the private six-seat literal inside _role_maps fed
    capabilities/fit validate against a stale set after an add/remove-role. Narrow ROLES to a single
    fake role and confirm _role_maps scans exactly it, ignoring a real role now outside the set."""
    monkeypatch.setattr(cli, "REPO", tmp_path)
    monkeypatch.setattr(cli, "ROLES", ("zzz",))
    _write_spine(tmp_path, "zzz", {"C-01": ["CAP-x"]})
    _write_spine(tmp_path, "cio", {"C-01": ["CAP-y"]})  # real role, now outside the set

    out = _role_maps()

    assert set(out) == {"zzz"}, "_role_maps must iterate the shared ROLES, not a private literal"
