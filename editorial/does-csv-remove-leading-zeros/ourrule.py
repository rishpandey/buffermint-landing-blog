"""Apply the typing rule of BufferMint's CSV to Excel tool to the same files, cell by cell.

python3 -I ourrule.py DATA_DIR > ourrule.json

The tool (buffermint-tools src/files/excel-viewer.html, parseCSV) stores a cell as a number only when
it matches -?digits(.digits)?, doesn't start with 0 followed by a digit, and is under 16 characters;
everything else stays text. A number is written as JavaScript's shortest form of the double, so
we classify each converted cell the way csvdiff.classify does for Calc.
"""
import csv, io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from csvdiff import classify, detect  # noqa: E402

RULE = re.compile(r'-?\d+(\.\d+)?')


def as_number(v):
    return bool(RULE.fullmatch(v)) and not re.match(r'0\d', v) and len(v) < 16


def js_number(v):
    """JavaScript's +v then its shortest round-trip string, for the values the rule accepts."""
    f = float(v)
    if f == int(f) and abs(f) < 1e21:
        return str(int(f))
    return repr(f)


def main():
    data = sys.argv[1]
    man = json.load(open(os.path.join(data, 'manifest.json')))
    out = {'files': 0, 'classes': {}, 'examples': {}}
    shas = set()
    for f in man['files']:
        if f['sha256'] in shas:  # the same file under two catalogue entries counts once (as in summarize.py)
            continue
        shas.add(f['sha256'])
        text, _enc, sep = detect(open(os.path.join(data, f['file']), 'rb').read())
        seen = set()
        for row in csv.reader(io.StringIO(text, newline=''), delimiter=sep):
            for v in row:
                if not as_number(v):
                    continue
                k = classify(v, ('n', js_number(v), 'General', None))
                if k:
                    c = out['classes'].setdefault(k, {'files': 0, 'cells': 0})
                    c['cells'] += 1
                    if k not in seen:
                        seen.add(k)
                        c['files'] += 1
                        ex = out['examples'].setdefault(k, [])
                        if len(ex) < 5:
                            ex.append({'file': f['file'], 'csv': v, 'number': js_number(v)})
        out['files'] += 1
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == '__main__':
    main()
