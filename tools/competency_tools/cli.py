from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from .audit import audit_role
from .models import ROLES  # shared six-seat tuple (single source of truth; issue #68)
from .render import _CITE_KEY, _CITE_PLACEHOLDERS, _POSITIONAL_CITE, render_role

if TYPE_CHECKING:
    from .models import Metric

REPO = Path(__file__).resolve().parents[2]
CAPS = REPO / "capabilities"


def _role_yaml(role: str) -> Path:
    return REPO / f"{role}-framework" / "role.yaml"


def _role_maps() -> dict[str, dict[str, list[str]]]:
    """maps_to for every role whose spine exists AND has at least one authored maps_to
    target (cio always; cto and the rest as they migrate). A5 reads cio's; Tier-B B1
    (deferred in provisional) reads the rest.

    The gate is "an authored target", not merely ``spine.exists()``: a role mid-migration
    can commit its competency spine before authoring maps_to (all empty). Including it on
    file-existence alone would drop it out of the ``args.role not in role_maps`` refusal
    below, and — Tier B being deferred in provisional — it would then validate an all-empty
    map and PASS instead of returning "no authored maps_to yet"."""
    from .models import load_competencies

    out: dict[str, dict[str, list[str]]] = {}
    for role in ROLES:
        spine = REPO / f"{role}-framework" / "spine" / "competencies.yaml"
        if not spine.exists():
            continue
        comp = load_competencies(spine)
        role_map = {c.id: list(c.maps_to) for c in comp.competencies}
        if any(role_map.values()):
            out[role] = role_map
    return out


_MATURITY_ENUM = {"Established", "Emerging", "Proxy"}


def kpi_maturity_problems(metrics: list[Metric]) -> list[str]:
    """Return a problem string for every metric whose maturity is non-empty and not in the enum."""
    return [
        f"{m.id}: maturity {m.maturity!r} not in {sorted(_MATURITY_ENUM)}"
        for m in metrics
        if m.maturity and m.maturity not in _MATURITY_ENUM
    ]


def _validate_crosswalks(rc_dir: Path, comp_ids: list[str], source_keys: set[str]) -> list[str]:
    """Schema-check spine/crosswalks.yaml: every cell resolves to a real competency,
    every mapped cell carries confidence + a basis tag (issue #8 acceptance), every
    citation (cell targets AND the chrome that renders into Section 4) resolves, and
    each table covers all competencies once. A no-op for roles that have not structured
    their crosswalks yet."""
    from .models import load_crosswalks

    path = rc_dir / "spine" / "crosswalks.yaml"
    if not path.exists():
        return []
    cw = load_crosswalks(path)
    comp_set = set(comp_ids)
    valid_conf = {"High", "Medium", "Low"}
    problems: list[str] = []

    def check_cites(text: str, loc: str) -> None:
        # Mirror render.apply_citations exactly (shared _CITE_KEY/_CITE_PLACEHOLDERS):
        # every lowercase-slug bracket token is a citation key except the documented
        # "[n]" placeholder. Using the renderer's own pattern means a single-char typo
        # like [x] is caught here at validate time instead of only blowing up render
        # on the generated Section 4.
        for key in _CITE_KEY.findall(text):
            if key in _CITE_PLACEHOLDERS:
                continue
            if key not in source_keys:
                problems.append(f"{loc}: cites unknown source [{key}]")
        # These same fields render into Section 4 via apply_citations, which RAISES on a
        # positional token (spec §3.4). The prose gate only scans prose/*.md, so without
        # this arm a stale [7]/[S-07] in a crosswalk field passes validate yet breaks
        # render — validate must mirror apply_citations on the crosswalk inputs too.
        positional = sorted(set(_POSITIONAL_CITE.findall(text)))
        if positional:
            problems.append(f"{loc}: positional citation token(s) {positional} — must be source keys")

    # Chrome citations render into Section 4 too, so validate them, not just cell targets —
    # else validate can report OK while render leaks an unresolved [key] (audit's backstop).
    check_cites(cw.intro, "crosswalks/intro")
    check_cites(cw.integrity_protocol, "crosswalks/integrity_protocol")
    check_cites(cw.closing, "crosswalks/closing")
    for table in cw.tables:
        check_cites(table.title, f"crosswalks {table.id}/title")
        check_cites(table.preamble, f"crosswalks {table.id}/preamble")
        check_cites(table.postamble, f"crosswalks {table.id}/postamble")
        check_cites(table.load_bearing, f"crosswalks {table.id}/load_bearing")
        seen: list[str] = []
        for cell in table.cells:
            loc = f"crosswalks {table.id}/{cell.competency}"
            seen.append(cell.competency)
            if cell.competency not in comp_set:
                problems.append(f"{loc}: unknown competency id")
            if cell.basis not in {"public-documented", "inferred", "none"}:
                problems.append(f"{loc}: basis {cell.basis!r} not public-documented|inferred|none")
            if cell.mapped:
                if cell.confidence not in valid_conf:
                    problems.append(f"{loc}: confidence must be High|Medium|Low, got {cell.confidence!r}")
                if not cell.target:
                    problems.append(f"{loc}: mapped cell needs a target")
                if cell.source_key and cell.source_key not in source_keys:
                    problems.append(f"{loc}: source_key {cell.source_key!r} not in sources.yaml")
            elif cell.confidence or cell.source_key or cell.target or cell.tag:
                # `tag` is included: _crosswalk_tag returns a literal tag BEFORE the unmapped
                # "no public basis" branch, so a tag on a no-basis cell would render a
                # provenance claim contradicting the empty target/confidence columns.
                problems.append(
                    f"{loc}: no-public-basis cell must not carry target/confidence/source_key/tag"
                )
            # target, note, and basis_note AND a literal tag all render into the Section 4 row,
            # so any inline citation in them must resolve (render fails fast on a bad key).
            for field_text in (cell.target, cell.note, cell.basis_note, cell.tag):
                check_cites(field_text, loc)
            # A literal tag (coo/cpo) replaces the generated label, so it must still assert
            # the same basis the enum claims — else tag and basis could silently disagree.
            # Require the basis label as the LEADING clause (not merely present): a coo tag
            # legitimately carries BOTH labels (e.g. "[Public-documented] factors …; alignment
            # [Inferred]"), so a substring check would pass even if `basis` were mis-set to the
            # other label; the dominant (leading) label is the one the basis enum must match.
            # `cell.mapped` guard: a basis:none cell has no public-documented/inferred label to assert.
            if cell.tag and cell.mapped:
                label = "[Public-documented]" if cell.basis == "public-documented" else "[Inferred]"
                if not cell.tag.strip().startswith(label):
                    problems.append(f"{loc}: literal tag must lead with its basis label {label}")
        if table.full_coverage:
            missing = [c for c in comp_ids if c not in seen]
            if missing:
                problems.append(f"crosswalks {table.id}: missing competencies {missing}")
        dupes = sorted({c for c in seen if seen.count(c) > 1})
        if dupes:
            problems.append(f"crosswalks {table.id}: duplicate competencies {dupes}")
    return problems


def _validate_prose_citations(rc, source_keys: set[str]) -> list[str]:
    """Canonical-input gate (spec §3.4): board-doc prose must cite only by sources.yaml
    key. The key arm mirrors render's _CITE_KEY/_CITE_PLACEHOLDERS (exactly as strict as
    apply_citations). The positional arm flags [S-NN]/[S#]/[n] tokens at validate time —
    before render runs; apply_citations also raises on these now, but validate catches
    them at the authoring gate (the empty-diff oracle alone could not — a positional token
    renders to the token the output already expects)."""
    from .render import _POSITIONAL_CITE

    problems: list[str] = []
    seen: set[str] = set()
    for part in rc.parts:
        for prose_id in part.prose:
            if prose_id.startswith("§") or prose_id in seen:
                continue
            seen.add(prose_id)
            path = rc.prose_path(prose_id)
            if not path.exists():
                continue
            txt = path.read_text(encoding="utf-8")
            positional = sorted(set(_POSITIONAL_CITE.findall(txt)))
            if positional:
                problems.append(
                    f"prose/{prose_id}.md: positional citation token(s) {positional} — must be source keys"
                )
            for key in _CITE_KEY.findall(txt):
                if key in _CITE_PLACEHOLDERS:
                    continue
                if key not in source_keys:
                    problems.append(f"prose/{prose_id}.md: cites unknown source [{key}]")
    return problems


def _capabilities_mode(promote: bool, library_status: str) -> tuple[str, str]:
    """(engine_mode, display_label) for ``capabilities validate``.

    A provisional library defers Tier B and only enforces it under ``--promote`` (the
    provisional→stable gate). A *stable* library enforces Tier B on every run, so a later
    regression — a role's ``maps_to`` dropping a capability below the B2 two-role floor, or
    an anchor slipping to ``unverified`` — fails the default run instead of surviving silently
    until someone happens to pass ``--promote``."""
    if promote:
        return "promote", "promote"
    if library_status == "stable":
        return "promote", "stable"
    return "provisional", "provisional"


def _print_capabilities_result(res, label: str) -> int:
    # Tier B was enforced iff the engine did not defer it (deferred_tier_b is populated only
    # in provisional mode); tier_b_failures is likewise empty unless Tier B actually ran.
    enforced = not res.deferred_tier_b
    extra_lines = []
    if res.unverified:
        extra_lines.append("UNVERIFIED anchors (surfaced; block promotion):\n  - "
                           + "\n  - ".join(res.unverified))
    if res.exclusions:
        extra_lines.append("COVERAGE EXCLUSIONS (surfaced):\n  - " + "\n  - ".join(res.exclusions))
    if res.tier_a_failures:
        print("TIER-A FAIL:\n  - " + "\n  - ".join(res.tier_a_failures))
    if res.tier_b_failures:
        print("TIER-B FAIL:\n  - " + "\n  - ".join(res.tier_b_failures))
    if res.deferred_tier_b:
        print("Tier B DEFERRED (not enforced in provisional mode):\n  - "
              + "\n  - ".join(res.deferred_tier_b))
    for block in extra_lines:
        print(block)
    if res.ok:
        print(f"CAPABILITIES VALIDATE: PASS ({label}); Tier B "
              + ("enforced" if enforced else "deferred"))
        return 0
    return 1


def _facts(args) -> int:
    from .facts import check_library, load_facts_library, sync_library, validate_library

    lib_path = REPO / "facts" / "facts-library.yaml"
    if not lib_path.exists():
        print(f"facts {args.action}: {lib_path} not found", file=sys.stderr)
        return 2
    lib = load_facts_library(lib_path)
    if args.action == "sync":
        # Fail closed: never stamp role files from a structurally-invalid master.
        problems = validate_library(lib)
        if problems:
            print("FACTS SYNC ABORTED (invalid library):\n  - " + "\n  - ".join(problems), file=sys.stderr)
            return 1
        log = sync_library(lib, REPO)
        detail = f"{len(log)} change(s)\n  - " + "\n  - ".join(log) if log else "nothing to update"
        print("facts sync: " + detail)
        return 0
    if args.action == "check":
        fails = check_library(lib, REPO)
        if fails:
            print("FACTS CHECK FAIL:\n  - " + "\n  - ".join(fails))
            return 1
        print("FACTS CHECK: PASS")
        return 0
    return 2


def _capabilities(args) -> int:
    from .build_anchors import generate, regenerate_matches, verify_manifest
    from .capabilities import (
        ExternalEvidence,
        load_attestation,
        load_library,
        load_onet_registry,
        validate_capabilities,
    )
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
        role_maps = _role_maps()
        if args.role not in role_maps:
            print(f"capabilities validate: role {args.role!r} has no authored maps_to yet "
                  f"(have {sorted(role_maps)}); migrate its spine first (Phase 2, #9)",
                  file=sys.stderr)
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
        mode, label = _capabilities_mode(args.promote, library.status)
        evidence = ExternalEvidence(sources=CompetencySources(REPO), attestation=attestation,
                                    onet=onet, onet_provenance=onet_prov)
        res = validate_capabilities(library, mode=mode, evidence=evidence, role_maps=role_maps)
        return _print_capabilities_result(res, label)
    return 2


def _role_maps_union() -> dict[str, set[str]]:
    """Each migrated role -> the UNION of its competencies' maps_to (the demand domain, F3)."""
    return {role: {t for ts in comp_map.values() for t in ts}
            for role, comp_map in _role_maps().items()}


def _fit(args) -> int:
    import hashlib
    import os

    from .capabilities import load_library
    from .fit import (
        _SLUG,
        assert_writable,
        compute_fit,
        load_demand,
        load_ladder,
        load_profile,
        render_report,
        resolve_profile_dir,
        scaffold_profile,
        validate_profile,
        validate_public,
    )

    ladder_path = CAPS / "capability-ladder.yaml"
    demand_path = CAPS / "role-demand.yaml"
    lib_path = CAPS / "capability-library.yaml"
    for p in (ladder_path, demand_path, lib_path):
        if not p.exists():
            print(f"fit {args.action}: {p} not found — author the Phase-A model first", file=sys.stderr)
            return 2
    active = {c.id for c in load_library(lib_path).active}
    ladder = load_ladder(ladder_path)
    demand = load_demand(demand_path)

    if args.action == "validate":
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT VALIDATE FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        print(f"FIT VALIDATE: PASS ({len(demand.roles)} roles, {len(active)} capabilities)")
        return 0

    profile_dir = resolve_profile_dir(REPO, args.profile, dict(os.environ))

    if args.action == "init":
        # The scaffold's guidance is DERIVED from the public model (active caps + ladder signals), so
        # the model must be clean before we seed a profile from it — else a blank/stale signal or a
        # broken demand seeds bad evidence guidance the user only discovers at `fit run`. Mirror run's
        # D7 gate (same one frozen artifact): fail fast on F1–F4/F6 rather than scaffold a bad target.
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT INIT ABORTED (public model invalid):\n  - " + "\n  - ".join(problems),
                  file=sys.stderr)
            return 1
        pid = args.id or "self"
        if not _SLUG.match(pid):
            print(f"fit init: id {pid!r} must be a slug (lowercase letters/digits/hyphens)", file=sys.stderr)
            return 2
        out = profile_dir / f"{pid}.yaml"
        try:
            assert_writable(out, profile_dir, REPO)
        except ValueError as exc:
            print(f"fit init: {exc}", file=sys.stderr)
            return 2
        if out.exists():
            print(f"fit init: {out} already exists — refusing to overwrite", file=sys.stderr)
            return 2
        profile_dir.mkdir(parents=True, exist_ok=True)
        out.write_text(scaffold_profile(active, ladder, pid, args.name or pid), encoding="utf-8")
        print(f"fit init: scaffolded {out}")
        return 0

    if args.action == "run":
        # Public model must be clean before any private run (D7 — no scoring against a broken target).
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT RUN ABORTED (public model invalid):\n  - " + "\n  - ".join(problems), file=sys.stderr)
            return 1
        if args.id:
            if not _SLUG.match(args.id):
                print(f"fit run: id {args.id!r} must be a slug (lowercase letters/digits/hyphens)",
                      file=sys.stderr)
                return 2
            prof_path = profile_dir / f"{args.id}.yaml"
        else:
            # Auto-discover: the single profile YAML in the dir. The report artifact is `{pid}-fit.md`,
            # so the `*.yaml` glob already excludes it — no stem filter (a real `*-fit.yaml` profile,
            # which `fit init --id team-fit` happily creates, must stay discoverable).
            candidates = list(profile_dir.glob("*.yaml")) if profile_dir.is_dir() else []
            if len(candidates) == 1:
                prof_path = candidates[0]
            elif len(candidates) > 1:
                print(
                    f"fit run: multiple profiles in {profile_dir} — pass --id to select one: "
                    + ", ".join(sorted(p.stem for p in candidates)),
                    file=sys.stderr,
                )
                return 2
            else:
                prof_path = profile_dir / "self.yaml"
        if not prof_path.exists():
            print(f"fit run: no profile at {prof_path} — run `fit init` first", file=sys.stderr)
            return 2
        profile = load_profile(prof_path)
        # A --id selection picks the file by stem; its declared profile.id must match. Otherwise a
        # hand-edited mismatch (alice.yaml declaring `id: bob`) would render bob-fit.md — clobbering
        # another profile's report while the CLI looked like it ran alice. Abort rather than silently
        # redirect the output or mislabel it. (Auto-discover takes no --id and keeps profile.id
        # authoritative over the filename by design — one profile in the dir, so no cross-clobber.)
        if args.id and profile.id and profile.id != args.id:
            print(f"fit run: {prof_path.name} declares profile.id {profile.id!r}, which does not match "
                  f"the selected --id {args.id!r} — fix the profile's id: or select the right file",
                  file=sys.stderr)
            return 2
        # Use the profile's declared id for output naming (authoritative over the filename).
        pid = profile.id or prof_path.stem
        pp = validate_profile(profile, active_caps=active)
        if pp:
            print("FIT RUN ABORTED (invalid profile):\n  - " + "\n  - ".join(pp), file=sys.stderr)
            return 1
        result = compute_fit(demand, profile, include_incomplete=args.include_incomplete)
        for s in result.ranked:
            print(f"{s.role}: fit={s.fit:.2f} raw={s.raw} coverage={s.coverage:.2f}"
                  + (f"  [incomplete {s.assessed}/{s.demanded} assessed]" if not s.rankable else ""))
        for s in result.insufficient:
            print(f"{s.role}: insufficient ({s.demanded - s.assessed}/{s.demanded} unassessed)")
        for s in result.no_data:
            print(f"{s.role}: no data (none of its {s.demanded} demanded capabilities assessed)")
        if args.render:
            def _h(p):
                return hashlib.sha256(p.read_bytes()).hexdigest()[:12]
            prov = {"ladder": _h(ladder_path), "demand": _h(demand_path), "library": _h(lib_path)}
            report = render_report(result, profile, prov)
            report_path = profile_dir / f"{pid}-fit.md"
            try:
                assert_writable(report_path, profile_dir, REPO)
            except ValueError as exc:
                print(f"fit run: {exc}", file=sys.stderr)
                return 2
            report_path.write_text(report, encoding="utf-8")
            print(f"fit run: wrote {report_path}")
        return 0
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="competency")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("render", "audit", "validate", "assemble", "prompt"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
    qp = sub.add_parser("qa-prep")
    qp.add_argument("role")
    qp.add_argument("--scope", default="tiered",
                    choices=["tiered", "all", "volatile", "sources"])
    for name in ("qa-report", "qa-fix"):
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
    fa = sub.add_parser("facts")
    fa.add_argument("action", choices=["sync", "check"])
    ft = sub.add_parser("fit")
    ft.add_argument("action", nargs="?", default="run", choices=["run", "init", "validate"])
    ft.add_argument("--profile", default=None, help="path to the private profile repo/dir")
    ft.add_argument("--name", default=None, help="fit init: display name for the profile")
    ft.add_argument("--id", default=None, help="fit init / fit run: profile id (safe slug)")
    ft.add_argument("--render", action="store_true", help="fit run: also write the report")
    ft.add_argument("--include-incomplete", action="store_true",
                    help="fit run: fold incomplete seats into the ranking as a labelled rough read")
    args = parser.parse_args(argv)

    if args.cmd == "capabilities":
        return _capabilities(args)

    if args.cmd == "facts":
        return _facts(args)

    if args.cmd == "fit":
        return _fit(args)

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
        from .config import load_role
        from .models import load_competencies, load_kpis, load_sources

        rc_dir = role_yaml.parent
        kr = load_kpis(rc_dir / "spine" / "kpi-registry.yaml")
        comp = load_competencies(rc_dir / "spine" / "competencies.yaml")
        sources_path = rc_dir / "spine" / "sources.yaml"
        source_keys = set(load_sources(sources_path).by_key) if sources_path.exists() else set()
        # maps_to targets must resolve to an active capability; refuse "publishable" on a provisional lib
        lib_path = CAPS / "capability-library.yaml"
        rc = load_role(role_yaml)
        problems: list[str] = _validate_crosswalks(
            rc_dir, [c.id for c in comp.competencies], source_keys
        )
        problems += _validate_prose_citations(rc, source_keys)
        problems += kpi_maturity_problems(kr.metrics)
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
        from .qa import claim_anchor_notices

        notices = claim_anchor_notices(rc)
        if notices:
            print(f"validate {args.role}: NOTICE — possible missed external claim(s):\n  - "
                  + "\n  - ".join(notices))
        cw_path = rc_dir / "spine" / "crosswalks.yaml"
        cw_note = ""
        if cw_path.exists():
            from .models import load_crosswalks

            cw_note = f", {len(load_crosswalks(cw_path).tables)} crosswalk tables"
        print(
            f"validate {args.role}: {len(kr.metrics)} metrics, "
            f"{len(comp.competencies)} competencies{cw_note} OK"
        )
        return 0
    if args.cmd == "qa-prep":
        from .qa import WORKLIST_NAME, build_worklist, write_worklist

        wl = build_worklist(role_yaml, scope=args.scope)
        out = role_yaml.parent / "_scratch" / WORKLIST_NAME
        write_worklist(wl, out)
        deep = sum(1 for s in wl.sources if s.tier == "deep")
        print(f"qa-prep {args.role}: {len(wl.sources)} sources ({deep} deep), "
              f"{len(wl.prose_claims)} prose claims -> {out.relative_to(REPO)}")
        return 0
    if args.cmd == "qa-report":
        from .qa import (
            FINDINGS_NAME,
            REPORT_NAME,
            WORKLIST_NAME,
            load_findings,
            load_worklist,
            render_report,
            validate_run,
        )

        problems = validate_run(role_yaml)
        if problems:
            print("QA-REPORT FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        scratch = role_yaml.parent / "_scratch"
        report = render_report(load_worklist(scratch / WORKLIST_NAME),
                               load_findings(scratch / FINDINGS_NAME))
        out = scratch / REPORT_NAME
        out.write_text(report, encoding="utf-8")
        print(f"qa-report {args.role}: PASS -> {out.relative_to(REPO)}")
        return 0
    if args.cmd == "qa-fix":
        from .qa import apply_fix

        ok, result = apply_fix(role_yaml)
        if not ok:
            print("QA-FIX BLOCKED:\n  - " + "\n  - ".join(result))
            return 1
        print(f"qa-fix {args.role}: applied {len(result['applied'])}, "
              f"skipped {len(result['skipped'])}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
