"""Tests for pages.py: the arithmetic, and the post's figures from the committed results.csv.

Run: python3 -I test_pages.py (the landing check runs it through tests/editorial-scripts.test.mjs).
"""
import contextlib, csv, io, os, re, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def summary_text():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        pages.summary()
    return out.getvalue()


class ToolEstimate(unittest.TestCase):
    def test_matches_the_calculator_formula(self):
        # 500/560/580 words per single-spaced 12 pt page; double halves it; 11 pt scales by (12/11)^2; A4 x1.02
        self.assertAlmostEqual(pages.tool_estimate('arial', 12, 2.0, 'letter'), 4.0)
        self.assertAlmostEqual(pages.tool_estimate('times', 12, 2.0, 'letter'), round(1000 / 280, 3))
        self.assertAlmostEqual(pages.tool_estimate('calibri', 12, 1.0, 'letter'), round(1000 / 580, 3))
        self.assertAlmostEqual(pages.tool_estimate('arial', 11, 1.0, 'a4'), round(1000 / (500 * (12 / 11) ** 2 * 1.02), 3))
        self.assertEqual(pages.tool_estimate('cambria', 12, 1.0, 'letter'), '')


class MeasuredPages(unittest.TestCase):
    def test_fraction_of_the_text_area(self):
        # Letter: text area from 72 pt to 720 pt (648 pt tall); a last line ending half way down is 0.5
        self.assertEqual(pages.measured_pages(3, [100.0, 396.0], 'letter'), 2.5)
        self.assertEqual(pages.measured_pages(1, [720.0], 'letter'), 1.0)
        self.assertEqual(pages.measured_pages(2, [800.0], 'letter'), 2.0)  # clamped to a full page
        self.assertEqual(pages.measured_pages(2, [60.0], 'letter'), 1.0)  # above the margin counts as empty

    def test_a4_is_taller(self):
        h = 297 / 25.4 * 72
        self.assertEqual(pages.measured_pages(1, [72 + (h - 144) / 4], 'a4'), 0.25)

    def test_no_text_is_an_error_not_a_crash(self):
        with self.assertRaises(ValueError):
            pages.measured_pages(2, [], 'letter')


class CommittedResults(unittest.TestCase):
    """The numbers the post quotes, recomputed from results.csv (no LibreOffice needed)."""

    @classmethod
    def setUpClass(cls):
        cls.rows = list(csv.DictReader(open(os.path.join(HERE, 'results.csv'))))
        cls.text = summary_text()

    def get(self, text, setup):
        return float(next(r['measured_pages'] for r in self.rows if r['text'] == text and r['setup'] == setup))

    def test_every_setup_is_there(self):
        self.assertEqual(len([r for r in self.rows if '-' in r['setup']]), 144)
        self.assertEqual(len(self.rows), 144 + 3 * 3)

    def test_headline_figures(self):
        self.assertEqual(self.get('essay', 'times-12-2.0-letter'), 2.66)
        self.assertAlmostEqual(self.get('essay', 'times-12-1.0-letter'), 1.341)
        self.assertAlmostEqual(self.get('novel', 'times-12-2.0-letter'), 3.362)
        self.assertEqual(self.get('essay', 'mla'), 2.873)
        self.assertEqual(self.get('essay', 'apa'), 3.703)

    def test_summary_ratios(self):
        for line in ('grid: 144 PDFs, 1.072 (essay times-11-1.0-a4) to 3.618 (novel arial-12-2.0-letter)',
                     'double / single (min, mean, max): (1.916, 1.98, 2.042)',
                     '12 pt / 11 pt: (1.094, 1.185, 1.25)',
                     'letter / a4: (0.995, 1.048, 1.093)',
                     'widest font / narrowest font, same text and setup: (1.063, 1.095, 1.139)',
                     'novel / essay: (1.195, 1.259, 1.353)',
                     'tool error, essay: mean +32.1%',
                     'tool error, novel: mean +5.1%',
                     'tool error, science: mean +25.2%'):
            self.assertIn(line, self.text)

    def test_words_per_line(self):
        self.assertIn('essay    times 46 lines x 16.3', self.text)
        self.assertIn('novel    times 46 lines x 12.5', self.text)

    def test_tool_estimates_in_the_csv_match_the_formula(self):
        for r in self.rows:
            if r['tool_estimate']:
                self.assertAlmostEqual(float(r['tool_estimate']),
                                       pages.tool_estimate(r['font'], int(r['size']), float(r['spacing']), r['paper']))

    def test_times_is_always_the_most_compact(self):
        groups = {}
        for r in self.rows:
            if '-' in r['setup']:
                groups.setdefault((r['text'], r['size'], r['spacing'], r['paper']), {})[r['font']] = float(r['measured_pages'])
        self.assertEqual(len(groups), 36)
        self.assertTrue(all(min(g, key=g.get) == 'times' for g in groups.values()))
        # the post says Times is level with Cambria in 18 of the 36 (equal to 3 decimals)
        self.assertEqual(sum(g['times'] == g['cambria'] for g in groups.values()), 18)
        self.assertTrue(all(g['times'] < min(g['arial'], g['calibri']) for g in groups.values()))
        widest = [max(g, key=g.get) for g in groups.values()]
        self.assertEqual((widest.count('arial'), widest.count('calibri')), (25, 11))

    def test_every_pdf_holds_the_whole_text(self):
        # pdftotext splits or joins a word at a dash now and then, so allow +-2 of the 1,000 put in;
        # the MLA heading and title add 13 words, the APA title (twice) 8
        extra = {'mla': 13, 'apa': 8, 'word2013': 0}
        for r in self.rows:
            want = pages.WORDS + extra.get(r['setup'], 0)
            self.assertLessEqual(abs(int(r['words_in_pdf']) - want), 2, (r['text'], r['setup']))


class PostRanking(unittest.TestCase):
    """'What moves the page count, biggest first' must list the effects in the order of their mean ratios."""

    def test_list_order_matches_the_data(self):
        with open(os.path.join(HERE, '..', '..', 'source', '_posts', 'how-many-pages-is-1000-words.blade.md'), encoding='utf-8') as fh:
            post = fh.read()
        section = post.split('## What moves the page count, biggest first', 1)[1].split('\n## ', 1)[0]
        items = re.findall(r'^\d\. \*\*(.+?)\.\*\*', section, flags=re.M)
        self.assertEqual(items, ['Line spacing', 'The kind of text', 'Font size', 'The font', 'Paper'])
        text = summary_text()
        mean = lambda label: float(re.search(re.escape(label) + r'.*?\(([\d.]+), ([\d.]+), ([\d.]+)\)', text).group(2))
        ratios = [mean('double / single'), mean('longest text / shortest text'), mean('12 pt / 11 pt'),
                  mean('widest font / narrowest font'), mean('letter / a4')]
        self.assertEqual(ratios, sorted(ratios, reverse=True))


class FontGuard(unittest.TestCase):
    def test_missing_font_stops_the_run(self):
        matched = {'Liberation Serif': 'Liberation Serif', 'Liberation Sans': 'Liberation Sans', 'Carlito': 'DejaVu Sans', 'Caladea': 'Caladea'}
        self.assertEqual(pages.missing_fonts(lambda fam: matched[fam]), ['Carlito'])
        self.assertEqual(pages.missing_fonts(lambda fam: fam), [])


if __name__ == '__main__':
    unittest.main()
