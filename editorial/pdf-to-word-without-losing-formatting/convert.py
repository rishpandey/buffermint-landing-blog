#!/usr/bin/env python3
"""Convert every corpus PDF to .docx with LibreOffice and pdf2docx, and OCR the scans first with Tesseract.

Usage: convert.py <corpus dir> <out dir>
Writes <out>/<converter>/<name>.docx and <out>/times.json (seconds per conversion).
Scans are converted twice: as they are (no text layer), and as <name>-ocr after
`tesseract <page> - pdf` made a searchable PDF (the image with an invisible text layer).
"""
import json, os, subprocess, sys, time, tempfile, shutil


LO = os.environ.get('LO_BIN', 'soffice')  # soffice.bin of The Document Foundation's own build (26.8.4)
PROFILE = tempfile.mkdtemp()


def lo(pdf, out):
    # Writer's PDF import: what "Open with LibreOffice Writer" and Save as Word do.
    # The Ubuntu 26.04 package (26.2.6) refused every PDF ("source file could not be loaded"), so we ran
    # TDF's 26.8.4 .deb build, unpacked; its first start only builds the profile and exits 81, so retry once.
    d = tempfile.mkdtemp()
    for _ in range(2):
        r = subprocess.run([LO, f'-env:UserInstallation=file://{PROFILE}/profile', '--headless', '--infilter=writer_pdf_import',
                            '--convert-to', 'docx:MS Word 2007 XML', '--outdir', d, os.path.abspath(pdf)], capture_output=True, timeout=600)
        if r.returncode != 81:
            break
    got = os.path.join(d, os.path.basename(pdf)[:-4] + '.docx')
    if not os.path.exists(got):
        shutil.rmtree(d)
        msg = (r.stderr or r.stdout or b'').decode(errors='replace').strip()[-300:]
        raise RuntimeError(f'LibreOffice ({LO}) wrote no .docx, exit {r.returncode}: {msg}')
    shutil.move(got, out); shutil.rmtree(d)


def p2d(pdf, out):
    from pdf2docx import Converter
    c = Converter(pdf); c.convert(out); c.close()


def ocr(pdf, out):
    """Tesseract 5 on each page image at 300 dpi, pages joined into one searchable PDF."""
    import fitz
    d = tempfile.mkdtemp(); src = fitz.open(pdf); parts = []
    for i, page in enumerate(src):
        png = os.path.join(d, f'p{i}.png'); page.get_pixmap(dpi=300).save(png)
        base = os.path.join(d, f'p{i}')
        subprocess.run(['tesseract', png, base, '-l', 'eng', 'pdf'], check=True, capture_output=True, timeout=600)
        parts.append(base + '.pdf')
    dst = fitz.open()
    for p in parts:
        dst.insert_pdf(fitz.open(p))
    dst.save(out); shutil.rmtree(d)


def main():
    corpus, out = sys.argv[1], sys.argv[2]
    man = json.load(open(os.path.join(corpus, 'manifest.json')))
    for c in ['libreoffice', 'pdf2docx']:
        os.makedirs(os.path.join(out, c), exist_ok=True)
    os.makedirs(os.path.join(out, 'ocr'), exist_ok=True)
    times = {}
    jobs = []
    for m in man:
        pdf = os.path.join(corpus, m['name'] + '.pdf')
        jobs.append((m['name'], pdf))
        if m['kind'] == 'scan':
            o = os.path.join(out, 'ocr', m['name'] + '-ocr.pdf')
            if os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(pdf):  # redo OCR when the scan was rebuilt
                jobs.append((m['name'] + '-ocr', o)); continue
            t = time.time(); ocr(pdf, o); times[f"ocr/{m['name']}"] = round(time.time() - t, 2)
            jobs.append((m['name'] + '-ocr', o))
    only = os.environ.get('ONLY')
    times_path = os.path.join(out, 'times.json')
    if os.path.exists(times_path):
        times = {**json.load(open(times_path)), **times}
    for name, pdf in jobs:
        for c, fn in [('libreoffice', lo), ('pdf2docx', p2d)]:
            if only and c != only:
                continue
            o = os.path.join(out, c, name + '.docx'); t = time.time()
            if os.path.exists(o):
                os.remove(o)  # a failed rerun must not leave the last run's file to be scored
            try:
                fn(pdf, o); times[f'{c}/{name}'] = round(time.time() - t, 2)
            except Exception as e:
                times[f'{c}/{name}'] = 'error: ' + str(e)[:200]
            print(c, name, times[f'{c}/{name}'], flush=True)
    json.dump(times, open(os.path.join(out, 'times.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
