#!/usr/bin/env python3
"""Printable test checklist and quick guide for DipStick DM5CQ on the NanoVNA-F (DE and EN)."""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, KeepTogether, Flowable, CondPageBreak)

pdfmetrics.registerFont(TTFont("Atk", "/home/claude/fontwork/atk-Regular.ttf"))
pdfmetrics.registerFont(TTFont("AtkB", "/home/claude/fontwork/atk-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Atk", normal="Atk", bold="AtkB", italic="Atk", boldItalic="AtkB")

INK = colors.HexColor("#111111")
ACC = colors.HexColor("#C99A00")      # dark yellow: prints well, matches the DipStick yellow
GREY = colors.HexColor("#666666")
LIGHT = colors.HexColor("#F4F1E6")
LINE = colors.HexColor("#BBBBBB")
SWR = [("#1E9E5A", "1.00 – 1.50"), ("#2F7FD8", "1.51 – 2.50"), ("#E68A00", "2.51 – 2.99"), ("#D62F2F", "≥ 3.00")]
IMG = "/home/claude/guide/img/"
FW = "V0.2-DM5CQ-5"

S = {
  "body": ParagraphStyle("body", fontName="Atk", fontSize=10.5, leading=14, textColor=INK, spaceAfter=4),
  "small": ParagraphStyle("small", fontName="Atk", fontSize=9, leading=11.5, textColor=INK),
  "smallg": ParagraphStyle("smallg", fontName="Atk", fontSize=8.5, leading=11, textColor=GREY),
  "cell": ParagraphStyle("cell", fontName="Atk", fontSize=9, leading=11.5, textColor=INK),
  "cellb": ParagraphStyle("cellb", fontName="AtkB", fontSize=9, leading=11.5, textColor=INK),
  "th": ParagraphStyle("th", fontName="AtkB", fontSize=9, leading=11, textColor=colors.white),
  "h1": ParagraphStyle("h1", fontName="AtkB", fontSize=22, leading=26, textColor=INK, spaceAfter=2),
  "sub": ParagraphStyle("sub", fontName="Atk", fontSize=11.5, leading=15, textColor=GREY, spaceAfter=8),
  "h2": ParagraphStyle("h2", fontName="AtkB", fontSize=14.5, leading=18, textColor=INK, spaceBefore=9, spaceAfter=4, keepWithNext=1),
  "h3": ParagraphStyle("h3", fontName="AtkB", fontSize=11.5, leading=14.5, textColor=INK, spaceBefore=5, spaceAfter=2, keepWithNext=1),
  "cap": ParagraphStyle("cap", fontName="Atk", fontSize=8, leading=10, textColor=GREY, alignment=TA_CENTER),
  "step": ParagraphStyle("step", fontName="Atk", fontSize=10.5, leading=13.5, textColor=INK, leftIndent=16, firstLineIndent=-16, spaceAfter=3),
}


class Box(Flowable):
    """An empty tick box to print."""
    def __init__(self, size=4.2 * mm):
        super().__init__(); self.s = size; self.width = self.height = size
    def draw(self):
        self.canv.setStrokeColor(INK); self.canv.setLineWidth(0.9); self.canv.rect(0, 0, self.s, self.s)


class Rule(Flowable):
    def __init__(self, w, color=ACC, t=2):
        super().__init__(); self.w, self.c, self.t = w, color, t; self.height = t + 2
    def draw(self):
        self.canv.setStrokeColor(self.c); self.canv.setLineWidth(self.t); self.canv.line(0, 1, self.w, 1)


def P(t, st="body"): return Paragraph(t, S[st])


def steps(items):
    return [P(f"<b>{i + 1}.</b>&nbsp;&nbsp;{t}", "step") for i, t in enumerate(items)]


def shots(files, caps, w=38 * mm):
    cells = []
    for f, c in zip(files, caps):
        im = Image(IMG + f, width=w, height=w * 798 / 480)
        cells.append([im, P(c, "cap")])
    t = Table([[c[0] for c in cells], [c[1] for c in cells]], colWidths=[w + 14 * mm] * len(cells))
    t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BOTTOMPADDING", (0, 0), (-1, 0), 2), ("TOPPADDING", (0, 1), (-1, 1), 0)]))
    return t


def side(text_flows, img, cap, w=25 * mm, total=174 * mm):
    im = [Image(IMG + img, width=w, height=w * 798 / 480), P(cap, "cap")]
    t = Table([[text_flows, im]], colWidths=[total - w - 8 * mm, w + 8 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (0, 0), 8)]))
    return t


def note(text, title=None):
    flows = ([P(f"<b>{title}</b>", "small")] if title else []) + [P(text, "small")]
    t = Table([[flows]], colWidths=[174 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def info_fields(L):
    rows = [[P(f"<b>{a}</b>", "cell"), "", P(f"<b>{b}</b>", "cell"), ""] for a, b in L["fields"]]
    t = Table(rows, colWidths=[30 * mm, 57 * mm, 30 * mm, 57 * mm], rowHeights=[8 * mm] * len(rows))
    t.setStyle(TableStyle([("LINEBELOW", (1, 0), (1, -1), 0.6, INK), ("LINEBELOW", (3, 0), (3, -1), 0.6, INK),
                           ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
    return t


def swr_table(L):
    rows = [[P(f"<b>{L['swr_h'][0]}</b>", "th"), P(f"<b>{L['swr_h'][1]}</b>", "th"), P(f"<b>{L['swr_h'][2]}</b>", "th"), P(f"<b>{L['swr_h'][3]}</b>", "th")]]
    for (c, rng), (col, word, mean) in zip(SWR, L["swr_rows"]):
        rows.append(["", P(rng, "cellb"), P(f"<b>{word}</b> – {col}", "cell"), P(mean, "cell")])
    t = Table(rows, colWidths=[10 * mm, 28 * mm, 42 * mm, 94 * mm])
    st = [("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]
    for i, (c, _) in enumerate(SWR, start=1): st.append(("BACKGROUND", (0, i), (0, i), colors.HexColor(c)))
    t.setStyle(TableStyle(st))
    return t


def checklist(L, part):
    hdr = [P(h, "th") for h in L["cl_head"]]
    rows = [hdr]
    for sec in part:
        rows.append([P(f"<b>{sec[0]}</b>", "cellb"), "", "", "", "", ""])
        for nr, test, exp in sec[1]:
            rows.append([P(nr, "cellb"), P(test, "cell"), P(exp, "cell"), Box(), Box(), ""])
    t = Table(rows, colWidths=[10 * mm, 59 * mm, 56 * mm, 10 * mm, 15 * mm, 24 * mm], repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE),
          ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (3, 1), (4, -1), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 4),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
    r = 1
    for sec in part:
        st += [("SPAN", (0, r), (-1, r)), ("BACKGROUND", (0, r), (-1, r), LIGHT), ("LINEBEFORE", (0, r), (0, r), 3, ACC)]
        r += 1 + len(sec[1])
    t.setStyle(TableStyle(st))
    return t


def protocol(L):
    rows = [[P(h, "th") for h in L["pr_head"]]] + [[""] * 7 for _ in range(14)]
    t = Table(rows, colWidths=[16 * mm, 24 * mm, 22 * mm, 16 * mm, 24 * mm, 18 * mm, 54 * mm], rowHeights=[None] + [8.5 * mm] * 14)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, 0), "MIDDLE")]))
    return t


def rfref(L):
    rows = [[P(h, "th") for h in L["rf_head"]]]
    for r in L["rf_rows"]: rows.append([P(x, "cell") for x in r] + ["", ""])
    t = Table(rows, colWidths=[22 * mm, 34 * mm, 34 * mm, 42 * mm, 21 * mm, 21 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    return t


def build(L, out):
    def page(c, d):
        c.saveState()
        c.setFillColor(ACC); c.rect(0, A4[1] - 7 * mm, A4[0], 7 * mm, stroke=0, fill=1)
        c.setFont("AtkB", 8.5); c.setFillColor(INK)
        c.drawString(18 * mm, A4[1] - 4.8 * mm, L["head"])
        c.setFont("Atk", 8); c.setFillColor(GREY)
        c.drawString(18 * mm, 10 * mm, L["foot"])
        c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"{L['page']} {d.page}")
        c.restoreState()
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                          title=L["title"], author="Stefan J. Kaiser DM5CQ / OE8KKS", subject=L["subject"])
    doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(18 * mm, 18 * mm, 174 * mm, A4[1] - 34 * mm, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=page)])
    s = []
    # ---- page 1: title, unit, what you need, calibration
    s += [P(L["title"], "h1"), P(L["subtitle"], "sub"), Rule(174 * mm), Spacer(1, 6), info_fields(L), Spacer(1, 8)]
    s += [P(L["need_h"], "h2")] + [P(f"•&nbsp;&nbsp;{x}", "step") for x in L["need"]]
    s += [P(L["fw_h"], "h2")] + steps(L["fw"])
    s += [CondPageBreak(120 * mm), P(L["cal_h"], "h2"), P(L["cal_intro"])]
    s += steps(L["cal"])
    s += [KeepTogether([Spacer(1, 3), shots(["fv2_cal_setup.png", "fv2_cal_open.png", "fv2_thru_step.png", "fv2_cal_done.png"], L["cal_caps"], w=21 * mm),
                        Spacer(1, 3), note(L["cal_tips"], L["cal_tips_h"])])]
    # ---- quick guide: measuring
    s += [PageBreak(), P(L["meas_h"], "h2")]
    s += [side([P(L["ac_h"], "h3"), P(L["ac"]), P(L["ac2"])], "fv2_check_20m.png", L["ac_cap"])]
    s += [P(L["swr_h3"], "h3"), swr_table(L), Spacer(1, 4)]
    s += [side([P(L["tune_h"], "h3"), P(L["tune"]), P(L["chart_h"], "h3"), P(L["chart"])], "fv2_tune.png", L["tune_cap"])]
    s += [CondPageBreak(70 * mm), side([P(L["p2_h"], "h3"), P(L["p2"]), P(L["p2b"])], "fv2_loss_bpf.png", L["p2_cap"])]
    s += [KeepTogether([P(L["save_h"], "h3"), P(L["save"])]), KeepTogether([P(L["extra_h"], "h3")] + [P(f"•&nbsp;&nbsp;{x}", "step") for x in L["extra"]])]
    # ---- checklist
    s += [CondPageBreak(90 * mm), P(L["cl_h"], "h2"), P(L["cl_intro"]), Spacer(1, 4), checklist(L, L["checks"])]
    s += [Spacer(1, 8), KeepTogether([P(L["rf_h"], "h3"), P(L["rf_intro"], "small"), Spacer(1, 3), rfref(L)])]
    s += [Spacer(1, 10), KeepTogether([P(L["sum_h"], "h3"), info_sum(L)])]
    # ---- protocol
    s += [PageBreak(), P(L["pr_h"], "h2"), P(L["pr_intro"]), Spacer(1, 4), protocol(L), Spacer(1, 10)]
    s += [P(L["src_h"], "h3")] + [P(x, "small") for x in L["src"]]
    doc.build(s)


def info_sum(L):
    rows = [[P(f"<b>{a}</b>", "cell"), Box(), P(b, "cell"), Box(), P(c, "cell")] for a, b, c in L["sum_rows"]]
    rows.append([P(f"<b>{L['sum_sign']}</b>", "cell"), "", "", "", ""])
    t = Table(rows, colWidths=[52 * mm, 8 * mm, 40 * mm, 8 * mm, 66 * mm], rowHeights=[8 * mm] * len(rows))
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (1, -1), (-1, -1), 0.6, INK), ("SPAN", (1, -1), (-1, -1))]))
    return t


from guide_text import DE, EN
build(DE, sys.argv[1] if len(sys.argv) > 1 else "/home/claude/guide/NanoVNA-F_DipStick-DM5CQ_Testcheckliste_DE.pdf")
build(EN, sys.argv[2] if len(sys.argv) > 2 else "/home/claude/guide/NanoVNA-F_DipStick-DM5CQ_Test-Checklist_EN.pdf")
print("ok")
