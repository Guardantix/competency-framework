from pathlib import Path

from competency_tools.audit import audit_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"

def test_cio_audit_passes_on_rendered_output():
    failures = audit_role(CIO / "role.yaml")
    assert failures == [], "\n".join(failures)
