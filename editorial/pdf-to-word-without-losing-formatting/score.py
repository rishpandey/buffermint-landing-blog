#!/usr/bin/env python3
"""Score each converted .docx against what its source document is known to hold (<name>.truth.json).

Usage: score.py <corpus dir> <out dir>   ->  <out>/results.json (one row per converter and file)

Measures, each a share from 0 to 1 unless noted:
  words      word recall (truth words found, as a multiset) and precision (output words that belong)
  order      difflib ratio of the output word sequence against the source's reading order
  paragraphs source paragraphs that come back whole inside one Word paragraph that holds no other source paragraph
             (not split at each line, not merged); paragraphs_merged: whole but sharing a paragraph with another
  headings   source headings that come back as Word headings (a Heading style or an outline level);
             heading_look: ... or at least as a bold or bigger line with the same text
  headings_own_line / headings_run_in  the heading's text alone in a Word paragraph / in the same paragraph as the text
             after it; headings_run_in_break: of those, separated from that text by a line break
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
            raw = {}
            for s in st.iterfind('w:style', NS):
                sid = s.get(q('styleId')); n = s.find('w:name', NS); b = s.find('w:rPr/w:b', NS)
                i = s.find('w:rPr/w:i', NS); num = s.find('w:pPr/w:numPr/w:numId', NS)
                base = s.find('w:basedOn', NS)
                raw[sid] = {'name': (n.get(q('val')) if n is not None else sid), 'outline': self._outline(s.find('w:pPr/w:outlineLvl', NS)),
                            'bold': None if b is None else self._on(b), 'italic': None if i is None else self._on(i),
                            'num': None if num is None else num.get(q('val'), '0') != '0', 'size': self._sz(s.find('w:rPr/w:sz', NS)),
                            'based': base.get(q('val')) if base is not None else None}
            # a style inherits what it doesn't set from the style it is based on
            for sid, v in raw.items():
                seen, cur, out = set(), v, dict(v)
                while cur.get('based') in raw and cur['based'] not in seen:
                    seen.add(cur['based']); cur = raw[cur['based']]
                    for k in ('outline', 'bold', 'italic', 'num', 'size'):
                        if out[k] is None and cur[k] is not None:  # unset inherits; an explicit off stays off
                            out[k] = cur[k]
                self.styles[sid] = out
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
            txt = ''.join(self.rtext(r) for r in p.iterfind('.//w:r', NS) if self._owner(r) is p)
            self.paras.append((p, txt))
        self.text = '\n'.join(t for _, t in self.paras)

    @staticmethod
    def rtext(r):
        # a run's text; a line break or carriage return is a newline and a tab a space, so words on either side stay apart
        out = []
        for c in r:
            if c.tag == q('t'):
                out.append(c.text or '')
            elif c.tag in (q('br'), q('cr')):
                out.append('\n')
            elif c.tag == q('tab'):
                out.append(' ')
        return ''.join(out)

    @staticmethod
    def _on(e):
        return e is not None and e.get(q('val')) not in ('0', 'false', 'off')

    @staticmethod
    def _outline(e):
        # outline levels 0-8 are heading levels; 9 means body text; None = not set here
        if e is None:
            return None
        v = e.get(q('val'), '0')
        return v.isdigit() and int(v) <= 8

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
        own = self._outline(p.find('w:pPr/w:outlineLvl', NS))
        if own is not None:  # the paragraph's own outline level wins over its style's (9 = body text)
            return own
        return bool(st.get('outline')) or str(st.get('name', '')).lower().startswith('heading')

    def is_list(self, p):
        # real Word numbering: a numPr with numId other than 0 (0 = numbering off), on the paragraph or its style
        n = p.find('w:pPr/w:numPr/w:numId', NS)
        if n is not None:
            return n.get(q('val'), '0') != '0'
        return bool(self.style(p).get('num'))

    def runs(self, p):
        """(text, bold, italic, size) for the paragraph's own runs; a run of only spaces has bold/italic None (neutral)."""
        st = self.style(p)
        out = []
        for r in p.iterfind('.//w:r', NS):
            if self._owner(r) is not p:
                continue
            t = self.rtext(r)
            if not t.strip():
                out.append((t, None, None, None))
                continue
            rpr = r.find('w:rPr', NS)
            on = lambda tag: rpr is not None and self._on(rpr.find('w:' + tag, NS))
            # a character style (w:rStyle) and then the paragraph style give the weight the run doesn't set itself
            rs = rpr.find('w:rStyle', NS) if rpr is not None else None
            def flag(tag, key):
                if rpr is not None and rpr.find('w:' + tag, NS) is not None:
                    return on(tag)
                inherited = self.styles.get(rs.get(q('val')), {}).get(key) if rs is not None else None
                return bool(st.get(key) if inherited is None else inherited)
            size = self._sz(rpr.find('w:sz', NS)) if rpr is not None else None
            out.append((t, flag('b', 'bold'), flag('i', 'italic'), size or st.get('size')))
        return out


def frac(a, b):
    return round(a / b, 4) if b else None


def has(needle, hay):
    # whole words only: 'so far as' isn't inside 'also far ask'
    return f' {needle} ' in f' {hay} '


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
    srcs = [norm(x) for x in truth['paragraphs']]
    # whole = inside one output paragraph that holds no other complete source paragraph (merging isn't keeping)
    whole = sum(1 for i, s in enumerate(srcs) if any(has(s, x) and not any(j != i and has(o, x) for j, o in enumerate(srcs)) for x in np_))
    merged_paras = sum(1 for i, s in enumerate(srcs) if any(has(s, x) and any(j != i and has(o, x) for j, o in enumerate(srcs)) for x in np_))
    R['paragraphs'] = frac(whole, len(truth['paragraphs']))
    R['paragraphs_merged'] = frac(merged_paras, len(truth['paragraphs']))
    # headings
    hs, hl = 0, 0
    for h in truth['headings']:
        nh = norm(h['text'])
        for p, t in d.paras:
            if norm(t) == nh:
                if d.is_heading(p):
                    hs += 1; hl += 1; break
                rs = [r for r in d.runs(p) if r[1] is not None]
                if rs and (all(b for _, b, _, _ in rs) or max((s or 0) for *_, s in rs) >= 13):
                    hl += 1; break
    R['headings'] = frac(hs, len(truth['headings']))
    # alone in a Word paragraph, or sharing one with the text after it ("1.1 Scope" + line break + "This provision …");
    # _break: of those, the ones where a line break separates them, so the heading still shows on a line of its own
    own = run_in = run_in_break = 0
    for h in truth['headings']:
        nh = norm(h['text'])
        if any(norm(t) == nh for _, t in d.paras):
            own += 1; continue
        hit = [t for _, t in d.paras if norm(t).startswith(nh + ' ')]
        if hit:
            run_in += 1
            def broken_after(t):
                pre = ''
                for piece in t.split('\n')[:-1]:
                    pre += ' ' + piece
                    if norm(pre) == nh:
                        return True
                return False
            if any(broken_after(t) for t in hit):
                run_in_break += 1
    R['headings_own_line'] = frac(own, len(truth['headings']))
    R['headings_run_in'] = frac(run_in, len(truth['headings']))
    R['headings_run_in_break'] = frac(run_in_break, len(truth['headings']))
    R['heading_look'] = frac(hl, len(truth['headings']))
    # bold / italic phrases
    for key, idx in [('bold', 1), ('italic', 2)]:
        runs_text = []
        for p, _ in d.paras:
            seq = ''.join(r[0] if r[idx] or r[idx] is None else '\u0000' for r in d.runs(p))
            runs_text.extend(norm(x) for x in seq.split('\u0000') if x.strip())
        found = sum(1 for ph in truth[key] if any(has(norm(ph), x) for x in runs_text))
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
                if d.is_list(p):
                    real += 1
                break
    R['list_items_own_line'] = frac(own, len(items)) if items else None
    R['lists'] = frac(real, len(items)) if items else None
    # tables: every output table row, in order, as (cell texts, grid spans)
    rows = []
    for tbl in d.doc.iter(q('tbl')):
        grid = len(tbl.findall('w:tblGrid/w:gridCol', NS))
        for tr in tbl.iterfind('w:tr', NS):
            cells, spans = [], []
            for tc in tr.iterfind('w:tc', NS):
                # runs of a cell paragraph joined as written (a word split over two runs stays whole), paragraphs by a space
                cells.append(norm(' '.join(''.join(Docx.rtext(r) for r in cp.iterfind('.//w:r', NS)) for cp in tc.iter(q('p')))))
                g = tc.find('w:tcPr/w:gridSpan', NS)
                spans.append(int(g.get(q('val'), '1')) if g is not None else 1)
            # old-style horizontal merge: a restart cell followed by continue cells counts as one cell spanning them
            hm = [tc.find('w:tcPr/w:hMerge', NS) for tc in tr.iterfind('w:tc', NS)]
            if hm and hm[0] is not None and hm[0].get(q('val')) == 'restart':
                n = 1
                while n < len(hm) and hm[n] is not None and hm[n].get(q('val'), 'continue') == 'continue':
                    n += 1
                spans[0] = n
            width = max(grid, sum(spans))
            rows.append((cells, spans, width))
    R['output_tables'] = sum(1 for _ in d.doc.iter(q('tbl')))
    used = set()  # each output row can stand for one source row only
    merged_ok = 0
    if truth['tables']:
        ok = n = 0
        per = []
        for t in truth['tables']:
            tok = tn = 0
            for ri, r in enumerate(t['cells']):
                want = [norm(c) if c else '' for c in r]
                title = t.get('merged_first_row') and ri == 0
                if title:
                    want = [want[0]]
                best, bi = 0, None
                for i, (g, _, _) in enumerate(rows):
                    if i in used:
                        continue
                    hit = sum(1 for j, c in enumerate(want) if c and j < len(g) and g[j] == c)
                    if hit > best:
                        best, bi = hit, i
                if bi is not None:
                    used.add(bi)
                    # the merged title counts only when that very cell spans every column of the table
                    if title and best and rows[bi][1][0] >= max(len(r), rows[bi][2]):
                        merged_ok += 1
                tok += best; tn += sum(1 for c in want if c)
            per.append({'ruled': t['ruled'], 'merged': t['merged_first_row'], 'cells': tn, 'exact': tok})
            ok += tok; n += tn
        R['tables'] = frac(ok, n)
        R['tables_ruled'] = frac(sum(p['exact'] for p in per if p['ruled']), sum(p['cells'] for p in per if p['ruled']))
        R['tables_borderless'] = frac(sum(p['exact'] for p in per if not p['ruled']), sum(p['cells'] for p in per if not p['ruled'])) if any(not p['ruled'] for p in per) else None
    else:
        R['tables'] = None
    if truth.get('merged'):
        R['merged'] = frac(merged_ok, truth['merged'])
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
        R['header'] = 1 if any(has(nh, norm(''.join(x.text or '' for x in h.iter(q('t'))))) for h in d.headers) else 0
        R['header_in_body'] = sum(1 for _, t in d.paras if has(nh, norm(t)))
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
                if isinstance(row['seconds'], str) and row['seconds'].startswith('error'):
                    row['error'] = row['seconds']
                elif os.path.exists(p):
                    try:
                        row.update(score(truth, p))
                    except Exception as e:
                        row['score_error'] = repr(e)[:200]  # a scorer failure, not the converter's
                else:
                    row['error'] = 'no output'
                res.append(row)
    json.dump(res, open(os.path.join(out, 'results.json'), 'w'), indent=1)
    print(len(res), 'rows')


if __name__ == '__main__':
    main()
