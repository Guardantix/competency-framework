from pathlib import Path

from competency_tools.audit import audit_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"


def test_cap_token_in_shared_is_flagged():
    # Inject a CAP- token directly into the real _shared/ dir and confirm audit flags it.
    # (Must be the real dir: audit_role resolves _shared from role.yaml, not a tmp path.)
    shared = CIO / "_shared"
    target = shared / "_cap_leak_probe.md"
    target.write_text("leak CAP-strategy-translation here\n", encoding="utf-8")
    try:
        failures = audit_role(CIO / "role.yaml")
        assert any("CAP-" in f and "_shared" in f for f in failures)
    finally:
        target.unlink()
