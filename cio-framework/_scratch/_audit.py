#!/usr/bin/env python3
import re, pathlib

ROOT = pathlib.Path("/home/guardantix/workspace/vaults/competency-framework/cio-framework")
OUT = ROOT / "output"
P1 = (OUT / "cio-framework-part1-framework-and-crosswalks.md").read_text(encoding="utf-8")
P2 = (OUT / "cio-framework-part2-assessment-and-metrics.md").read_text(encoding="utf-8")
P3 = (OUT / "cio-framework-part3-plans-toolkits-references.md").read_text(encoding="utf-8")
ALL = {"Part1": P1, "Part2": P2, "Part3": P3}
WHOLE = P1 + "\n" + P2 + "\n" + P3
fail = []

# ---- CHECK 1: forbidden dashes ----
bad = {"em U+2014": "—", "en U+2013": "–", "horiz-bar U+2015": "―",
       "figure U+2012": "‒", "minus U+2212": "−"}
print("== CHECK 1: forbidden dashes ==")
for part, txt in ALL.items():
    for nm, ch in bad.items():
        c = txt.count(ch)
        if c:
            fail.append(f"{part}: {c}x {nm}")
            print(f"  FAIL {part}: {c}x {nm}")
print("  (silence above = none)")

# ---- CHECK 2: bare DORA ----
print("== CHECK 2: bare DORA ==")
# allowed: 'DORA (DevOps' and 'EU DORA'
for part, txt in ALL.items():
    for m in re.finditer(r'DORA', txt):
        s = max(0, m.start()-4); e = m.end()+9
        ctx = txt[s:e]
        if "EU DORA" in txt[max(0,m.start()-3):m.end()] or txt[m.start():m.start()+12].startswith("DORA (DevOps"):
            continue
        # re-test cleanly
        pre = txt[max(0,m.start()-3):m.start()]
        post = txt[m.end():m.end()+8]
        if pre.endswith("EU ") or post.startswith(" (DevOps"):
            continue
        fail.append(f"{part}: bare DORA near '...{ctx}...'")
        print(f"  FAIL {part}: bare DORA near '...{ctx.strip()}...'")
print("  (silence above = all disambiguated)")

# ---- registry canonical names ----
REG = {
 1:"IT spend as % of revenue",2:"Run/Grow/Transform spend mix",3:"Benefits realization rate",
 4:"Portfolio ROI / NPV",5:"Unit cost / cost-per-transaction",6:"Cloud cost efficiency (waste %)",
 7:"Digital revenue contribution",8:"Digital & AI initiative success rate",9:"Innovation pipeline conversion",
 10:"Application rationalization rate",11:"Technical debt remediation",12:"Target-platform migration progress",
 13:"Data quality & governance maturity",14:"AI governance coverage",15:"Deployment frequency",
 16:"Lead time for changes",17:"Change failure rate",18:"Failed-deployment recovery time",
 19:"Flow efficiency / throughput",20:"Service availability",21:"SLA / XLA attainment",
 22:"Major incident rate & MTTR",23:"ITSM change success rate",24:"Vendor performance attainment",
 25:"Sourcing mix ratio",26:"Audit & regulatory findings",27:"Operational resilience (RTO/RPO)",
 28:"Security posture",29:"Engagement & regretted attrition",30:"Critical-skills & succession coverage",
 31:"Business-partner satisfaction (IT NPS)"}

# ---- CHECK 3: all 31 metrics defined as bold headers in Part 2 ----
print("== CHECK 3: Section 7 defines all 31 metrics (bold header) ==")
defined = set(int(x) for x in re.findall(r'\*\*M-0*(\d+)', P2))
for n in range(1,32):
    if n not in defined:
        fail.append(f"Section 7 missing bold definition for M-{n:02d}")
        print(f"  FAIL: M-{n:02d} not defined as **M-..** in Part 2")
print(f"  defined as bold headers: {sorted(defined)}")

# ---- CHECK 4: every M-id referenced anywhere is in range and defined in Part2 ----
print("== CHECK 4: referenced KPI IDs in range and defined ==")
refs = set(int(x) for x in re.findall(r'M-0*(\d+)', WHOLE))
oor = [n for n in refs if n<1 or n>31]
undef = [n for n in refs if 1<=n<=31 and n not in defined]
if oor: fail.append(f"KPI out of range: {oor}"); print(f"  FAIL out-of-range: {oor}")
if undef: fail.append(f"KPI referenced but not defined in S7: {undef}"); print(f"  FAIL referenced-not-defined: {undef}")
print(f"  distinct KPI IDs referenced overall: {sorted(refs)}")

# ---- CHECK 5: SWAP detector for high-confusion phrases ----
print("== CHECK 5: KPI mislabel/swap detector ==")
# (distinctive phrase -> the ONLY id it may be adjacent to)
SIG = [
 (r'deployment frequency',15),(r'lead time for change',16),(r'change failure',17),
 (r'failed[- ]deployment recovery',18),(r'service availability',20),
 (r'ITSM change success|change success rate',23),(r'benefits realization',3),
 (r'application rationali',10),(r'cloud (cost )?(efficiency|waste)',6),
 (r'succession coverage|critical-skills',30),(r'regretted attrition|engagement',29),
]
for pat,cid in SIG:
    for m in re.finditer(pat, WHOLE, flags=re.I):
        win = WHOLE[max(0,m.start()-22):m.end()+22]
        ids = [int(x) for x in re.findall(r'M-0*(\d+)', win)]
        wrong = [i for i in ids if i != cid]
        if wrong:
            fail.append(f"possible swap: '{m.group(0)}' near M-{wrong} (expected M-{cid:02d})")
            print(f"  CHECK '{m.group(0)}' -> adjacent M-{wrong}, expected M-{cid:02d} | ctx: ...{win.strip()}...")
print("  (silence above = no phrase is glued to the wrong M-id)")

# ---- CHECK 6: source citation resolution ----
print("== CHECK 6: source citations resolve to Section 14 ==")
# citations are [n] with n 1..49; ignore [UNVERIFIED], [Inferred], [Public-documented], [NEW-...]
cites = set(int(x) for x in re.findall(r'\[(\d{1,2})\]', WHOLE))
oor_c = sorted(n for n in cites if n<1 or n>49)
if oor_c: fail.append(f"citation out of range: {oor_c}"); print(f"  FAIL out-of-range citations: {oor_c}")
# Section 14 numbered entries in Part 3
refs14 = set(int(x) for x in re.findall(r'(?m)^(\d{1,2})\.\s', P3))
dangling = sorted(n for n in cites if 1<=n<=49 and n not in refs14)
orphan = sorted(n for n in range(1,50) if n not in cites)
if dangling: fail.append(f"cited but not in S14: {dangling}"); print(f"  FAIL dangling (cited, not in refs): {dangling}")
print(f"  Section 14 numbered entries found: {len(refs14)} (expect 49)")
print(f"  distinct citations used in body: {len(cites)} -> {sorted(cites)}")
print(f"  orphan sources (in list, never cited): {orphan if orphan else 'none'}")

# ---- CHECK 7: competency headings present, Part 1 ----
print("== CHECK 7: competency headings C-01..C-14 in Part 1 ==")
comps = set(int(x) for x in re.findall(r'#{3,4} C-0*(\d+)', P1))
miss = [n for n in range(1,15) if n not in comps]
if miss: fail.append(f"missing competency headings: {miss}"); print(f"  FAIL missing: {miss}")
print(f"  competency ### headings present: {sorted(comps)}")

# ---- CHECK 8: word counts raw + prose (strip table rows) ----
print("== CHECK 8: word counts ==")
def counts(txt):
    raw = len(txt.split())
    prose = len("\n".join(l for l in txt.splitlines() if not l.lstrip().startswith("|")).split())
    return raw, prose
for part, txt in ALL.items():
    r,p = counts(txt); print(f"  {part}: raw={r}  prose(no-table-rows)={p}")

print("\n==== AUDIT RESULT:", "PASS (no blocking failures)" if not fail else f"{len(fail)} ISSUE(S)", "====")
for x in fail: print("   -", x)
