"""Summarise results.json: python3 -I summarize.py results.json manifest.json > summary.json

Each distinct file counts once (dedupe). Per setting: how many files had at least one cell of each change class (and how many cells),
files with at least one change that loses information (csvdiff.LOST), split by catalogue, and the
columns where leading zeros were lost, grouped by what their header names.
"""
import json, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from csvdiff import LOST  # noqa: E402

# Classes that keep the value but change its text or type (reported, not counted as lost).
SAME_VALUE = ('number_format', 'thousands', 'scientific', 'spaces_trimmed', 'paren_negative', 'date', 'percent',
              'currency', 'boolean', 'text_whitespace')
PARSER = ('text_changed', 'missing')  # Python's csv module and Calc read a malformed line differently

KINDS = [  # header words -> what the column holds; first match wins
    ('postcode', r'post\s*code|postcode|postal|zip|pcode|\bpc\b'),
    ('phone', r'phone|\btel|fax|mobile'),
    ('date or time part', r'date|time|year|month|\bday\b|period|\bdt\b|hour|week|quarter|\bfy\b'),
    ('code or ID', r'code|\bid\b|_id\b|\bid_|\bno\b|\bnum|number|\bref|\bkey\b|abn|acn|\bsa[1-4]\b|lga|fips|census|\bcd\b|\bnr\b|identifier|class|\buid\b|\bobject'),
]


def kind(header):
    h = re.sub(r'([a-z])([A-Z])', r'\1 \2', header).replace('_', ' ').lower()
    for name, rx in KINDS:
        if re.search(rx, h):
            return name
    return 'other'


def dedupe(files, man):
    """Count each distinct file once: two catalogue entries can list the very same file (same SHA-256).
    Keeps the first draw in manifest order; returns the kept files and {dropped: kept}."""
    first, dups = {}, {}
    for f in man['files']:
        if f['file'] not in files:
            continue
        if f['sha256'] in first:
            dups[f['file']] = first[f['sha256']]
        else:
            first[f['sha256']] = f['file']
    return {k: v for k, v in files.items() if k not in dups}, dups


def main():
    res = json.load(open(sys.argv[1]))
    man = json.load(open(sys.argv[2]))
    files, dups = dedupe(res['files'], man)
    cats = Counter(f['catalogue'] for f in files.values())
    out = {'libreoffice': res.get('libreoffice'), 'draws': len(res['files']), 'duplicates': dups,
           'files': len(files), 'by_catalogue': dict(cats),
           'rejected': len(man['rejected']), 'rejected_why': dict(Counter(r['why'].split(':')[0] if r['why'].startswith('download') else r['why'] for r in man['rejected'])),
           'truncated': sum(1 for f in files.values() if f['truncated']),
           'bytes': sum(f['bytes'] for f in files.values()),
           'cells': None, 'encodings': dict(Counter(f['encoding'] for f in files.values())),
           'separators': dict(Counter(f['sep'] for f in files.values())), 'settings': {}}
    for s in ('A', 'B', 'C'):
        ok = {k: f['settings'][s] for k, f in files.items() if s in f['settings'] and 'error' not in f['settings'][s]}
        if out['cells'] is None:
            out['cells'] = sum(v['cells'] for v in ok.values())
        classes = sorted({c for v in ok.values() for c in v['counts']})
        per = {c: {'files': sum(1 for v in ok.values() if v['counts'].get(c)),
                   'cells': sum(v['counts'].get(c, 0) for v in ok.values()),
                   'columns': sum(len([n for n, x in v['columns'].get(c, {}).items() if x]) for v in ok.values())}
               for c in classes}
        lost = {k for k, v in ok.items() if any(v['counts'].get(c) for c in LOST)}
        changed = {k for k, v in ok.items() if any(v['counts'].get(c) for c in LOST + SAME_VALUE)}
        lz_cols = [(k, n, x) for k, v in ok.items() for n, x in v['columns'].get('leading_zero', {}).items() if x]
        sw_cols = [(k, n, x) for k, v in ok.items() for n, x in v['columns'].get('date_swapped', {}).items() if x]
        out['settings'][s] = {
            'files': len(ok), 'failed': len(files) - len(ok),
            'files_with_lost_information': len(lost),
            'files_with_any_change': len(changed),
            'lost_by_catalogue': {c: sum(1 for k in lost if files[k]['catalogue'] == c) for c in cats},
            'classes': per,
            'leading_zero_columns_by_kind': dict(Counter(kind(n) for _, n, _ in lz_cols).most_common()),
            'leading_zero_columns': sorted([f'{k}: {n} ({x})' for k, n, x in lz_cols]),
            'date_swapped_columns': sorted([f'{k}: {n} ({x})' for k, n, x in sw_cols]),
            'examples': {c: [dict(e, file=k) for k, v in ok.items() for e in v['examples'].get(c, [])][:8] for c in classes},
        }
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == '__main__':
    main()
