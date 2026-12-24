#!/usr/bin/env bash
# Rerun the whole test (2026-12-24 on buffermint-vps, Ubuntu 26.04):
#   python venv with python-docx 1.2.0, pdf2docx 0.5.13 (PyMuPDF 2.3), Pillow 13.0.0; Tesseract 5.5.0;
#   LibreOffice 26.8.4 from The Document Foundation's .deb tarball, unpacked (LO_BIN=.../program/soffice.bin);
#   Node 20 + Playwright for ours.mjs (buffermint.com/tools/pdf/pdf-to-word/, "Editable text").
# pg1404.txt = Project Gutenberg eBook #1404, sha256 0b92fadc9d7afd767eefd27805a20e44417ff26d1fb2f964229f39dcc7b2a65d
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${WORK:-/home/agent/pdf2word-study}
python=${PYTHON:-$work/venv/bin/python}
# TDF's 26.8.4 build, unpacked; the Ubuntu package refuses every PDF import, so never fall back to it
export LO_BIN=${LO_BIN:-$work/lo/root/opt/libreoffice26.8/program/soffice.bin}
[ -x "$LO_BIN" ] || { echo "run.sh: LO_BIN $LO_BIN not found (unpack LibreOffice 26.8.4 there or set LO_BIN)" >&2; exit 1; }
"$python" "$here/gen.py" "$work/src/pg1404.txt" "$work/corpus"
"$python" -W ignore "$here/convert.py" "$work/corpus" "$work/out"
# a scan gives no file: TOOL_TIMEOUT_MS=30000 records its "No text found" status after 30 s instead of 5 minutes
(cd "$work" && TOOL_TIMEOUT_MS=30000 "$here/../../../bin/one-chrome" node "$here/ours.mjs" corpus out)
"$python" "$here/score.py" "$work/corpus" "$work/out"
"$python" "$here/summarize.py" "$work/out/results.json" "$work/out"
