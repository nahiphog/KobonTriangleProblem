from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

import sys
src = sys.argv[1] if len(sys.argv) > 1 else r".cluster/kobon-n16-proof/brief.md"
out = sys.argv[2] if len(sys.argv) > 2 else r"DELIVERY/Kobon-N16-proof-status.docx"

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(10.5)

lines = open(src, encoding="utf-8").read().splitlines()
i = 0
first_h1 = True
while i < len(lines):
    line = lines[i].rstrip()
    if not line:
        i += 1
        continue
    if line.startswith("| "):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in row):
                rows.append(row)
            i += 1
        if rows:
            ncol = max(len(r) for r in rows)
            table = doc.add_table(rows=0, cols=ncol)
            table.style = "Light Grid Accent 1"
            for r in rows:
                cells = table.add_row().cells
                for j in range(ncol):
                    cells[j].text = r[j] if j < len(r) else ""
                    for p in cells[j].paragraphs:
                        for run in p.runs:
                            run.font.size = Pt(9)
        continue
    if line.startswith("# "):
        h = doc.add_heading(line[2:], level=1)
        h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    elif line.startswith("## "):
        doc.add_heading(line[3:], level=2)
    elif line.startswith("### "):
        doc.add_heading(line[4:], level=3)
    elif line.startswith("- "):
        doc.add_paragraph(line[2:], style="List Bullet")
    elif line[:3].strip().rstrip(".").isdigit() and line[1:3] in (". ", ") "):
        doc.add_paragraph(line[3:], style="List Number")
    else:
        p = doc.add_paragraph()
        # simple bold for **...**
        text = line
        parts = text.split("**")
        for k, part in enumerate(parts):
            run = p.add_run(part)
            if k % 2 == 1:
                run.bold = True
    i += 1

doc.save(out)
print("saved", out)
