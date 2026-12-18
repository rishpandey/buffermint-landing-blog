"""Sum up results.json (officesize.py) and resave.json (resave.py) into summary.json (BufferMint blog, Dec 2026).

    python3 -I summarize.py results.json resave.json flags.json MANIFEST... > summary.json   (one manifest.json per catalogue)

Counts are over distinct files (SHA-256 in manifest.json). "Share of bytes" is a category's compressed
bytes over the total of the files in the group; "main cause" is the largest category in a file. The rezips
and the LibreOffice re-save are measured against the original file; images, empty and drop_meta were
measured on top of the rezip, so their saving is counted against the rezipped size (what that fix adds).
A fix "matters" for a file when it takes at least 10% of the original file's size.
"""
import json, statistics, sys
from collections import Counter, defaultdict

BIG = 1_000_000  # "large" files: 1 MB and over
MATTERS = 0.10


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def main():
    results, resave, flags = (json.load(open(p)) for p in sys.argv[1:4])
    sha = {f['file']: f['sha256'] for p in sys.argv[4:] for f in json.load(open(p))['files']}
    seen, rows = set(), []
    for r in results:
        if 'error' in r:
            continue
        h = sha.get(r['file'])
        if h is None:
            sys.exit(f"{r['file']} is in no manifest given: pass every catalogue's manifest.json")
        if h in seen:
            continue
        seen.add(h)
        rows.append(r)
    rs = {r['file']: r for r in resave}
    out = {'files': len(rows), 'errors': [r for r in results if 'error' in r]}
    for fmt in ('xlsx', 'docx'):
        g = [r for r in rows if r['format'] == fmt]
        total = sum(r['bytes'] for r in g)
        cat = Counter()
        for r in g:
            cat.update(r['by_category'])
        main_all = Counter(max(r['by_category'], key=r['by_category'].get) for r in g)
        big = [r for r in g if r['bytes'] >= BIG]
        main_big = Counter(max(r['by_category'], key=r['by_category'].get) for r in big)
        s = {
            'files': len(g), 'bytes': total, 'median_bytes': statistics.median(r['bytes'] for r in g) if g else None,
            'files_1mb_plus': len(big), 'bytes_in_1mb_plus': sum(r['bytes'] for r in big),
            'share_of_bytes': {k: pct(v, total) for k, v in cat.most_common()},
            'main_cause_all': dict(main_all.most_common()), 'main_cause_1mb_plus': dict(main_big.most_common()),
            'files_500k_plus': sum(1 for r in g if r['bytes'] >= 500_000),
            'main_cause_500k_plus': dict(Counter(max(r['by_category'], key=r['by_category'].get) for r in g if r['bytes'] >= 500_000).most_common()),
            'largest_file_pct_of_bytes': pct(max((r['bytes'] for r in g), default=0), total),
        }
        fixes = defaultdict(lambda: {'saved_bytes': 0, 'files_10pct': 0, 'median_pct': None})
        per = defaultdict(list)
        for r in g:
            for k, v in r['fixes'].items():
                if k == 'images_changed':
                    continue
                saved = r['bytes'] - v if k in ('rezip', 'rezip6') else r['fixes']['rezip'] - v
                fixes[k]['saved_bytes'] += saved
                fixes[k]['files_10pct'] += saved >= MATTERS * r['bytes']
                per[k].append(saved / r['bytes'])
            x = rs.get(r['file'], {})
            if 'resaved' in x:
                saved = r['bytes'] - x['resaved']
                fixes['libreoffice_resave']['saved_bytes'] += saved
                fixes['libreoffice_resave']['files_10pct'] += saved >= MATTERS * r['bytes']
                fixes['libreoffice_resave']['grew'] = fixes['libreoffice_resave'].get('grew', 0) + (saved < 0)
                per['libreoffice_resave'].append(saved / r['bytes'])
        for k in fixes:
            fixes[k]['pct_of_all_bytes'] = pct(fixes[k]['saved_bytes'], total)
            fixes[k]['median_pct'] = round(100 * statistics.median(per[k]), 1)
            fixes[k]['files_measured'] = len(per[k])
        s['fixes'] = dict(fixes)
        # the rezip by the option the writer recorded: any entry flagged super fast, or none
        for label, test in (('super_fast', lambda o: 'super fast' in o), ('not_super_fast', lambda o: 'super fast' not in o)):
            sub = [r for r in g if test(flags['files'][r['file']])]
            b = sum(r['bytes'] for r in sub)
            s[f'rezip_{label}'] = {'files': len(sub), 'bytes': b, 'saved_pct': pct(sum(r['bytes'] - r['fixes']['rezip'] for r in sub), b),
                                   'files_10pct': sum(1 for r in sub if r['bytes'] - r['fixes']['rezip'] >= MATTERS * r['bytes'])}
        s['resave_failed'] = [r['file'] for r in g if 'resaved' not in rs.get(r['file'], {})]
        s['zip_stored_files'] = sum(1 for r in g if r['stored_bytes'] > 0.1 * r['bytes'])
        imgs = [i for r in g for i in r['images']]
        s['images'] = {'files_with_media': sum(1 for r in g if r['images']), 'count': len(imgs),
                       'formats': dict(Counter(i.get('format') for i in imgs).most_common()),
                       'over_300ppi': sum(1 for i in imgs if (i.get('ppi') or 0) > 300),
                       'opaque_png_100k': sum(1 for i in imgs if 'as_jpeg85' in i),
                       'opaque_png_100k_bytes': sum(i['bytes'] for i in imgs if 'as_jpeg85' in i),
                       'opaque_png_100k_as_jpeg85': sum(i['as_jpeg85'] for i in imgs if 'as_jpeg85' in i),
                       'files_with_opaque_png_100k': sum(1 for r in g if any('as_jpeg85' in i for i in r['images'])),
                       'with_ppi': sum(1 for i in imgs if i.get('ppi'))}
        if fmt == 'xlsx':
            hollow = []
            for r in g:
                saved = r['fixes']['rezip'] - r['fixes']['empty']  # what the trim adds to the rezip
                if saved >= 0.25 * r['bytes']:
                    sh = max(r['sheets'], key=lambda q: q['empty_cells'])
                    hollow.append({'file': r['file'], 'bytes': r['bytes'], 'after': r['fixes']['empty'], 'trim_saved': saved, 'empty_rows': sh['last_row_any'] - sh['last_row_data'],
                                   'empty_cells': sh['empty_cells'], 'data_cells': sh['data_cells'],
                                   'used_range': (sh['dimension'] or {}).get('ref'),
                                   'last_row_any': sh['last_row_any'], 'last_row_data': sh['last_row_data']})
            s['empty_formatted_25pct'] = sorted(hollow, key=lambda h: -h['bytes'])
            ranges = [(r['file'], q) for r in g for q in r['sheets'] if q['dimension']]
            s['sheets'] = len([q for r in g for q in r['sheets']])
            s['sheets_range_10x_data'] = sum(1 for _, q in ranges if q['dimension']['cells'] >= 10 * max(1, q['data_cells']))
            s['styles'] = sorted(({'file': r['file'], 'bytes': r['bytes'], 'named_styles': r.get('named_styles'),
                                   'cell_formats': r.get('cell_formats'), 'used': r.get('cell_formats_used'),
                                   'styles_pct': pct(r['by_category'].get('styles', 0), r['bytes'])}
                                  for r in g if (r.get('named_styles') or 0) >= 1000 or (r.get('cell_formats') or 0) >= 1000),
                                 key=lambda x: -x['bytes'])
            s['cache_heavy'] = sorted(({'file': r['file'], 'bytes': r['bytes'], 'cause': c, 'pct': pct(r['by_category'][c], r['bytes'])}
                                       for r in g for c in ('pivot cache', 'external links')
                                       if r['by_category'].get(c, 0) >= 0.25 * r['bytes']), key=lambda x: -x['bytes'])
        else:
            s['media_half'] = sum(1 for r in g if r['by_category'].get('media', 0) >= 0.5 * r['bytes'])
            s['fonts'] = sorted(({'file': r['file'], 'bytes': r['bytes'], 'fonts_pct': pct(r['by_category']['embedded fonts'], r['bytes'])}
                                 for r in g if r['by_category'].get('embedded fonts')), key=lambda x: -x['fonts_pct'])
            s['text_chars_median'] = statistics.median(r['text_chars'] for r in g) if g else None
            s['ppi_examples'] = sorted(({'file': r['file'], 'part': i['part'], 'px': i['px'], 'shown_in': i['shown_in'], 'ppi': i['ppi'], 'bytes': i['bytes']}
                                        for r in g for i in r['images'] if i.get('ppi')), key=lambda x: -x['ppi'])[:15]
            s['big_examples'] = sorted(({'file': r['file'], 'bytes': r['bytes'], 'text_chars': r['text_chars'],
                                         'media_pct': pct(r['by_category'].get('media', 0), r['bytes']), 'after_images': r['fixes']['images']}
                                        for r in g), key=lambda x: -x['bytes'])[:10]
        out[fmt] = s
    json.dump(out, sys.stdout, indent=1)


if __name__ == '__main__':
    main()
