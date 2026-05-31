from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .audit import audit_role
from .render import render_role

REPO = Path(__file__).resolve().parents[2]
CAPS = REPO / "capabilities"


def _role_yaml(role: str) -> Path:
    return REPO / f"{role}-framework" / "role.yaml"


def _cio_role_maps() -> dict[str, dict[str, list[str]]]:
    from .models import load_competencies
    comp = load_competencies(REPO / "cio-framework" / "spine" / "competencies.yaml")
    return {"cio": {c.id: list(c.maps_to) for c in comp.competencies}}


def _print_capabilities_result(res, mode: str) -> int:
    extra_lines = []
    if res.unverified:
        extra_lines.append("UNVERIFIED anchors (surfaced; block promotion):\n  - "
                           + "\n  - ".join(res.unverified))
    if res.exclusions:
        extra_lines.append("COVERAGE EXCLUSIONS (surfaced):\n  - " + "\n  - ".join(res.exclusions))
    if res.tier_a_failures:
        print("TIER-A FAIL:\n  - " + "\n  - ".join(res.tier_a_failures))
    if mode == "promote" and res.tier_b_failures:
        print("TIER-B FAIL:\n  - " + "\n  - ".join(res.tier_b_failures))
    if res.deferred_tier_b:
        print("Tier B DEFERRED (not enforced in provisional mode):\n  - "
              + "\n  - ".join(res.deferred_tier_b))
    for block in extra_lines:
        print(block)
    if res.ok:
        print(f"CAPABILITIES VALIDATE: PASS ({mode}); Tier B "
              + ("enforced" if mode == "promote" else "deferred"))
        return 0
    return 1


def _capabilities(args) -> int:
    from .build_anchors import generate, regenerate_matches, verify_manifest
    from .capabilities import load_attestation, load_library, load_onet_registry, validate_capabilities
    from .competency_sources import CompetencySources

    if args.action == "build-anchors":
        out = generate(CAPS)
        print(f"build-anchors: wrote {out.name}" if out else "build-anchors: no O*NET source; nothing to do")
        return 0
    if args.action == "verify-anchors":
        from .verify_anchors import main as verify_main
        passthru: list[str] = []
        if args.refresh:
            passthru.append("--refresh")
        if args.sfia_export:
            passthru += ["--sfia-export", args.sfia_export]
        if args.verified_by:
            passthru += ["--verified-by", args.verified_by]
        return verify_main(passthru)
    if args.action == "validate":
        if args.role != "cio":
            print(f"capabilities validate: only 'cio' is supported in Phase 1 (got {args.role!r}); "
                  "other roles author maps_to in Phase 2 (#9)", file=sys.stderr)
            return 2
        lib_path = CAPS / "capability-library.yaml"
        if not lib_path.exists():
            print(f"capabilities validate: {lib_path} not found — build the library first (Task 11)",
                  file=sys.stderr)
            return 2
        library = load_library(lib_path)
        attestation = load_attestation(CAPS / "anchors-attestation.yaml")
        onet = load_onet_registry(CAPS / "anchors-onet.yaml")
        onet_prov = verify_manifest(CAPS) + regenerate_matches(CAPS)
        res = validate_capabilities(
            library, mode="promote" if args.promote else "provisional",
            sources=CompetencySources(REPO), attestation=attestation, onet=onet,
            onet_provenance=onet_prov, role_maps=_cio_role_maps(),
        )
        return _print_capabilities_result(res, "promote" if args.promote else "provisional")
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="competency")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("render", "audit", "validate", "assemble", "prompt"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
    cap = sub.add_parser("capabilities")
    cap.add_argument("action", choices=["validate", "build-anchors", "verify-anchors"])
    cap.add_argument("role", nargs="?", default="cio")
    cap.add_argument("--promote", action="store_true")
    cap.add_argument("--refresh", action="store_true",
                     help="verify-anchors: rewrite the attestation from the licensed SFIA export")
    cap.add_argument("--sfia-export", default=None, help="verify-anchors: path to the licensed SFIA export")
    cap.add_argument("--verified-by", default=None, help="verify-anchors: name recorded in the attestation")
    args = parser.parse_args(argv)

    if args.cmd == "capabilities":
        return _capabilities(args)

    role_yaml = _role_yaml(args.role)
    if args.cmd in ("render", "assemble"):
        written = render_role(role_yaml)
        print(f"rendered {len(written)} parts for {args.role} (+ _shared contract views)")
        return 0
    if args.cmd == "prompt":
        from .prompt_engine import assemble_prompt

        out = assemble_prompt(role_yaml)
        print(f"assembled prompt: {out.relative_to(REPO)}")
        return 0
    if args.cmd == "audit":
        failures = audit_role(role_yaml)
        if failures:
            print("AUDIT FAIL:\n  - " + "\n  - ".join(failures))
            return 1
        print("AUDIT RESULT: PASS")
        return 0
    if args.cmd == "validate":
        from .capabilities import load_library
        from .models import load_competencies, load_kpis

        rc_dir = role_yaml.parent
        kr = load_kpis(rc_dir / "spine" / "kpi-registry.yaml")
        comp = load_competencies(rc_dir / "spine" / "competencies.yaml")
        # maps_to targets must resolve to an active capability; refuse "publishable" on a provisional lib
        lib_path = CAPS / "capability-library.yaml"
        problems: list[str] = []
        if lib_path.exists():
            lib = load_library(lib_path)
            active = {c.id for c in lib.active}
            for c in comp.competencies:
                for t in c.maps_to:
                    if t not in active:
                        problems.append(f"{c.id}: maps_to {t} not an active capability")
            if lib.status != "stable":
                print(f"validate {args.role}: capability library is '{lib.status}' "
                      "-> role is NOT certified publishable/stable")
        if problems:
            print("VALIDATE FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        print(f"validate {args.role}: {len(kr.metrics)} metrics, {len(comp.competencies)} competencies OK")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
