"""Which deflate option each file's writer recorded in its ZIP entries (BufferMint blog, Dec 2026).

    python3 -I flags.py DATA_DIR... > flags.json

ZIP APPNOTE 4.4.4: for deflate, general-purpose flag bits 2-1 record the option used: 0 normal,
1 maximum, 2 fast, 3 super fast. Stored (uncompressed) entries carry no option and are skipped.
"""
import json, os, sys, zipfile
from collections import Counter

NAMES = {0: 'normal', 1: 'maximum', 2: 'fast', 3: 'super fast'}


def options(path):
    with zipfile.ZipFile(path) as z:
        return sorted({NAMES[(i.flag_bits >> 1) & 3] for i in z.infolist() if i.compress_type == zipfile.ZIP_DEFLATED})


def main():
    files = {}
    for d in sys.argv[1:]:
        for fn in sorted(os.listdir(d)):
            if fn.endswith(('.xlsx', '.docx')):
                files[fn] = options(os.path.join(d, fn))
    tally = Counter((fn.rsplit('.', 1)[1], '+'.join(o) or 'none') for fn, o in files.items())
    json.dump({'tally': {f'{k[0]} {k[1]}': v for k, v in sorted(tally.items())}, 'files': files}, sys.stdout, indent=1)


if __name__ == '__main__':
    main()
