#!/usr/bin/env python3
"""Tests for measure.py.

The pure helpers are tested with the standard library only (the repo's check runs every editorial test_*.py with
`python3 -I`); the end-to-end tests also need PyMuPDF and are skipped without it (run them in the study's venv).
Run: python3 test_measure.py
"""
import os
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure  # noqa: E402

try:
    import pymupdf
except ImportError:
    pymupdf = None

TOK = {"name": "okonkwo", "account": "441722906631"}  # tokens() gives "okonkwovale"; the shorter one is enough here


class Helpers(unittest.TestCase):
    def test_counting_ignores_case_dashes_and_line_breaks(self):
        self.assertEqual(measure.count_copies("Okonkwo‑Vale, 4417-\n2290-6631", TOK), {"name": 1, "account": 1})
        self.assertEqual(measure.count_copies("nothing to see", TOK), {"name": 0, "account": 0})

    def test_earlier_revisions_are_cut_at_each_earlier_eof(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.pdf"
            f.write_bytes(b"%PDF-1.7\nfirst\nstartxref\n9\n%%EOF\nsecond\nstartxref\n30\n%%EOF\n")
            revs = measure.revisions(f, t)
            self.assertEqual(len(revs), 1)
            self.assertEqual(revs[0].read_bytes(), b"%PDF-1.7\nfirst\nstartxref\n9\n%%EOF\n")
            f.write_bytes(b"%PDF-1.7\nonly\n%%EOF\n")
            self.assertEqual(measure.revisions(f, t), [])

    def test_an_eof_inside_a_stream_or_a_linearized_first_section_is_no_revision(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.pdf"
            f.write_bytes(b"%PDF-1.7\nstream\n%%EOF\nendstream\nstartxref\n9\n%%EOF\n")
            self.assertEqual(measure.revisions(f, t), [])
            f.write_bytes(b"%PDF-1.7\n1 0 obj <</Linearized 1>> endobj\nstartxref\n0\n%%EOF\nrest\nstartxref\n9\n%%EOF\n")
            self.assertEqual(measure.revisions(f, t), [])
            f.write_bytes(b"%PDF-1.7\n1 0 obj <</Linearized 1>> endobj\nstream\n%%EOF\nendstream\nstartxref\n0\n%%EOF\n"
                          b"rest\nstartxref\n9\n%%EOF\n")
            self.assertEqual(measure.revisions(f, t), [])

    def test_literal_strings_are_unescaped(self):
        title = "\ufeffOkonkwo".encode("utf-16-be")
        octal = b"".join(b"\\%03o" % x for x in title)
        got = measure.literal_strings(b"<</Title (" + octal + b") /A (a\\(b\\) (c) \\\\d\\n)>>")
        self.assertEqual(measure.decoded(got[0]), "Okonkwo")
        self.assertEqual(got[1], b"a(b) (c) \\d\n")

    def test_raw_scan_finds_an_octal_escaped_utf16_title(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "c.pdf"
            title = "\ufeff4417-2290-6631 Okonkwo".encode("utf-16-be")
            f.write_bytes(b"1 0 obj <</Title (" + b"".join(b"\\%03o" % x for x in title) + b")>> endobj\n")
            self.assertEqual(measure.raw_hits(f, TOK), {"name": 1, "account": 1})

    def test_a_binary_stream_before_the_title_does_not_swallow_it(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "d.pdf"
            title = "\ufeffOkonkwo".encode("utf-16-be")
            f.write_bytes(b"1 0 obj <</Length 9>>stream\n\x00(\x9c\x01 binary\nendstream endobj\n"
                          + b"2 0 obj <</Title (" + b"".join(b"\\%03o" % x for x in title) + b")>> endobj\n")
            self.assertEqual(measure.raw_hits(f, TOK)["name"], 1)
            self.assertEqual(measure.literal_strings(b"(" + b"x" * 5000), [])

    def test_objects_between_two_streams_are_scanned(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "g.pdf"
            body = b"1 0 obj <</Length 3>>stream\nabc\nendstream\nendobj\n2 0 obj <</Title (Okonkwo)>> endobj\n"
            f.write_bytes(body + b"3 0 obj <</Length 3>>stream\nxyz\nendstream\nendobj\n")
            self.assertEqual(measure.raw_hits(f, TOK)["name"], 1)

    def test_an_uncompressed_stream_is_read(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "h.pdf"
            f.write_bytes(b"1 0 obj <</Type/Metadata/Length 30>>stream\n<dc:title>Okonkwo</dc:title>\nendstream\nendobj\n")
            self.assertEqual(measure.raw_hits(f, TOK)["name"], 1)

    def test_utf16_hex_without_a_byte_order_mark_is_read(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "e.pdf"
            f.write_bytes(b"<</Title <" + "Okonkwo".encode("utf-16-be").hex().encode() + b">>>")
            self.assertEqual(measure.raw_hits(f, TOK)["name"], 1)

    def test_tokens_come_from_the_secrets(self):
        self.assertEqual(measure.tokens({"name": "Jo Smith-Ng", "account": "12-34"}), {"name": "smithng", "account": "1234"})

    def test_raw_scan_reads_compressed_streams_hex_and_utf16(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "b.pdf"
            hexstr = ("﻿4417-2290-6631".encode("utf-16-be")).hex().encode()
            f.write_bytes(b"1 0 obj <</Length 9>>stream\n" + zlib.compress(b"(Okonkwo-Vale) Tj") + b"\nendstream\n"
                          + b"2 0 obj <</Title <" + hexstr + b">>> endobj\n")
            hits = measure.raw_hits(f, TOK)
            self.assertGreaterEqual(hits["name"], 1)
            self.assertGreaterEqual(hits["account"], 1)
            f.write_bytes(b"1 0 obj <</Title (Schedule)>> endobj\n")
            self.assertEqual(measure.raw_hits(f, TOK), {"name": 0, "account": 0})


@unittest.skipUnless(pymupdf, "needs PyMuPDF (the study's venv)")
class EndToEnd(unittest.TestCase):
    def doc(self, text, title="", toc=None):
        d = pymupdf.open()
        d.new_page().insert_text((72, 72), text)
        d.set_metadata({"title": title})
        if toc:
            d.set_toc(toc)
        return d

    def test_each_hidden_place_is_seen(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "a.pdf"
            self.doc("nothing here", title="Okonkwo file", toc=[[1, "Acct 4417-2290-6631", 1]]).save(f)
            r = measure.measure(f, TOK, {"nothing"}, Path(t))
            self.assertEqual(sum(r["copy"].values()), 0)
            self.assertEqual(r["title"]["name"], 1)
            self.assertEqual(r["bookmark"]["account"], 1)

    def test_an_incremental_save_keeps_the_earlier_revision(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "b.pdf"
            self.doc("Pay 4417-2290-6631").save(f)
            d = pymupdf.open(f)
            d[0].add_redact_annot(d[0].search_for("4417-2290-6631")[0])
            d[0].apply_redactions()
            d.save(f, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
            d.close()
            r = measure.measure(f, TOK, {"pay"}, Path(t))
            self.assertEqual(r["copy"]["account"], 0)
            self.assertEqual([e["account"] for e in r["earlier"]], [1])


if __name__ == "__main__":
    unittest.main()
