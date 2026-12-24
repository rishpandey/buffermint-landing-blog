"""Apply each redaction method to the test letter (our tool is run separately by ours.mjs).

Usage: python methods.py <corpus dir> <out dir>
Every method covers the same 6 visible copies of the secrets (found with PyMuPDF's search on the original, 1 pt padding).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf

BLACK = (0, 0, 0)


def boxes(doc, secrets):
    """{page number: [rects]} for every visible copy of every secret."""
    out = {}
    for page in doc:
        rs = []
        for s in secrets:
            rs += [r + (-1, -1, 1, 1) for r in page.search_for(s)]
        out[page.number] = rs
    return out


def covered(src, kind, secrets):
    doc = pymupdf.open(src)
    for pno, rs in boxes(doc, secrets).items():
        page = doc[pno]
        for r in rs:
            if kind == "drawn":  # a filled rectangle drawn into the page, like a shape tool in an editor or a Word shape
                page.draw_rect(r, color=BLACK, fill=BLACK)
            elif kind == "annot":  # a rectangle comment/markup, like a viewer's "draw rectangle" tool
                a = page.add_rect_annot(r)
                a.set_colors(stroke=BLACK, fill=BLACK)
                a.update()
            elif kind == "redact":  # a real redaction: mark, then apply (removes what lies under the box)
                page.add_redact_annot(r, fill=BLACK)
        if kind == "redact":
            page.apply_redactions()
    return doc


def main(corpus, out):
    corpus, out = Path(corpus), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    sec = json.loads((corpus / "secrets.json").read_text())
    secrets = [sec["name"], sec["account"], sec["email"]]
    orig = corpus / "original.pdf"
    log = {}

    shutil.copy(orig, out / "00-original.pdf")
    shutil.copy(corpus / "highlight.pdf", out / "01-word-black-highlight.pdf")
    shutil.copy(corpus / "whitetext.pdf", out / "02-word-white-text.pdf")
    covered(orig, "drawn", secrets).save(out / "03-drawn-rectangle.pdf", garbage=3, deflate=True)
    covered(orig, "annot", secrets).save(out / "04-rectangle-annotation.pdf", garbage=3, deflate=True)
    # "print it to PDF": two print-to-PDF engines over the annotated file (both draw the annotation into the page)
    subprocess.run(["pdftocairo", "-pdf", out / "04-rectangle-annotation.pdf", out / "05-print-to-pdf-cairo.pdf"], check=True)
    subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dPrinted", "-dPreserveAnnots=false",
                    "-sOutputFile=" + str(out / "06-print-to-pdf-ghostscript.pdf"), str(out / "04-rectangle-annotation.pdf")], check=True)
    # print as image: every page rendered at 150 dpi with the boxes, then put back together as a PDF
    src = pymupdf.open(out / "04-rectangle-annotation.pdf")
    img = pymupdf.open()
    for page in src:
        pix = page.get_pixmap(dpi=150, annots=True)
        p = img.new_page(width=page.rect.width, height=page.rect.height)
        p.insert_image(p.rect, pixmap=pix)
    img.save(out / "07-print-as-image.pdf", garbage=3, deflate=True)
    # real redaction, saved as a new file
    covered(orig, "redact", secrets).save(out / "08-redact-tool.pdf", garbage=4, deflate=True)
    # real redaction, saved over the same file with an incremental save (what "Save" does in many editors)
    inc = out / "09-redact-tool-incremental-save.pdf"
    shutil.copy(orig, inc)
    d = covered(inc, "redact", secrets)
    d.save(inc, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
    d.close()
    # real redaction plus a sanitise pass (PyMuPDF's scrub: metadata, XMP, links, hidden text, attachments ...)
    d = covered(orig, "redact", secrets)
    d.scrub()
    d.save(out / "10-redact-tool-and-sanitise.pdf", garbage=4, deflate=True)
    log["pymupdf"] = pymupdf.VersionBind
    log["boxes"] = {k: len(v) for k, v in boxes(pymupdf.open(orig), secrets).items()}
    (out / "methods.json").write_text(json.dumps(log, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
