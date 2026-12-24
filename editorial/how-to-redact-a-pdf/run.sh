#!/usr/bin/env bash
# Rerun the whole test (2026-12-25 on buffermint-vps, Ubuntu 26.04):
#   python venv with PyMuPDF 2.3, python-docx 1.2.0; LibreOffice 26.2.6.3 (Ubuntu package) for the Word-to-PDF export;
#   poppler 26.01 (pdftotext, pdftocairo), Ghostscript 10.06.0; Node 20 + Playwright for ours.mjs (buffermint.com/tools/pdf/redact-pdf/).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${WORK:-$here/work}   # outside git: the redacted PDFs and the venv
python=${PYTHON:-$work/venv/bin/python}
export TMPDIR=/tmp   # Ghostscript can't write its temp file under the lane's TMPDIR
mkdir -p "$work" && cd "$work"
python=$(command -v "$python" || true)
if [ -z "$python" ] || ! "$python" -c 'import pymupdf, docx' 2>/dev/null; then   # missing, or half-installed by a failed run
  [ -x "$work/venv/bin/python" ] || python3 -m venv "$work/venv"
  "$work/venv/bin/pip" install -q "pymupdf==2.3.*" "python-docx==1.2.0"
  python=$work/venv/bin/python
fi
# ours.mjs drives the live tool with Playwright, looked up from here ($work)
if [ ! -d node_modules/playwright ]; then npm install --no-save --silent playwright && npx playwright install chromium; fi
"$python" "$here/gen.py" corpus
"$python" "$here/methods.py" corpus out
# our workspace runs browser jobs one at a time through bin/one-chrome; elsewhere run node directly
chrome=$here/../../../bin/one-chrome
if [ -x "$chrome" ]; then "$chrome" node "$here/ours.mjs" corpus out; else node "$here/ours.mjs" corpus out; fi
"$python" "$here/measure.py" corpus out | tee out/table.md
"$python" "$here/gap.py" corpus out | tee out/gap.json
cp out/results.json out/table.md out/gap.json out/methods.json out/ours.json "$here/results/"
cp corpus/original.pdf "$here/results/test-letter.pdf"
