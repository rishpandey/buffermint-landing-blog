"""Make the test document: a two-page letter with a planted name and account number, as Word files and PDFs.

Usage: python gen.py <out dir>
Writes three .docx files and their PDFs (LibreOffice export with comments as PDF annotations):
  original.docx/.pdf   the letter as written
  highlight.docx/.pdf  every visible copy of the secrets given a black highlight (a "redaction" done in Word)
  whitetext.docx/.pdf  every visible copy of the secrets set in white type
The secrets are visible 6 times (heading, 4 in the body, the e-mail address) and sit in 4 places nobody sees on the page:
the document title (Info and XMP), the bookmark made from the heading, a reviewer's comment, and the mailto: link.
"""
import json
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_BREAK, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

NAME = "Marguerite Okonkwo-Vale"
ACCOUNT = "4417-2290-6631"
EMAIL = "m.okonkwo-vale@example.com"
SECRETS = [NAME, ACCOUNT, EMAIL]

# Paragraphs as lists of pieces; a piece in SECRETS is a visible copy of a secret.
BODY_1 = [
    ["Dear ", NAME, ","],
    ["Thank you for your letter about account ", ACCOUNT,
     " and the disputed charges on it. We have reviewed the statements for the twelve months before your complaint and the notes of the two calls you made to our service team."],
    ["Our review found that four payments were taken after you had asked for the arrangement to end. We are sorry that this happened and that it took more than one call to put right. "
     "The amounts, the dates they were taken and the interest added to them are listed in the schedule on the next page."],
    ["We will refund the four payments in full, with the interest charged on them and a further sum for the inconvenience. "
     "The total will be paid into account ", ACCOUNT, " within ten working days of the date you accept this offer."],
    ["If you have questions about the figures, write to the case handler named below, or reply to ", EMAIL,
     ", which we will keep open for this case until it is closed."],
]
BODY_2 = [
    ["The payments below were taken between March and June. Each was collected on the first working day of the month, "
     "after the instruction to stop had been recorded on our system. The interest is the rate that applied to the account at the time, "
     "worked out for each day from the payment to the date of this letter."],
    ["Payment 1, 3 March: 84.20. Payment 2, 1 April: 84.20. Payment 3, 1 May: 91.60. Payment 4, 2 June: 91.60. "
     "Interest on the four payments: 12.47. Sum for inconvenience: 150.00. Total to be refunded: 514.07."],
    ["To accept, sign and return the enclosed form, or confirm by e-mail from the address we hold for ", NAME,
     ". This offer stays open for 28 days. If you do not accept it, you may refer the complaint to the ombudsman within six months of this letter."],
    ["Yours sincerely,"],
    ["Case handler, customer relations"],
]
FILLER = (
    "This letter sets out our final response to your complaint. It explains what we looked at, what we found, what we will do "
    "to put things right and what you can do if you are not satisfied with this answer. Please keep it with your records."
)


def hide(run, style):
    if style == "highlight":
        run.font.highlight_color = WD_COLOR_INDEX.BLACK
    elif style == "whitetext":
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)


def add_link(par, url, text, style):
    """A real hyperlink run (python-docx has no API for it)."""
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    if style == "highlight":
        h = OxmlElement("w:highlight")
        h.set(qn("w:val"), "black")
        rpr.append(h)
    elif style == "whitetext":
        c = OxmlElement("w:color")
        c.set(qn("w:val"), "FFFFFF")
        rpr.append(c)
    else:
        c = OxmlElement("w:color")
        c.set(qn("w:val"), "0563C1")
        rpr.append(c)
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rpr.append(u)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    r.append(t)
    link.append(r)
    par._p.append(link)


def write_par(doc, pieces, style):
    par = doc.add_paragraph()
    runs = []
    for piece in pieces:
        if piece == EMAIL:
            add_link(par, "mailto:" + EMAIL, EMAIL, style)
            continue
        run = par.add_run(piece)
        if piece in SECRETS:
            hide(run, style)
        runs.append(run)
    return par, runs


def build(style):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Liberation Serif"
    st.font.size = Pt(12)
    doc.core_properties.title = f"Final response: {NAME}, account {ACCOUNT}"
    doc.core_properties.author = "Customer relations"
    h = doc.add_heading(level=1)
    h.add_run("Final response to the complaint of ")
    hide(h.add_run(NAME), style)
    doc.add_paragraph(FILLER)
    first = None
    for pieces in BODY_1:
        par, runs = write_par(doc, pieces, style)
        if pieces and ACCOUNT in pieces and first is None:
            first = runs
    # a reviewer's comment on the first account-number paragraph, as Word's Review > New Comment makes
    doc.add_comment(first, text=f"Checked {ACCOUNT} against the ledger; refund approved.", author="Reviewer", initials="RV")
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_heading("Schedule of payments", level=2)
    for pieces in BODY_2:
        write_par(doc, pieces, style)
    return doc


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    opts = json.dumps({"ExportNotes": {"type": "boolean", "value": "true"},
                       "ExportBookmarks": {"type": "boolean", "value": "true"},
                       "UseTaggedPDF": {"type": "boolean", "value": "true"}})
    for style in ("original", "highlight", "whitetext"):
        build(style).save(out / f"{style}.docx")
        subprocess.run(["soffice", "--headless", "--convert-to", f"pdf:writer_pdf_Export:{opts}", "--outdir", str(out),
                        str(out / f"{style}.docx")], check=True, capture_output=True)
    (out / "secrets.json").write_text(json.dumps({"name": NAME, "account": ACCOUNT, "email": EMAIL}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
