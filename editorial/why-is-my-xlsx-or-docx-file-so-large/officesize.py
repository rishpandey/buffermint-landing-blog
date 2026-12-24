"""Where the bytes of an .xlsx or .docx go, and what each fix saves (BufferMint blog, Dec 2026).

    python officesize.py DATA_DIR... > results.json      (Python 3.14 with Pillow 13 for the image fix)

An .xlsx or .docx is a ZIP of XML parts and media (Office Open XML, ECMA-376). For each file this reads
the ZIP directory and puts every part's compressed bytes (what it costs on disk) in one category
(CATEGORIES below), then measures what's inside:
  .xlsx  per sheet: the declared used range, cells written, cells that hold a value or formula, cells that
         hold only a format (empty `<c .../>`), the last row with a value; the style table (cell formats,
         named styles) and how many cell formats the sheets use; shared strings; pivot cache records.
  .docx  text characters, revision ids (rsid) in settings, tracked changes, embedded fonts, and for each
         picture its pixel size against the size it is shown at (pixels per inch).
Then it applies one fix at a time to a copy and records the new size of the whole file:
  rezip      every part recompressed with deflate level 9 (what the writer's compression left);
             rezip6 the same at zlib's default level 6, to tell a fast writer from level 9's extra squeeze
  images     each PNG/JPEG/GIF/BMP/TIFF re-encoded in its own format by Pillow (JPEG quality 85; PNG optimise),
             after downscaling to 220 pixels per inch at the size shown (.docx) or to 2,000 px on the long
             side where the size shown isn't known; a part is kept only when it got smaller
  empty      (.xlsx) every cell that holds only a format removed, and rows left with no cells
  drop_meta  thumbnail, printer settings and calcChain removed (each is rebuilt or optional)
and, measured but not applied: each opaque PNG/BMP/TIFF of 100 KB or more as a quality-85 JPEG (as_jpeg85).
LibreOffice re-saves are measured by resave.py, not here.
"""
import io, json, os, posixpath, re, sys, urllib.parse, zipfile, zlib
from collections import Counter

try:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 400_000_000
except ImportError:  # the image fix needs Pillow; everything else is stdlib
    Image = None

EMU_PER_INCH = 914400
TARGET_PPI = 220
LONG_SIDE = 2000

# (category, pattern) in order; the first match wins. Paths are lower-cased.
CATEGORIES = [
    ('media', r'^(xl|word|ppt)/media/'),
    ('embedded objects', r'^(xl|word)/embeddings/'),
    ('embedded fonts', r'^word/fonts/'),
    ('pivot cache', r'^xl/pivotcache/'),
    ('data model', r'^xl/model/'),  # the Power Pivot data model (item.data), a compressed copy of the source data
    ('sheet data', r'^xl/worksheets/sheet[^/]*\.xml$'),
    ('shared strings', r'^xl/sharedstrings\.xml$'),
    ('styles', r'^(xl|word)/styles\.xml$|^word/styleswitheffects\.xml$|^word/stylesWithEffects\.xml$'),
    ('document text', r'^word/(document|header\d*|footer\d*|footnotes|endnotes|comments[a-z]*)\.xml$'),
    ('charts and drawings', r'^(xl|word)/(charts|drawings|diagrams)/'),
    ('external links', r'^xl/externallinks/'),
    ('calc chain', r'^xl/calcchain\.xml$'),
    ('printer settings', r'/printersettings/'),
    ('thumbnail', r'^docprops/thumbnail'),
    ('macros', r'vbaproject\.bin$'),
    ('custom xml', r'^customxml/'),
    ('theme', r'/theme/'),
    ('glossary', r'^word/glossary/'),
]
CAT_RE = [(c, re.compile(p)) for c, p in CATEGORIES]
META = re.compile(r'^docprops/thumbnail|/printersettings/|^xl/calcchain\.xml$')
IMAGE_EXT = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tif', '.tiff')

EMPTY_CELL = re.compile(rb'<(?:\w+:)?c\b[^>]*/>|<((?:\w+:)?c)\b[^>]*>\s*</\1>')
EMPTY_ROW = re.compile(rb'<((?:\w+:)?row)\b[^>]*>\s*</\1>|<(?:\w+:)?row\b[^>]*/>')
ROW_NUM = re.compile(rb'<(?:\w+:)?row\b[^>]*?\br="(\d+)"')
CELL = re.compile(rb'<(?:\w+:)?c\b')
STYLE_ATTR = re.compile(rb'<(?:\w+:)?c\b[^>]*?\bs="(\d+)"')
DIMENSION = re.compile(rb'<(?:\w+:)?dimension\b[^>]*\bref="([^"]+)"')
ROW_END = re.compile(rb'</(?:\w+:)?row>')


def category(name):
    n = name.lower()
    for c, rx in CAT_RE:
        if rx.search(n):
            return c
    return 'other XML and parts'


def col_num(letters):
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n


def range_cells(ref):
    """Rows, columns and cells of an A1-style range (B2:D10 -> 9, 3, 27)."""
    m = re.fullmatch(r'\$?([A-Z]+)\$?(\d+)(?::\$?([A-Z]+)\$?(\d+))?', ref.strip().upper())
    if not m:
        return None
    c1, r1 = col_num(m[1]), int(m[2])
    c2, r2 = (col_num(m[3]), int(m[4])) if m[3] else (c1, r1)
    rows, cols = abs(r2 - r1) + 1, abs(c2 - c1) + 1
    return {'ref': ref, 'rows': rows, 'cols': cols, 'cells': rows * cols}


def scan_sheet(zf, name):
    """Stream one sheet: counts, last data row, and its XML with empty cells and rows removed (compressed size)."""
    st = {'cells': 0, 'empty_cells': 0, 'last_row_any': 0, 'last_row_data': 0, 'styles_used': set(), 'dimension': None}
    # level 9 on both sides, the level zip_size uses for the rezip the trim is counted against (deflate output
    # doesn't depend on how the input is chunked, so this equals the part's size in the rezipped file)
    comp = zlib.compressobj(9, zlib.DEFLATED, -15)
    orig = zlib.compressobj(9, zlib.DEFLATED, -15)
    trimmed = original = 0
    buf = b''

    def segment(seg, final=False):
        nonlocal trimmed, original
        original += len(orig.compress(seg))
        if st['dimension'] is None:
            m = DIMENSION.search(seg)
            if m:
                st['dimension'] = range_cells(m[1].decode())
        st['cells'] += len(CELL.findall(seg))
        st['empty_cells'] += len(EMPTY_CELL.findall(seg))
        st['styles_used'].update(int(s) for s in STYLE_ATTR.findall(seg))
        rows = ROW_NUM.findall(seg)
        if rows:
            st['last_row_any'] = max(st['last_row_any'], int(rows[-1]))
        t = EMPTY_ROW.sub(b'', EMPTY_CELL.sub(b'', seg))
        rows = ROW_NUM.findall(t)
        if rows:
            st['last_row_data'] = max(st['last_row_data'], int(rows[-1]))
        trimmed += len(comp.compress(t))

    with zf.open(name) as f:
        while True:
            chunk = f.read(1 << 22)
            if not chunk:
                break
            buf += chunk
            ends = list(ROW_END.finditer(buf))
            if ends:
                cut = ends[-1].end()
                segment(buf[:cut]); buf = buf[cut:]
    segment(buf, True)
    trimmed += len(comp.flush())
    original += len(orig.flush())
    st['empty_saving'] = original - trimmed  # level-9 deflate both ways
    st['data_cells'] = st['cells'] - st['empty_cells']
    st['trimmed_compressed'] = trimmed
    return st


def xlsx_details(zf, names):
    sheets, used = [], set()
    for n in names:
        if re.match(r'(?i)^xl/worksheets/sheet[^/]*\.xml$', n):
            s = scan_sheet(zf, n)
            used |= s.pop('styles_used')
            s['part'] = n
            sheets.append(s)
    out = {'sheets': sheets}
    if 'xl/styles.xml' in names:
        x = zf.read('xl/styles.xml')
        def count(tag):
            m = re.search(rb'<(?:\w+:)?' + tag + rb'\b[^>]*\bcount="(\d+)"', x)
            return int(m[1]) if m else 0
        out['cell_formats'] = count(b'cellXfs')
        out['named_styles'] = count(b'cellStyles')
        out['fonts'] = count(b'fonts')
        out['cell_formats_used'] = len(used)
    if 'xl/sharedStrings.xml' in names:
        x = zf.read('xl/sharedStrings.xml')[:4096]
        m = re.search(rb'uniqueCount="(\d+)"', x); m2 = re.search(rb'\bcount="(\d+)"', x)
        out['shared_strings'] = {'unique': int(m[1]) if m else None, 'uses': int(m2[1]) if m2 else None}
    pc = [i for i in zf.infolist() if re.match(r'(?i)^xl/pivotCache/pivotCacheRecords', i.filename)]
    out['pivot_records_bytes'] = sum(i.compress_size for i in pc)
    return out


def docx_details(zf, names):
    out = {}
    doc = zf.read('word/document.xml')
    out['text_chars'] = sum(len(t) for t in re.findall(rb'<w:t(?:\s[^>]*)?>([^<]*)</w:t>', doc))
    out['tracked_changes'] = len(re.findall(rb'<w:(?:ins|del)\b', doc))
    if 'word/settings.xml' in names:
        out['rsids'] = len(re.findall(rb'<w:rsid\b', zf.read('word/settings.xml')))
    out['embedded_fonts'] = sum(1 for n in names if n.lower().startswith('word/fonts/'))
    # pictures: the size shown (wp:extent, EMU) for each relationship id, then its target
    rels = {}
    for part in [n for n in names if re.match(r'word/_rels/[^/]+\.xml\.rels$', n)]:
        src = 'word/' + part.split('/')[-1][:-5]
        for rel in re.findall(rb'<(?:\w+:)?Relationship\b[^>]*>', zf.read(part)):
            rid, tgt = re.search(rb'\bId="([^"]+)"', rel), re.search(rb'\bTarget="([^"]+)"', rel)
            if not rid or not tgt or re.search(rb'TargetMode\s*=\s*["\']External', rel):
                continue  # a linked (not embedded) picture has no part in the package
            t = urllib.parse.unquote(tgt[1].decode())  # part names are percent-encoded in rels ("my%20pic.png")
            # an absolute target is from the package root; a relative one from word/
            rels[(src, rid[1].decode())] = posixpath.normpath(t.lstrip('/') if t.startswith('/') else 'word/' + t)
    shown = {}
    for src in [n for n in names if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n)]:
        x = doc if src == 'word/document.xml' else zf.read(src)
        for block in re.findall(rb'<w:drawing>.*?</w:drawing>', x, re.S):
            ext = re.search(rb'<wp:extent cx="(\d+)" cy="(\d+)"', block)
            # a cropped picture (a:srcRect, in 1/1000 of a percent per side) shows only part of its pixels in
            # the extent: scale the extent up to the whole picture's size on the page
            crop = re.search(rb'<a:srcRect\b([^>]*)/?>', block)
            fx = fy = 1.0
            if crop:
                side = {k.decode(): int(v) for k, v in re.findall(rb'\b([ltrb])="(-?\d+)"', crop[1])}
                fx = max(0.01, 1 - (side.get('l', 0) + side.get('r', 0)) / 100000)
                fy = max(0.01, 1 - (side.get('t', 0) + side.get('b', 0)) / 100000)
            for rid in re.findall(rb'r:embed="([^"]+)"', block):
                tgt = rels.get((src, rid.decode()))
                if ext and tgt:
                    cx, cy = round(int(ext[1]) / fx), round(int(ext[2]) / fy)
                    prev = shown.get(tgt)
                    if not prev or cx > prev[0]:  # the largest place it is shown
                        shown[tgt] = (cx, cy)
    out['shown'] = shown
    return out


def image_info(data):
    if Image is None:
        return None
    try:
        im = Image.open(io.BytesIO(data))
        return {'format': im.format, 'px': list(im.size), 'mode': im.mode}
    except Exception:  # noqa: BLE001 (EMF, WMF, SVG or a broken image)
        return None


def as_jpeg85(data, info):
    """JPEG quality-85 size of an opaque PNG/BMP/TIFF of 100 KB or more at the same pixel size, else None.
    (A photo saved as PNG; text and line art would blur, so this is a measure, not a fix applied.)"""
    if Image is None or not info or info.get('format') not in ('PNG', 'BMP', 'TIFF') or len(data) < 100_000:
        return None
    try:
        im = Image.open(io.BytesIO(data)); im.load()
    except Exception:  # noqa: BLE001
        return None
    if im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info:
        return None
    b = io.BytesIO()
    im.convert('L' if im.mode in ('1', 'L', 'I;16', 'I') else 'RGB').save(b, 'JPEG', quality=85, optimize=True)
    return len(b.getvalue())


def shrink_image(name, data, shown):
    """Re-encoded bytes, or None if Pillow can't make it smaller."""
    if Image is None or not name.lower().endswith(IMAGE_EXT):
        return None
    try:
        im = Image.open(io.BytesIO(data)); im.load()
    except Exception:  # noqa: BLE001
        return None
    fmt = im.format
    if getattr(im, 'n_frames', 1) > 1:  # an animated GIF or multi-page TIFF would keep only its first frame
        return None
    w, h = im.size
    if shown and shown[0] > 0 and shown[1] > 0:
        tw = round(TARGET_PPI * shown[0] / EMU_PER_INCH); th = round(TARGET_PPI * shown[1] / EMU_PER_INCH)
        scale = min(1.0, max(tw / w, th / h))
    else:
        scale = min(1.0, LONG_SIDE / max(w, h))
    b = io.BytesIO()
    try:
        if scale < 1.0:  # inside the try: some modes (PA, some I;16) can't be resampled; then the picture is left as is
            im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.LANCZOS)
        if fmt == 'JPEG':
            im.convert('RGB' if im.mode not in ('L', 'RGB', 'CMYK') else im.mode).save(b, 'JPEG', quality=85, optimize=True)
        elif fmt == 'PNG':
            im.save(b, 'PNG', optimize=True)
        elif fmt == 'GIF':
            im.save(b, 'GIF', optimize=True)
        elif fmt in ('BMP', 'TIFF'):
            im.save(b, fmt, compression='tiff_deflate') if fmt == 'TIFF' else im.save(b, 'BMP')
        else:
            return None
    except Exception:  # noqa: BLE001
        return None
    out = b.getvalue()
    return out if len(out) < len(data) else None


class Sink:
    """A seekable stream that keeps no bytes, only the size of what was written. Seekable, so ZipFile writes
    a plain ZIP (sizes patched into each local header) with no data descriptors or zip64 extras: the same
    bytes rezip.py writes to a real file."""
    def __init__(self):
        self.pos = self.n = 0

    def write(self, b):
        self.pos += len(b)
        self.n = max(self.n, self.pos)
        return len(b)

    def tell(self):
        return self.pos

    def seekable(self):
        return True

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.n + off
        return self.pos

    def flush(self):
        pass


def zip_size(zf, keep=lambda n: True, replace=None, level=9):
    """Size of a ZIP of zf's parts (those keep() allows; replace maps name -> new bytes), deflate level 9.
    Parts are streamed in 4 MB chunks, so a sheet of hundreds of MB never sits in memory."""
    replace = replace or {}
    sink = Sink()
    with zipfile.ZipFile(sink, 'w') as z:
        for i in zf.infolist():
            if i.is_dir() or not keep(i.filename):
                continue
            zi = zipfile.ZipInfo(i.filename, (1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.compress_level = level
            # zip64 only for a part that needs it (ZipFile decides from file_size), as a real rezip does
            zi.file_size = len(replace[i.filename]) if i.filename in replace else i.file_size
            with z.open(zi, 'w') as w:
                if i.filename in replace:
                    w.write(replace[i.filename])
                else:
                    with zf.open(i) as f:
                        while chunk := f.read(1 << 22):
                            w.write(chunk)
    return sink.n


def analyse(path):
    fmt = 'xlsx' if path.lower().endswith('.xlsx') else 'docx'
    size = os.path.getsize(path)
    zf = zipfile.ZipFile(path)
    infos = [i for i in zf.infolist() if not i.is_dir()]
    names = [i.filename for i in infos]
    by_cat, uncomp_cat = Counter(), Counter()
    stored = 0
    for i in infos:
        by_cat[category(i.filename)] += i.compress_size
        uncomp_cat[category(i.filename)] += i.file_size
        if i.compress_type == zipfile.ZIP_STORED and i.file_size > 1024:
            stored += i.file_size
    r = {'file': os.path.basename(path), 'format': fmt, 'bytes': size, 'parts': len(infos),
         'by_category': dict(by_cat), 'uncompressed_by_category': dict(uncomp_cat),
         'zip_overhead': size - sum(by_cat.values()), 'stored_bytes': stored}
    r.update(xlsx_details(zf, names) if fmt == 'xlsx' else docx_details(zf, names))
    shown = r.pop('shown', {})
    images = []
    for i in infos:
        if category(i.filename) == 'media':
            data = zf.read(i.filename) if i.file_size < 200_000_000 else b''
            info = image_info(data) or {'format': os.path.splitext(i.filename)[1].lstrip('.').upper() or '?'}
            info.update(part=i.filename, bytes=i.compress_size)
            j = as_jpeg85(data, info)
            if j is not None:
                info['as_jpeg85'] = j
            s = shown.get(i.filename)
            if s and info.get('px'):
                info['shown_in'] = [round(s[0] / EMU_PER_INCH, 2), round(s[1] / EMU_PER_INCH, 2)]
                info['ppi'] = round(info['px'][0] / (s[0] / EMU_PER_INCH)) if s[0] else None
            images.append(info)
    r['images'] = images
    # fixes, one at a time, each measured as the whole file's new size
    base = zip_size(zf)
    fixes = {'rezip': base, 'rezip6': zip_size(zf, level=6)}
    replace = {}
    for i in infos:
        if category(i.filename) == 'media' and i.file_size < 200_000_000:
            s = shrink_image(i.filename, zf.read(i.filename), shown.get(i.filename))
            if s is not None:
                replace[i.filename] = s
    fixes['images'] = zip_size(zf, replace=replace) if replace else base
    fixes['images_changed'] = len(replace)
    if fmt == 'xlsx':
        # each sheet's saving from the stream (deflate level 9 before and after, as in the rezip), taken off it
        fixes['empty'] = base - sum(s['empty_saving'] for s in r['sheets'])
    fixes['drop_meta'] = zip_size(zf, keep=lambda n: not META.search(n.lower()))
    r['fixes'] = fixes
    return r


def main():
    files = []
    for d in sys.argv[1:]:
        for fn in sorted(os.listdir(d)):
            if fn.endswith(('.xlsx', '.docx')):
                files.append(os.path.join(d, fn))
    out = []
    for p in files:
        try:
            out.append(analyse(p))
        except Exception as e:  # noqa: BLE001
            out.append({'file': os.path.basename(p), 'error': f'{type(e).__name__}: {e}'})
        print(os.path.basename(p), file=sys.stderr, flush=True)
    json.dump(out, sys.stdout, indent=1)


if __name__ == '__main__':
    main()
