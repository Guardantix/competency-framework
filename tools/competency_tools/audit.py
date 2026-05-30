from __future__ import annotations

import re
from pathlib import Path

from .config import load_role


def audit_role(role_yaml: Path) -> list[str]:
    rc = load_role(role_yaml)
    parts = [(p.file, rc.output_path(p.file).read_text(encoding="utf-8")) for p in rc.parts]
    whole = "\n".join(t for _, t in parts)
    fail: list[str] = []

    # 1. forbidden dashes
    for fn, txt in parts:
        for ch in rc.forbidden_dashes:
            if ch in txt:
                fail.append(f"{fn}: contains forbidden dash {ch!r} ({txt.count(ch)}x)")

    # 2. bare DORA
    if rc.dora_rule:
        for fn, txt in parts:
            for m in re.finditer(r"DORA", txt):
                pre = txt[max(0, m.start() - 3):m.start()]
                post = txt[m.end():m.end() + 8]
                if pre.endswith("EU ") or post.startswith(" (DevOps"):
                    continue
                ctx = txt[m.start() - 15:m.end() + 10].strip()
                fail.append(f"{fn}: bare DORA near '...{ctx}...'")

    # 3. all metrics defined as bold somewhere; 4. refs in range
    last = rc.kpi_last
    defined = {int(x) for x in re.findall(r"\*\*M-0*(\d+)", whole)}
    for i in range(rc.kpi_first, last + 1):
        if i not in defined:
            fail.append(f"M-{i:02d} not defined in bold anywhere")
    refs = {int(x) for x in re.findall(r"M-0*(\d+)", whole)}
    oor = sorted(n for n in refs if n < rc.kpi_first or n > last)
    if oor:
        fail.append(f"KPI refs out of range: {oor}")
    undef = sorted(n for n in refs if rc.kpi_first <= n <= last and n not in defined)
    if undef:
        fail.append(f"KPI referenced but not defined: {undef}")

    # 5. competency headings present
    comps = {int(x) for x in re.findall(r"#{3,4} C-0*(\d+)", whole)}
    miss = [n for n in range(rc.comp_first, rc.comp_last + 1) if n not in comps]
    if miss:
        fail.append(f"missing competency headings: {miss}")

    # 6. citation resolution to Section 14 (last part)
    cites = {int(x) for x in re.findall(r"\[(\d{1,2})\]", whole)}
    cites = {n for n in cites if 1 <= n <= rc.source_count}
    refs14 = {int(x) for x in re.findall(r"(?m)^(\d{1,2})\.\s", parts[-1][1])}
    dangling = sorted(cites - refs14)
    if dangling:
        fail.append(f"citations not in Section 14: {dangling}")
    if len(refs14) != rc.source_count:
        fail.append(f"Section 14 has {len(refs14)} entries, expected {rc.source_count}")

    # 7. CAP-* containment (spec §3.8): capability IDs must not leak into board docs
    for fn, txt in parts:
        if "CAP-" in txt:
            fail.append(f"{fn}: CAP-* token leaked into rendered output")

    return fail
