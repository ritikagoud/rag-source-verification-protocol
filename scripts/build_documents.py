"""Build derivative DOCX and PDF versions from the repository handbook."""
from pathlib import Path
import re

from docx import Document
from docx.shared import Inches, Pt
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from xml.sax.saxutils import escape

SOURCE = Path("docs/RAG_Source_Verification_Protocol.md")
OUT = Path("dist")
OUT.mkdir(exist_ok=True)
lines = SOURCE.read_text(encoding="utf-8").splitlines()
doc = Document()
sec = doc.sections[0]
sec.top_margin = sec.bottom_margin = Inches(0.8)
sec.left_margin = sec.right_margin = Inches(0.85)
styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10)

pdf_styles = getSampleStyleSheet()
pdf_styles.add(ParagraphStyle(name="ProtocolTitle", parent=pdf_styles["Title"], fontSize=18, leading=22, spaceAfter=14))
pdf_styles.add(ParagraphStyle(name="ProtocolHeading", parent=pdf_styles["Heading2"], fontSize=12, leading=16, spaceBefore=12, spaceAfter=6))
pdf_styles.add(ParagraphStyle(name="ProtocolBody", parent=pdf_styles["BodyText"], fontSize=9.2, leading=13.2, spaceAfter=6))
story = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    if line.startswith("# "):
        label = line[2:]
        doc.add_heading(label, 0)
        story.append(Paragraph(escape(label), pdf_styles["ProtocolTitle"]))
    elif line.startswith("## "):
        label = line[3:]
        doc.add_heading(label, 1)
        story.append(Paragraph(escape(label), pdf_styles["ProtocolHeading"]))
    else:
        doc.add_paragraph(line)
        story.append(Paragraph(escape(line), pdf_styles["ProtocolBody"]))

doc.save(OUT / "RAG_Source_Verification_Protocol.docx")
pdf = SimpleDocTemplate(str(OUT / "RAG_Source_Verification_Protocol.pdf"), pagesize=(612, 792),
                        leftMargin=50, rightMargin=50, topMargin=46, bottomMargin=46)
pdf.build(story)
print("Built PDF and DOCX derivatives")
