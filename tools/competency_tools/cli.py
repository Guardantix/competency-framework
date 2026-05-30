from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .audit import audit_role
from .render import render_role


def _role_yaml(role: str) -> Path:
    return Path(__file__).resolve().parents[2] / f"{role}-framework" / "role.yaml"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="competency")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("render", "audit", "validate", "assemble"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
    args = parser.parse_args(argv)
    role_yaml = _role_yaml(args.role)

    if args.cmd in ("render", "assemble"):
        written = render_role(role_yaml)
        print(f"rendered {len(written)} parts for {args.role}")
        return 0
    if args.cmd == "audit":
        failures = audit_role(role_yaml)
        if failures:
            print("AUDIT FAIL:\n  - " + "\n  - ".join(failures))
            return 1
        print("AUDIT RESULT: PASS")
        return 0
    if args.cmd == "validate":
        from .models import load_competencies, load_kpis

        rc_dir = role_yaml.parent
        kr = load_kpis(rc_dir / "spine" / "kpi-registry.yaml")
        comp = load_competencies(rc_dir / "spine" / "competencies.yaml")
        print(f"validate {args.role}: {len(kr.metrics)} metrics, {len(comp.competencies)} competencies OK")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
