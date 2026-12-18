"""Rezip an .xlsx, .docx or .pptx at full deflate (level 9). Every part keeps its exact bytes; only the ZIP
compression changes, so nothing inside the document can change.

    python3 rezip.py report.xlsx report-smaller.xlsx

We checked it on two files from the sample (au-xlsx-018, au-docx-027, 2026-12-18): LibreOffice 26.2's
CSV and text exports of the original and the rezipped file were byte-identical (same SHA-256).
"""
import sys, zipfile

src, dst = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, 'w') as out:
    for info in z.infolist():
        out.writestr(info, z.read(info), zipfile.ZIP_DEFLATED, 9)
