#!/usr/bin/env python3
"""Build menu-landscape.docx from menu.js.

A4 landscape, ONE page: the drinks front (page 1) on the left half and the
food menu (page 2) on the right half, side by side. Real, editable Word text.

The PDF (menu-landscape.pdf) is exported from this DOCX by Word, so both
always match.  Requires: python-docx  (pip install python-docx)

Run:  python build_docx.py
"""

import json
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
OUT = HERE / "menu-landscape.docx"
LOGO = HERE / "logo.png"
QR = HERE / "qr.png"

NAVY = RGBColor(0x14, 0x26, 0x5C)
SKY = RGBColor(0x2F, 0x8F, 0xD6)
SUN = RGBColor(0xF7, 0xC3, 0x3F)
MUTED = RGBColor(0x5F, 0x6F, 0x90)
FAINT = RGBColor(0x8B, 0x97, 0xAD)

NAVY_HEX = "14265c"
LINE_HEX = "d7e3f1"
GOLD_HEX = "f7c33f"

SANS = "Segoe UI"
SERIF = "Georgia"

PHONES = "0720 396 191  \u00b7  0143 738 144"
URL = "error-code22.github.io/azul-bay-menu"


# --------------------------------------------------------------------------
# Data: read MENU (food) and DRINKS from menu.js
# --------------------------------------------------------------------------
def parse_array(name):
    text = (HERE / "menu.js").read_text(encoding="utf-8")
    m = re.search(r"const\s+" + name + r"\s*=\s*\[(.*?)\];", text, re.S)
    if not m:
        raise SystemExit("Could not find " + name + " in menu.js")
    items = []
    for entry in re.finditer(r"\{([^{}]*)\}", m.group(1)):
        obj = {}
        for kv in re.finditer(r'(\w+)\s*:\s*("(?:[^"\\]|\\.)*"|[^,}]+)', entry.group(1)):
            key, val = kv.group(1), kv.group(2).strip()
            if val.startswith('"'):
                val = json.loads(val)
            elif val in ("true", "false"):
                val = val == "true"
            else:
                try:
                    val = int(val)
                except ValueError:
                    val = float(val)
            obj[key] = val
        if "name" in obj:
            items.append(obj)
    return items


def group_by(items):
    groups = {}
    for item in items:
        groups.setdefault(item["category"], []).append(item)
    return list(groups.items())


def money(n):
    return f"{n:,}/="


# --------------------------------------------------------------------------
# Low-level Word XML helpers
# --------------------------------------------------------------------------
def twips(mm):
    return int(round(mm * 56.692913))


def style_run(run, font=SANS, size=9, bold=False, italic=False, color=NAVY, spacing=None, caps=False):
    run.font.name = font
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    if caps:
        run.font.all_caps = True
    if spacing is not None:
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:val"), str(int(round(spacing * 20))))
        rpr.insert_element_before(
            sp, "w:w", "w:kern", "w:position", "w:sz", "w:szCs", "w:highlight", "w:u",
            "w:effect", "w:bdr", "w:shd", "w:fitText", "w:vertAlign", "w:rtl", "w:cs",
            "w:em", "w:lang", "w:eastAsianLayout", "w:specVanish", "w:oMath",
        )
    return run


def fmt_para(p, align=None, before=0, after=0, line=1.0):
    pf = p.paragraph_format
    if align is not None:
        pf.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    return p


def para_border(p, edge="bottom", color=LINE_HEX, sz=4, space=1):
    ppr = p._p.get_or_add_pPr()
    pbdr = ppr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        ppr.insert_element_before(
            pbdr, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
            "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi",
            "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing",
            "w:mirrorIndents", "w:suppressOverlap", "w:jc", "w:textDirection",
            "w:textAlignment", "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle",
            "w:rPr", "w:sectPr", "w:pPrChange",
        )
    el = OxmlElement("w:" + edge)
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    pbdr.append(el)


def table_setup(table, widths_mm):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblpr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblpr.insert_element_before(
        borders, "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption",
        "w:tblDescription",
    )
    for i, w in enumerate(widths_mm):
        table.columns[i].width = Mm(w)
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Mm(widths_mm[i])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP


def cell_margins(cell, top=0, left=0, bottom=0, right=0):
    tcpr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + tag)
        el.set(qn("w:w"), str(twips(val)))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcpr.insert_element_before(
        mar, "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark", "w:headers",
        "w:cellIns", "w:cellDel", "w:cellMerge", "w:tcPrChange",
    )


def drop_first_empty_paragraph(cell):
    p = cell.paragraphs[0]
    p._element.getparent().remove(p._element)


def add_tab(p, pos_mm, leader=WD_TAB_LEADER.DOTS):
    p.paragraph_format.tab_stops.add_tab_stop(
        Mm(pos_mm), WD_TAB_ALIGNMENT.RIGHT, leader
    )


def add_rule(doc_or_cell, before=0, after=0, color=LINE_HEX, sz=4, space=1):
    """Tiny empty paragraph carrying a bottom border, used as a horizontal rule."""
    p = doc_or_cell.add_paragraph()
    fmt_para(p, before=before, after=after, line=1.0)
    r = p.add_run("")
    r.font.size = Pt(1)
    para_border(p, "bottom", color, sz, space)
    return p


# --------------------------------------------------------------------------
# Building blocks
# --------------------------------------------------------------------------
def add_items(cell, items, tab_mm, name_pt, price_pt, note_pt, after_pt):
    for item in items:
        p = cell.add_paragraph()
        fmt_para(p, after=after_pt if not item.get("note") else 0)
        add_tab(p, tab_mm)
        sold = item.get("available") is False
        r = p.add_run(item["name"])
        style_run(r, size=name_pt, color=FAINT if sold else NAVY)
        if sold:
            r.font.strike = True
        p.add_run("\t")
        if sold:
            r = p.add_run("Sold out")
            style_run(r, size=price_pt - 1.4, bold=True, color=FAINT, spacing=0.6, caps=True)
        else:
            r = p.add_run(money(item["price"]))
            style_run(r, size=price_pt, bold=True, color=NAVY)
        if item.get("note"):
            np_ = cell.add_paragraph()
            fmt_para(np_, after=after_pt)
            r = np_.add_run(item["note"])
            style_run(r, size=note_pt, color=MUTED)


def add_section(cell, cat, rows, tab_mm, heading_pt, name_pt, price_pt, note_pt,
                heading_before, heading_after, item_after, rule_color=LINE_HEX):
    p = cell.add_paragraph()
    fmt_para(p, before=heading_before, after=heading_after)
    para_border(p, "bottom", rule_color, 4, 1)
    r = p.add_run("\u25cf  ")
    style_run(r, size=heading_pt - 1.5, bold=True, color=SUN)
    r = p.add_run(cat.upper())
    style_run(r, size=heading_pt, bold=True, color=NAVY, spacing=1.3)
    add_items(cell, rows, tab_mm, name_pt, price_pt, note_pt, item_after)


# --------------------------------------------------------------------------
# Build the document
# --------------------------------------------------------------------------
def main():
    food = parse_array("MENU")
    drinks = parse_array("DRINKS")

    doc = Document()

    normal = doc.styles["Normal"]
    normal.font.name = SANS
    normal.font.size = Pt(9)
    normal.font.color.rgb = NAVY
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.0

    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Mm(297)
    sec.page_height = Mm(210)
    sec.left_margin = sec.right_margin = Mm(6)
    sec.top_margin = sec.bottom_margin = Mm(6)
    sec.header_distance = Mm(0)
    sec.footer_distance = Mm(0)

    # Outer sheet: [ left: drinks front 115mm ] [ gap 5mm ] [ right: food 165mm ]
    outer = doc.add_table(rows=1, cols=3)
    table_setup(outer, [115, 5, 165])
    left = outer.cell(0, 0)
    right = outer.cell(0, 2)
    cell_margins(left, left=2, right=2)
    cell_margins(right, left=0, right=0)

    # ====================== LEFT PANEL: drinks front ======================
    LW = 111.0  # content width of left panel in mm

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, after=4)
    p.add_run().add_picture(str(LOGO), width=Mm(68))

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=4, after=0)
    style_run(p.add_run("MENU"), font=SERIF, size=28, bold=True, color=NAVY, spacing=9)

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=4, after=2)
    style_run(p.add_run("Delicious Food"), font=SERIF, size=12.5, italic=True, color=SKY)
    style_run(p.add_run("  \u2022  "), font=SERIF, size=12.5, color=SUN)
    style_run(p.add_run("Great Drinks"), font=SERIF, size=12.5, italic=True, color=SKY)

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=1, after=2)
    style_run(p.add_run("\u2014\u2014\u2014  "), size=7.5, color=RGBColor(0xC9, 0xD7, 0xE8))
    style_run(p.add_run("\u25c6"), size=7.5, color=SUN)
    style_run(p.add_run("  \u2014\u2014\u2014"), size=7.5, color=RGBColor(0xC9, 0xD7, 0xE8))

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=10, after=2)
    style_run(p.add_run("HOT & COLD DRINKS"), size=11.5, bold=True, color=NAVY, spacing=2.6)

    for idx, (cat, rows) in enumerate(group_by(drinks)):
        add_section(
            left, cat, rows, tab_mm=LW,
            heading_pt=15, name_pt=13.8, price_pt=13.8, note_pt=9,
            heading_before=11 if idx else 5, heading_after=4.5, item_after=5.5,
        )

    # QR block
    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=22, after=3)
    p.add_run().add_picture(str(QR), width=Mm(26))

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=1, after=0)
    style_run(p.add_run("SCAN FOR OUR ONLINE MENU"), size=9.6, bold=True, color=NAVY, spacing=1.5)

    p = left.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.CENTER, before=1.5, after=0)
    style_run(p.add_run(URL), size=8, color=MUTED)

    # Front footer
    p = left.add_paragraph()
    fmt_para(p, before=18, after=0)
    para_border(p, "top", "c3d3e6", 4, 5)
    add_tab(p, LW, WD_TAB_LEADER.SPACES)
    style_run(p.add_run("Welcome \u00b7 Karibu"), font=SERIF, size=12.5, italic=True, color=SKY)
    p.add_run("\t")
    style_run(p.add_run(PHONES), size=9.4, bold=True, color=NAVY)
    drop_first_empty_paragraph(left)

    # ====================== RIGHT PANEL: food ======================
    RW = 163.0  # content width of right panel in mm

    # Header: [ logo 38mm ][ titles 125mm ]
    head = right.add_table(rows=1, cols=2)
    table_setup(head, [38, RW - 38])
    for c in (head.cell(0, 0), head.cell(0, 1)):
        cell_margins(c, 0, 0, 0, 0)

    hc0, hc1 = head.cell(0, 0), head.cell(0, 1)
    p = hc0.paragraphs[0]
    fmt_para(p, after=0)
    p.add_run().add_picture(str(LOGO), width=Mm(36))

    p = hc1.paragraphs[0]
    fmt_para(p, WD_ALIGN_PARAGRAPH.RIGHT, before=1, after=1)
    style_run(p.add_run("AZUL BAY CAFE  \u00b7  PRICES IN KES"), size=7.2, bold=True, color=MUTED, spacing=1.4)

    p = hc1.add_paragraph()
    fmt_para(p, WD_ALIGN_PARAGRAPH.RIGHT, before=0, after=0)
    style_run(p.add_run("Food Menu"), font=SERIF, size=21, bold=True, color=NAVY)

    drop_first_empty_paragraph(right)

    add_rule(right, before=3, after=0, color=NAVY_HEX, sz=8, space=1)
    add_rule(right, before=1.2, after=5, color=GOLD_HEX, sz=6, space=0)

    # Food columns: split sections at the most balanced point (same idea as print.html)
    sections = group_by(food)
    weights = [sum(1.4 if i.get("note") else 1.0 for i in rows) + 2.0 for _, rows in sections]
    total = sum(weights)
    best_k, best_diff, acc = 1, float("inf"), 0.0
    for k in range(1, len(sections)):
        acc += weights[k - 1]
        diff = abs(acc - (total - acc))
        if diff < best_diff:
            best_diff, best_k = diff, k

    cols = right.add_table(rows=1, cols=2)
    table_setup(cols, [RW / 2, RW / 2])
    col_cells = [cols.cell(0, 0), cols.cell(0, 1)]
    cell_margins(col_cells[0], 0, 0, 0, 4)
    cell_margins(col_cells[1], 0, 0, 0, 0)

    for col_idx, chunk in enumerate((sections[:best_k], sections[best_k:])):
        cell = col_cells[col_idx]
        content_w = RW / 2 - (4 if col_idx == 0 else 0)
        for s_idx, (cat, rows) in enumerate(chunk):
            add_section(
                cell, cat, rows, tab_mm=content_w - 0.5,
                heading_pt=10.9, name_pt=9.5, price_pt=9.7, note_pt=7.3,
                heading_before=6.6 if s_idx else 0, heading_after=2.7, item_after=1.8,
            )
        drop_first_empty_paragraph(cell)

    # Back footer = the paragraph python-docx left after the last nested table
    foot = right.paragraphs[-1]
    fmt_para(foot, WD_ALIGN_PARAGRAPH.CENTER, before=5, after=0)
    para_border(foot, "top", "c3d3e6", 4, 3)
    r = foot.add_run("All prices in Kenyan Shillings (KES).")
    style_run(r, size=7.2, bold=True, color=MUTED)
    r = foot.add_run("  \u00b7  Items may sell out \u2014 please ask our team.  \u00b7  " + PHONES)
    style_run(r, size=7.2, color=MUTED)

    # Word needs a paragraph after the outer table — keep it 1pt so it can't spill to page 2
    tail = doc.add_paragraph()
    fmt_para(tail, after=0, line=1.0)
    tail.add_run("").font.size = Pt(1)

    doc.save(OUT)
    print("Saved", OUT)


if __name__ == "__main__":
    main()
