#!/usr/bin/env python3
"""Sum results.json up into summary.json and summary.md: per converter, each measure pooled over the files it applies to.

Usage: summarize.py <results.json> <out dir> [corpus dir]
Each cell is the mean of the per-file shares, with the lowest and highest file and the number of files it applies to;
scans are kept apart from the 9 text PDFs. Faux styles: file set 2 (Carlito, regular face only) is
also reported on its own for bold and italic.
"""
import json, os, sys

CONV = ['libreoffice', 'pdf2docx', 'buffermint']
MEASURES = ['words_recall', 'words_precision', 'order', 'paragraphs', 'headings', 'heading_look', 'bold', 'italic',
            'list_items_own_line', 'lists', 'tables', 'tables_ruled', 'tables_borderless', 'merged', 'images', 'links',
            'header', 'page_numbers', 'columns']


def src_cells(t, ruled):
    # non-empty source cells, as score.py counts them (a merged title row counts once)
    n = 0
    for tb in t['tables']:
        if tb['ruled'] != ruled:
            continue
        for i, r in enumerate(tb['cells']):
            row = r[:1] if (i == 0 and tb['merged_first_row']) else r
            n += sum(1 for x in row if x)
    return n


def main():
    rows = json.load(open(sys.argv[1])); out = sys.argv[2]
    # a file a converter gave no output for scores 0 on every measure another converter's row has for that file
    applies = {}
    for r in rows:
        if 'error' not in r:
            applies.setdefault(r['file'], set()).update(k for k in MEASURES + ['headings_own_line', 'headings_run_in', 'headings_run_in_break'] if r.get(k) is not None)
    bad = [f"{r['converter']}/{r['file']}" for r in rows if 'score_error' in r]
    if bad:  # a file the scorer failed on would silently drop out of every mean and count
        sys.exit('summarize.py: score.py failed on ' + ', '.join(bad) + '; fix the scorer and score again')
    for r in rows:
        if 'error' in r:
            for k in applies.get(r['file'], ()):
                r[k] = 0
    S = {}
    for group, pick in [('text PDFs (9)', lambda r: r['kind'] in ('report', 'tables', 'columns')),
                        ('scans, no OCR (3)', lambda r: r['kind'] == 'scan'),
                        ('scans after Tesseract OCR (3)', lambda r: r['kind'] == 'scan+ocr'),
                        ('real bold/italic fonts (6)', lambda r: r['kind'] in ('report', 'tables', 'columns') and r['font'] != 'Carlito'),
                        ('faux bold/italic, Carlito (3)', lambda r: r['kind'] in ('report', 'tables', 'columns') and r['font'] == 'Carlito'),
                        ('two-column (3)', lambda r: r['kind'] == 'columns')]:
        S[group] = {}
        for c in CONV:
            rs = [r for r in rows if r['converter'] == c and pick(r)]
            m = {}
            for k in MEASURES:
                vals = [r[k] for r in rs if r.get(k) is not None]
                m[k] = {'mean': round(sum(vals) / len(vals), 3) if vals else None, 'min': min(vals) if vals else None,
                        'max': max(vals) if vals else None, 'files': len(vals)}
            ok_rows = [r for r in rs if 'error' not in r]  # lower-is-better totals only from files the converter did
            m['header_in_body_total'] = sum(r.get('header_in_body', 0) for r in ok_rows)
            m['boxes_total'] = sum(r.get('boxes', 0) for r in ok_rows)
            m['score_errors'] = sum(1 for r in rs if 'score_error' in r)
            m['outputs'] = sum(1 for r in rs if 'error' not in r)
            m['seconds_mean'] = round(sum(r['seconds'] for r in rs if isinstance(r.get('seconds'), (int, float))) / max(1, sum(1 for r in rs if isinstance(r.get('seconds'), (int, float)))), 2)
            S[group][c] = m
    json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    lines = []
    for g, d in S.items():
        lines.append(f'\n## {g}\n\n| measure | ' + ' | '.join(CONV) + ' |\n|---|' + '---|' * len(CONV))
        for k in MEASURES + ['header_in_body_total', 'boxes_total', 'outputs', 'score_errors', 'seconds_mean']:
            cells = []
            for c in CONV:
                v = d[c][k]
                if isinstance(v, dict):
                    cells.append('–' if v['mean'] is None else f"{v['mean']:.3f} ({v['min']}–{v['max']}, n={v['files']})")
                else:
                    cells.append(str(v))
            lines.append(f'| {k} | ' + ' | '.join(cells) + ' |')
    # pooled counts over the 9 text PDFs: found / total, from each file's share times its count in the truth file
    corpus = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), '..', 'corpus')
    corpus = sys.argv[3] if len(sys.argv) > 3 else corpus
    T = {r['file']: json.load(open(os.path.join(corpus, r['file'] + '.truth.json'))) for r in rows if r['kind'] in ('report', 'tables', 'columns')}
    n_of = {'paragraphs': lambda t: len(t['paragraphs']), 'headings': lambda t: len(t['headings']), 'heading_look': lambda t: len(t['headings']),
            'headings_own_line': lambda t: len(t['headings']), 'headings_run_in': lambda t: len(t['headings']),
            'headings_run_in_break': lambda t: len(t['headings']), 'paragraphs_merged': lambda t: len(t['paragraphs']),
            'bold': lambda t: len(t['bold']), 'italic': lambda t: len(t['italic']),
            'list_items_own_line': lambda t: len(t['bullets']) + len(t['numbered']), 'lists': lambda t: len(t['bullets']) + len(t['numbered']),
            'links': lambda t: len(t['links']), 'merged': lambda t: t['merged'], 'images': lambda t: t['images'],
            'header': lambda t: 1 if t['header'] else 0, 'page_numbers': lambda t: 1 if t['footer_page_numbers'] else 0,
            'columns': lambda t: 1 if t['columns'] > 1 else 0,
            'tables_ruled': lambda t: src_cells(t, True), 'tables_borderless': lambda t: src_cells(t, False)}
    C = {}
    for c in CONV:
        for grp, keep in [('real faces', lambda t: t['font'] != 'Carlito'), ('faux, Carlito', lambda t: t['font'] == 'Carlito')]:
            for k in ['bold', 'italic', 'headings']:
                found = tot = 0
                for r in rows:
                    if r['converter'] == c and r['file'] in T and keep(T[r['file']]) and r.get(k) is not None:
                        n = n_of[k](T[r['file']]); tot += n; found += round(r[k] * n)
                C.setdefault(c + ' ' + grp, {})[k] = [found, tot]
        C[c] = {}
        for k, f in n_of.items():
            found = tot = 0
            for r in rows:
                if r['converter'] != c or r['file'] not in T or r.get(k) is None:
                    continue
                n = f(T[r['file']]); tot += n; found += round(r[k] * n)
            C[c][k] = [found, tot]
    S['counts, text PDFs (9)'] = C
    json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    lines.append('\n## counts, text PDFs (9): found / total\n\n| item | ' + ' | '.join(CONV) + ' |\n|---|' + '---|' * len(CONV))
    for k in n_of:
        lines.append(f'| {k} | ' + ' | '.join(f'{C[c][k][0]} / {C[c][k][1]}' for c in CONV) + ' |')
    for grp in ['real faces', 'faux, Carlito']:
        for k in ['bold', 'italic', 'headings']:
            lines.append(f'| {k}, {grp} | ' + ' | '.join(f"{C[c + ' ' + grp][k][0]} / {C[c + ' ' + grp][k][1]}" for c in CONV) + ' |')
    open(os.path.join(out, 'summary.md'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
