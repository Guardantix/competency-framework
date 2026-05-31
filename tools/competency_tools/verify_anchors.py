from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
from pathlib import Path

import yaml

from .build_anchors import sha256_file
from .capabilities import load_attestation, load_library

# Skill subjects only: `skills:CODE a sfia:Skill` at line start. The trailing \b (word boundary)
# accepts `;`, `.`, `,` or a multi-type list after `sfia:Skill` while still EXCLUDING
# `sfia:SkillLevel` (\b fails between "Skill" and "Level") and the skilllevels:/attributes: decoys
# (the ^skills: prefix anchor). Assumes the `a sfia:Skill` type is on the subject's own line,
# which matches the real SFIA 9 export; T11's verify-anchors empirically confirms the 147 count.
_SKILL = re.compile(r"(?m)^skills:([A-Za-z0-9]+)\s+a\s+sfia:Skill\b")


def parse_sfia_skill_codes(ttl_text: str) -> set[str]:
    return set(_SKILL.findall(ttl_text))


def _default_export(capabilities_dir: Path) -> Path | None:
    env = os.environ.get("SFIA_EXPORT")
    if env:
        return Path(env)
    licensed = capabilities_dir / "_sfia-licensed"
    ttls = sorted(licensed.glob("*.ttl"))
    if not ttls:
        return None
    if len(ttls) > 1:
        print(
            f"verify-anchors: {len(ttls)} TTLs in _sfia-licensed/; using {ttls[0].name}"
            " (set $SFIA_EXPORT to override)",
            file=sys.stderr,
        )
    return ttls[0]


def verify(
    capabilities_dir: Path, export_path: Path, *, ignore_stale_attestation: bool = False
) -> tuple[list[str], set[str]]:
    """Returns (failures, authoritative_codes). Checks attestation sha256 + that every
    attestation skill_code and every library SFIA anchor code exists in the export.

    ``ignore_stale_attestation`` suppresses the two checks derived from the *existing*
    attestation receipt — the checksum match and the attestation skill_codes — because
    --refresh is about to overwrite both (refresh_attestation recomputes skill_codes from
    the library and the sha from the export). The library-anchor check still runs, so
    refresh can never bless a library anchor absent from the export.
    """
    failures: list[str] = []
    codes = parse_sfia_skill_codes(Path(export_path).read_text(encoding="utf-8"))
    att = load_attestation(capabilities_dir / "anchors-attestation.yaml")
    actual_sha = sha256_file(export_path)
    if not ignore_stale_attestation:
        if att.export_sha256 and att.export_sha256 != actual_sha:
            failures.append(f"attestation export_sha256 != export ({att.export_sha256} != {actual_sha})")
        for code in sorted(att.skill_codes):
            if code not in codes:
                failures.append(f"attestation skill_code {code} not found in SFIA export")
    library = load_library(capabilities_dir / "capability-library.yaml")
    for cap in library.active:
        for code in cap.anchor.sfia9:
            if code not in codes:
                failures.append(f"{cap.id}: SFIA code {code} not found in SFIA export")
    return failures, codes


def refresh_attestation(capabilities_dir: Path, export_path: Path, verified_by: str) -> None:
    library = load_library(capabilities_dir / "capability-library.yaml")
    used = sorted({c for cap in library.active for c in cap.anchor.sfia9})
    data = {
        "sfia": {
            "version": "9",
            "rdf_namespace": "https://rdf.sfia-online.org/9/",
            "export": Path(export_path).name,
            "export_sha256": sha256_file(export_path),
            "licensed_not_redistributable": True,
            "verified_on": _dt.date.today().isoformat(),
            "verified_by": verified_by,
            "skill_codes": used,
        }
    }
    (capabilities_dir / "anchors-attestation.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )


def main(argv: list[str] | None = None) -> int:
    repo = Path(__file__).resolve().parents[2]
    caps = repo / "capabilities"
    parser = argparse.ArgumentParser(prog="verify-anchors")
    parser.add_argument("--sfia-export", default=None)
    parser.add_argument("--refresh", action="store_true", help="rewrite the attestation from the export")
    parser.add_argument("--verified-by", default=os.environ.get("USER", ""))
    args = parser.parse_args(argv)

    export = Path(args.sfia_export) if args.sfia_export else _default_export(caps)
    if not export or not export.exists():
        print("verify-anchors: no SFIA export found (set --sfia-export or $SFIA_EXPORT, "
              "or place the licensed TTL in capabilities/_sfia-licensed/)", file=sys.stderr)
        return 2
    failures, codes = verify(caps, export, ignore_stale_attestation=args.refresh)
    if args.refresh and not failures:
        refresh_attestation(caps, export, args.verified_by)
        print(f"verify-anchors: refreshed attestation from {export.name} ({len(codes)} SFIA skills)")
        return 0
    if args.refresh and failures:
        print("verify-anchors: --refresh skipped (fix the failures below first)", file=sys.stderr)
    if failures:
        print("VERIFY-ANCHORS FAIL:\n  - " + "\n  - ".join(failures), file=sys.stderr)
        return 1
    print(f"VERIFY-ANCHORS PASS: {len(codes)} SFIA skills in export; all anchors + attestation codes present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
