"""Közös színek és Word/PPT segédfüggvények — Digitális kultúra 4."""

from __future__ import annotations

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Emu, Inches

from pptx import Presentation
from pptx.dml.color import RGBColor as PptRGB
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu as PptEmu, Inches as PptInches, Pt as PptPt

# --- paletta (iskola, nem gyerekrajz) ---
NAVY = PptRGB(0x0B, 0x2D, 0x3E)
TEAL = PptRGB(0x1A, 0x7A, 0x74)
CORAL = PptRGB(0xC9, 0x5C, 0x42)
GOLD = PptRGB(0xC4, 0x95, 0x45)
CREAM = PptRGB(0xF6, 0xF1, 0xE6)
WHITE = PptRGB(0xFF, 0xFF, 0xFF)
INK = PptRGB(0x1C, 0x23, 0x29)
MUTED = PptRGB(0x5A, 0x63, 0x68)
SOFT = PptRGB(0xE6, 0xF0, 0xEE)
CARD_LINE = PptRGB(0xD5, 0xD0, 0xC4)

W_NAVY = RGBColor(0x0B, 0x2D, 0x3E)
W_TEAL = RGBColor(0x1A, 0x7A, 0x74)
W_CORAL = RGBColor(0xC9, 0x5C, 0x42)
W_INK = RGBColor(0x1C, 0x23, 0x29)
W_YELLOW = "FFF2CC"
W_HEADER = "0B2D3E"
W_SOFT = "E6F0EE"

SLIDE_W = PptInches(13.333)
SLIDE_H = PptInches(7.5)


def shade_cell(cell, hex_color: str) -> None:
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_run_font(run, name="Calibri", size=12, bold=False, color=None, italic=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:eastAsia"), name)


def add_text(p, text, **kwargs):
    run = p.add_run(text)
    set_run_font(run, **kwargs)
    return run


def para(doc_or_cell, text="", *, bold=False, size=12, color=None, space_after=6, space_before=0, align=None, italic=False):
    if hasattr(doc_or_cell, "add_paragraph"):
        p = doc_or_cell.add_paragraph()
    else:
        p = doc_or_cell.paragraphs[0] if doc_or_cell.paragraphs[0].text == "" and len(doc_or_cell.paragraphs) == 1 else doc_or_cell.add_paragraph()
        if p.text and text:
            p = doc_or_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.12
    if align:
        p.alignment = align
    if text:
        add_text(p, text, bold=bold, size=size, color=color, italic=italic)
    return p


def cell_text(cell, text, *, bold=False, size=11, color=None, fill=None, align=None):
    cell.text = ""
    lines = (text or "").split("\n") or [""]
    last = None
    for i, line in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        if align:
            p.alignment = align
        add_text(p, line, bold=bold, size=size, color=color)
        last = p
    if fill:
        shade_cell(cell, fill)
    return last


def set_narrow_margins(section, cm=1.6):
    section.left_margin = Cm(cm)
    section.right_margin = Cm(cm)
    section.top_margin = Cm(1.4)
    section.bottom_margin = Cm(1.4)


def disable_autofit_list(p):
    """Ne legyen Word-sorszámozás: sima bekezdés."""
    p.paragraph_format.left_indent = Cm(0)


# ---------- PPT ----------

def new_prs():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def blank_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    fill_shape(slide, 0, 0, SLIDE_W, SLIDE_H, CREAM)
    return slide


def fill_shape(slide, l, t, w, h, color, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def rounded(slide, l, t, w, h, color, line=None):
    s = fill_shape(slide, l, t, w, h, color, MSO_SHAPE.ROUNDED_RECTANGLE)
    try:
        s.adjustments[0] = 0.08
    except Exception:
        pass
    if line:
        s.line.color.rgb = line
        s.line.width = PptPt(1)
    else:
        s.line.fill.background()
    return s


def tb(slide, l, t, w, h, text, *, size=18, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font="Calibri"):
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    try:
        tf._txBody.bodyPr.set("anchor", {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = PptPt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    return box


def set_box_text(shape, lines, *, size=16, color=INK, bold_first=False, align=PP_ALIGN.LEFT, space=8):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.clear()
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = PptPt(space)
        run = p.add_run()
        run.text = line
        run.font.size = PptPt(size)
        run.font.bold = bold_first and i == 0
        run.font.color.rgb = color
        run.font.name = "Calibri"


def header_bar(slide, kicker: str, title: str):
    fill_shape(slide, 0, 0, SLIDE_W, PptInches(1.18), NAVY)
    fill_shape(slide, 0, PptInches(1.18), SLIDE_W, PptInches(0.08), TEAL)
    tb(slide, PptInches(0.55), PptInches(0.12), PptInches(12.2), PptInches(0.32), kicker, size=13, color=GOLD, bold=True)
    tb(slide, PptInches(0.55), PptInches(0.40), PptInches(12.2), PptInches(0.68), title, size=28, color=WHITE, bold=True)


def footer(slide, n: int, page: str, course: str | None = None):
    fill_shape(slide, 0, PptInches(7.22), SLIDE_W, PptInches(0.28), NAVY)
    left = course or f"Digitális kultúra 4.  ·  {n}. óra"
    tb(slide, PptInches(0.5), PptInches(7.22), PptInches(8), PptInches(0.28), left, size=11, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    tb(slide, PptInches(10.5), PptInches(7.22), PptInches(2.4), PptInches(0.28), page, size=11, color=WHITE, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)


def title_slide(prs, n, topic, title, subtitle, tk, *, badge: str | None = None, meta: str | None = None):
    slide = blank_slide(prs)
    fill_shape(slide, 0, 0, PptInches(0.28), SLIDE_H, TEAL)
    fill_shape(slide, 0, 0, SLIDE_W, PptInches(0.28), NAVY)
    fill_shape(slide, 0, PptInches(7.22), SLIDE_W, PptInches(0.28), NAVY)
    badge_box = rounded(slide, PptInches(0.7), PptInches(1.35), PptInches(2.55), PptInches(0.48), CORAL)
    set_box_text(badge_box, [badge or f"{n}. óra"], size=16, color=WHITE, align=PP_ALIGN.CENTER)
    tb(slide, PptInches(0.7), PptInches(2.05), PptInches(12), PptInches(0.4), topic.upper(), size=14, color=TEAL, bold=True)
    tb(slide, PptInches(0.7), PptInches(2.5), PptInches(12), PptInches(1.6), title, size=40, color=NAVY, bold=True)
    tb(slide, PptInches(0.7), PptInches(4.25), PptInches(11.5), PptInches(1.1), subtitle, size=20, color=MUTED)
    tb(slide, PptInches(0.7), PptInches(6.35), PptInches(11), PptInches(0.5), meta or f"OH-DIG04TA  ·  {tk}  ·  45 perc  ·  4.b", size=14, color=NAVY, bold=True)
    return slide


def content_slide(prs, n, kicker, title, page="", *, course: str | None = None):
    slide = blank_slide(prs)
    header_bar(slide, kicker, title)
    footer(slide, n, page, course=course)
    return slide
