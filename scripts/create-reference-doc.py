from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from pathlib import Path
import shutil
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_resources" / "reference.docx"


def set_font(style, name, size, bold=False, color="000000"):
    style.font.name = name
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    fonts.set(qn("w:ascii"), name)
    fonts.set(qn("w:hAnsi"), name)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = tc_pr.find(qn("w:shd"))
    if shading is None:
        shading = OxmlElement("w:shd")
        tc_pr.append(shading)
    shading.set(qn("w:fill"), fill)


def set_cell_margins(cell, value=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for edge in ("top", "left", "bottom", "right"):
        node = tc_mar.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def remove_title_border(style):
    p_pr = style.element.get_or_add_pPr()
    border = p_pr.find(qn("w:pBdr"))
    if border is not None:
        p_pr.remove(border)


def add_table_style(styles):
    try:
        style = styles["Table"]
    except KeyError:
        style = styles.add_style("Table", WD_STYLE_TYPE.TABLE)
    set_font(style, "Arial", 10.5)

    style_pr = style.element
    for tag in ("w:tblPr", "w:tblStylePr"):
        for existing in list(style_pr.findall(qn(tag))):
            style_pr.remove(existing)
    tbl_pr = OxmlElement("w:tblPr")
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        border = OxmlElement(f"w:{edge}")
        border.set(qn("w:val"), "single")
        border.set(qn("w:sz"), "4")
        border.set(qn("w:space"), "0")
        border.set(qn("w:color"), "D9D9D9")
        borders.append(border)
    tbl_pr.append(borders)

    margins = OxmlElement("w:tblCellMar")
    for edge, value in (("top", 100), ("left", 120), ("bottom", 100), ("right", 120)):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        margins.append(node)
    tbl_pr.append(margins)
    style_pr.append(tbl_pr)

    first_row = OxmlElement("w:tblStylePr")
    first_row.set(qn("w:type"), "firstRow")
    first_rpr = OxmlElement("w:rPr")
    first_rpr.append(OxmlElement("w:b"))
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "000000")
    first_rpr.append(color)
    first_row.append(first_rpr)
    first_tcpr = OxmlElement("w:tcPr")
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), "DCE6EB")
    first_tcpr.append(shading)
    first_row.append(first_tcpr)
    style_pr.append(first_row)

    band = OxmlElement("w:tblStylePr")
    band.set(qn("w:type"), "band1Horz")
    band_tcpr = OxmlElement("w:tcPr")
    band_shading = OxmlElement("w:shd")
    band_shading.set(qn("w:fill"), "F2F5F6")
    band_tcpr.append(band_shading)
    band.append(band_tcpr)
    style_pr.append(band)
    return style


def normalize_bullets(path):
    source = path.with_suffix(".source.docx")
    path.replace(source)
    with ZipFile(source, "r") as zin, ZipFile(path, "w", ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/numbering.xml":
                xml = data.decode("utf-8")
                xml = xml.replace('w:lvlText w:val=""', 'w:lvlText w:val="•"')
                xml = xml.replace('w:lvlText w:val=""', 'w:lvlText w:val="▪"')
                xml = xml.replace('w:ascii="Symbol"', 'w:ascii="Arial"')
                xml = xml.replace('w:hAnsi="Symbol"', 'w:hAnsi="Arial"')
                xml = xml.replace('w:cs="Symbol"', 'w:cs="Arial"')
                data = xml.encode("utf-8")
            zout.writestr(item, data)
    source.unlink()


quarto = shutil.which("quarto")
if quarto is None:
    local_quarto = ROOT / ".tools" / "quarto" / "bin" / "quarto"
    if local_quarto.exists():
        quarto = str(local_quarto)
    else:
        raise RuntimeError("Quarto blev ikke fundet")

default_reference = subprocess.run(
    [quarto, "pandoc", "--print-default-data-file", "reference.docx"],
    capture_output=True,
    check=True,
).stdout
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_bytes(default_reference)

doc = Document(OUTPUT)
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.2)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(2.3)
section.right_margin = Cm(2.3)

styles = doc.styles
set_font(styles["Normal"], "Arial", 11)
styles["Normal"].paragraph_format.space_after = Pt(6)
styles["Normal"].paragraph_format.line_spacing = 1.12

set_font(styles["Title"], "Arial", 26, True, "000000")
styles["Title"].paragraph_format.space_after = Pt(14)
remove_title_border(styles["Title"])
set_font(styles["Subtitle"], "Arial", 14, False, "425563")
set_font(styles["Heading 1"], "Arial", 19, True, "000000")
styles["Heading 1"].paragraph_format.space_before = Pt(18)
styles["Heading 1"].paragraph_format.space_after = Pt(8)
set_font(styles["Heading 2"], "Arial", 15, True, "000000")
styles["Heading 2"].paragraph_format.space_before = Pt(14)
styles["Heading 2"].paragraph_format.space_after = Pt(6)
set_font(styles["Heading 3"], "Arial", 12, True, "000000")
styles["Heading 3"].paragraph_format.space_before = Pt(10)
styles["Heading 3"].paragraph_format.space_after = Pt(4)
table_style = add_table_style(styles)

header = section.header
p = header.paragraphs[0]
p.text = "AARHUS TECH  |  Lokal undervisningsplan"
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for run in p.runs:
    run.font.name = "Arial"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string("425563")

footer = section.footer
p = footer.paragraphs[0]
p.text = "Data- og kommunikationsuddannelsen"
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
for run in p.runs:
    run.font.name = "Arial"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string("425563")

doc.save(OUTPUT)
normalize_bullets(OUTPUT)
print(OUTPUT)
