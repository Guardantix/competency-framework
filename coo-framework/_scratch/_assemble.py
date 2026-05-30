#!/usr/bin/env python3
"""Assemble the three COO output files from the _scratch drafts.
Strips manifests, normalizes heading levels, promotes [NEW-1] -> [53],
prepends canonical Part banners. coo-tuned."""
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRATCH = SCRIPT_DIR
OUT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "output"))

def body(fn):
    with open(os.path.join(SCRATCH, fn), encoding="utf-8") as f:
        t = f.read()
    return t.split("=== MANIFEST ===")[0].rstrip()

def demote_one(text):
    """Demote every ATX heading by one level (# -> ##, ## -> ###, ### -> ####)."""
    out = []
    for line in text.splitlines():
        if line.startswith("#### "):
            out.append("#" + line)
        elif line.startswith("### "):
            out.append("#" + line)
        elif line.startswith("## "):
            out.append("#" + line)
        elif line.startswith("# "):
            out.append("#" + line)
        else:
            out.append(line)
    return "\n".join(out)

def fix_cd(text):
    """Domain C+D draft: combined-domain heading + '## C-XX' competencies.
    Make four-level: '### Domain C/D' headers, '#### C-XX' competencies."""
    out = []
    for line in text.splitlines():
        if line.startswith("### Domain C"):
            out.append("### Domain C: Risk, Resilience and Continuity")
        elif line.startswith("## C-12"):
            out.append("### Domain D: Organization, Transformation and People")
            out.append("")
            out.append("##" + line)          # '## C-12' -> '#### C-12'
        elif line.startswith("## C-"):
            out.append("##" + line)          # '## C-09..' -> '#### C-09..'
        else:
            out.append(line)
    return "\n".join(out)

def banner(part, sub, secs):
    return (
        "# The World-Class COO Competency Framework\n\n"
        f"**Part {part} of 3: {sub} (Sections {secs}).** Version 1.0, prepared 2026-05-30.\n"
    )

# ---- Part 1: Sections 1-4 ----
sec3 = "## Section 3. COO Competency Framework\n\n" + demote_one(body("section3-domainsAB.md")) + "\n\n" + fix_cd(body("section3-domainsCD.md"))
part1 = "\n\n".join([
    banner(1, "Framework and Crosswalks", "1-4"),
    body("sections1-2.md"),
    sec3,
    body("section4-crosswalks.md"),
]) + "\n"

# ---- Part 2: Sections 5-7 ----
part2 = "\n\n".join([
    banner(2, "Assessment and Metrics", "5-7"),
    body("sections5-6.md"),
    demote_one(body("section7.md")),   # section7 used '#'/'##'/'###'; demote to '##'/'###'/'####'
]) + "\n"

# ---- Part 3: Sections 8-14 + Limitations ----
sec8_13 = body("sections8-13.md").replace("[NEW-1]", "[53]")
part3 = "\n\n".join([
    banner(3, "Plans, Toolkits and References", "8-14"),
    sec8_13,
    body("section14-references.md"),
    body("limitations.md"),
]) + "\n"

files = {
    "coo-framework-part1-framework-and-crosswalks.md": part1,
    "coo-framework-part2-assessment-and-metrics.md": part2,
    "coo-framework-part3-plans-toolkits-references.md": part3,
}
os.makedirs(OUT, exist_ok=True)
for fn, txt in files.items():
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
        f.write(txt)
    print(f"wrote {fn}: {len(txt.split())} words, {txt.count(chr(10))+1} lines")
