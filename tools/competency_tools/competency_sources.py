from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from .models import ROLES  # shared six-seat tuple (single source of truth; issue #68)

# Every role carries exactly C-01..C-14 — the locked competency-ID invariant. Named so the parse
# guard reads one constant instead of a bare literal (issue #68).
EXPECTED_COMPETENCIES = 14

_CID = re.compile(r"\bC-(\d{2})\b")
# ciso bullet: "- **C-01 Name Of Competency** — definition starts..."  (em dash or hyphen)
_CISO = re.compile(r"^-\s+\*\*\s*C-(\d{2})\s+(.+?)\s*\*\*\s*[—\-]\s*(.*)$")


@dataclass(frozen=True)
class SourceCompetency:
    role: str
    id: str
    name: str
    definition: str


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _parse_table(md: str) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for line in md.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) < 3:
            continue
        m = _CID.search(cells[0])
        if not m:
            continue  # header, separator, or non-competency row
        cid = f"C-{int(m.group(1)):02d}"
        name = cells[1].strip().strip("*").strip()
        rows.append((cid, name, cells[2].strip()))
    return rows


def _parse_ciso_bullets(md: str) -> list[tuple[str, str, str]]:
    rows: list[list[str]] = []
    cur: list[str] | None = None
    for line in md.splitlines():
        m = _CISO.match(line)
        if m:
            if cur:
                rows.append(cur)
            cur = [f"C-{int(m.group(1)):02d}", m.group(2).strip(), m.group(3).strip()]
        elif cur is not None and line.startswith("  ") and line.strip():
            cur[2] = (cur[2] + " " + line.strip()).strip()
        elif cur is not None and not line.strip():
            rows.append(cur)
            cur = None
    if cur:
        rows.append(cur)
    return [(r[0], r[1], r[2]) for r in rows]


class CompetencySources:
    def __init__(self, repo_root: Path):
        self.root = Path(repo_root)
        self._cache: dict[str, list[SourceCompetency]] = {}

    def _path(self, role: str) -> Path:
        # A migrated role's canonical competency source is its spine YAML (cio, and now
        # cto): its _shared/competencies.md is a RENDERED view of that spine, so re-reading
        # the view would re-parse rendered chrome rather than the source of truth. Legacy
        # roles still author the _shared/competencies.md table directly.
        spine = self.root / f"{role}-framework" / "spine" / "competencies.yaml"
        if spine.exists():
            return spine
        return self.root / f"{role}-framework" / "_shared" / "competencies.md"

    def iter_competencies(self, role: str) -> list[SourceCompetency]:
        if role not in ROLES:
            raise ValueError(f"unknown role {role!r}")
        if role in self._cache:
            return self._cache[role]
        path = self._path(role)
        if not path.exists():
            raise FileNotFoundError(path)
        text = path.read_text(encoding="utf-8")
        if path.suffix in (".yaml", ".yml"):
            raw = yaml.safe_load(text)
            # `or ""` not `.get(..., "")`: an explicit `definition: null` in YAML makes
            # the key present with value None, which would violate SourceCompetency's str
            # field; map that (and a missing key) to "".
            rows = [(c["id"], c["name"], c.get("definition") or "") for c in raw["competencies"]]
        elif role == "ciso":
            rows = _parse_ciso_bullets(text)
        else:
            rows = _parse_table(text)
        comps = [SourceCompetency(role, cid, name, dfn) for cid, name, dfn in rows]
        if len(comps) != EXPECTED_COMPETENCIES:
            raise ValueError(
                f"{role}: expected {EXPECTED_COMPETENCIES} competencies, parsed {len(comps)}"
            )
        self._cache[role] = comps
        return comps

    def competency(self, role: str, c_id: str) -> SourceCompetency | None:
        return next((c for c in self.iter_competencies(role) if c.id == c_id), None)

    def all_competencies(self) -> list[SourceCompetency]:
        out: list[SourceCompetency] = []
        for role in ROLES:
            out.extend(self.iter_competencies(role))
        return out
