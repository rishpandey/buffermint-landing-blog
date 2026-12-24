#!/usr/bin/env python3
"""Score each converted .docx against what its source document is known to hold (<name>.truth.json).

Usage: score.py <corpus dir> <out dir>   ->  <out>/results.json (one row per converter and file)

Measures, each a share from 0 to 1 unless noted:
  words      word recall (truth words found, as a multiset) and precision (output words that belong)
  order      difflib ratio of the output word sequence against the source's reading order
  paragraphs source paragraphs that come back whole inside one Word paragraph (not split at each line)
  headings   source headings that come back as Word headings (a Heading style or an outline level);
             heading_look: ... or at least as a bold or bigger line with the same text
  headings_own_line / headings_run_in  the heading's text alone in a paragraph / run into the next paragraph
  bold/italic source bold (italic) phrases found inside bold (italic) runs
  list_items_own_line  list items that come back one per paragraph (typed bullet or not)
  lists      list items that come back as real Word list items (numbering), not typed bullets
  tables     source table cells found at the same row and column in an output table row
  merged     merged cells kept as one cell spanning columns (gridSpan)
  images     pictures found / pictures in the source
  links      source links that come back as clickable links to the same URL
  header     the running header is in a Word header (1) or not (0); header_in_body = times it is body text
  page_numbers  a PAGE field in a footer
  columns    the two-column section comes back as Word columns (w:cols num=2)
  boxes      count of text boxes and frames (positioned text a user has to drag, not type into)
"""
import difflib, json, os, re, sys, zipfile
import xml.etree.ElementTree as etree  # standard library only, so the repo's check can run the tests

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W, 'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'v': 'urn:schemas-microsoft-com:vml'}
q = lambda t: '{%s}%s' % (W, t)


def words(s):
    return re.findall(r'[a-z0-9]+', s.lower())


def norm(s):
    return ' '.join(words(s))


class Docx:
    def __init__(self, path):
        z = zipfile.ZipFile(path)
        self.z = z
        self.doc = etree.fromstring(z.read('word/document.xml'))
        # a drawing is stored twice (mc:Choice for Word 2010+, mc:Fallback VML for older readers): count it once
        parent = {c: p for p in self.doc.iter() for c in p}
        for fb in self.doc.findall('.//{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback'):
            parent[fb].remove(fb)
        self.parent = {c: p for p in self.doc.iter() for c in p}
        self.styles = {}
        if 'word/styles.xml' in z.namelist():
            st = etree.fromstring(z.read('word/styles.xml'))
            for s in st.iterfind('w:style', NS):
                sid = s.get(q('styleId')); n = s.find('w:name', NS)
                ol = s.find('w:pPr/w:outlineLvl', NS)
                self.styles[sid] = {'name': (n.get(q('val')) if n is not None else sid), 'outline': ol is not None,
                                    'bold': s.find('w:rPr/w:b', NS) is not None,
                                    'size': self._sz(s.find('w:rPr/w:sz', NS))}
        rels = {}
        rp = 'word/_rels/document.xml.rels'
        if rp in z.namelist():
            for r in etree.fromstring(z.read(rp)):
                rels[r.get('Id')] = r.get('Target')
        self.rels = rels
        self.headers = [etree.fromstring(z.read(n)) for n in z.namelist() if re.match(r'word/header\d*\.xml', n)]
        self.footers = [etree.fromstring(z.read(n)) for n in z.namelist() if re.match(r'word/footer\d*\.xml', n)]
        body = self.doc.find('w:body', NS)
        # every paragraph in reading order, text boxes included (their w:p sit inside the anchor's run)
        self.paras = []
        for p in body.iter(q('p')):
            # a paragraph that holds a text box: take its own runs only; the box's paragraphs come by themselves
            txt = ''.join(t.text or '' for t in p.iterfind('.//w:r/w:t', NS) if self._owner(t) is p)
            self.paras.append((p, txt))
        self.text = '\n'.join(t for _, t in self.paras)

    @staticmethod
    def _sz(e):
        return int(e.get(q('val'))) / 2 if e is not None and e.get(q('val')) else None

    def _owner(self, t):
        # the nearest enclosing paragraph (a text box's paragraphs sit inside the anchor paragraph's run)
        e = self.parent.get(t)
        while e is not None and e.tag != q('p'):
            e = self.parent.get(e)
        return e

    def style(self, p):
        s = p.find('w:pPr/w:pStyle', NS)
        return self.styles.get(s.get(q('val')), {'name': s.get(q('val'))}) if s is not None else {}

    def is_heading(self, p):
        st = self.style(p)
        return p.find('w:pPr/w:outlineLvl', NS) is not None or st.get('outline') or str(st.get('name', '')).lower().startswith('heading')

    def runs(self, p):
        """(text, bold, italic, size) for the paragraph's own runs."""
        st = self.style(p)
        out = []
        for r in p.iterfind('.//w:r', NS):
            if self._owner(r) is not p:
                continue
            t = ''.join(x.text or '' for x in r.iterfind('w:t', NS))
            if not t:
                continue
            rpr = r.find('w:rPr', NS)
            on = lambda tag: rpr is not None and rpr.find('w:' + tag, NS) is not None and rpr.find('w:' + tag, NS).get(q('val')) not in ('0', 'false')
            b = on('b') or (st.get('bold') and not (rpr is not None and rpr.find('w:b', NS) is not None))
            size = self._sz(rpr.find('w:sz', NS)) if rpr is not None else None
            out.append((t, bool(b), on('i'), size or st.get('size')))
        return out


def frac(a, b):
    return round(a / b, 4) if b else None


def multiset_overlap(truth, got):
    from collections import Counter
    T, G = Counter(truth), Counter(got)
    hit = sum(min(T[w], G[w]) for w in T)
    return frac(hit, sum(T.values())), frac(hit, sum(G.values()))


def score(truth, path):
    d = Docx(path)
    R = {}
    body_truth = ' '.join(truth['body_order'])
    tw, gw = words(body_truth), words(d.text)
    R['words_recall'], R['words_precision'] = multiset_overlap(tw, gw)
    R['order'] = round(difflib.SequenceMatcher(None, tw, gw, autojunk=False).ratio(), 4) if gw else 0
    R['output_paragraphs'] = sum(1 for _, t in d.paras if t.strip())
    np_ = [norm(t) for _, t in d.paras]
    whole = sum(1 for s in truth['paragraphs'] if any(norm(s) in x for x in np_))
    R['paragraphs'] = frac(whole, len(truth['paragraphs']))
    # headings
    hs, hl = 0, 0
    for h in truth['headings']:
        nh = norm(h['text'])
        for p, t in d.paras:
            if norm(t) == nh:
                if d.is_heading(p):
                    hs += 1; hl += 1; break
                rs = d.runs(p)
                if rs and (all(b for _, b, _, _ in rs) or max((s or 0) for *_, s in rs) >= 13):
                    hl += 1; break
    R['headings'] = frac(hs, len(truth['headings']))
    # on a line of its own, or run into the start of the next paragraph ("1.1 Scope Notwithstanding …")
    own = sum(1 for h in truth['headings'] if any(norm(t) == norm(h['text']) for _, t in d.paras))
    run_in = sum(1 for h in truth['headings'] if not any(norm(t) == norm(h['text']) for _, t in d.paras)
                 and any(norm(t).startswith(norm(h['text']) + ' ') for _, t in d.paras))
    R['headings_own_line'] = frac(own, len(truth['headings']))
    R['headings_run_in'] = frac(run_in, len(truth['headings']))
    R['heading_look'] = frac(hl, len(truth['headings']))
    # bold / italic phrases
    for key, idx in [('bold', 1), ('italic', 2)]:
        runs_text = []
        for p, _ in d.paras:
            seq = ''.join(r[0] if r[idx] else '\u0000' for r in d.runs(p))
            runs_text.extend(norm(x) for x in seq.split('\u0000') if x.strip())
        found = sum(1 for ph in truth[key] if any(norm(ph) in x for x in runs_text))
        R[key] = frac(found, len(truth[key]))
    # lists: each item on its own line (paragraph), and whether that line is a real Word list item
    items = truth['bullets'] + truth['numbered']
    own, real = 0, 0
    for it in items:
        ni = norm(it)
        for p, t in d.paras:
            nt = norm(re.sub(r'^[\s\u2022\u00b7\uf0b7\-]*(\d+[.)])?\s*', '', t))
            if nt == ni:
                own += 1
                st = d.style(p)
                if p.find('w:pPr/w:numPr', NS) is not None or 'list' in str(st.get('name', '')).lower():
                    real += 1
                break
    R['list_items_own_line'] = frac(own, len(items)) if items else None
    R['lists'] = frac(real, len(items)) if items else None
    # tables: every output table row, in order
    rows = []
    for tbl in d.doc.iter(q('tbl')):
        for tr in tbl.iterfind('w:tr', NS):
            cells = []
            for tc in tr.iterfind('w:tc', NS):
                cells.append(norm(''.join(x.text or '' for x in tc.iter(q('t')))))
            rows.append(cells)
    R['output_tables'] = sum(1 for _ in d.doc.iter(q('tbl')))
    if truth['tables']:
        ok = n = 0
        per = []
        for t in truth['tables']:
            tok = tn = 0
            for r in t['cells']:
                want = [norm(c) if c else '' for c in r]
                if truth.get('merged') and t.get('merged_first_row') and r is t['cells'][0]:
                    want = [want[0]]
                best = max((sum(1 for i, c in enumerate(want) if c and i < len(g) and g[i] == c) for g in rows), default=0)
                tok += best; tn += sum(1 for c in want if c)
            per.append({'ruled': t['ruled'], 'merged': t['merged_first_row'], 'cells': tn, 'exact': tok})
            ok += tok; n += tn
        R['tables'] = frac(ok, n)
        R['tables_ruled'] = frac(sum(p['exact'] for p in per if p['ruled']), sum(p['cells'] for p in per if p['ruled']))
        R['tables_borderless'] = frac(sum(p['exact'] for p in per if not p['ruled']), sum(p['cells'] for p in per if not p['ruled'])) if any(not p['ruled'] for p in per) else None
    else:
        R['tables'] = None
    if truth.get('merged'):
        spans = d.doc.findall('.//w:tc/w:tcPr/w:gridSpan', NS)
        R['merged'] = frac(min(len([s for s in spans if int(s.get(q('val'), '1')) > 1]), truth['merged']), truth['merged'])
    pics = len(d.doc.findall('.//a:blip', NS)) + len(d.doc.findall('.//v:imagedata', NS))
    R['images_found'] = pics
    R['images'] = frac(min(pics, truth['images']), truth['images']) if truth['images'] else None
    if truth['links']:
        got = set()
        for h in d.doc.iter(q('hyperlink')):
            rid = h.get('{%s}id' % NS['r'])
            if rid and d.rels.get(rid):
                got.add(d.rels[rid].rstrip('/'))
        for it in d.doc.iter(q('instrText')):
            m = re.search(r'HYPERLINK\s+"([^"]+)"', it.text or '')
            if m:
                got.add(m.group(1).rstrip('/'))
        R['links'] = frac(sum(1 for l in truth['links'] if l['url'].rstrip('/') in got), len(truth['links']))
    if truth['header']:
        nh = norm(truth['header'])
        R['header'] = 1 if any(nh in norm(''.join(x.text or '' for x in h.iter(q('t')))) for h in d.headers) else 0
        R['header_in_body'] = sum(1 for _, t in d.paras if nh in norm(t))
    if truth['footer_page_numbers']:
        R['page_numbers'] = 1 if any('PAGE' in (x.text or '') for f in d.footers for x in f.iter(q('instrText'))) or \
            any('PAGE' in (x.get(q('instr')) or '') for f in d.footers for x in f.iter(q('fldSimple'))) else 0
    if truth['columns'] > 1:
        R['columns'] = 1 if any(int(c.get(q('num'), '1')) >= 2 for c in d.doc.iter(q('cols'))) else 0
    R['boxes'] = len(d.doc.findall('.//w:txbxContent', NS)) + len(d.doc.findall('.//w:pPr/w:framePr', NS))
    R['bytes'] = os.path.getsize(path)
    return R


def main():
    corpus, out = sys.argv[1], sys.argv[2]
    man = json.load(open(os.path.join(corpus, 'manifest.json')))
    times = json.load(open(os.path.join(out, 'times.json')))
    res = []
    for conv in ['libreoffice', 'pdf2docx', 'buffermint']:
        for m in man:
            names = [m['name']] + ([m['name'] + '-ocr'] if m['kind'] == 'scan' else [])
            truth = json.load(open(os.path.join(corpus, m['name'] + '.truth.json')))
            for n in names:
                p = os.path.join(out, conv, n + '.docx')
                row = {'converter': conv, 'file': n, 'kind': m['kind'] + ('+ocr' if n.endswith('-ocr') else ''), 'font': m['font'],
                       'seconds': times.get(f'{conv}/{n}')}
                if os.path.exists(p):
                    try:
                        row.update(score(truth, p))
                    except Exception as e:
                        row['error'] = repr(e)[:200]
                else:
                    row['error'] = 'no output'
                res.append(row)
    json.dump(res, open(os.path.join(out, 'results.json'), 'w'), indent=1)
    print(len(res), 'rows')


if __name__ == '__main__':
    main()
