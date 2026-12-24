"""Word-to-PDF export with LibreOffice, failing loudly when no new PDF appears.

soffice can exit 0 without writing anything (another LibreOffice instance holding the profile, say), which would leave
an older PDF from an earlier run in place to be measured as if it were new. So the old PDF is deleted first, and a
missing PDF afterwards is an error.
"""
import subprocess
from pathlib import Path


def export_pdf(docx, outdir, filt, run=subprocess.run):
    docx, outdir = Path(docx), Path(outdir)
    pdf = outdir / (docx.stem + ".pdf")
    pdf.unlink(missing_ok=True)
    run(["soffice", "--headless", "--convert-to", filt, "--outdir", str(outdir), str(docx)], check=True, capture_output=True)
    if not pdf.exists():
        raise RuntimeError(f"soffice wrote no {pdf.name} (is another LibreOffice instance running?)")
    return pdf
