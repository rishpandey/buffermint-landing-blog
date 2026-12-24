#!/usr/bin/env python3
"""Build the test corpus: Word documents with a known structure, exported to PDF by LibreOffice.

Every source is written with python-docx, so we know exactly what it holds (headings, bold and
italic phrases, lists, tables, a merged cell, an image, a link, a header and footer, two columns).
That list is saved next to each PDF as <name>.truth.json and is what score.py compares against.

Usage: gen.py <prose.txt> <outdir>
  prose.txt = Project Gutenberg eBook #1404 (The Federalist Papers, public domain).
Three variants of each layout, one per font (Liberation Serif, Carlito, DejaVu Sans), each with
different paragraphs. Scans: each report rendered to 200 dpi greyscale with a slight skew and noise.
"""
import json, os, random, re, subprocess, sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor
from PIL import Image, ImageDraw, ImageFilter

FONTS = ['Liberation Serif', 'Carlito', 'DejaVu Sans']
LINK = 'https://www.gutenberg.org/ebooks/1404'


def prose(path):
    t = open(path, encoding='utf-8').read()
    t = t[t.index('FEDERALIST No. 1'):t.index('*** END OF THE PROJECT GUTENBERG')]
    paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
    # plain sentences only: 300-700 characters, no all-caps lines, no brackets or footnote marks
    return [p for p in paras if 300 <= len(p) <= 700 and not re.search(r'[\[\]_*|{}]|FEDERALIST|PUBLIUS', p)]


def words(s):
    return re.findall(r'[a-z0-9]+', s.lower())


def set_font(doc, font):
    for name in ['Normal', 'Heading 1', 'Heading 2', 'Title', 'List Bullet', 'List Number']:
        st = doc.styles[name]
        st.font.name = font
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ['w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia']:
            rf.set(qn(a), font)
        for a in ['w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme']:
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        if name.startswith('Heading') or name == 'Title':
            st.font.color.rgb = RGBColor(0, 0, 0)
    doc.styles['Normal'].font.size = Pt(11)


def add_link(par, text, url):
    rid = par.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid)
    r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
    u = OxmlElement('w:u'); u.set(qn('w:val'), 'single'); rpr.append(u)
    c = OxmlElement('w:color'); c.set(qn('w:val'), '0563C1'); rpr.append(c)
    r.append(rpr); t = OxmlElement('w:t'); t.text = text; r.append(t); h.append(r); par._p.append(h)


def add_page_field(par):
    for kind, txt in [('begin', None), (None, 'PAGE'), ('end', None)]:
        r = OxmlElement('w:r')
        if kind:
            f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), kind); r.append(f)
        else:
            it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r.append(it)
        par._p.append(r)


class Truth:
    def __init__(self, kind, font):
        self.d = {'kind': kind, 'font': font, 'headings': [], 'paragraphs': [], 'bold': [], 'italic': [],
                  'bullets': [], 'numbered': [], 'tables': [], 'merged': 0, 'images': 0, 'links': [],
                  'header': None, 'footer_page_numbers': False, 'columns': 1, 'body_order': []}

    def text(self, s):
        self.d['body_order'].append(s)


def para_with_marks(doc, truth, text, rng, bold=1, italic=1):
    """A body paragraph with `bold` bold phrases and `italic` italic phrases (3-word spans)."""
    ws = text.split(' ')
    spans = {}
    picks = rng.sample(range(2, max(3, len(ws) - 4)), bold + italic) if len(ws) > 12 else []
    picks.sort()
    last = -10
    chosen = []
    for p in picks:
        if p - last >= 5:
            chosen.append(p); last = p
    for i, p in enumerate(chosen):
        spans[p] = 'b' if i < bold else 'i'
    par = doc.add_paragraph()
    i = 0
    buf = []
    while i < len(ws):
        if i in spans:
            if buf:
                par.add_run(' '.join(buf) + ' '); buf = []
            phrase = ' '.join(ws[i:i + 3])
            run = par.add_run(phrase)
            if spans[i] == 'b':
                run.bold = True; truth.d['bold'].append(phrase)
            else:
                run.italic = True; truth.d['italic'].append(phrase)
            if i + 3 < len(ws):
                par.add_run(' ')
            i += 3
        else:
            buf.append(ws[i]); i += 1
    if buf:
        par.add_run(' '.join(buf))
    truth.d['paragraphs'].append(text)
    truth.text(text)
    return par


def heading(doc, truth, text, level):
    doc.add_heading(text, level)
    truth.d['headings'].append({'text': text, 'level': level})
    truth.text(text)


def table(doc, truth, rows, style='Table Grid', merge_first_row=False):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    if style:
        t.style = style
    for ri, r in enumerate(rows):
        for ci, c in enumerate(r):
            if c is None:
                continue
            t.cell(ri, ci).text = c
    if merge_first_row:
        a = t.cell(0, 0).merge(t.cell(0, len(rows[0]) - 1)); a.text = rows[0][0]
        truth.d['merged'] += 1
    truth.d['tables'].append({'cells': rows, 'ruled': bool(style), 'merged_first_row': merge_first_row})
    for r in rows:
        for c in r:
            if c:
                truth.text(c)
    return t


def chart_png(path, seed):
    rng = random.Random(seed)
    im = Image.new('RGB', (900, 450), 'white'); d = ImageDraw.Draw(im)
    for i in range(8):
        h = rng.randint(60, 380)
        d.rectangle([60 + i * 100, 420 - h, 130 + i * 100, 420], fill=(30 + i * 25, 90, 160))
    d.line([40, 420, 880, 420], fill='black', width=3)
    im.save(path)


def report(out, font, paras, seed):
    rng = random.Random(seed)
    doc = Document(); set_font(doc, font); tr = Truth('report', font)
    sec = doc.sections[0]
    sec.header.paragraphs[0].text = f'Annual review {2020 + seed}'
    tr.d['header'] = f'Annual review {2020 + seed}'
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fp.add_run('Page '); add_page_field(fp)
    tr.d['footer_page_numbers'] = True
    it = iter(paras)
    heading(doc, tr, f'Review of the year {2020 + seed}', 1)
    para_with_marks(doc, tr, next(it), rng)
    for s in range(3):
        heading(doc, tr, f'{s + 1}. ' + ['Background', 'Findings', 'Recommendations'][s], 1)
        for sub in range(2):
            heading(doc, tr, f'{s + 1}.{sub + 1} ' + ['Scope', 'Method', 'Results', 'Costs', 'Next steps', 'Risks'][s * 2 + sub], 2)
            para_with_marks(doc, tr, next(it), rng)
            para_with_marks(doc, tr, next(it), rng, bold=0, italic=1)
        if s == 0:
            items = [' '.join(words(next(it))[:7]).capitalize() for _ in range(4)]
            for x in items:
                doc.add_paragraph(x, style='List Bullet'); tr.d['bullets'].append(x); tr.text(x)
            p = doc.add_paragraph('The full text is at '); add_link(p, 'Project Gutenberg', LINK); p.add_run('.')
            tr.d['links'].append({'text': 'Project Gutenberg', 'url': LINK}); tr.text('The full text is at Project Gutenberg.')
        if s == 1:
            png = out + '.chart.png'; chart_png(png, seed); doc.add_picture(png, width=Cm(14)); os.remove(png)
            tr.d['images'] += 1
            rows = [['Region', 'Q1', 'Q2', 'Q3', 'Q4']] + [[r] + [str(rng.randint(100, 999)) for _ in range(4)] for r in ['North', 'South', 'East', 'West']]
            table(doc, tr, rows)
        if s == 2:
            items = [' '.join(words(next(it))[:6]).capitalize() for _ in range(3)]
            for x in items:
                doc.add_paragraph(x, style='List Number'); tr.d['numbered'].append(x); tr.text(x)
    return doc, tr


def tables_doc(out, font, paras, seed):
    rng = random.Random(seed)
    doc = Document(); set_font(doc, font); tr = Truth('tables', font)
    it = iter(paras)
    heading(doc, tr, f'Statement {1000 + seed}', 1)
    para_with_marks(doc, tr, next(it), rng, bold=1, italic=0)
    table(doc, tr, [['Account', f'00{seed}-{rng.randint(10000, 99999)}'], ['Period', f'1 to 31 March {2020 + seed}'], ['Currency', 'USD']])
    heading(doc, tr, 'Transactions', 2)
    bal = rng.randint(1000, 9000) + 0.0
    rows = [['Date', 'Description', 'Debit', 'Credit', 'Balance']]
    for d in range(1, 31):
        desc = ' '.join(words(rng.choice(paras))[:3]).capitalize()
        amt = round(rng.uniform(5, 900), 2)
        deb = rng.random() < 0.7
        bal = round(bal - amt if deb else bal + amt, 2)
        rows.append([f'{d:02d} Mar', desc, f'{amt:,.2f}' if deb else '', '' if deb else f'{amt:,.2f}', f'{bal:,.2f}'])
    table(doc, tr, rows)
    heading(doc, tr, 'Summary by category', 2)
    rows = [['Spending by category', None, None]] + [['Category', 'Count', 'Total']] + [[c, str(rng.randint(1, 12)), f'{rng.uniform(50, 3000):,.2f}'] for c in ['Travel', 'Office', 'Software', 'Meals', 'Other']]
    table(doc, tr, rows, merge_first_row=True)
    heading(doc, tr, 'Fees', 2)
    para_with_marks(doc, tr, next(it), rng, bold=0, italic=1)
    # a borderless table: columns lined up with no rules, as many statements and invoices print them
    rows = [['Fee', 'Rate', 'Charged']] + [[f, f'{rng.uniform(0.5, 3):.2f}%', f'{rng.uniform(1, 60):,.2f}'] for f in ['Card', 'Transfer', 'Exchange', 'Late payment']]
    table(doc, tr, rows, style=None)
    return doc, tr


def columns_doc(out, font, paras, seed):
    rng = random.Random(seed)
    doc = Document(); set_font(doc, font); tr = Truth('columns', font)
    it = iter(paras)
    heading(doc, tr, f'Newsletter, issue {seed + 10}', 1)
    para_with_marks(doc, tr, next(it), rng, bold=1, italic=0)
    sec = doc.add_section(WD_SECTION.CONTINUOUS)
    cols = sec._sectPr.xpath('./w:cols')
    c = cols[0] if cols else OxmlElement('w:cols')
    c.set(qn('w:num'), '2'); c.set(qn('w:space'), '567')
    if not cols:
        sec._sectPr.append(c)
    tr.d['columns'] = 2
    for s, h in enumerate(['From the editor', 'Around the office', 'Letters', 'Coming up']):
        heading(doc, tr, h, 2)
        for _ in range(2):
            para_with_marks(doc, tr, next(it), rng)
    return doc, tr


def export(docx, pdfdir):
    # LibreOffice writes the PDF the way most people make one: File > Export as PDF
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', pdfdir, docx], check=True, capture_output=True, timeout=180)


def scan(pdf, out, seed):
    """Render each page at 200 dpi greyscale, skew 0.4-0.8 degrees, add noise: a typical office scan."""
    import fitz
    rng = random.Random(seed)
    src = fitz.open(pdf); dst = fitz.open()
    for i, page in enumerate(src):
        pix = page.get_pixmap(dpi=200, colorspace=fitz.csGRAY)
        im = Image.frombytes('L', (pix.width, pix.height), pix.samples)
        im = im.rotate(rng.choice([-1, 1]) * rng.uniform(0.4, 0.8), fillcolor=255, expand=False)
        im = Image.blend(im, Image.effect_noise(im.size, 12), 0.08)
        im = im.filter(ImageFilter.GaussianBlur(0.5))
        jp = f'{out}.p{i}.jpg'; im.save(jp, quality=80)
        p = dst.new_page(width=page.rect.width, height=page.rect.height); p.insert_image(p.rect, filename=jp); os.remove(jp)
    dst.save(out)


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    P = prose(src)
    manifest = []
    for v, font in enumerate(FONTS):
        rng = random.Random(1000 + v)
        pool = rng.sample(P, 120)  # 40 paragraphs for each layout, none shared between them
        for li, (kind, fn) in enumerate([('report', report), ('tables', tables_doc), ('columns', columns_doc)]):
            name = f'{kind}-{v + 1}'
            base = os.path.join(outdir, name)
            doc, tr = fn(base, font, pool[li * 40:(li + 1) * 40], v + 1)
            doc.save(base + '.docx'); export(base + '.docx', outdir)
            json.dump(tr.d, open(base + '.truth.json', 'w'), indent=1)
            manifest.append({'name': name, 'kind': kind, 'font': font})
            if kind == 'report':
                scan(base + '.pdf', os.path.join(outdir, f'scan-{v + 1}.pdf'), v)
                t = dict(tr.d); t['kind'] = 'scan'
                json.dump(t, open(os.path.join(outdir, f'scan-{v + 1}.truth.json'), 'w'), indent=1)
                manifest.append({'name': f'scan-{v + 1}', 'kind': 'scan', 'font': font})
    json.dump(manifest, open(os.path.join(outdir, 'manifest.json'), 'w'), indent=1)
    print(len(manifest), 'PDFs in', outdir)


if __name__ == '__main__':
    main()
