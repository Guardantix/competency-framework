from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

from .audit import audit_role
from .models import ROLES  # shared six-seat tuple (single source of truth; issue #68)
from .render import _CITE_KEY, _CITE_PLACEHOLDERS, _POSITIONAL_CITE, render_role

if TYPE_CHECKING:
    from .fit import DemandMatrix, Ladder
    from .models import Metric

REPO = Path(__file__).resolve().parents[2]
CAPS = REPO / "capabilities"


def _role_yaml(role: str) -> Path:
    return REPO / f"{role}-framework" / "role.yaml"


def _bullets(header: str, items: list[str]) -> str:
    """`header`, then each item as an indented ``- `` bullet — the single home of the bulleted
    failure/notice idiom that was hand-rolled at ~17 sites before (issue #74)."""
    return f"{header}\n  - " + "\n  - ".join(items)


def _fail(header: str, items: list[str], *, code: int = 1, stream=None) -> int:
    """Emit a failure block (`header` + bulleted `items`) to `stream` and return `code`. The one
    chokepoint where the CLI's failure idiom — and its stdout-vs-stderr target — is decided once
    per call site instead of re-hand-rolled (issue #74). Default stderr/1; validation failures
    that historically wrote to stdout pass ``stream=sys.stdout`` explicitly. `stream` defaults via
    a None sentinel (not ``sys.stderr`` in the signature) so it resolves at call time — a def-time
    default would capture the original stderr and bypass pytest's capsys stream swap."""
    print(_bullets(header, items), file=stream if stream is not None else sys.stderr)
    return code


def _err(msg: str, *, code: int = 2) -> int:
    """Emit a single-line error to stderr and return `code` — the single-line sibling of `_fail`,
    so the stderr target and the rc-2 usage/setup-refusal convention (distinct from `_fail`'s rc-1
    validation failures) live in one place (issue #74)."""
    print(msg, file=sys.stderr)
    return code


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
        extra_lines.append(_bullets("UNVERIFIED anchors (surfaced; block promotion):", res.unverified))
    if res.exclusions:
        extra_lines.append(_bullets("COVERAGE EXCLUSIONS (surfaced):", res.exclusions))
    if res.tier_a_failures:
        print(_bullets("TIER-A FAIL:", res.tier_a_failures))
    if res.tier_b_failures:
        print(_bullets("TIER-B FAIL:", res.tier_b_failures))
    if res.deferred_tier_b:
        print(_bullets("Tier B DEFERRED (not enforced in provisional mode):", res.deferred_tier_b))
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
        return _err(f"facts {args.action}: {lib_path} not found")
    lib = load_facts_library(lib_path)
    if args.action == "sync":
        # Fail closed: never stamp role files from a structurally-invalid master.
        problems = validate_library(lib)
        if problems:
            return _fail("FACTS SYNC ABORTED (invalid library):", problems)
        log = sync_library(lib, REPO)
        detail = _bullets(f"{len(log)} change(s)", log) if log else "nothing to update"
        print("facts sync: " + detail)
        return 0
    # args.action == "check" — argparse choices=["sync", "check"] leaves no other value here.
    fails = check_library(lib, REPO)
    if fails:
        return _fail("FACTS CHECK FAIL:", fails, stream=sys.stdout)
    print("FACTS CHECK: PASS")
    return 0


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
    # args.action == "validate" — argparse choices leave no other value here.
    role_maps = _role_maps()
    if args.role not in role_maps:
        return _err(f"capabilities validate: role {args.role!r} has no authored maps_to yet "
                    f"(have {sorted(role_maps)}); migrate its spine first (Phase 2, #9)")
    lib_path = CAPS / "capability-library.yaml"
    if not lib_path.exists():
        return _err(f"capabilities validate: {lib_path} not found — build the library first (Task 11)")
    library = load_library(lib_path)
    attestation = load_attestation(CAPS / "anchors-attestation.yaml")
    onet = load_onet_registry(CAPS / "anchors-onet.yaml")
    onet_prov = verify_manifest(CAPS) + regenerate_matches(CAPS)
    mode, label = _capabilities_mode(args.promote, library.status)
    evidence = ExternalEvidence(sources=CompetencySources(REPO), attestation=attestation,
                                onet=onet, onet_provenance=onet_prov)
    res = validate_capabilities(library, mode=mode, evidence=evidence, role_maps=role_maps)
    return _print_capabilities_result(res, label)


def _role_maps_union() -> dict[str, set[str]]:
    """Each migrated role -> the UNION of its competencies' maps_to (the demand domain, F3)."""
    return {role: {t for ts in comp_map.values() for t in ts}
            for role, comp_map in _role_maps().items()}


class _FitModel(NamedTuple):
    """The Phase-A public scoring model + the paths it hashes, loaded once and shared by all three
    fit actions (the per-action handlers no longer each re-load it)."""
    ladder: Ladder
    demand: DemandMatrix
    active: set[str]
    ladder_path: Path
    demand_path: Path
    lib_path: Path


def _require_clean_public_model(model: _FitModel, *, header: str, stream=None) -> int | None:
    """The D7 public-model gate (validate_public, F1–F4/F6) shared verbatim by fit
    validate/init/run — all three score against the same frozen artifacts, so none may proceed on
    a broken target. Return the failure rc (header + bullets via `_fail`) if invalid, else None.
    `stream` is forwarded to `_fail` (None -> stderr at call time; fit validate passes stdout)."""
    from .fit import validate_public

    problems = validate_public(model.ladder, model.demand,
                               active_caps=model.active, role_maps=_role_maps_union())
    if problems:
        return _fail(header, problems, stream=stream)
    return None


def _check_slug(action: str, pid: str) -> int | None:
    """Refuse a non-slug profile id (rc 2, stderr) before it becomes a filename. Shared by fit
    init and fit run, where it was hand-rolled twice. None when the id is a valid slug."""
    from .fit import _SLUG

    if not _SLUG.match(pid):
        return _err(f"{action}: id {pid!r} must be a slug (lowercase letters/digits/hyphens)")
    return None


def _guard_writable(path: Path, profile_dir: Path, action: str) -> int | None:
    """The D6 sandbox guard shared by fit init (scaffold) and fit run (report): refuse (rc 2,
    stderr) if `path` escapes the profile dir or lands in the repo tree, else None."""
    from .fit import assert_writable

    try:
        assert_writable(path, profile_dir, REPO)
    except ValueError as exc:
        return _err(f"{action}: {exc}")
    return None


def _fit_validate(args, model: _FitModel) -> int:
    rc = _require_clean_public_model(model, header="FIT VALIDATE FAIL:", stream=sys.stdout)
    if rc is not None:
        return rc
    print(f"FIT VALIDATE: PASS ({len(model.demand.roles)} roles, {len(model.active)} capabilities)")
    return 0


def _fit_init(args, model: _FitModel) -> int:
    import os

    from .fit import resolve_profile_dir, scaffold_profile

    # The scaffold's guidance is DERIVED from the public model (active caps + ladder signals), so
    # the model must be clean before we seed a profile from it — else a blank/stale signal or a
    # broken demand seeds bad evidence guidance the user only discovers at `fit run`. Mirror run's
    # D7 gate (same one frozen artifact): fail fast on F1–F4/F6 rather than scaffold a bad target.
    rc = _require_clean_public_model(model, header="FIT INIT ABORTED (public model invalid):")
    if rc is not None:
        return rc
    profile_dir = resolve_profile_dir(REPO, args.profile, dict(os.environ))
    pid = args.id or "self"
    rc = _check_slug("fit init", pid)
    if rc is not None:
        return rc
    out = profile_dir / f"{pid}.yaml"
    rc = _guard_writable(out, profile_dir, "fit init")
    if rc is not None:
        return rc
    if out.exists():
        return _err(f"fit init: {out} already exists — refusing to overwrite")
    profile_dir.mkdir(parents=True, exist_ok=True)
    out.write_text(scaffold_profile(model.active, model.ladder, pid, args.name or pid), encoding="utf-8")
    print(f"fit init: scaffolded {out}")
    return 0


def _fit_run(args, model: _FitModel) -> int:
    import os

    from .fit import compute_fit, load_profile, render_report, resolve_profile_dir, validate_profile
    from .publish import sha256_12

    # Public model must be clean before any private run (D7 — no scoring against a broken target).
    rc = _require_clean_public_model(model, header="FIT RUN ABORTED (public model invalid):")
    if rc is not None:
        return rc
    profile_dir = resolve_profile_dir(REPO, args.profile, dict(os.environ))
    if args.id:
        rc = _check_slug("fit run", args.id)
        if rc is not None:
            return rc
        prof_path = profile_dir / f"{args.id}.yaml"
    else:
        # Auto-discover: the single profile YAML in the dir. The report artifact is `{pid}-fit.md`,
        # so the `*.yaml` glob already excludes it — no stem filter (a real `*-fit.yaml` profile,
        # which `fit init --id team-fit` happily creates, must stay discoverable). No is_dir() guard:
        # Path.glob yields an empty iterator on a missing/non-directory path (so a --profile pointing
        # at a file falls through to the clean "no profile" exit, covered by a test).
        candidates = list(profile_dir.glob("*.yaml"))
        if len(candidates) == 1:
            prof_path = candidates[0]
        elif len(candidates) > 1:
            return _err(f"fit run: multiple profiles in {profile_dir} — pass --id to select one: "
                        + ", ".join(sorted(p.stem for p in candidates)))
        else:
            prof_path = profile_dir / "self.yaml"
    if not prof_path.exists():
        return _err(f"fit run: no profile at {prof_path} — run `fit init` first")
    profile = load_profile(prof_path)
    # A --id selection picks the file by stem; its declared profile.id must match. Otherwise a
    # hand-edited mismatch (alice.yaml declaring `id: bob`) would render bob-fit.md — clobbering
    # another profile's report while the CLI looked like it ran alice. Abort rather than silently
    # redirect the output or mislabel it. (Auto-discover takes no --id and keeps profile.id
    # authoritative over the filename by design — one profile in the dir, so no cross-clobber.)
    if args.id and profile.id and profile.id != args.id:
        return _err(f"fit run: {prof_path.name} declares profile.id {profile.id!r}, which does not match "
                    f"the selected --id {args.id!r} — fix the profile's id: or select the right file")
    # Use the profile's declared id for output naming (authoritative over the filename).
    pid = profile.id or prof_path.stem
    pp = validate_profile(profile, active_caps=model.active)
    if pp:
        return _fail("FIT RUN ABORTED (invalid profile):", pp)
    result = compute_fit(model.demand, profile, include_incomplete=args.include_incomplete)
    for s in result.ranked:
        print(f"{s.role}: fit={s.fit:.2f} raw={s.raw} coverage={s.coverage:.2f}"
              + (f"  [incomplete {s.assessed}/{s.demanded} assessed]" if not s.rankable else ""))
    for s in result.insufficient:
        print(f"{s.role}: insufficient ({s.demanded - s.assessed}/{s.demanded} unassessed)")
    for s in result.no_data:
        print(f"{s.role}: no data (none of its {s.demanded} demanded capabilities assessed)")
    if args.render:
        def _h(p):
            return sha256_12(p.read_bytes())
        prov = {"ladder": _h(model.ladder_path), "demand": _h(model.demand_path),
                "library": _h(model.lib_path)}
        report = render_report(result, profile, prov)
        report_path = profile_dir / f"{pid}-fit.md"
        rc = _guard_writable(report_path, profile_dir, "fit run")
        if rc is not None:
            return rc
        report_path.write_text(report, encoding="utf-8")
        print(f"fit run: wrote {report_path}")
    return 0


def _fit(args) -> int:
    from .capabilities import load_library
    from .fit import load_demand, load_ladder

    ladder_path = CAPS / "capability-ladder.yaml"
    demand_path = CAPS / "role-demand.yaml"
    lib_path = CAPS / "capability-library.yaml"
    for p in (ladder_path, demand_path, lib_path):
        if not p.exists():
            return _err(f"fit {args.action}: {p} not found — author the Phase-A model first")
    model = _FitModel(
        ladder=load_ladder(ladder_path),
        demand=load_demand(demand_path),
        active={c.id for c in load_library(lib_path).active},
        ladder_path=ladder_path, demand_path=demand_path, lib_path=lib_path,
    )
    # argparse choices=["run", "init", "validate"] guarantees the lookup hits.
    return {"validate": _fit_validate, "init": _fit_init, "run": _fit_run}[args.action](args, model)


def _render(args) -> int:
    # Serves both `render` and `assemble` (the same render_role pipeline).
    written = render_role(_role_yaml(args.role))
    print(f"rendered {len(written)} parts for {args.role} (+ _shared contract views)")
    return 0


def _publish(args) -> int:
    from .publish import build_published, write_published
    from .publish_md import build_published_md

    roles = ROLES if args.role == "all" else (args.role,)
    # Build BOTH artifacts for every role first, so any failure (malformed output, dangling anchor,
    # unhomed cross-reference) aborts before a single write — `publish all` stays all-or-nothing
    # across roles, and within a role it is both files or neither.
    built: list[tuple[Path, str]] = []
    for role in roles:
        ry = _role_yaml(role)
        built.append(build_published(ry))
        built.append(build_published_md(ry))
    for out, content in built:
        write_published(out, content)
        print(f"published {out.relative_to(REPO)}")
    return 0


def _prompt(args) -> int:
    from .prompt_engine import assemble_prompt

    out = assemble_prompt(_role_yaml(args.role))
    print(f"assembled prompt: {out.relative_to(REPO)}")
    return 0


def _audit(args) -> int:
    failures = audit_role(_role_yaml(args.role))
    if failures:
        return _fail("AUDIT FAIL:", failures, stream=sys.stdout)
    print("AUDIT RESULT: PASS")
    return 0


class _ValidateReport(NamedTuple):
    """The result of collecting `validate`'s checks, so the handler prints at the edge (mirrors
    facts/fit). `lib_note` (the non-stable-library line) surfaces on PASS *and* FAIL; `claim_notices`
    print only on PASS."""
    problems: list[str]
    lib_note: str
    claim_notices: list[str]
    summary: str


def _collect_validate(role_yaml: Path, role: str) -> _ValidateReport:
    """Gather validate's problems + notices + summary WITHOUT printing — the canonical-input gate
    (crosswalks + prose citations + KPI maturity + maps_to resolution) reduced to data."""
    from .capabilities import load_library
    from .config import load_role
    from .models import load_competencies, load_crosswalks, load_kpis, load_sources
    from .qa import claim_anchor_notices

    rc_dir = role_yaml.parent
    kr = load_kpis(rc_dir / "spine" / "kpi-registry.yaml")
    comp = load_competencies(rc_dir / "spine" / "competencies.yaml")
    sources_path = rc_dir / "spine" / "sources.yaml"
    source_keys = set(load_sources(sources_path).by_key) if sources_path.exists() else set()
    rc = load_role(role_yaml)

    problems: list[str] = _validate_crosswalks(rc_dir, [c.id for c in comp.competencies], source_keys)
    problems += _validate_prose_citations(rc, source_keys)
    problems += kpi_maturity_problems(kr.metrics)

    # maps_to targets must resolve to an active capability; refuse "publishable" on a provisional lib.
    lib_note = ""
    lib_path = CAPS / "capability-library.yaml"
    if lib_path.exists():
        lib = load_library(lib_path)
        active = {c.id for c in lib.active}
        for c in comp.competencies:
            for t in c.maps_to:
                if t not in active:
                    problems.append(f"{c.id}: maps_to {t} not an active capability")
        if lib.status != "stable":
            lib_note = (f"validate {role}: capability library is '{lib.status}' "
                        "-> role is NOT certified publishable/stable")

    # Pure diagnostic, printed only when problems is empty — and computed only then, because
    # claim_anchor_notices loads sources.yaml UNGUARDED; a failing role may lack it (validate
    # tolerates a missing sources.yaml above), so computing it on the failure path could crash.
    claim_notices = claim_anchor_notices(rc) if not problems else []

    cw_path = rc_dir / "spine" / "crosswalks.yaml"
    cw_note = f", {len(load_crosswalks(cw_path).tables)} crosswalk tables" if cw_path.exists() else ""
    summary = (f"validate {role}: {len(kr.metrics)} metrics, "
               f"{len(comp.competencies)} competencies{cw_note} OK")
    return _ValidateReport(problems, lib_note, claim_notices, summary)


def _validate(args) -> int:
    report = _collect_validate(_role_yaml(args.role), args.role)
    if report.lib_note:  # surfaces whether the run passes or fails
        print(report.lib_note)
    if report.problems:
        return _fail("VALIDATE FAIL:", report.problems, stream=sys.stdout)
    if report.claim_notices:
        print(_bullets(f"validate {args.role}: NOTICE — possible missed external claim(s):",
                       report.claim_notices))
    print(report.summary)
    return 0


def _qa_prep(args) -> int:
    from .qa import WORKLIST_NAME, build_worklist, write_worklist

    role_yaml = _role_yaml(args.role)
    wl = build_worklist(role_yaml, scope=args.scope)
    out = role_yaml.parent / "_scratch" / WORKLIST_NAME
    write_worklist(wl, out)
    deep = sum(1 for s in wl.sources if s.tier == "deep")
    print(f"qa-prep {args.role}: {len(wl.sources)} sources ({deep} deep), "
          f"{len(wl.prose_claims)} prose claims -> {out.relative_to(REPO)}")
    return 0


def _qa_report(args) -> int:
    from .qa import (
        FINDINGS_NAME,
        REPORT_NAME,
        WORKLIST_NAME,
        load_findings,
        load_worklist,
        render_report,
        validate_run,
    )

    role_yaml = _role_yaml(args.role)
    problems = validate_run(role_yaml)
    if problems:
        return _fail("QA-REPORT FAIL:", problems, stream=sys.stdout)
    scratch = role_yaml.parent / "_scratch"
    report = render_report(load_worklist(scratch / WORKLIST_NAME),
                           load_findings(scratch / FINDINGS_NAME))
    out = scratch / REPORT_NAME
    out.write_text(report, encoding="utf-8")
    print(f"qa-report {args.role}: PASS -> {out.relative_to(REPO)}")
    return 0


def _qa_fix(args) -> int:
    from .qa import apply_fix

    ok, result = apply_fix(_role_yaml(args.role))
    if not ok:
        return _fail("QA-FIX BLOCKED:", result, stream=sys.stdout)
    print(f"qa-fix {args.role}: applied {len(result['applied'])}, "
          f"skipped {len(result['skipped'])}")
    return 0


# cmd -> handler. Every subparser name below is a key, so main()'s dispatch can't miss (the
# subparsers are `required=True`). Both `render` and `assemble` share the one render handler.
_DISPATCH = {
    "render": _render,
    "assemble": _render,
    "publish": _publish,
    "prompt": _prompt,
    "audit": _audit,
    "validate": _validate,
    "qa-prep": _qa_prep,
    "qa-report": _qa_report,
    "qa-fix": _qa_fix,
    "capabilities": _capabilities,
    "facts": _facts,
    "fit": _fit,
}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="competency")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("render", "audit", "validate", "assemble", "prompt", "publish"):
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
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    return _DISPATCH[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
