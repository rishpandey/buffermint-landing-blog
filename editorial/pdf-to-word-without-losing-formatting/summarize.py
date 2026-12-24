#!/usr/bin/env python3
"""Sum results.json up into summary.json and summary.md: per converter, each measure pooled over the files it applies to.

Usage: summarize.py <results.json> <out dir>
Each cell is the mean of the per-file shares, with the lowest and highest file and the number of files it applies to;
scans are kept apart from the 9 text PDFs. Faux styles: file set 2 (Carlito, regular face only) is
also reported on its own for bold and italic.
"""
import json, os, sys
from collections import defaultdict

CONV = ['libreoffice', 'pdf2docx', 'buffermint']
MEASURES = ['words_recall', 'words_precision', 'order', 'paragraphs', 'headings', 'heading_look', 'bold', 'italic',
            'list_items_own_line', 'lists', 'tables', 'tables_ruled', 'tables_borderless', 'merged', 'images', 'links',
            'header', 'page_numbers', 'columns']


def main():
    rows = json.load(open(sys.argv[1])); out = sys.argv[2]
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
            m['header_in_body_total'] = sum(r.get('header_in_body', 0) for r in rs)
            m['boxes_total'] = sum(r.get('boxes', 0) for r in rs)
            m['outputs'] = sum(1 for r in rs if 'error' not in r)
            m['seconds_mean'] = round(sum(r['seconds'] for r in rs if isinstance(r.get('seconds'), (int, float))) / max(1, sum(1 for r in rs if isinstance(r.get('seconds'), (int, float)))), 2)
            S[group][c] = m
    json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    lines = []
    for g, d in S.items():
        lines.append(f'\n## {g}\n\n| measure | ' + ' | '.join(CONV) + ' |\n|---|' + '---|' * len(CONV))
        for k in MEASURES + ['header_in_body_total', 'boxes_total', 'outputs', 'seconds_mean']:
            cells = []
            for c in CONV:
                v = d[c][k]
                if isinstance(v, dict):
                    cells.append('–' if v['mean'] is None else f"{v['mean']:.3f} ({v['min']}–{v['max']}, n={v['files']})")
                else:
                    cells.append(str(v))
            lines.append(f'| {k} | ' + ' | '.join(cells) + ' |')
    open(os.path.join(out, 'summary.md'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
