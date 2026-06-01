# tools/competency_tools/qa.py
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .config import RoleConfig

QA_PREP_VERSION = 1
DEFAULT_RUN_WINDOW_HOURS = 48

WORKLIST_NAME = "_qa-worklist.yaml"
FINDINGS_NAME = "_qa-findings.yaml"
REPORT_NAME = "_qa-research-report.md"

UNVERIFIED_TAG = "[UNVERIFIED - confirm before use]"
# Canonical proposed-tag shapes (style.md). qa-prep/agent must emit exactly these.
# _UNVERIFIED_RE is derived from UNVERIFIED_TAG so the two cannot drift.
_UNVERIFIED_RE = re.compile(r"^" + re.escape(UNVERIFIED_TAG) + r"$")
_VOLATILE_RE = re.compile(r"^\[Volatile - verified ([A-Z][a-z]+) (\d{4}), reverify before use\]$")

_STATUSES = {"ok", "changed", "dead", "redirected", "unverifiable"}


@dataclass
class WorkSource:
    key: str
    citation_label: str
    url: str
    group: str
    claim: str
    volatility_class: str | None
    tier: str  # "deep" | "cheap"


@dataclass
class WorkProseClaim:
    id: str
    kind: str  # "stat" | "volatile-tag" | "unverified-tag"
    file: str  # role-dir-relative, e.g. "prose/sections1-4.md"
    excerpt: str
    anchor: str  # exact, unique substring of `file` — qa-fix's write target
    tier: str  # always "deep"


@dataclass
class WorkList:
    role: str
    access_date: str
    inputs: dict  # {"qa_prep_version": int, "files": {rel_path: "sha256:..."}}
    sources: list[WorkSource]
    prose_claims: list[WorkProseClaim]


@dataclass
class Evidence:
    url: str
    quote: str
    fetched_at: str  # ISO 8601 with timezone


@dataclass
class SourceFinding:
    key: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None


@dataclass
class ProseFinding:
    id: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None
    anchor: str


@dataclass
class Findings:
    role: str
    verified_at: str
    sources: list[SourceFinding] = field(default_factory=list)
    prose_claims: list[ProseFinding] = field(default_factory=list)


def load_worklist(path: str | Path) -> WorkList:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return WorkList(
        role=raw["role"],
        access_date=str(raw["access_date"]),
        inputs=raw["inputs"],
        sources=[WorkSource(**s) for s in raw.get("sources", [])],
        prose_claims=[WorkProseClaim(**p) for p in raw.get("prose_claims", [])],
    )


def _evidence(items: list[dict] | None) -> list[Evidence]:
    # str() on fetched_at parallels access_date/verified_at: PyYAML parses an unquoted
    # ISO timestamp as a datetime, so coerce it back to a string for the str-typed field.
    return [Evidence(url=e.get("url", ""), quote=e.get("quote", ""),
                     fetched_at=str(e.get("fetched_at", ""))) for e in (items or [])]


def load_findings(path: str | Path) -> Findings:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return Findings(
        role=raw["role"],
        verified_at=str(raw["verified_at"]),
        sources=[SourceFinding(key=s["key"], status=s["status"], observed=s.get("observed", ""),
                               evidence=_evidence(s.get("evidence")),
                               proposed_tag=s.get("proposed_tag")) for s in raw.get("sources", [])],
        prose_claims=[ProseFinding(id=p["id"], status=p["status"], observed=p.get("observed", ""),
                                   evidence=_evidence(p.get("evidence")),
                                   proposed_tag=p.get("proposed_tag"), anchor=p["anchor"])
                      for p in raw.get("prose_claims", [])],
    )


def _sha256(path: Path) -> str:
    return "sha256:" + hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_files(rc: RoleConfig) -> dict[str, str]:
    """sha256 of every file qa-prep consumes, by role-dir-relative path. The prose
    dir is globbed in sorted order so an ADDED prose file shows up as a new key
    (detected by validate_run's input-freshness check)."""
    out = {
        "role.yaml": _sha256(rc.role_dir / "role.yaml"),
        "spine/sources.yaml": _sha256(rc.spine_path("sources.yaml")),
    }
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        out[f"prose/{md.name}"] = _sha256(md)
    return out


def build_manifest(rc: RoleConfig) -> dict:
    return {"qa_prep_version": QA_PREP_VERSION, "files": manifest_files(rc)}


# Universal volatile categories from prompts/caio-framework.md:59 (spec §4). A role
# extends this via role.yaml `qa.volatility_patterns`; role patterns are tried first.
DEFAULT_VOLATILITY_PATTERNS = [
    {"class": "eu-ai-act", "match": r"EU AI Act|Digital Omnibus|Regulation \(EU\) 2024/1689|AI Office"},
    {"class": "us-federal-ai", "match": r"\bOMB\b|Executive Order|\bEO \d|federal CAIO|White House"},
    {"class": "us-state-ai", "match": r"Colorado AI Act|state AI law|\bSB ?\d|California.*\bAI\b"},
    {"class": "atlas-owasp", "match": r"MITRE ATLAS|OWASP"},
    {"class": "credential-bok", "match": r"body of knowledge|\bCBK\b|prerequisite|credential"},
    {"class": "adoption-stat", "match": r"\d{1,3}\s?%|adoption|prevalence|surveyed"},
]


def classify_volatility(text: str, extra: list[dict] | None = None) -> str | None:
    for rule in (extra or []) + DEFAULT_VOLATILITY_PATTERNS:
        if re.search(rule["match"], text, re.I):
            return rule["class"]
    return None


def load_qa_config(role_yaml: Path) -> dict:
    raw = yaml.safe_load(Path(role_yaml).read_text(encoding="utf-8")) or {}
    qa_block = raw.get("qa") or {}
    return {
        "volatility_patterns": qa_block.get("volatility_patterns") or [],
        "run_window_hours": qa_block.get("run_window_hours", DEFAULT_RUN_WINDOW_HOURS),
    }
