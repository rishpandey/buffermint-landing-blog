#!/usr/bin/env python3
"""How many pages is 1,000 words? Typeset three 1,000-word texts 48 ways and measure.

Usage (from this folder):
  python3 -I pages.py cut <gutenberg-dir>    # writes texts/*.txt (exactly 1,000 words each)
  python3 -I pages.py run                    # writes build/*.fodt, build/*.pdf, results.csv
  python3 -I pages.py summary                # prints the post's figures from results.csv alone
  python3 -I test_pages.py                   # tests the arithmetic against the committed results.csv

Needs LibreOffice (soffice), poppler-utils (pdfinfo, pdftotext) and the fonts Liberation Serif,
Liberation Sans, Carlito and Caladea. The matrix is 4 fonts x 2 sizes x 3 line spacings x 2 paper
sizes = 48 setups per text, plus three presets (MLA, APA student paper, and the Normal style of
Word 2013-2021 in Carlito), all with 1-inch margins.

Pages are measured, not counted: full pages before the last one, plus how far down the text area
the last line ends (from pdftotext -bbox-layout). So 3.42 means three full pages and 42% of a fourth.
"""
import csv, os, re, subprocess, sys, shutil
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TEXTS = {
    # name: (Gutenberg ebook number, a line the excerpt starts at, what kind of text)
    'novel': (1342, 'It is a truth universally acknowledged', 'Pride and Prejudice, ch. 1-2: dialogue, many short paragraphs'),
    'essay': (71, 'I heartily accept the motto', 'Civil Disobedience: argued prose, long paragraphs'),
    'science': (1228, 'When we look to the individuals of the same variety', 'On the Origin of Species, ch. 1: dense technical prose'),
}
WORDS = 1000
FONTS = {'times': 'Liberation Serif', 'arial': 'Liberation Sans', 'calibri': 'Carlito', 'cambria': 'Caladea'}
SIZES = [11, 12]
SPACINGS = [1.0, 1.5, 2.0]
PAPERS = {'letter': (8.5, 11.0), 'a4': (210 / 25.4, 297 / 25.4)}
MARGIN = 1.0  # inch, all sides (Word's default and the MLA/APA rule)


def words(s):
    return s.split()  # whitespace-separated, as Word and Google Docs count


def cut(gdir):
    os.makedirs(os.path.join(HERE, 'texts'), exist_ok=True)
    for name, (num, start, _) in TEXTS.items():
        raw = open(os.path.join(gdir, f'pg{num}.txt'), encoding='utf-8').read()
        raw = raw[raw.index(start):]
        raw = re.sub(r'\[Illustration:.*?\]\]|\[Illustration[^\]]*\]', '', raw, flags=re.S)
        paras, out, n = [p for p in re.split(r'\n\s*\n', raw)], [], 0
        for p in paras:
            p = ' '.join(p.split()).replace('_', '')
            if not p or re.fullmatch(r'(CHAPTER|Chapter) [IVXLC]+\.?\]?', p) or p.startswith('['):
                continue  # chapter headings and notes are not body text
            w = words(p)
            if n + len(w) >= WORDS:
                out.append(' '.join(w[:WORDS - n]))
                break
            out.append(p)
            n += len(w)
        text = '\n'.join(out)
        assert len(words(text)) == WORDS, (name, len(words(text)))
        open(os.path.join(HERE, 'texts', f'{name}.txt'), 'w', encoding='utf-8').write(text + '\n')
        print(name, 'paragraphs', len(out), 'chars/word', round(sum(len(x) for x in words(text)) / WORDS, 2))


def fodt(paras, font, size, spacing, paper, indent=0.5, after_pt=0, head=(), title=None, title_page=False):
    w, h = PAPERS[paper]
    pct = f'{round(spacing * 100)}%'
    body = []
    if title_page:  # APA 7 student title page: title bold, centred, then the page break
        body.append(f'<text:p text:style-name="TitleBold">{escape(title)}</text:p>')
        body.append('<text:p text:style-name="Break"/>')
        body.append(f'<text:p text:style-name="TitleBold">{escape(title)}</text:p>')
    else:
        body += [f'<text:p text:style-name="Plain">{escape(x)}</text:p>' for x in head]
        if title:
            body.append(f'<text:p text:style-name="Title">{escape(title)}</text:p>')
    body += [f'<text:p text:style-name="Body">{escape(p)}</text:p>' for p in paras]
    para = (f'fo:line-height="{pct}" fo:margin-top="0in" fo:margin-bottom="{after_pt}pt" '
            f'fo:widows="2" fo:orphans="2" fo:hyphenation-ladder-count="no-limit"')
    text = f'style:font-name="F" fo:font-size="{size}pt" fo:hyphenate="false" fo:language="en" fo:country="US"'
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
 xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0" office:version="1.3" office:mimetype="application/vnd.oasis.opendocument.text">
<office:font-face-decls><style:font-face style:name="F" svg:font-family="'{font}'"/></office:font-face-decls>
<office:styles>
 <style:default-style style:family="paragraph"><style:paragraph-properties {para}/><style:text-properties {text}/></style:default-style>
 <style:style style:name="Plain" style:family="paragraph"><style:paragraph-properties fo:text-indent="0in"/></style:style>
 <style:style style:name="Body" style:family="paragraph"><style:paragraph-properties fo:text-indent="{indent}in" fo:text-align="start"/></style:style>
 <style:style style:name="Title" style:family="paragraph"><style:paragraph-properties fo:text-align="center"/></style:style>
 <style:style style:name="TitleBold" style:family="paragraph"><style:paragraph-properties fo:text-align="center"/><style:text-properties fo:font-weight="bold"/></style:style>
 <style:style style:name="Break" style:family="paragraph"><style:paragraph-properties fo:break-after="page"/></style:style>
</office:styles>
<office:automatic-styles><style:page-layout style:name="PL"><style:page-layout-properties fo:page-width="{w:.4f}in" fo:page-height="{h:.4f}in"
 fo:margin-top="{MARGIN}in" fo:margin-bottom="{MARGIN}in" fo:margin-left="{MARGIN}in" fo:margin-right="{MARGIN}in"/></style:page-layout></office:automatic-styles>
<office:master-styles><style:master-page style:name="Standard" style:page-layout-name="PL"/></office:master-styles>
<office:body><office:text>
{chr(10).join(body)}
</office:text></office:body></office:document>
'''


def setups():
    for f in FONTS:
        for s in SIZES:
            for sp in SPACINGS:
                for pa in PAPERS:
                    yield f'{f}-{s}-{sp}-{pa}', dict(font=f, size=s, spacing=sp, paper=pa)
    # MLA 9: 12 pt Times, double, 1-inch margins, four-line heading and a centred title, no title page.
    yield 'mla', dict(font='times', size=12, spacing=2.0, paper='letter',
                      head=('Student Name', 'Instructor Name', 'Course 101', '4 December 2026'), title='Title of the Paper')
    # APA 7 student paper: 12 pt Times, double, title page, bold centred title above the text.
    yield 'apa', dict(font='times', size=12, spacing=2.0, paper='letter', title='Title of the Paper', title_page=True)
    # Word 2013-2021 Normal style: Calibri 11, multiple 1.08, 8 pt after, no first-line indent.
    yield 'word2013', dict(font='calibri', size=11, spacing=1.08, paper='letter', indent=0, after_pt=8)


LINE_BOTTOM = re.compile(r'<line xMin="[\d.]+" yMin="[\d.]+" xMax="[\d.]+" yMax="([\d.]+)"')


def measured_pages(pages, line_bottoms, paper):
    """Full pages before the last, plus the share of the last page's text area above its lowest line (points)."""
    if pages < 1 or not line_bottoms:
        raise ValueError(f'no text on the last of {pages} pages')
    h = PAPERS[paper][1]
    top, area = MARGIN * 72, (h - 2 * MARGIN) * 72
    return round(pages - 1 + min(1.0, max(0.0, (max(line_bottoms) - top) / area)), 3)


def bbox(pdf, page):
    return subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l', str(page), pdf, '-'],
                          capture_output=True, text=True).stdout


def measure(pdf, paper):
    info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    last = pages
    while last > 1 and not LINE_BOTTOM.search(bbox(pdf, last)):
        last -= 1  # an empty trailing page (a spilled paragraph gap) is not text
    m = measured_pages(last, [float(y) for y in LINE_BOTTOM.findall(bbox(pdf, last))], paper)
    got = len(subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout.split())
    # lines and words on page 1 (a full page of body text in the plain setups)
    p1 = bbox(pdf, 1)
    return pages, m, got, p1.count('<line '), p1.count('<word ')


def tool_estimate(font, size, spacing, paper, n=WORDS):
    """The formula in buffermint.com/tools/education/words-to-pages/ (src/education/words-to-pages.html, 2026-10-20)."""
    base = {'arial': 500, 'times': 560, 'calibri': 580}.get(font)
    if base is None:
        return ''
    per = base * (12 / size) ** 2 / spacing * (1.02 if paper == 'a4' else 1)
    return round(n / per, 3)


def fc_match(family):
    return subprocess.run(['fc-match', '-f', '%{family}', family], capture_output=True, text=True).stdout


def missing_fonts(match=fc_match):
    """Families in FONTS that fontconfig would swap for another font (LibreOffice substitutes silently)."""
    return [f for f in FONTS.values() if f.lower() not in match(f).lower()]


def run():
    gone = missing_fonts()
    if gone:
        sys.exit(f'missing fonts (LibreOffice would substitute and change every figure): {", ".join(gone)}')
    build = os.path.join(HERE, 'build')
    shutil.rmtree(build, ignore_errors=True)
    os.makedirs(build)
    texts = {n: open(os.path.join(HERE, 'texts', f'{n}.txt'), encoding='utf-8').read().split('\n') for n in TEXTS}
    jobs = []
    for tname, paras in texts.items():
        paras = [p for p in paras if p]
        for sid, cfg in setups():
            c = dict(cfg)
            font = FONTS[c.pop('font')]
            path = os.path.join(build, f'{tname}--{sid}.fodt')
            open(path, 'w', encoding='utf-8').write(fodt(paras, font, **c))
            jobs.append((tname, sid, cfg, path))
    profile = os.path.join(build, 'lo-profile')
    subprocess.run(['soffice', f'-env:UserInstallation=file://{profile}', '--headless', '--convert-to', 'pdf',
                    '--outdir', build] + [j[3] for j in jobs], check=True, capture_output=True)
    rows = []
    for tname, sid, cfg, path in jobs:
        pdf = path[:-5] + '.pdf'
        pages, measured, got, lines1, words1 = measure(pdf, cfg['paper'])
        est = tool_estimate(cfg['font'], cfg['size'], cfg['spacing'], cfg['paper']) if '-' in sid else ''
        rows.append(dict(text=tname, setup=sid, font=cfg['font'], size=cfg['size'], spacing=cfg['spacing'],
                         paper=cfg['paper'], pdf_pages=pages, measured_pages=measured, words_in_pdf=got,
                         lines_page1=lines1, words_page1=words1, tool_estimate=est))
    with open(os.path.join(HERE, 'results.csv'), 'w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    print(len(rows), 'PDFs measured -> results.csv')


def summary():
    """Print the figures the post quotes, from results.csv."""
    rows = list(csv.DictReader(open(os.path.join(HERE, 'results.csv'))))
    for r in rows:
        r['m'] = float(r['measured_pages'])
    grid = [r for r in rows if '-' in r['setup']]
    get = lambda t, f, s, sp, pa: next(r['m'] for r in grid if (r['text'], r['font'], r['size'], r['spacing'], r['paper']) == (t, f, s, sp, pa))
    lo, hi = min(grid, key=lambda r: r['m']), max(grid, key=lambda r: r['m'])
    print(f'grid: {len(grid)} PDFs, {lo["m"]} ({lo["text"]} {lo["setup"]}) to {hi["m"]} ({hi["text"]} {hi["setup"]})')
    combos = [(f, s, sp, pa) for f in FONTS for s in map(str, SIZES) for sp in map(str, SPACINGS) for pa in PAPERS]
    ratio = lambda pairs: (round(min(a / b for a, b in pairs), 3), round(sum(a / b for a, b in pairs) / len(pairs), 3), round(max(a / b for a, b in pairs), 3))
    print('double / single (min, mean, max):', ratio([(get(t, f, s, '2.0', pa), get(t, f, s, '1.0', pa)) for t in TEXTS for f in FONTS for s in map(str, SIZES) for pa in PAPERS]))
    print('12 pt / 11 pt:', ratio([(get(t, f, '12', sp, pa), get(t, f, '11', sp, pa)) for t in TEXTS for f in FONTS for sp in map(str, SPACINGS) for pa in PAPERS]))
    print('letter / a4:', ratio([(get(t, f, s, sp, 'letter'), get(t, f, s, sp, 'a4')) for t in TEXTS for f in FONTS for s in map(str, SIZES) for sp in map(str, SPACINGS)]))
    fonts = [[get(t, f, s, sp, pa) for f in FONTS] for t in TEXTS for (_, s, sp, pa) in combos[:12]]
    print('widest font / narrowest font, same text and setup:', ratio([(max(x), min(x)) for x in fonts]))
    texts = [[get(t, f, s, sp, pa) for t in TEXTS] for (f, s, sp, pa) in combos]
    print('longest text / shortest text, same setup:', ratio([(max(x), min(x)) for x in texts]))
    print('novel / essay:', ratio([(get('novel', *c), get('essay', *c)) for c in combos]))
    print('\nletter, 12 pt (single | 1.5 | double) per text and font:')
    for t in TEXTS:
        for f in FONTS:
            print(f'  {t:8} {f:8}', ' | '.join(f'{get(t, f, "12", sp, "letter"):.2f}' for sp in map(str, SPACINGS)))
    print('\npresets:')
    for sid in ('mla', 'apa', 'word2013'):
        print(f'  {sid:12}', '  '.join(f'{t} {next(r["m"] for r in rows if r["text"] == t and r["setup"] == sid):.2f}' for t in TEXTS),
              f'(pdf pages: {"/".join(next(r["pdf_pages"] for r in rows if r["text"] == t and r["setup"] == sid) for t in TEXTS)})')
    est = [r for r in grid if r['tool_estimate']]
    for t in TEXTS:
        e = [(float(r['tool_estimate']) - r['m']) / r['m'] for r in est if r['text'] == t]
        print(f'tool error, {t}: mean {100 * sum(e) / len(e):+.1f}%, range {100 * min(e):+.1f}% to {100 * max(e):+.1f}% ({len(e)} setups)')
    for f in ('times', 'arial', 'calibri'):
        e = [(float(r['tool_estimate']) - r['m']) / r['m'] for r in est if r['font'] == f]
        print(f'tool error, {f}: mean {100 * sum(e) / len(e):+.1f}%')
    e = [abs(float(r['tool_estimate']) - r['m']) / r['m'] for r in est]
    print(f'tool mean absolute error: {100 * sum(e) / len(e):.1f}% over {len(e)} setups')
    print('\n12 pt single, letter, page 1: lines on the page, words per line (pdftotext words / lines)')
    for t in TEXTS:
        out = []
        for f in FONTS:
            r = next(r for r in grid if r['setup'] == f'{f}-12-1.0-letter' and r['text'] == t)
            lines = int(r['lines_page1'])
            out.append(f'{f} {lines} lines x {int(r["words_page1"]) / lines:.1f}')
        print(f'  {t:8}', '  '.join(out))
    print('\naverage words per page (1,000 / measured pages), 12 pt letter:')
    for t in TEXTS:
        for sp in map(str, SPACINGS):
            print(f'  {t:8} {sp}:', '  '.join(f'{f} {round(WORDS / get(t, f, "12", sp, "letter"))}' for f in FONTS))


if __name__ == '__main__':
    {'cut': lambda: cut(sys.argv[2]), 'run': run, 'summary': summary}[sys.argv[1]]()
