#!/usr/bin/env python3
# Assemble + audit, writing ALL results to a file (stdout is unreliable this session).
import re, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
RES = ROOT / "_scratch" / "_verify_result.txt"
log = []
def p(*a): log.append(" ".join(str(x) for x in a))

# run assembler
import importlib.util
spec = importlib.util.spec_from_file_location("asm", str(ROOT/"_scratch"/"_assemble.py"))
assert spec is not None and spec.loader is not None
m = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(m)
    p("ASSEMBLE: ok")
except Exception as e:
    p("ASSEMBLE: FAILED", repr(e)); RES.write_text("\n".join(log)); sys.exit()

P1 = (OUT/"cio-framework-part1-framework-and-crosswalks.md").read_text()
P2 = (OUT/"cio-framework-part2-assessment-and-metrics.md").read_text()
P3 = (OUT/"cio-framework-part3-plans-toolkits-references.md").read_text()
ALL = {"P1":P1,"P2":P2,"P3":P3}; WHOLE = P1+"\n"+P2+"\n"+P3

# 1 dashes
bad = {"em":"—","en":"–","bar":"―","fig":"‒","minus":"−"}
d = {part:{nm:txt.count(ch) for nm,ch in bad.items() if txt.count(ch)} for part,txt in ALL.items()}
p("1 DASHES:", {k:v for k,v in d.items() if v} or "none -> PASS")

# 2 bare DORA
bare = []
for part,txt in ALL.items():
    for mt in re.finditer(r'DORA', txt):
        pre = txt[max(0,mt.start()-3):mt.start()]; post = txt[mt.end():mt.end()+8]
        if pre.endswith("EU ") or post.startswith(" (DevOps"): continue
        bare.append((part, txt[max(0,mt.start()-15):mt.end()+10]))
p("2 BARE DORA:", "none -> PASS" if not bare else bare[:5])

# 3 crosswalk header count
hdr = len(re.findall(r'(?m)^#{2,4}.*Crosswalk Tables\s*$', P1))
p("3 CROSSWALK HEADERS in P1:", hdr, "-> PASS" if hdr==1 else "-> FAIL (want 1)")
# also any leftover bad "## 4. Crosswalk" exact
p("   leftover '## 4. Crosswalk':", P1.count("## 4. Crosswalk Tables"), "-> PASS" if P1.count("## 4. Crosswalk Tables")==0 else "-> FAIL")

# 4 H1 per part
for part,txt in ALL.items():
    h1 = len(re.findall(r'(?m)^# ', txt))
    p(f"4 H1 in {part}:", h1, "-> PASS" if h1==1 else "-> FAIL (want 1)")

# 5 all 31 metrics defined in P2 bold
defined = set(int(x) for x in re.findall(r'\*\*M-0*(\d+)', P2))
p("5 METRICS defined in S7:", len(defined), "-> PASS" if defined==set(range(1,32)) else f"-> FAIL missing {sorted(set(range(1,32))-defined)}")

# 6 KPI refs in range
refs = set(int(x) for x in re.findall(r'M-0*(\d+)', WHOLE))
oor = [n for n in refs if n<1 or n>31]
p("6 KPI refs range:", "PASS" if not oor else f"FAIL oor={oor}", "| distinct:", len(refs))

# 7 competencies in P1
comps = set(int(x) for x in re.findall(r'(?m)^#{3,4} C-0*(\d+)', P1))
p("7 COMPETENCY headings in P1:", len(comps), "-> PASS" if comps==set(range(1,15)) else f"-> FAIL {sorted(comps)}")

# 8 citations resolve, no orphans
cites = set(int(x) for x in re.findall(r'\[(\d{1,2})\]', WHOLE))
cites = {n for n in cites if 1<=n<=49}
refs14 = set(int(x) for x in re.findall(r'(?m)^(\d{1,2})\.\s', P3))
dangling = sorted(cites - refs14); orphan = sorted(set(range(1,50)) - cites)
p("8 CITATIONS: distinct used:", len(cites), "| S14 entries:", len(refs14))
p("   dangling(cited,no ref):", dangling or "none -> PASS")
p("   orphan(ref,never cited):", orphan or "none -> PASS")

# 9 no manifest / NEW leak
p("9 MANIFEST leak:", any("=== MANIFEST" in t for t in ALL.values()), "| NEW- leak:", any("[NEW-" in t for t in ALL.values()))

# 10 EU AI Act correction present
p("10 EU AI Act '2 December 2027' in P3:", "2 December 2027" in P3, "| 'Digital Omnibus':", "Digital Omnibus" in P3)

# 11 word counts
def cw(t): return len(t.split())
p("11 WORDS: P1=%d P2=%d P3=%d total=%d" % (cw(P1),cw(P2),cw(P3),cw(P1)+cw(P2)+cw(P3)))

# 12 unverified count
p("12 UNVERIFIED tags:", len(re.findall(r'\[UNVERIFIED', WHOLE)))

RES.write_text("\n".join(log)+"\n")
print("done")
