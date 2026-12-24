#!/usr/bin/env python3
"""summarize.py refuses results where the scorer failed on a file, instead of quietly leaving the file out of the counts.

Standard library only (the repo's check runs every editorial test_*.py with `python3 -I`).
"""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


class SummarizeTest(unittest.TestCase):
    def run_on(self, rows):
        d = tempfile.mkdtemp()
        os.mkdir(os.path.join(d, 'out')); os.mkdir(os.path.join(d, 'corpus'))
        p = os.path.join(d, 'out', 'results.json')
        json.dump(rows, open(p, 'w'))
        return subprocess.run([sys.executable, '-I', os.path.join(HERE, 'summarize.py'), p, os.path.join(d, 'out')],
                              capture_output=True, text=True)

    def test_a_score_error_stops_the_summary(self):
        r = self.run_on([{'converter': 'pdf2docx', 'file': 'scan-1', 'kind': 'scan', 'font': 'X', 'score_error': 'boom'}])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('pdf2docx/scan-1', r.stderr)

    def test_scan_rows_without_errors_summarize(self):
        r = self.run_on([{'converter': c, 'file': 'scan-1', 'kind': 'scan', 'font': 'X', 'words_recall': 0, 'seconds': 1}
                         for c in ('libreoffice', 'pdf2docx', 'buffermint')])
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == '__main__':
    unittest.main()
