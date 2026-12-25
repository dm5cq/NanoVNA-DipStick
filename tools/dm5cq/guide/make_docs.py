#!/usr/bin/env python3
"""Quickguide and function list for DipStick DM5CQ V1.0 (DE and EN), same look as the test checklist.
Usage: make_docs.py OUTDIR"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# Reuse the fonts, colours, styles and helpers of make_guide.py (everything before its build calls).
_src = open(os.path.join(HERE, "make_guide.py"), encoding="utf-8").read().split("from guide_text import")[0]
exec(compile(_src, "make_guide.py", "exec"))
from release_text import QG_DE, QG_EN, FL_DE, FL_EN


def grid(rows, widths):
    data = [[P(f"<b>{h}</b>", "th") for h in rows[0]]] + [[P(c, "cell") for c in r] for r in rows[1:]]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t


def doc_for(L, out):
    def page(c, d):
        c.saveState()
        c.setFillColor(ACC); c.rect(0, A4[1] - 7 * mm, A4[0], 7 * mm, stroke=0, fill=1)
        c.setFont("AtkB", 8.5); c.setFillColor(INK); c.drawString(18 * mm, A4[1] - 4.8 * mm, L["head"])
        c.setFont("Atk", 8); c.setFillColor(GREY); c.drawString(18 * mm, 10 * mm, L["foot"])
        c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"{L['page']} {d.page}")
        c.restoreState()
    d = BaseDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                        title=L["title"], author="Stefan J. Kaiser DM5CQ / OE8KKS", subject=L["subject"])
    d.addPageTemplates([PageTemplate(id="p", frames=[Frame(18 * mm, 18 * mm, 174 * mm, A4[1] - 34 * mm, id="f",
                        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=page)])
    return d


def build_qg(L, out):
    s = [P(L["title"], "h1"), P(L["subtitle"], "sub"), Rule(174 * mm), Spacer(1, 4)]
    for head, parts in L["sections"]:
        block = [P(head, "h2")]
        for kind, *a in parts:
            if kind == "p": block.append(P(a[0]))
            elif kind == "list": block += [P(f"•&nbsp;&nbsp;{x}", "step") for x in a[0]]
            elif kind == "steps": block += steps(a[0])
            elif kind == "note": block += [Spacer(1, 3), note(a[0], a[1]), Spacer(1, 2)]
            elif kind == "table":
                n = len(a[0][0])
                w = [44 * mm, 50 * mm, 80 * mm] if n == 3 else [174 * mm / n] * n
                block += [Spacer(1, 2), grid(a[0], w), Spacer(1, 3)]
        s.append(KeepTogether(block[:3])); s += block[3:]
    doc_for(L, out).build(s)


def build_fl(L, out):
    s = [P(L["title"], "h1"), P(L["subtitle"], "sub"), Rule(174 * mm), Spacer(1, 4), P(L["intro"])]
    for head, items in L["groups"]:
        rows = [[P(f"<b>{a}</b>", "cellb"), P(b, "cell")] for a, b in items]
        t = Table(rows, colWidths=[40 * mm, 134 * mm])
        t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("BACKGROUND", (0, 0), (0, -1), LIGHT), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        s += [KeepTogether([P(head, "h2"), t])]
    s += [Spacer(1, 6), KeepTogether([P(L["limits_h"], "h3")] + [P(f"•&nbsp;&nbsp;{x}", "step") for x in L["limits"]])]
    doc_for(L, out).build(s)


o = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/guide"
build_qg(QG_DE, f"{o}/NanoVNA-F_DipStick-DM5CQ_Quickguide_DE.pdf")
build_qg(QG_EN, f"{o}/NanoVNA-F_DipStick-DM5CQ_Quickguide_EN.pdf")
build_fl(FL_DE, f"{o}/NanoVNA-F_DipStick-DM5CQ_Funktionsliste_DE.pdf")
build_fl(FL_EN, f"{o}/NanoVNA-F_DipStick-DM5CQ_Function-List_EN.pdf")
print("ok")
