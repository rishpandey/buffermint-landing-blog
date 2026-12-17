"""Does "Format quoted field as text" save the zeros? Setting Q (A plus quoted-as-text) on every file
that lost leading zeros under A.

python3 -I quoted.py DATA_DIR results.json > quoted.json
"""
import json, os, shutil, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from csvdiff import CHARSET, SETTINGS, convert, detect, diff_file  # noqa: E402


def main():
    data, results = sys.argv[1], json.load(open(sys.argv[2]))['files']
    lz = sorted(k for k, f in results.items() if f['settings']['A']['counts'].get('leading_zero'))
    out = {'setting': SETTINGS['Q'], 'files': {}}
    profile, work = tempfile.mkdtemp(prefix='q-lo-'), tempfile.mkdtemp(prefix='q-out-')
    try:
        for key in lz:
            raw = open(os.path.join(data, key), 'rb').read()
            text, enc, sep = detect(raw)
            src = os.path.join(work, key)
            open(src, 'wb').write(raw)
            x = convert(src, work, SETTINGS['Q'].format(sep=ord(sep), cs=CHARSET[enc]), profile)
            os.remove(src)
            if not x:
                out['files'][key] = {'A': results[key]['settings']['A']['counts'].get('leading_zero', 0), 'error': 'conversion failed'}
                continue
            d = diff_file(text, sep, x)
            out['files'][key] = {'A': results[key]['settings']['A']['counts'].get('leading_zero', 0),
                                 'Q': d['counts'].get('leading_zero', 0)}
            os.remove(x)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
        shutil.rmtree(work, ignore_errors=True)
    f = [v for v in out['files'].values() if 'error' not in v]
    out['failed'] = len(out['files']) - len(f)
    out['files_saved'] = sum(1 for v in f if v['Q'] == 0)
    out['cells_A'], out['cells_Q'] = sum(v['A'] for v in f), sum(v['Q'] for v in f)
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == '__main__':
    main()
