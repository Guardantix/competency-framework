#!/usr/bin/env python3
import re, pathlib

ROOT = pathlib.Path("/home/guardantix/workspace/vaults/competency-framework/cio-framework")
SCR = ROOT / "_scratch"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

def body(fn):
    """Read a scratch file, drop the MANIFEST block and everything after."""
    txt = (SCR / fn).read_text(encoding="utf-8")
    # cut at the manifest marker (line that is === MANIFEST === with optional spaces)
    m = re.search(r'^\s*===\s*MANIFEST\s*===\s*$', txt, flags=re.M)
    if m:
        txt = txt[:m.start()]
    return txt.rstrip() + "\n"

def normalize_sec4(txt):
    # Strip ANY leading crosswalk-header line variants, then prepend exactly one canonical header.
    lines = txt.split("\n")
    while lines and re.match(r'^\s*#{2,4}\s*(Section\s+)?4[\.\:]?\s*Crosswalk Tables\s*$', lines[0]):
        lines.pop(0)
    while lines and lines[0].strip() == "":
        lines.pop(0)
    return "## Section 4. Crosswalk Tables\n\n" + "\n".join(lines)

TITLE1 = ("# The World-Class CIO Competency Framework\n"
          "## Part 1 of 3: Framework and Crosswalks (Sections 1 to 4)\n\n"
          "Version v1.0. Date 2026-05-29. This report is delivered in three parts that form one document. "
          "KPI identifiers (M-01 to M-31) cited in this part are defined in Part 2, Section 7. "
          "Competency identifiers C-01 to C-14 are consistent across all three parts.\n\n---\n\n")

TITLE2 = ("# The World-Class CIO Competency Framework\n"
          "## Part 2 of 3: Assessment and Metrics (Sections 5 to 7)\n\n"
          "Version v1.0. Date 2026-05-29. Section 7 is the single source of truth for every metric (M-01 to M-31) "
          "referenced by ID elsewhere in the report.\n\n---\n\n")

TITLE3 = ("# The World-Class CIO Competency Framework\n"
          "## Part 3 of 3: Plans, Toolkits and References (Sections 8 to 14, plus Limitations)\n\n"
          "Version v1.0. Date 2026-05-29. Section 14 lists every source cited across the three parts. "
          "The closing Limitations and Confidence note states what to verify before board use.\n\n---\n\n")

# Part 1
p1 = TITLE1 + body("sections1-2.md") + "\n\n" + body("section3-domainsAB.md") + "\n\n" \
     + body("section3-domainsCD.md") + "\n\n" + normalize_sec4(body("section4-crosswalks.md"))
(OUT / "cio-framework-part1-framework-and-crosswalks.md").write_text(p1, encoding="utf-8")

# Part 2
p2 = TITLE2 + body("sections5-6.md") + "\n\n" + body("section7.md")
(OUT / "cio-framework-part2-assessment-and-metrics.md").write_text(p2, encoding="utf-8")

# Part 3
p3 = TITLE3 + body("sections8-13.md") + "\n\n" + body("section14-references.md") + "\n\n" + body("limitations.md")
(OUT / "cio-framework-part3-plans-toolkits-references.md").write_text(p3, encoding="utf-8")

for f in ["cio-framework-part1-framework-and-crosswalks.md",
          "cio-framework-part2-assessment-and-metrics.md",
          "cio-framework-part3-plans-toolkits-references.md"]:
    p = OUT / f
    t = p.read_text(encoding="utf-8")
    print(f"{f}: {len(t.split())} words, {t.count(chr(10))+1} lines")
print("ASSEMBLY DONE")
