#!/usr/bin/env python3
"""Tests for export.py (standard library only). Run: python3 test_export.py"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export import export_pdf  # noqa: E402


class ExportTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.docx = self.dir / "original.docx"
        self.docx.write_bytes(b"docx")
        (self.dir / "original.pdf").write_bytes(b"%PDF old run")

    def test_a_silent_soffice_failure_is_an_error_not_the_old_pdf(self):
        with self.assertRaises(RuntimeError):
            export_pdf(self.docx, self.dir, "pdf", run=lambda *a, **k: None)
        self.assertFalse((self.dir / "original.pdf").exists())

    def test_a_fresh_pdf_is_returned(self):
        def fake(cmd, **k):
            (self.dir / "original.pdf").write_bytes(b"%PDF new")
        pdf = export_pdf(self.docx, self.dir, "pdf", run=fake)
        self.assertEqual(pdf.read_bytes(), b"%PDF new")


if __name__ == "__main__":
    unittest.main()
