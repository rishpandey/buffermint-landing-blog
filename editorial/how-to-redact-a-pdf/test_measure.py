"""Unit tests for measure.py: run with  python -m unittest test_measure  (in the venv with PyMuPDF)."""
import tempfile
import unittest
from pathlib import Path

import pymupdf

import measure

TOK = {"name": "okonkwo", "account": "441722906631"}


def pdf(text, title="", toc=None):
    d = pymupdf.open()
    p = d.new_page()
    p.insert_text((72, 72), text)
    d.set_metadata({"title": title})
    if toc:
        d.set_toc(toc)
    return d


class Measure(unittest.TestCase):
    def test_norm_ignores_case_dashes_and_line_breaks(self):
        self.assertEqual(measure.count_copies("Okonkwo‑Vale, 4417-\n2290-6631", TOK), {"name": 1, "account": 1})

    def test_each_place_is_seen(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.pdf"
            pdf("nothing here", title="Okonkwo file", toc=[[1, "Acct 4417-2290-6631", 1]]).save(f)
            r = measure.measure(f, TOK, {"nothing"}, Path(t))
            self.assertEqual(sum(r["copy"].values()), 0)
            self.assertEqual(r["title"]["name"], 1)
            self.assertEqual(r["bookmark"]["account"], 1)
            self.assertEqual(r["anywhere"]["name"] >= 1 and r["anywhere"]["account"] >= 1, True)

    def test_an_incremental_save_keeps_the_earlier_revision(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "b.pdf"
            pdf("Pay 4417-2290-6631").save(f)
            d = pymupdf.open(f)
            d[0].add_redact_annot(d[0].search_for("4417-2290-6631")[0])
            d[0].apply_redactions()
            d.save(f, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
            d.close()
            r = measure.measure(f, TOK, {"pay"}, Path(t))
            self.assertEqual(r["copy"]["account"], 0)
            self.assertEqual([e["account"] for e in r["earlier"]], [1])

    def test_a_full_save_has_no_earlier_revision(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "c.pdf"
            pdf("Pay 4417-2290-6631").save(f)
            self.assertEqual(measure.revisions(f, t), [])


if __name__ == "__main__":
    unittest.main()
