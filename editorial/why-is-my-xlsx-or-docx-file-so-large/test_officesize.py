"""Tests for officesize.py on small hand-made packages whose answers are known.

    python -I test_officesize.py   (Python 3.14; the picture tests need Pillow 13 and are skipped without it,
                                    as in the landing check's system python; our venv: /home/agent/officestudy-venv)
"""
import io, os, sys, tempfile, unittest, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import officesize as o  # noqa: E402

try:
    from PIL import Image
except ImportError:
    Image = None
HAVE_PIL = Image is not None
needs_pil = unittest.skipUnless(HAVE_PIL, 'Pillow not installed')

CT = b'<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>'


def sheet(data_rows, empty_rows, cols=5):
    rows = []
    for r in range(1, data_rows + 1):
        rows.append(f'<row r="{r}">' + ''.join(f'<c r="{chr(64 + c)}{r}" s="1"><v>{r * c}</v></c>' for c in range(1, cols + 1)) + '</row>')
    for r in range(data_rows + 1, data_rows + empty_rows + 1):
        rows.append(f'<row r="{r}">' + ''.join(f'<c r="{chr(64 + c)}{r}" s="2"/>' for c in range(1, cols + 1)) + '</row>')
    last = data_rows + empty_rows
    return (f'<worksheet><dimension ref="A1:{chr(64 + cols)}{last}"/><sheetData>' + ''.join(rows) + '</sheetData></worksheet>').encode()


def png(w, h):
    b = io.BytesIO()
    Image.effect_noise((w, h), 60).convert('RGB').save(b, 'PNG')
    return b.getvalue()


def jpeg(w, h):
    b = io.BytesIO()
    Image.effect_noise((w, h), 60).convert('RGB').save(b, 'JPEG', quality=100)
    return b.getvalue()


def write_zip(path, parts, stored=()):
    with zipfile.ZipFile(path, 'w') as z:
        for n, d in parts.items():
            z.writestr(n, d, zipfile.ZIP_STORED if n in stored else zipfile.ZIP_DEFLATED, 1)


class Xlsx(unittest.TestCase):
    @classmethod
    def setUpClass(cls):  # built and analysed once: the picture makes it slow
        self = cls
        self.dir = tempfile.mkdtemp()
        self.path = os.path.join(self.dir, 'a.xlsx')
        styles = b'<styleSheet><fonts count="1"/><cellXfs count="40"/><cellStyles count="300"/></styleSheet>'
        parts = {
            '[Content_Types].xml': CT, 'xl/workbook.xml': b'<workbook/>',
            'xl/worksheets/sheet1.xml': sheet(10, 5000),
            'xl/styles.xml': styles,
            'xl/sharedStrings.xml': b'<sst count="7" uniqueCount="3"/>',
            'docProps/thumbnail.jpeg': os.urandom(3000),
            'xl/printerSettings/printerSettings1.bin': os.urandom(4000),
        }
        if HAVE_PIL:
            parts['xl/media/image1.png'] = png(2400, 1200)
        write_zip(self.path, parts, stored={'xl/media/image1.png'})
        self.r = o.analyse(self.path)

    def test_categories_add_up_to_the_file(self):
        self.assertEqual(sum(self.r['by_category'].values()) + self.r['zip_overhead'], os.path.getsize(self.path))
        self.assertIn('sheet data', self.r['by_category'])
        self.assertIn('thumbnail', self.r['by_category'])
        self.assertIn('printer settings', self.r['by_category'])

    def test_sheet_counts(self):
        s = self.r['sheets'][0]
        self.assertEqual(s['cells'], 5 * 5010)
        self.assertEqual(s['empty_cells'], 5 * 5000)
        self.assertEqual(s['data_cells'], 50)
        self.assertEqual(s['last_row_any'], 5010)
        self.assertEqual(s['last_row_data'], 10)
        self.assertEqual(s['dimension']['cells'], 5 * 5010)
        self.assertGreater(s['empty_saving'], 0)

    def test_styles(self):
        self.assertEqual(self.r['cell_formats'], 40)
        self.assertEqual(self.r['named_styles'], 300)
        self.assertEqual(self.r['cell_formats_used'], 2)
        self.assertEqual(self.r['shared_strings'], {'unique': 3, 'uses': 7})

    def test_fixes(self):
        f = self.r['fixes']
        self.assertLess(f['empty'], f['rezip'])
        self.assertIn('rezip6', f)
        self.assertLess(f['drop_meta'], f['rezip'])

    @needs_pil
    def test_picture_fixes(self):
        f = self.r['fixes']
        self.assertIn('media', self.r['by_category'])
        self.assertGreater(self.r['stored_bytes'], 0)
        self.assertEqual(f['images_changed'], 1)  # 2400 px wide -> 2000 px
        self.assertLess(f['images'], f['rezip'])
        self.assertEqual(self.r['images'][0]['px'], [2400, 1200])
        self.assertLess(self.r['images'][0]['as_jpeg85'], self.r['images'][0]['bytes'])  # opaque noise PNG, 8.6 MB

    @needs_pil
    def test_as_jpeg85_skips_transparent_and_small(self):
        b = io.BytesIO(); Image.effect_noise((600, 600), 60).convert('RGBA').save(b, 'PNG')
        self.assertIsNone(o.as_jpeg85(b.getvalue(), {'format': 'PNG'}))
        b = io.BytesIO(); Image.new('RGB', (50, 50)).save(b, 'PNG')
        self.assertIsNone(o.as_jpeg85(b.getvalue(), {'format': 'PNG'}))
        self.assertIsNone(o.as_jpeg85(b'x' * 200_000, {'format': 'JPEG'}))

    def test_empty_fix_equals_rezip_with_the_trimmed_sheet(self):
        # the trim's saving and the rezip must be measured at the same level (a review found level 6 against 9)
        import zipfile as zf_
        z = zf_.ZipFile(self.path)
        x = z.read('xl/worksheets/sheet1.xml')
        trimmed = o.EMPTY_ROW.sub(b'', o.EMPTY_CELL.sub(b'', x))
        self.assertEqual(self.r['fixes']['empty'], o.zip_size(z, replace={'xl/worksheets/sheet1.xml': trimmed}))

    def test_long_sheet_streams_in_chunks(self):
        p = os.path.join(self.dir, 'b.xlsx')
        write_zip(p, {'[Content_Types].xml': CT, 'xl/workbook.xml': b'<workbook/>', 'xl/worksheets/sheet1.xml': sheet(20000, 200000)})
        r = o.analyse(p)
        # zlib levels aren't monotonic on very repetitive XML (level 6 can lose to 1), so only sanity bounds
        for k in ('rezip', 'rezip6'):
            self.assertLess(r['fixes'][k], 2 * r['bytes'])
            self.assertGreater(r['fixes'][k], r['bytes'] // 4)
        z = zipfile.ZipFile(p)
        trimmed = o.EMPTY_ROW.sub(b'', o.EMPTY_CELL.sub(b'', z.read('xl/worksheets/sheet1.xml')))
        self.assertEqual(r['fixes']['empty'], o.zip_size(z, replace={'xl/worksheets/sheet1.xml': trimmed}))  # across chunks too
        s = r['sheets'][0]  # about 9 MB of XML: several 4 MB chunks, cut at row ends
        self.assertEqual(s['data_cells'], 100000)
        self.assertEqual(s['empty_cells'], 1000000)
        self.assertEqual(s['last_row_data'], 20000)
        self.assertEqual(s['last_row_any'], 220000)

    def test_prefixed_and_open_close_empty_cells(self):
        x = (b'<x:worksheet><x:sheetData><x:row r="1"><x:c r="A1"><x:v>1</x:v></x:c><x:c r="B1" s="3"></x:c></x:row>'
             b'<x:row r="2"><x:c r="A2" s="3"/></x:row></x:sheetData></x:worksheet>')
        p = os.path.join(self.dir, 'c.xlsx')
        write_zip(p, {'[Content_Types].xml': CT, 'xl/workbook.xml': b'<workbook/>', 'xl/worksheets/sheet1.xml': x})
        s = o.analyse(p)['sheets'][0]
        self.assertEqual((s['cells'], s['empty_cells'], s['last_row_data'], s['last_row_any']), (3, 2, 1, 2))


class Docx(unittest.TestCase):
    @needs_pil
    def test_picture_shown_small_is_downscaled(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, 'a.docx')
        cx = 2 * o.EMU_PER_INCH  # shown 2 inches wide
        doc = (b'<w:document><w:body><w:p><w:r><w:t>Hello world</w:t></w:r></w:p><w:p><w:r><w:drawing><wp:inline>'
               b'<wp:extent cx="%d" cy="%d"/><a:blip r:embed="rId5"/></wp:inline></w:drawing></w:r></w:p>'
               b'<w:ins w:id="1"/></w:body></w:document>') % (cx, cx // 2)
        rels = b'<Relationships><Relationship Id="rId5" Type="image" Target="media/image1.jpeg"/></Relationships>'
        write_zip(p, {'[Content_Types].xml': CT, 'word/document.xml': doc, 'word/_rels/document.xml.rels': rels,
                      'word/media/image1.jpeg': jpeg(2400, 1200),
                      'word/settings.xml': b'<w:settings><w:rsids><w:rsid w:val="1"/><w:rsid w:val="2"/></w:rsids></w:settings>',
                      'word/fonts/font1.odttf': os.urandom(3000)})
        r = o.analyse(p)
        self.assertEqual(r['format'], 'docx')
        self.assertEqual(r['text_chars'], 11)
        self.assertEqual(r['tracked_changes'], 1)
        self.assertEqual(r['rsids'], 2)
        self.assertEqual(r['embedded_fonts'], 1)
        img = r['images'][0]
        self.assertEqual(img['ppi'], 1200)  # 2400 px over 2 in
        self.assertEqual(img['shown_in'], [2.0, 1.0])
        self.assertEqual(r['fixes']['images_changed'], 1)
        self.assertLess(r['fixes']['images'], r['fixes']['rezip'] / 3)  # to 440 px wide
        self.assertIn('embedded fonts', r['by_category'])


class Docx2(unittest.TestCase):
    def test_absolute_and_external_targets(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, 'b.docx')
        doc = (b'<w:document><w:body><w:p><w:r><w:drawing><wp:inline><wp:extent cx="914400" cy="914400"/>'
               b'<a:blip r:embed="rId1"/></wp:inline></w:drawing></w:r></w:p><w:p><w:r><w:drawing><wp:inline>'
               b'<wp:extent cx="914400" cy="914400"/><a:blip r:embed="rId2"/></wp:inline></w:drawing></w:r></w:p></w:body></w:document>')
        rels = (b'<Relationships><Relationship Target="/word/media/a.png" Type="image" Id="rId1"/>'
                b'<Relationship Id="rId2" Type="image" Target="http://example.com/b.png" TargetMode="External"/></Relationships>')
        write_zip(p, {'[Content_Types].xml': CT, 'word/document.xml': doc, 'word/_rels/document.xml.rels': rels,
                      'word/media/a.png': b'x' * 10})
        zf = zipfile.ZipFile(p)
        o.docx_details(zf, zf.namelist())  # must not raise on the external target
        self.assertEqual(o.docx_details(zf, zf.namelist())['shown'], {'word/media/a.png': (914400, 914400)})

    def test_a_picture_that_cannot_be_resized_is_left_alone(self):
        # a stub Image module (no Pillow needed, so the landing check runs it): resize raises as on mode PA
        class Im:
            format, size, mode, info = 'PNG', (3000, 100), 'PA', {}
            def load(self): pass
            def resize(self, *a, **k): raise ValueError('image has wrong mode')
        class Stub:
            LANCZOS = 1
            @staticmethod
            def open(_): return Im()
        orig = o.Image
        o.Image = Stub
        try:
            self.assertIsNone(o.shrink_image('word/media/x.png', b'\x89PNG fake', None))
        finally:
            o.Image = orig

    def test_percent_encoded_and_dotted_targets(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, 'c.docx')
        doc = (b'<w:document><w:body><w:p><w:r><w:drawing><wp:inline><wp:extent cx="914400" cy="457200"/>'
               b'<a:blip r:embed="rId1"/></wp:inline></w:drawing></w:r></w:p><w:p><w:r><w:drawing><wp:inline>'
               b'<wp:extent cx="914400" cy="914400"/><a:blip r:embed="rId2"/></wp:inline></w:drawing></w:r></w:p></w:body></w:document>')
        rels = (b'<Relationships><Relationship Id="rId1" Target="media/my%20pic.png"/>'
                b'<Relationship Id="rId2" Target="/word/media/../media/b.png"/></Relationships>')
        write_zip(p, {'[Content_Types].xml': CT, 'word/document.xml': doc, 'word/_rels/document.xml.rels': rels,
                      'word/media/my pic.png': b'x', 'word/media/b.png': b'y'})
        zf = zipfile.ZipFile(p)
        self.assertEqual(o.docx_details(zf, zf.namelist())['shown'],
                         {'word/media/my pic.png': (914400, 457200), 'word/media/b.png': (914400, 914400)})


class Summary(unittest.TestCase):
    def test_a_file_missing_from_the_manifests_stops_the_summary(self):
        import json, subprocess
        d = tempfile.mkdtemp()
        res = [{'file': f'au-xlsx-00{i}.xlsx', 'format': 'xlsx', 'bytes': 10, 'by_category': {'sheet data': 9}, 'fixes': {},
                'sheets': [], 'images': [], 'stored_bytes': 0} for i in range(2)]
        for n, v in (('r.json', res), ('rs.json', []), ('f.json', {'files': {}}), ('m.json', {'files': []})):
            json.dump(v, open(os.path.join(d, n), 'w'))
        run = subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'summarize.py')]
                             + [os.path.join(d, n) for n in ('r.json', 'rs.json', 'f.json', 'm.json')], capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn('in no manifest', run.stderr)


class Units(unittest.TestCase):
    def test_range_cells(self):
        self.assertEqual(o.range_cells('B2:D10')['cells'], 27)
        self.assertEqual(o.range_cells('A1:XFD1048576')['cells'], 16384 * 1048576)
        self.assertEqual(o.range_cells('A1')['cells'], 1)
        self.assertIsNone(o.range_cells('nonsense'))

    def test_category(self):
        self.assertEqual(o.category('xl/worksheets/sheet12.xml'), 'sheet data')
        self.assertEqual(o.category('xl/worksheets/_rels/sheet1.xml.rels'), 'other XML and parts')
        self.assertEqual(o.category('xl/pivotCache/pivotCacheRecords1.xml'), 'pivot cache')
        self.assertEqual(o.category('word/media/image3.emf'), 'media')
        self.assertEqual(o.category('word/header2.xml'), 'document text')
        self.assertEqual(o.category('xl/model/item.data'), 'data model')


class Rezip(unittest.TestCase):
    def test_zip_size_is_what_rezip_py_writes(self):
        # the measured size must be a plain ZIP's, as rezip.py writes it: no zip64 extras or data descriptors
        import subprocess
        d = tempfile.mkdtemp()
        src, dst = os.path.join(d, 'a.xlsx'), os.path.join(d, 'b.xlsx')
        parts = {'[Content_Types].xml': CT, 'xl/workbook.xml': b'<workbook/>', 'xl/worksheets/sheet1.xml': sheet(200, 50)}
        parts.update({f'xl/x{i}.xml': b'<x/>' * i for i in range(30)})  # many small parts: per-part overhead shows
        write_zip(src, parts)
        subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rezip.py'), src, dst],
                       check=True)
        with zipfile.ZipFile(src) as zf:
            self.assertEqual(o.zip_size(zf), os.path.getsize(dst))
            self.assertLess(o.zip_size(zf, level=6), os.path.getsize(src))

    def test_sink_counts_like_a_file_after_seeks(self):
        s = o.Sink()
        s.write(b'abcdef'); s.seek(2); s.write(b'XY')
        self.assertEqual((s.n, s.tell()), (6, 4))
        s.seek(0, 2)
        self.assertEqual(s.tell(), 6)


class Pictures(unittest.TestCase):
    def test_a_cropped_picture_counts_its_whole_size_on_the_page(self):
        # shown 1 in wide with half the picture cropped away (l=50%): the whole picture is 2 in at that scale
        d = tempfile.mkdtemp()
        p = os.path.join(d, 'c.docx')
        doc = (b'<w:document><w:body><w:p><w:r><w:drawing><wp:inline><wp:extent cx="914400" cy="914400"/>'
               b'<pic:blipFill><a:blip r:embed="rId1"/><a:srcRect l="50000"/></pic:blipFill></wp:inline></w:drawing>'
               b'</w:r></w:p></w:body></w:document>')
        rels = b'<Relationships><Relationship Id="rId1" Target="media/a.png"/></Relationships>'
        write_zip(p, {'[Content_Types].xml': CT, 'word/document.xml': doc, 'word/_rels/document.xml.rels': rels,
                      'word/media/a.png': b'x'})
        zf = zipfile.ZipFile(p)
        self.assertEqual(o.docx_details(zf, zf.namelist())['shown'], {'word/media/a.png': (1828800, 914400)})

    def test_an_animated_picture_is_left_alone(self):
        class Im:
            format, size, mode, info, n_frames = 'GIF', (100, 100), 'P', {}, 40
            def load(self): pass
            def save(self, b, *a, **k): b.write(b'g')  # one frame: smaller, so it would count as a saving
        class Stub:
            LANCZOS = 1
            @staticmethod
            def open(_): return Im()
        orig = o.Image
        o.Image = Stub
        try:
            self.assertIsNone(o.shrink_image('word/media/x.gif', b'GIF89a fake', None))
        finally:
            o.Image = orig


if __name__ == '__main__':
    unittest.main()
