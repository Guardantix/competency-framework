#!/usr/bin/env python3
# Tight KPI-binding verifier. Checks only DIRECT bindings, two forms:
#   "M-NN <canonical phrase>"   and   "<canonical phrase> (M-NN)"
# Uses a NAMED group for the id and non-capturing groups in phrases.
import re, pathlib
ROOT = pathlib.Path("/home/guardantix/workspace/vaults/competency-framework/cio-framework")
OUT = ROOT / "output"
WHOLE = "\n".join((OUT/f).read_text(encoding="utf-8") for f in [
 "cio-framework-part1-framework-and-crosswalks.md",
 "cio-framework-part2-assessment-and-metrics.md",
 "cio-framework-part3-plans-toolkits-references.md"])

# canonical id -> regex of its distinctive phrase (all groups non-capturing)
REG = {
 1:r'IT spend as (?:a )?(?:%|percent)', 2:r'run.?grow.?transform',
 3:r'benefits realization', 5:r'unit cost|cost.per.transaction', 6:r'cloud (?:cost efficiency|waste)',
 7:r'digital revenue', 8:r'digital (?:and|&) AI initiative success', 9:r'innovation (?:pipeline )?conversion',
 10:r'application rationali', 11:r'technical.debt remediation', 12:r'target.platform migration|migration progress',
 13:r'data quality', 14:r'AI governance coverage', 15:r'deployment frequency', 16:r'lead time for change',
 17:r'change failure rate', 18:r'failed.deployment recovery', 19:r'flow efficiency', 20:r'service availability',
 21:r'SLA ?/? ?(?:and )?XLA', 22:r'major incident rate|incident rate (?:and|&) MTTR',
 23:r'ITSM change success|change success rate', 24:r'vendor performance attainment', 25:r'sourcing mix',
 26:r'audit (?:and|&) regulatory findings', 27:r'operational resilience|RTO ?(?:and|/)? ?RPO',
 28:r'security posture', 29:r'engagement (?:and|&) regretted attrition|regretted attrition',
 30:r'critical.skills (?:and|&) succession|succession coverage', 31:r'business.partner satisfaction|IT NPS',
}
problems = 0; checked = 0
for cid, ph in REG.items():
    # form 1: M-NN [optional short connector word] <phrase>
    for m in re.finditer(rf'M-0*(?P<id>\d+)\s+(?:[a-zA-Z][\w/&%.\- ]{{0,4}} )?(?:{ph})', WHOLE, flags=re.I):
        got = int(m.group('id')); checked += 1
        if got != cid:
            problems += 1; print(f"  MISLABEL f1: phrase#{cid:02d} '{ph[:24]}' bound to M-{got:02d}: ...{WHOLE[m.start():m.start()+50]}...")
    # form 2: <phrase> (M-NN)
    for m in re.finditer(rf'(?:{ph})[\w/&%.\- ]{{0,3}}\(M-0*(?P<id>\d+)\)', WHOLE, flags=re.I):
        got = int(m.group('id')); checked += 1
        if got != cid:
            problems += 1; print(f"  MISLABEL f2: phrase#{cid:02d} '{ph[:24]}' bound to (M-{got:02d}): ...{WHOLE[max(0,m.start()):m.start()+50]}...")
print(f"Tight KPI-binding check: {checked} direct bindings tested, {problems} mislabels.")
print("RESULT:", "PASS - every distinctive phrase binds to its correct M-id" if problems==0 else f"FAIL - {problems} real mislabels")
