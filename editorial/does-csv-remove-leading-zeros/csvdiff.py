"""Open CSV files in LibreOffice Calc (headless) and diff every cell against the original text.

python3 -I csvdiff.py --data DATA_DIR --out results.json [--settings A,B] [--limit N]

For each file in DATA_DIR/manifest.json:
  1. detect the encoding (UTF-8, else Windows-1252) and the separator (the most common of , ; tab |
     in the first line) and parse the file with Python's csv module: that is the original text of
     every cell;
  2. convert it to .xlsx with `soffice --headless --infilter=...` under each setting:
       A  the documented defaults of every import option (quoted field as text off, detect special
          numbers off, trim spaces off, evaluate formulas off, scientific notation on), language en-US
       B  the same with "Detect special numbers" on
     C  B in the English of the catalogue's country (en-CA, en-GB, en-AU)
  3. read the cells back from the .xlsx (zipfile + the sheet XML: type, value, number format) and
     classify every cell whose content differs from the CSV text (see classify()).
The .xlsx files are deleted after reading; results.json holds the per-file counts, examples and the
column headers of changed cells.
"""
import argparse, csv, datetime, io, json, os, re, shutil, subprocess, sys, tempfile, time, zipfile
from decimal import Decimal, InvalidOperation
import xml.etree.ElementTree as ET

csv.field_size_limit(1 << 30)
M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
CHARSET = {'utf-8': '76', 'cp1252': '1'}
SETTINGS = {
    # tokens: sep, quote, charset, first line, column formats, language, quoted-as-text,
    # detect special numbers, (export), (export), trim spaces, (export), evaluate formulas, (BOM), sci notation
    'A': '{sep},34,{cs},1,,1033,false,false,false,false,false,0,false,false,true',
    'B': '{sep},34,{cs},1,,1033,false,true,false,false,false,0,false,false,true',
    'C': '{sep},34,{cs},1,,{lang},false,true,false,false,false,0,false,false,true',
    # Q: A with "Format quoted field as text" on (quoted.py runs it on the files that lost zeros under A)
    'Q': '{sep},34,{cs},1,,1033,true,false,false,false,false,0,false,false,true',
}
# C: B in the English of the catalogue's own country (Microsoft language ids, as the import filter takes)
LANG = {'ca': 4105, 'uk': 2057, 'au': 3081, 'pilot': 2057}
SLASH_DATE = re.compile(r'\s*(\d{1,2})[/.-](\d{1,2})[/.-](\d{2}|\d{4})(\s.*)?')
EPOCH = datetime.date(1899, 12, 30)
# What each class means for the data. "lost": the original text can't be got back from the cell.
LOST = ('leading_zero', 'rounded_integer', 'plus_sign', 'trailing_sign', 'formula', 'overflow', 'date_swapped',
        'code_as_number')
# E-notation with no decimal point and no exponent sign (12E10, 072E47, 000550307131E0): in the sample every
# one was a code (map sheets, hex colours, road IDs), while every real number in E-form had a dot or a sign.
CODE_E = re.compile(r'\d+[eE]\d+')
PLAIN_NUMBER = re.compile(r'-?(0|[1-9]\d*)(\.\d*[1-9])?')
DBL_MAX = Decimal('1.7976931348623157E+308')
DATE_CODES = re.compile(r'(?<![\\"])[ymdhs]', re.I)


def detect(raw):
    if raw.startswith(b'\xef\xbb\xbf'):
        raw = raw[3:]
    try:
        text, enc = raw.decode('utf-8'), 'utf-8'
    except UnicodeDecodeError:
        text, enc = raw.decode('cp1252', errors='replace'), 'cp1252'
    first = text.split('\n', 1)[0]
    sep = max([',', ';', '\t', '|'], key=first.count)
    return text, enc, sep


def is_date_format(code):
    if not code or code in ('General', '@'):
        return False
    stripped = re.sub(r'"[^"]*"|\[[^\]]*\]', '', code)
    return bool(DATE_CODES.search(stripped)) and 'E+' not in stripped.upper()


def to_decimal(s):
    try:
        d = Decimal(s.replace(',', ''))
        return d if d.is_finite() else None
    except (InvalidOperation, ValueError):
        return None


def classify(orig, cell):
    """orig: the CSV text of a cell. cell: (type, value, number format, formula) or None.
    Returns None when the cell holds the same content, else a class name."""
    o = orig.replace('\r\n', '\n').replace('\r', '\n')
    if cell is None:
        return None if o == '' else 'missing'
    t, val, fmt, formula = cell
    if formula is not None:
        return 'formula'
    if t in ('s', 'str', 'inlineStr'):
        if val == o:
            return None
        if ' '.join(val.split()) == ' '.join(o.split()):
            return 'text_whitespace'  # e.g. a line break at the end of a cell dropped
        return 'text_changed'  # the two parsers read a malformed line differently
    if t == 'b':
        return 'boolean'
    if t == 'e':
        return 'error'
    # a number
    s = o.strip()
    if is_date_format(fmt):
        return 'date'
    if fmt and '%' in fmt:
        return 'percent'
    if fmt and '[$' in fmt:
        return 'currency'
    if re.fullmatch(r'[+-]?0\d+(\.\d*)?', s.replace(',', '')):
        return 'leading_zero'
    if re.fullmatch(r'\d[\d,]*(\.\d+)?[+-]', s):
        return 'trailing_sign'  # "65+" (an age group) read as 65, "5-" as -5
    d0, d1 = to_decimal(s.strip('()')), to_decimal(val)
    if d0 is None:
        return 'number_other'
    if s.startswith('(') and s.endswith(')'):
        d0 = -d0
    if abs(d0) > DBL_MAX:
        return 'overflow'
    if d1 is None or d0 != d1:  # Calc keeps 15 significant digits
        return 'rounded_integer' if re.fullmatch(r'[+-]?\d+', s.replace(',', '')) else 'rounded_decimal'
    if s.startswith('+'):
        return 'plus_sign'
    if CODE_E.fullmatch(s):
        return 'code_as_number'  # 426E40 (a colour) -> 4.26E+42, 32E03 (a map sheet) -> 32000
    if 'e' in s.lower():
        return 'scientific'
    if ',' in s:
        return 'thousands'
    if s.startswith('('):
        return 'paren_negative'
    if s != o:
        return 'spaces_trimmed'
    if PLAIN_NUMBER.fullmatch(s) and s != '-0':
        return None
    return 'number_format'  # same value, other text: 3.50 -> 3.5, .5 -> 0.5, 1. -> 1, -0 -> 0


def col_index(ref):
    n = 0
    for ch in ref:
        if ch.isdigit():
            break
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """Yield (row index, {col: (type, value, format, formula)}) for every row in the first sheet."""
    z = zipfile.ZipFile(path)
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for _, si in ET.iterparse(z.open('xl/sharedStrings.xml')):
            if si.tag == M + 'si':
                ss.append(''.join(t.text or '' for t in si.iter(M + 't')))
                si.clear()
    st = ET.fromstring(z.read('xl/styles.xml'))
    fmts = {int(n.get('numFmtId')): n.get('formatCode') for n in st.iter(M + 'numFmt')}
    builtin = {0: 'General', 49: '@', 14: 'm/d/yyyy', 15: 'd-mmm-yy', 16: 'd-mmm', 17: 'mmm-yy', 18: 'h:mm AM/PM',
               19: 'h:mm:ss AM/PM', 20: 'h:mm', 21: 'h:mm:ss', 22: 'm/d/yyyy h:mm', 45: 'mm:ss', 46: '[h]:mm:ss', 47: 'mm:ss.0',
               9: '0%', 10: '0.00%', 11: '0.00E+00'}  # ECMA-376 built-in ids (LibreOffice writes custom ids >= 164)
    xf = st.find(M + 'cellXfs')
    xfs = [int(x.get('numFmtId', 0)) for x in xf.findall(M + 'xf')] if xf is not None else []
    for _, row in ET.iterparse(z.open('xl/worksheets/sheet1.xml')):
        if row.tag != M + 'row':
            continue
        cells = {}
        for c in row.findall(M + 'c'):
            t, s = c.get('t', 'n'), int(c.get('s', 0))
            v, f, isel = c.find(M + 'v'), c.find(M + 'f'), c.find(M + 'is')
            if v is not None:
                val = v.text or ''
            elif isel is not None:
                val = ''.join(x.text or '' for x in isel.iter(M + 't'))
            else:
                continue
            if t == 's':
                val = ss[int(val)]
            fid = xfs[s] if s < len(xfs) else 0
            cells[col_index(c.get('r'))] = (t, val, fmts.get(fid, builtin.get(fid)), None if f is None else (f.text or ''))
        yield int(row.get('r')) - 1, cells
        row.clear()


def convert(src, outdir, opts, profile):
    cmd = ['soffice', f'-env:UserInstallation=file://{profile}', '--headless', '--norestore',
           f'--infilter=Text - txt - csv (StarCalc):{opts}', '--convert-to', 'xlsx', '--outdir', outdir, src]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600, check=False)
    out = os.path.join(outdir, os.path.splitext(os.path.basename(src))[0] + '.xlsx')
    return out if os.path.exists(out) else None


def header_row(rows):
    """The column names: of the first 10 rows, the first with the most filled cells (some files put
    a title line or a blank line above the header)."""
    top = rows[:10]
    if not top:
        return []
    most = max(sum(1 for v in r if v.strip()) for r in top)
    return next(r for r in top if sum(1 for v in r if v.strip()) == most)


def diff_file(text, sep, xlsx):
    rows = list(csv.reader(io.StringIO(text, newline=''), delimiter=sep))
    header = header_row(rows)
    counts, cols, examples, n_cells = {}, {}, {}, 0
    seen = set()
    order = {}  # column -> {'dmy': n, 'mdy': n} day-first-only / month-first-only values (left as text or not)
    read_as = {}  # column -> {'mdy': n, 'dmy': n} slash dates Calc turned into a date, by how it read them
    for r, cells in read_xlsx(xlsx):
        seen.add(r)
        ref = rows[r] if r < len(rows) else []
        for c in set(range(len(ref))) | set(cells):
            o = ref[c] if c < len(ref) else ''
            k = classify(o, cells.get(c))
            m = SLASH_DATE.fullmatch(o)
            if m:
                a_, b_ = int(m.group(1)), int(m.group(2))
                if a_ > 12 >= b_:
                    order.setdefault(c, {}).setdefault('dmy', 0); order[c]['dmy'] += 1
                elif b_ > 12 >= a_:
                    order.setdefault(c, {}).setdefault('mdy', 0); order[c]['mdy'] += 1
                if k == 'date' and a_ <= 12 and b_ <= 12 and a_ != b_:
                    try:
                        d = EPOCH + datetime.timedelta(days=int(float(cells[c][1])))
                        how = 'mdy' if (d.month, d.day) == (a_, b_) else 'dmy' if (d.month, d.day) == (b_, a_) else None
                    except (ValueError, OverflowError):
                        how = None
                    if how:
                        read_as.setdefault(c, {}).setdefault(how, 0); read_as[c][how] += 1
            if o != '':
                n_cells += 1
            if k:
                counts[k] = counts.get(k, 0) + 1
                name = header[c].strip() if c < len(header) else f'col{c + 1}'
                cols.setdefault(k, {}).setdefault(name, 0)
                cols[k][name] += 1
                ex = examples.setdefault(k, [])
                if len(ex) < 3:
                    shown = cells.get(c)
                    ex.append({'row': r + 1, 'col': name, 'csv': o[:60], 'cell': None if shown is None else shown[1][:60]})
    for r, ref in enumerate(rows):  # rows the sheet left out
        if r not in seen:
            for c, o in enumerate(ref):
                if o != '':
                    n_cells += 1
                    counts['missing'] = counts.get('missing', 0) + 1
    # A slash date Calc read month-first in a column that also holds a day-first-only date (13/05/2019)
    # was swapped, and the other way round: 03/05/2019 became 5 March in a column of 3 May dates.
    for c, how in read_as.items():
        ev = order.get(c, {})
        wrong = (how.get('mdy', 0) if ev.get('dmy') and not ev.get('mdy') else 0) + \
                (how.get('dmy', 0) if ev.get('mdy') and not ev.get('dmy') else 0)
        if wrong:
            name = header[c].strip() if c < len(header) else f'col{c + 1}'
            counts['date'] -= wrong
            cols['date'][name] -= wrong
            if not counts['date']:
                del counts['date']
            if not cols['date'][name]:
                del cols['date'][name]
            counts['date_swapped'] = counts.get('date_swapped', 0) + wrong
            sw = cols.setdefault('date_swapped', {})
            sw[name] = sw.get(name, 0) + wrong  # two columns may share a header
    return {'rows': len(rows), 'cells': n_cells, 'counts': counts, 'columns': cols, 'examples': examples}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--settings', default='A,B,C')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--redo', default='', help='comma-separated file names to compute again')
    a = ap.parse_args()
    man = json.load(open(os.path.join(a.data, 'manifest.json')))
    files = man['files'][:a.limit or None]
    res = json.load(open(a.out)) if os.path.exists(a.out) else {'files': {}}
    res['libreoffice'] = subprocess.run(['soffice', '--version'], capture_output=True, text=True).stdout.strip()
    res['settings'] = SETTINGS
    res['languages'] = LANG
    profile = tempfile.mkdtemp(prefix='csvdiff-lo-')
    work = tempfile.mkdtemp(prefix='csvdiff-out-')
    try:
        for i, f in enumerate(files):
            key = f['file']
            if key not in a.redo.split(',') and key in res['files'] and all(s in res['files'][key].get('settings', {}) for s in a.settings.split(',')):
                continue
            raw = open(os.path.join(a.data, key), 'rb').read()
            text, enc, sep = detect(raw)
            old = res['files'].get(key, {}).get('settings', {})  # a run with other --settings keeps the ones it didn't ask for
            entry = {'catalogue': f['catalogue'], 'encoding': enc, 'sep': sep, 'bytes': f['bytes'],
                     'truncated': f['truncated'], 'settings': dict(old)}
            src = os.path.join(work, key)
            with open(src, 'wb') as fh:  # LibreOffice reads the file with the charset we name
                fh.write(raw)
            for name in a.settings.split(','):
                opts = SETTINGS[name].format(sep=ord(sep), cs=CHARSET[enc], lang=LANG.get(f['catalogue'], 1033))
                t0 = time.time()
                x = convert(src, work, opts, profile)
                if not x:
                    entry['settings'][name] = {'error': 'conversion failed'}
                    continue
                d = diff_file(text, sep, x)
                d['seconds'] = round(time.time() - t0, 1)
                entry['settings'][name] = d
                os.remove(x)
            os.remove(src)
            res['files'][key] = entry
            json.dump(res, open(a.out, 'w'), indent=None, separators=(',', ':'))
            print(i + 1, key, enc, repr(sep), {k: v.get('counts') for k, v in entry['settings'].items()}, flush=True)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
