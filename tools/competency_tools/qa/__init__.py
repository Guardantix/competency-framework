# tools/competency_tools/qa/__init__.py
"""Follow-up-research QA, split by concern (issue #71):

- `models`  — the work-list / findings dataclasses + their YAML (de)serialization.
- `scan`    — the deterministic input side: prose-claim scanner, input manifest, work-list.
- `checks`  — the verification gate: the registered check suite, `validate_run`, the report.
- `fix`     — `qa-fix`: the fail-closed, transactional auto-tagger.

This package is a thin re-export façade so `competency_tools.qa.<name>` keeps resolving for the
CLI and tests — import paths did not churn when the 933-line module became a package. Two notes
for test authors: freeze the clock by patching `qa.checks._now` (validate_run resolves it there;
patching this façade would not take effect — see the `frozen_now` fixture), and stub the
re-render by patching `qa.fix.render_role` (apply_fix calls it from the `fix` submodule).
"""
from __future__ import annotations

# Re-exported for back-compat with the pre-split surface (e.g. the clock-freeze lambdas that
# build a frozen datetime as `qa.datetime(...)` / `qa.timezone.utc`).
from datetime import datetime, timedelta, timezone

from .checks import render_report, validate_run
from .fix import apply_fix
from .models import (
    FINDINGS_NAME,
    REPORT_NAME,
    UNVERIFIED_TAG,
    WORKLIST_NAME,
    Evidence,
    Findings,
    ProseFinding,
    SourceFinding,
    WorkList,
    WorkProseClaim,
    WorkSource,
    load_findings,
    load_worklist,
    write_worklist,
)
from .scan import (
    DEFAULT_RUN_WINDOW_HOURS,
    DEFAULT_VOLATILITY_PATTERNS,
    QA_PREP_VERSION,
    build_manifest,
    build_worklist,
    claim_anchor_notices,
    classify_volatility,
    load_qa_config,
    manifest_files,
    scan_prose_claims,
    unique_anchor,
)

__all__ = [
    # data model
    "WorkSource", "WorkProseClaim", "WorkList", "Evidence", "SourceFinding", "ProseFinding",
    "Findings", "load_worklist", "load_findings", "write_worklist",
    "WORKLIST_NAME", "FINDINGS_NAME", "REPORT_NAME", "UNVERIFIED_TAG",
    # scan / work-list
    "build_worklist", "scan_prose_claims", "claim_anchor_notices", "classify_volatility",
    "load_qa_config", "build_manifest", "manifest_files", "unique_anchor",
    "QA_PREP_VERSION", "DEFAULT_RUN_WINDOW_HOURS", "DEFAULT_VOLATILITY_PATTERNS",
    # checks / report
    "validate_run", "render_report",
    # fix
    "apply_fix",
    # datetime re-exports
    "datetime", "timedelta", "timezone",
]
