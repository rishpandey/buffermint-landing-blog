"""Tests for csvdiff.py. python3 -I -m unittest test_csvdiff  (the LibreOffice tests need soffice)."""
import json, os, shutil, subprocess, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import csvdiff  # noqa: E402
import summarize  # noqa: E402
import ourrule  # noqa: E402

PILOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pilot.csv')


class Classify(unittest.TestCase):
    def n(self, val, fmt='General'):
        return ('n', val, fmt, None)

    def test_unchanged(self):
        for o, v in [('5', '5'), ('-7', '-7'), ('0.5', '0.5'), ('1234567890123456', '1234567890123456'), ('0', '0')]:
            self.assertIsNone(csvdiff.classify(o, self.n(v)), o)
        self.assertIsNone(csvdiff.classify('abc', ('s', 'abc', 'General', None)))
        self.assertIsNone(csvdiff.classify('a\r\nb', ('s', 'a\nb', 'General', None)))
        self.assertIsNone(csvdiff.classify('', None))

    def test_lost(self):
        self.assertEqual(csvdiff.classify('007', self.n('7')), 'leading_zero')
        self.assertEqual(csvdiff.classify('00', self.n('0')), 'leading_zero')
        self.assertEqual(csvdiff.classify('-007', self.n('-7')), 'leading_zero')
        self.assertEqual(csvdiff.classify('12345678901234567', self.n('12345678901234600')), 'rounded_integer')
        self.assertEqual(csvdiff.classify('9999999999999999', self.n('10000000000000000')), 'rounded_integer')
        self.assertEqual(csvdiff.classify('12,345,678,901,234,567', self.n('12345678901234600')), 'rounded_integer')
        self.assertEqual(csvdiff.classify('45.48664778981412', self.n('45.4866477898141')), 'rounded_decimal')
        self.assertEqual(csvdiff.classify('+44', self.n('44')), 'plus_sign')
        self.assertEqual(csvdiff.classify('65+', self.n('65')), 'trailing_sign')
        self.assertEqual(csvdiff.classify('5-', self.n('-5')), 'trailing_sign')
        self.assertEqual(csvdiff.classify('=1+1', ('n', '2', 'General', '1+1')), 'formula')
        self.assertEqual(csvdiff.classify('1E400', self.n('1.7976931348623157E+308', '@')), 'overflow')
        # codes that look like E-notation: the text can't be got back from the number
        self.assertEqual(csvdiff.classify('426E40', self.n('4.26E+042')), 'code_as_number')
        self.assertEqual(csvdiff.classify('072E47', self.n('7.2E+048')), 'code_as_number')
        self.assertEqual(csvdiff.classify('32E03', self.n('32000')), 'code_as_number')
        self.assertEqual(csvdiff.classify('000550307131E0', self.n('550307131')), 'code_as_number')
        self.assertIn('code_as_number', csvdiff.LOST)

    def test_same_value_other_text(self):
        self.assertEqual(csvdiff.classify('3.50', self.n('3.5')), 'number_format')
        self.assertEqual(csvdiff.classify('.5', self.n('0.5')), 'number_format')
        self.assertEqual(csvdiff.classify('-0', self.n('0')), 'number_format')
        self.assertEqual(csvdiff.classify('1,234', self.n('1234')), 'thousands')
        self.assertEqual(csvdiff.classify('1.5E+05', self.n('150000')), 'scientific')
        self.assertEqual(csvdiff.classify('2e-3', self.n('0.002')), 'scientific')
        self.assertEqual(csvdiff.classify(' 5 ', self.n('5')), 'spaces_trimmed')
        self.assertEqual(csvdiff.classify('(12)', self.n('-12')), 'paren_negative')

    def test_types(self):
        self.assertEqual(csvdiff.classify('2024-03-05', self.n('45356', 'yyyy\\-mm\\-dd')), 'date')
        self.assertEqual(csvdiff.classify('12:30', self.n('0.52', 'hh:mm:ss\\ AM/PM')), 'date')
        self.assertEqual(csvdiff.classify('5%', self.n('0.05', '0.00%')), 'percent')
        self.assertEqual(csvdiff.classify('$5', self.n('5', '[$$-409]#,##0.00')), 'currency')
        self.assertEqual(csvdiff.classify('TRUE', ('b', '1', 'x', None)), 'boolean')
        self.assertEqual(csvdiff.classify('x', None), 'missing')
        self.assertFalse(csvdiff.is_date_format('0.00E+00'))
        self.assertFalse(csvdiff.is_date_format('"Day"0'))

    def test_header_row(self):
        self.assertEqual(csvdiff.header_row([['Title', '', ''], ['a', 'b', 'c'], ['1', '2', '3']]), ['a', 'b', 'c'])
        self.assertEqual(csvdiff.header_row([['', '', ''], ['a', 'b', ''], ['1', '2', '3']]), ['1', '2', '3'])
        self.assertEqual(csvdiff.header_row([['a', 'b'], ['1', '2']]), ['a', 'b'])
        self.assertEqual(csvdiff.header_row([]), [])

    def test_detect(self):
        self.assertEqual(csvdiff.detect(b'\xef\xbb\xbfa;b\n1;2\n')[1:], ('utf-8', ';'))
        self.assertEqual(csvdiff.detect('caf\xe9,b\n'.encode('cp1252'))[1:], ('cp1252', ','))


class OurRule(unittest.TestCase):
    def test_rule(self):
        n = ourrule.as_number
        for v in ('5', '-7', '0.5', '3.50', '123456789012345', '-007'):
            self.assertTrue(n(v), v)
        for v in ('007', '02134', '1234567890123456', '+44', '1E5', '1,234', '2024-03-05', '65+', ' 5', '.5'):
            self.assertFalse(n(v), v)
        self.assertEqual(ourrule.js_number('3.50'), '3.5')
        self.assertEqual(ourrule.js_number('-007'), '-7')
        self.assertEqual(ourrule.js_number('42'), '42')


class Dedupe(unittest.TestCase):
    def test_same_file_twice_counts_once(self):
        files = {'a.csv': 1, 'b.csv': 2, 'c.csv': 3}
        man = {'files': [{'file': 'a.csv', 'sha256': 'x'}, {'file': 'b.csv', 'sha256': 'y'},
                         {'file': 'c.csv', 'sha256': 'x'}, {'file': 'gone.csv', 'sha256': 'y'}]}
        kept, dups = summarize.dedupe(files, man)
        self.assertEqual(kept, {'a.csv': 1, 'b.csv': 2})
        self.assertEqual(dups, {'c.csv': 'a.csv'})


class Kinds(unittest.TestCase):
    def test_headers(self):
        k = summarize.kind
        self.assertEqual(k('BD_PER_ADD_PCODE'), 'postcode')
        self.assertEqual(k('Postal Code'), 'postcode')
        self.assertEqual(k('ZipCode'), 'postcode')
        self.assertEqual(k('Telephone'), 'phone')
        self.assertEqual(k('Month'), 'date or time part')
        self.assertEqual(k('REF_DATE'), 'date or time part')
        self.assertEqual(k('Account Code'), 'code or ID')
        self.assertEqual(k('LGA_CODE_2021'), 'code or ID')
        self.assertEqual(k('ObjectId'), 'code or ID')
        self.assertEqual(k('Amount'), 'other')


@unittest.skipUnless(shutil.which('soffice'), 'needs LibreOffice')
class Pilot(unittest.TestCase):
    """The pilot file holds one example of each change; this is what decided which classes to report."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        shutil.copy(PILOT, os.path.join(cls.tmp, 'pilot.csv'))
        json.dump({'files': [{'file': 'pilot.csv', 'catalogue': 'pilot', 'bytes': 1, 'truncated': False}]},
                  open(os.path.join(cls.tmp, 'manifest.json'), 'w'))
        out = os.path.join(cls.tmp, 'r.json')
        subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(PILOT), 'csvdiff.py'),
                        '--data', cls.tmp, '--out', out], check=True, capture_output=True)
        cls.r = json.load(open(out))['files']['pilot.csv']['settings']

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def cols(self, s, k):
        return set(self.r[s]['columns'].get(k, {}))

    def test_defaults(self):
        self.assertEqual(self.cols('A', 'leading_zero'), {'id', 'zip', 'phone', 'neg_zero'})
        self.assertEqual(self.cols('A', 'rounded_integer'), {'longnum', 'over_2_53'})
        self.assertEqual(self.cols('A', 'rounded_decimal'), {'decimals'})
        self.assertEqual(self.cols('A', 'plus_sign'), {'plus'})
        self.assertEqual(self.cols('A', 'date'), {'iso_date'})
        self.assertEqual(self.cols('A', 'scientific'), {'sci2'})
        self.assertEqual(self.cols('A', 'code_as_number'), {'sci'})  # 1E5
        self.assertEqual(self.cols('A', 'thousands'), {'thousands'})
        self.assertEqual(self.cols('A', 'number_format'), {'dec', 'ver'})
        self.assertEqual(self.cols('A', 'spaces_trimmed'), {'num_spaces'})
        self.assertNotIn('formula', self.r['A']['counts'])  # evaluate formulas off
        self.assertNotIn('text_changed', self.r['A']['counts'])  # text, padded text and line breaks kept

    def test_dates_by_language(self):
        # day_first holds 13/05/2019 and 03/05/2019: in US English Calc reads the second as 5 March
        self.assertEqual(self.r['B']['columns'].get('date_swapped'), {'day_first': 1})
        self.assertEqual(self.r['B']['columns']['date'].get('day_first'), None)
        # in British English (setting C for the pilot) it reads 3 May, so nothing is swapped
        self.assertNotIn('date_swapped', self.r['C']['counts'])
        self.assertEqual(self.r['C']['columns']['date'].get('day_first'), 2)
        self.assertEqual(self.r['A']['columns'].get('date', {}).get('day_first'), None)

    def test_special_numbers(self):
        self.assertEqual(self.cols('B', 'date'), {'iso_date', 'us_date', 'month_year', 'fraction', 'time'})
        self.assertEqual(self.cols('B', 'percent'), {'pct'})
        self.assertEqual(self.cols('B', 'boolean'), {'bool'})
        self.assertEqual(self.cols('B', 'currency'), {'dollar'})
        self.assertEqual(self.cols('B', 'overflow'), {'huge'})
        # what stays text in both: day-first dates, 5-Mar, gene names, ranges, hex, dotted dates
        for s in 'AB':
            changed = set().union(*[set(v) for v in self.r[s]['columns'].values()])
            for c in ('dmy', 'short_date', 'range', 'gene', 'hex', 'dot_date', 'card', 'padded'):
                self.assertNotIn(c, changed, (s, c))



@unittest.skipUnless(shutil.which('soffice'), 'needs LibreOffice')
class Fixes(unittest.TestCase):
    """The ways to keep the zeros that the post gives, and the one that doesn't work alone (quotes)."""

    def run_opts(self, opts):
        tmp = tempfile.mkdtemp()
        try:
            src = os.path.join(tmp, 'f.csv')
            with open(src, 'w') as f:
                f.write('zip,quoted,phone\n02134,"02134",+4420\n')
            x = csvdiff.convert(src, tmp, opts, os.path.join(tmp, 'profile'))
            return dict(list(csvdiff.read_xlsx(x))[1][1])
        finally:
            shutil.rmtree(tmp)

    def test_quotes_alone_dont_keep_zeros(self):
        row = self.run_opts(csvdiff.SETTINGS['A'].format(sep=44, cs=76))
        self.assertEqual([row[c][1] for c in range(3)], ['2134', '2134', '4420'])

    def test_quoted_field_as_text(self):
        row = self.run_opts('44,34,76,1,,1033,true,false,false,false,false,0,false,false,true')
        self.assertEqual([row[c][1] for c in range(3)], ['2134', '02134', '4420'])

    def test_text_column_type(self):
        row = self.run_opts('44,34,76,1,1/2/3/2,1033,false,false,false,false,false,0,false,false,true')
        self.assertEqual([row[c][1] for c in range(3)], ['02134', '2134', '+4420'])


def tiny_xlsx(path, rows, fmt_id):
    """A minimal .xlsx: rows of (type, value, style) cells; style 1 uses the built-in number format fmt_id."""
    import zipfile
    ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    cell = lambda r, c, x: (f'<c r="{chr(65 + c)}{r}" t="inlineStr"><is><t>{x[1]}</t></is></c>' if x[0] == 's'
                            else f'<c r="{chr(65 + c)}{r}" s="{x[2]}"><v>{x[1]}</v></c>')
    sheet = ''.join(f'<row r="{r + 1}">' + ''.join(cell(r + 1, c, x) for c, x in enumerate(row)) + '</row>' for r, row in enumerate(rows))
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('xl/styles.xml', f'<styleSheet xmlns="{ns}"><cellXfs><xf numFmtId="0"/><xf numFmtId="{fmt_id}"/></cellXfs></styleSheet>')
        z.writestr('xl/worksheets/sheet1.xml', f'<worksheet xmlns="{ns}"><sheetData>{sheet}</sheetData></worksheet>')


class ReadAndDiff(unittest.TestCase):
    def test_builtin_datetime_format_is_a_date_and_shared_headers_add_up(self):
        import datetime
        march5 = (datetime.date(2019, 3, 5) - csvdiff.EPOCH).days  # 03/05/2019 read month-first
        text = 'd,d\n13/05/2019,13/05/2019\n03/05/2019,03/05/2019\n'
        tmp = tempfile.mkdtemp()
        try:
            x = os.path.join(tmp, 't.xlsx')
            tiny_xlsx(x, [[('s', 'd'), ('s', 'd')], [('s', '13/05/2019'), ('s', '13/05/2019')],
                          [('n', march5, 1), ('n', march5, 1)]], 22)
            self.assertEqual(dict(list(csvdiff.read_xlsx(x))[2][1])[0][2], 'm/d/yyyy h:mm')
            d = csvdiff.diff_file(text, ',', x)
        finally:
            shutil.rmtree(tmp)
        self.assertEqual(d['counts']['date_swapped'], 2)
        self.assertEqual(d['columns']['date_swapped'], {'d': 2})

    def test_main_keeps_settings_it_was_not_asked_for(self):
        tmp = tempfile.mkdtemp()
        try:
            shutil.copy(PILOT, os.path.join(tmp, 'p.csv'))
            size = os.path.getsize(PILOT)
            json.dump({'files': [{'file': 'p.csv', 'catalogue': 'pilot', 'bytes': size, 'truncated': False}]},
                      open(os.path.join(tmp, 'manifest.json'), 'w'))
            out = os.path.join(tmp, 'r.json')
            here = os.path.dirname(os.path.abspath(__file__))
            for s in ('A', 'Q'):
                subprocess.run([sys.executable, '-I', os.path.join(here, 'csvdiff.py'), '--data', tmp, '--out', out,
                                '--settings', s], check=True, capture_output=True, timeout=300)
            self.assertEqual(sorted(json.load(open(out))['files']['p.csv']['settings']), ['A', 'Q'])
        finally:
            shutil.rmtree(tmp)


class SavedResults(unittest.TestCase):
    """The post's numbers come from these files: they must still agree with each other."""
    HERE = os.path.dirname(os.path.abspath(__file__))

    def load(self, name):
        return json.load(open(os.path.join(self.HERE, name)))

    def test_summary_comes_from_results(self):
        out = subprocess.run([sys.executable, '-I', 'summarize.py', 'results.json', 'manifest.json'], cwd=self.HERE,
                             capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), self.load('summary.json'))

    def test_setting_q_is_a_with_quoted_as_text(self):
        a, q = csvdiff.SETTINGS['A'].split(','), csvdiff.SETTINGS['Q'].split(',')
        self.assertEqual(q[6], 'true')
        self.assertEqual(a[:6] + a[7:], q[:6] + q[7:])

    def test_quoted_run_covers_every_zero_losing_file(self):
        q, s = self.load('quoted.json'), self.load('summary.json')['settings']['A']['classes']['leading_zero']
        self.assertEqual(len(q['files']), s['files'])
        self.assertEqual(q['cells_A'], s['cells'])
        self.assertEqual(q['files_saved'], sum(1 for v in q['files'].values() if v['Q'] == 0))
        self.assertTrue(all(v['Q'] <= v['A'] for v in q['files'].values()))


if __name__ == '__main__':
    unittest.main()
