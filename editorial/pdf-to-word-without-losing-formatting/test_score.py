#!/usr/bin/env python3
"""Tests for score.py: build small .docx files with known contents and check what each measure finds.

Run: python -m unittest test_score.py   (needs python-docx and lxml, as score.py does)
"""
import os, re, shutil, tempfile, unittest, zipfile

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from score import score

URL = 'https://example.org/x'
P1 = 'The first paragraph of the test has enough words in it to check that it comes back whole.'
P2 = 'A second paragraph follows with a few more words so that the order can be measured too.'


def truth(**kw):
    t = {'kind': 'report', 'font': 'X', 'headings': [{'text': 'Scope', 'level': 1}], 'paragraphs': [P1, P2],
         'bold': ['first paragraph of'], 'italic': [], 'bullets': ['One item here'], 'numbered': [],
         'tables': [{'cells': [['A', 'B'], ['1', '2']], 'ruled': True, 'merged_first_row': False}], 'merged': 0,
         'images': 0, 'links': [{'text': 'link', 'url': URL}], 'header': 'Running head', 'footer_page_numbers': True,
         'columns': 1, 'body_order': ['Scope', P1, P2, 'One item here', 'A', 'B', '1', '2']}
    t.update(kw)
    return t


def good_docx(path):
    """A Word file that keeps everything: heading style, bold run, list style, table, link, header, PAGE field."""
    d = Document()
    d.sections[0].header.paragraphs[0].text = 'Running head'
    fp = d.sections[0].footer.paragraphs[0]
    for kind, txt in [('begin', None), (None, 'PAGE'), ('end', None)]:
        r = OxmlElement('w:r')
        if kind:
            f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), kind); r.append(f)
        else:
            it = OxmlElement('w:instrText'); it.text = txt; r.append(it)
        fp._p.append(r)
    d.add_heading('Scope', 1)
    p = d.add_paragraph('The '); p.add_run('first paragraph of').bold = True
    p.add_run(' the test has enough words in it to check that it comes back whole.')
    d.add_paragraph(P2)
    d.add_paragraph('One item here', style='List Bullet')
    t = d.add_table(rows=2, cols=2)
    for i, row in enumerate([['A', 'B'], ['1', '2']]):
        for j, v in enumerate(row):
            t.cell(i, j).text = v
    p = d.add_paragraph()
    rid = p.part.relate_to(URL, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid)
    r = OxmlElement('w:r'); tt = OxmlElement('w:t'); tt.text = 'link'; r.append(tt); h.append(r); p._p.append(h)
    d.save(path)


def flat_docx(path):
    """What a weak conversion looks like: heading run into the paragraph, lines split, typed bullet, header in the body."""
    d = Document()
    d.add_paragraph('Running head')
    cut = P1.index(' has ')
    d.add_paragraph('Scope ' + P1[:cut])
    d.add_paragraph(P1[cut + 1:])
    d.add_paragraph(P2)
    d.add_paragraph('• One item here')
    d.add_paragraph('A B 1 2')
    d.save(path)


class ScoreTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_a_faithful_docx_scores_full_marks(self):
        f = os.path.join(self.dir, 'good.docx'); good_docx(f)
        r = score(truth(), f)
        for k in ['words_recall', 'paragraphs', 'headings', 'headings_own_line', 'bold', 'list_items_own_line', 'lists',
                  'tables', 'links', 'header', 'page_numbers']:
            self.assertEqual(r[k], 1, k)
        self.assertEqual(r['header_in_body'], 0)
        self.assertEqual(r['headings_run_in'], 0)
        self.assertEqual(r['boxes'], 0)

    def test_a_flattened_docx_loses_structure_but_keeps_words(self):
        f = os.path.join(self.dir, 'flat.docx'); flat_docx(f)
        r = score(truth(), f)
        self.assertEqual(r['words_recall'], 1)
        self.assertLess(r['words_precision'], 1)        # the header's words are extra body text
        self.assertEqual(r['header_in_body'], 1)
        self.assertEqual(r['header'], 0)
        self.assertEqual(r['page_numbers'], 0)
        self.assertEqual(r['headings'], 0)
        self.assertEqual(r['headings_run_in'], 1)       # "Scope The first …"
        self.assertEqual(r['paragraphs'], 0.5)          # P1 split across two paragraphs, P2 whole
        self.assertEqual(r['bold'], 0)
        self.assertEqual(r['list_items_own_line'], 1)   # typed bullet, own line
        self.assertEqual(r['lists'], 0)                 # but not a Word list
        self.assertEqual(r['tables'], 0)
        self.assertEqual(r['links'], 0)

    def test_text_box_fallback_copies_are_counted_once(self):
        f = os.path.join(self.dir, 'box.docx'); Document().save(f)
        W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        box = lambda: (f'<w:txbxContent><w:p><w:r><w:t>{P1}</w:t></w:r></w:p></w:txbxContent>')
        alt = ('<w:p><w:r><mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
               f'<mc:Choice Requires="wps"><w:drawing><wps:txbx xmlns:wps="x">{box()}</wps:txbx></w:drawing></mc:Choice>'
               f'<mc:Fallback><w:pict><v:textbox xmlns:v="urn:schemas-microsoft-com:vml">{box()}</v:textbox></w:pict></mc:Fallback>'
               '</mc:AlternateContent></w:r></w:p>')
        src = zipfile.ZipFile(f); parts = {n: src.read(n) for n in src.namelist()}; src.close()
        xml = parts['word/document.xml'].decode()
        parts['word/document.xml'] = re.sub(r'(<w:body>)', r'\1' + alt, xml, count=1).encode()
        with zipfile.ZipFile(f, 'w') as z:
            for n, b in parts.items():
                z.writestr(n, b)
        r = score(truth(paragraphs=[P1], body_order=[P1], headings=[], bold=[], bullets=[], tables=[], links=[],
                        header=None, footer_page_numbers=False), f)
        self.assertEqual(r['boxes'], 1)
        self.assertEqual(r['words_recall'], 1)
        self.assertEqual(r['words_precision'], 1)       # not 0.5: the fallback copy is dropped
        self.assertEqual(r['paragraphs'], 1)


if __name__ == '__main__':
    unittest.main()
