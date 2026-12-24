#!/usr/bin/env bash
# Rerun the whole test (2026-12-25 on buffermint-vps, Ubuntu 26.04):
#   python venv with PyMuPDF 2.3, python-docx 1.2.0; LibreOffice 26.2.6.3 (Ubuntu package) for the Word-to-PDF export;
#   poppler 26.01 (pdftotext, pdftocairo), Ghostscript 10.06.0; Node 20 + Playwright for ours.mjs (buffermint.com/tools/pdf/redact-pdf/).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${WORK:-/home/agent/redact-study}
python=${PYTHON:-$work/venv/bin/python}
export TMPDIR=/tmp   # Ghostscript can't write its temp file under the lane's TMPDIR
mkdir -p "$work" && cd "$work"
"$python" "$here/gen.py" corpus
"$python" "$here/methods.py" corpus out
"$here/../../../bin/one-chrome" node "$here/ours.mjs" corpus out
"$python" "$here/measure.py" corpus out | tee out/table.md
"$python" "$here/gap.py" corpus out | tee out/gap.json
