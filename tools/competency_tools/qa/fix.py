# tools/competency_tools/qa/fix.py
"""`qa-fix`: fail-closed, transactional auto-tagging. It re-runs `validate_run` first and
writes nothing on any failure; edits only prose/*.md; then re-renders. Every file it (or the
re-render) could touch is snapshotted by `_atomic_files` and restored byte-for-byte if anything
raises, so a partial write/render never leaves the tree half-edited."""
from __future__ import annotations

from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from ..config import RoleConfig, load_role
from ..render import render_role
from .checks import validate_run
from .models import (
    FINDINGS_NAME,
    WORKLIST_NAME,
    Findings,
    WorkList,
    WorkProseClaim,
    load_findings,
    load_worklist,
)
from .scan import _TAG_RE


def _apply_one(text: str, wp: WorkProseClaim, tag: str) -> tuple[str, bool]:
    """Apply one tag to `text`; return (new_text, did_write). Acts only on an exact,
    unique anchor; non-unique/absent -> no write. Idempotent."""
    if text.count(wp.anchor) != 1:
        return text, False
    if wp.kind in ("stat", "claim"):
        # Splice the tag at the claim's clause end inside the anchor, not at the anchor
        # end — the anchor may have grown rightward past the claim for uniqueness, and
        # appending there would land mid-word in the disambiguation context. A `claim`
        # (dated/numbered assertion) shares this insertion path with `stat`, never the
        # tag-replacement path below. Legacy work-lists (insert_at is None) fall back to
        # appending at the anchor end.
        off = wp.insert_at if wp.insert_at is not None else len(wp.anchor)
        tagged = f"{wp.anchor[:off]} {tag}{wp.anchor[off:]}"
        if tagged in text:  # already tagged
            return text, False
        return text.replace(wp.anchor, tagged, 1), True
    # volatile-tag / unverified-tag: replace the embedded [..] tag inside the anchor
    new_anchor = _TAG_RE.sub(lambda _: tag, wp.anchor, count=1)
    if new_anchor == wp.anchor:  # same tag already present
        return text, False
    return text.replace(wp.anchor, new_anchor, 1), True


def _plan_edits(wl: WorkList, fnd: Findings,
                rc: RoleConfig) -> dict[Path, list[tuple[WorkProseClaim, str]]]:
    """Group the prose-claim findings that carry a proposed_tag into per-file edit lists,
    resolving each finding id back to its work-list claim (which holds the anchor + insert
    offset). A finding with no proposed_tag, or an id absent from the work-list (a fabrication —
    already rejected by validate_run), contributes no edit. Pure: testable without touching disk."""
    wl_by_id = {p.id: p for p in wl.prose_claims}
    edits: dict[Path, list[tuple[WorkProseClaim, str]]] = {}
    for f in fnd.prose_claims:
        wp = wl_by_id.get(f.id)
        if wp is None or not f.proposed_tag:
            continue
        edits.setdefault(rc.role_dir / wp.file, []).append((wp, f.proposed_tag))
    return edits


@contextmanager
def _atomic_files(paths: Iterable[Path]) -> Iterator[None]:
    """Snapshot each path's contents AND existence on enter; on any exception inside the block,
    restore every one byte-for-byte — rewriting a changed file, and unlinking one that did not
    exist when we entered (the existence sentinel, so a file the block newly created is removed
    on rollback, not left behind). On success it is a no-op. Re-raises so the caller can report
    the failure. This is the safety-critical restore made testable in isolation."""
    snapshot: dict[Path, str | None] = {
        p: (p.read_text(encoding="utf-8") if p.exists() else None) for p in paths
    }
    try:
        yield
    except Exception:
        for p, text in snapshot.items():
            if text is None:
                if p.exists():
                    p.unlink()
            else:
                p.write_text(text, encoding="utf-8")
        raise


def apply_fix(role_yaml: Path) -> tuple[bool, Any]:
    """Fail-closed, transactional. Returns (True, {"applied":[...], "skipped":[...]})
    on success, or (False, [problems]) when validate_run rejects the run or a write/
    render fails (in which case prose, output, AND the _shared views are restored
    byte-for-byte)."""
    rc = load_role(role_yaml)
    problems = validate_run(role_yaml)
    if problems:
        return False, problems

    scratch = rc.role_dir / "_scratch"
    wl = load_worklist(scratch / WORKLIST_NAME)
    fnd = load_findings(scratch / FINDINGS_NAME)
    edits_by_file = _plan_edits(wl, fnd, rc)

    # render_role writes the output parts AND re-renders the _shared/*.md contract views (for
    # roles with contract_views), so the transaction must guard both alongside the edited prose
    # — a render failure that already mutated a shared view must restore it too. The _shared glob
    # covers every role with a committed _shared/ (the only roles qa-fix runs against) and is
    # empty for a contract_views-free fixture, so it adds nothing there.
    out_files = [rc.output_path(part.file) for part in rc.parts]
    out_files += sorted((rc.role_dir / "_shared").glob("*.md"))
    guarded = list(edits_by_file) + out_files

    applied: list[str] = []
    skipped: list[str] = []
    try:
        with _atomic_files(guarded):  # restores prose + output + _shared on any failure below
            for path, edits in edits_by_file.items():
                text = path.read_text(encoding="utf-8")
                for wp, tag in edits:
                    text, did = _apply_one(text, wp, tag)
                    (applied if did else skipped).append(wp.id)
                path.write_text(text, encoding="utf-8")
            render_role(role_yaml)
    except Exception as e:  # broad on purpose: any write/render error triggers full rollback
        return False, [f"qa-fix failed, rolled back (no files changed): {e}"]
    return True, {"applied": applied, "skipped": skipped}
