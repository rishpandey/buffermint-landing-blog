#!/usr/bin/env python3
"""Tests for score.py: write small .docx files with known contents and check what each measure finds.

Standard library only (the repo's check runs every editorial test_*.py with `python3 -I`).
Run: python3 test_score.py
"""
import os, shutil, sys, tempfile, unittest, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import score

URL = 'https://example.org/x'
P1 = 'The first paragraph of the test has enough words in it to check that it comes back whole.'
P2 = 'A second paragraph follows with a few more words so that the order can be measured too.'
NSDECL = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
          'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
          'xmlns:v="urn:schemas-microsoft-com:vml"')
STYLES = (f'<w:styles {NSDECL}>'
          '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:pPr><w:outlineLvl w:val="0"/></w:pPr></w:style>'
          '<w:style w:type="paragraph" w:styleId="ListBullet"><w:name w:val="List Bullet"/></w:style>'
          '</w:styles>')
HL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'


def para(text, style=None, num=False, bold=None):
    ppr = ''
    if style or num:
        ppr = '<w:pPr>' + (f'<w:pStyle w:val="{style}"/>' if style else '') + ('<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' if num else '') + '</w:pPr>'
    if bold:
        a, b = text.split(bold, 1)
        runs = f'<w:r><w:t xml:space="preserve">{a}</w:t></w:r><w:r><w:rPr><w:b/></w:rPr><w:t>{bold}</w:t></w:r><w:r><w:t xml:space="preserve">{b}</w:t></w:r>'
    else:
        runs = f'<w:r><w:t xml:space="preserve">{text}</w:t></w:r>'
    return f'<w:p>{ppr}{runs}</w:p>'


def table(rows):
    return '<w:tbl>' + ''.join('<w:tr>' + ''.join(f'<w:tc><w:p><w:r><w:t>{c}</w:t></w:r></w:p></w:tc>' for c in r) + '</w:tr>' for r in rows) + '</w:tbl>'


def write_docx(path, body, header=None, footer_page=False, link=False):
    rels = ['<Relationship Id="rS" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>']
    parts = {'word/styles.xml': STYLES}
    if link:
        rels.append(f'<Relationship Id="rL" Type="{HL}" Target="{URL}" TargetMode="External"/>')
    if header:
        parts['word/header1.xml'] = f'<w:hdr {NSDECL}>{para(header)}</w:hdr>'
    if footer_page:
        parts['word/footer1.xml'] = (f'<w:ftr {NSDECL}><w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                                     '<w:r><w:instrText>PAGE</w:instrText></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')
    parts['word/document.xml'] = f'<w:document {NSDECL}><w:body>{body}</w:body></w:document>'
    parts['word/_rels/document.xml.rels'] = ('<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                                             + ''.join(rels) + '</Relationships>')
    with zipfile.ZipFile(path, 'w') as z:
        for n, b in parts.items():
            z.writestr(n, b)


def truth(**kw):
    t = {'kind': 'report', 'font': 'X', 'headings': [{'text': 'Scope', 'level': 1}], 'paragraphs': [P1, P2],
         'bold': ['first paragraph of'], 'italic': [], 'bullets': ['One item here'], 'numbered': [],
         'tables': [{'cells': [['A', 'B'], ['1', '2']], 'ruled': True, 'merged_first_row': False}], 'merged': 0,
         'images': 0, 'links': [{'text': 'link', 'url': URL}], 'header': 'Running head', 'footer_page_numbers': True,
         'columns': 1, 'body_order': ['Scope', P1, P2, 'One item here', 'A', 'B', '1', '2']}
    t.update(kw)
    return t


class ScoreTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_a_faithful_docx_scores_full_marks(self):
        """Heading style, bold run, list numbering, table, link, header part and PAGE field: everything kept."""
        f = os.path.join(self.dir, 'good.docx')
        body = (para('Scope', style='Heading1') + para(P1, bold='first paragraph of') + para(P2)
                + para('One item here', style='ListBullet', num=True) + table([['A', 'B'], ['1', '2']])
                + '<w:p><w:hyperlink r:id="rL"><w:r><w:t>link</w:t></w:r></w:hyperlink></w:p>')
        write_docx(f, body, header='Running head', footer_page=True, link=True)
        r = score(truth(), f)
        for k in ['words_recall', 'paragraphs', 'headings', 'headings_own_line', 'bold', 'list_items_own_line', 'lists',
                  'tables', 'links', 'header', 'page_numbers']:
            self.assertEqual(r[k], 1, k)
        self.assertEqual(r['header_in_body'], 0)
        self.assertEqual(r['headings_run_in'], 0)
        self.assertEqual(r['boxes'], 0)

    def test_a_flattened_docx_loses_structure_but_keeps_words(self):
        """What a weak conversion looks like: header in the body, heading run into the text, lines split, typed bullet."""
        f = os.path.join(self.dir, 'flat.docx')
        cut = P1.index(' has ')
        body = (para('Running head') + para('Scope ' + P1[:cut]) + para(P1[cut + 1:]) + para(P2)
                + para('• One item here') + para('A B 1 2'))
        write_docx(f, body)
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
        f = os.path.join(self.dir, 'box.docx')
        box = f'<w:txbxContent><w:p><w:r><w:t>{P1}</w:t></w:r></w:p></w:txbxContent>'
        body = ('<w:p><w:r><mc:AlternateContent>'
                f'<mc:Choice Requires="wps"><w:drawing>{box}</w:drawing></mc:Choice>'
                f'<mc:Fallback><w:pict><v:textbox>{box}</v:textbox></w:pict></mc:Fallback>'
                '</mc:AlternateContent></w:r></w:p>')
        write_docx(f, body)
        r = score(truth(paragraphs=[P1], body_order=[P1], headings=[], bold=[], bullets=[], tables=[], links=[],
                        header=None, footer_page_numbers=False), f)
        self.assertEqual(r['boxes'], 1)
        self.assertEqual(r['words_recall'], 1)
        self.assertEqual(r['words_precision'], 1)       # not 0.5: the fallback copy is dropped
        self.assertEqual(r['paragraphs'], 1)

    def test_a_bold_style_counts_and_an_explicit_off_does_not(self):
        """A run is bold through <w:b/>, but <w:b w:val="0"/> (what pdf2docx writes for faux bold) is not bold."""
        f = os.path.join(self.dir, 'b.docx')
        body = ('<w:p><w:r><w:rPr><w:b w:val="0"/></w:rPr><w:t xml:space="preserve">The first paragraph of </w:t></w:r>'
                '<w:r><w:t>the test.</w:t></w:r></w:p>')
        write_docx(f, body)
        r = score(truth(paragraphs=[], body_order=['The first paragraph of the test.'], headings=[], bullets=[],
                        tables=[], links=[], header=None, footer_page_numbers=False), f)
        self.assertEqual(r['bold'], 0)

    def test_outline_level_9_is_body_text_not_a_heading(self):
        f = os.path.join(self.dir, 'ol.docx')
        write_docx(f, '<w:p><w:pPr><w:outlineLvl w:val="9"/></w:pPr><w:r><w:t>Scope</w:t></w:r></w:p>'
                      '<w:p><w:pPr><w:outlineLvl w:val="1"/></w:pPr><w:r><w:t>Method</w:t></w:r></w:p>')
        r = score(truth(headings=[{'text': 'Scope', 'level': 1}, {'text': 'Method', 'level': 2}], paragraphs=[], bold=[],
                        bullets=[], tables=[], links=[], header=None, footer_page_numbers=False, body_order=['Scope', 'Method']), f)
        self.assertEqual(r['headings'], 0.5)

    def test_a_heading_and_text_split_by_a_line_break_share_a_paragraph(self):
        """pdf2docx's way: heading, <w:br/>, body text, all in one Word paragraph. Words stay apart; it is not a heading."""
        f = os.path.join(self.dir, 'br.docx')
        write_docx(f, f'<w:p><w:r><w:t>Scope</w:t></w:r><w:r><w:br/></w:r><w:r><w:t>{P1}</w:t></w:r></w:p>')
        r = score(truth(paragraphs=[P1], bold=[], bullets=[], tables=[], links=[], header=None, footer_page_numbers=False,
                        body_order=['Scope', P1]), f)
        self.assertEqual(r['words_recall'], 1)          # "Scope" and "The" are not glued into one word
        self.assertEqual(r['headings_own_line'], 0)
        self.assertEqual(r['headings_run_in'], 1)
        self.assertEqual(r['headings_run_in_break'], 1)
        self.assertEqual(r['paragraphs'], 1)

    def test_one_output_row_stands_for_one_source_row_and_a_merge_must_be_on_the_title(self):
        f = os.path.join(self.dir, 't.docx')
        # the source has the row ['A', 'B'] twice; the output has it once. The title is not merged, but another cell is.
        body = ('<w:tbl><w:tr><w:tc><w:p><w:r><w:t>Title</w:t></w:r></w:p></w:tc><w:tc><w:p/></w:tc></w:tr>'
                '<w:tr><w:tc><w:p><w:r><w:t>A</w:t></w:r></w:p></w:tc><w:tc><w:p><w:r><w:t>B</w:t></w:r></w:p></w:tc></w:tr>'
                '<w:tr><w:tc><w:tcPr><w:gridSpan w:val="2"/></w:tcPr><w:p><w:r><w:t>x</w:t></w:r></w:p></w:tc></w:tr></w:tbl>')
        write_docx(f, body)
        t = truth(tables=[{'cells': [['Title', None], ['A', 'B'], ['A', 'B']], 'ruled': True, 'merged_first_row': True}],
                  merged=1, paragraphs=[], bold=[], bullets=[], headings=[], links=[], header=None, footer_page_numbers=False,
                  body_order=['Title', 'A', 'B', 'A', 'B'])
        r = score(t, f)
        self.assertEqual(r['tables'], 0.6)              # Title + one A/B row: 3 of the 5 source cells
        self.assertEqual(r['merged'], 0)

    def test_a_child_style_that_turns_bold_off_stays_off(self):
        f = os.path.join(self.dir, 'st.docx')
        write_docx(f, '<w:p><w:pPr><w:pStyle w:val="Plain"/></w:pPr><w:r><w:t xml:space="preserve">The first paragraph of the test.</w:t></w:r></w:p>')
        with zipfile.ZipFile(f) as z:
            parts = {n: z.read(n) for n in z.namelist()}
        parts['word/styles.xml'] = (f'<w:styles {NSDECL}>'
                                    '<w:style w:type="paragraph" w:styleId="Strong"><w:name w:val="Strong body"/><w:rPr><w:b/></w:rPr></w:style>'
                                    '<w:style w:type="paragraph" w:styleId="Plain"><w:name w:val="Plain body"/><w:basedOn w:val="Strong"/><w:rPr><w:b w:val="0"/></w:rPr></w:style>'
                                    '</w:styles>').encode()
        with zipfile.ZipFile(f, 'w') as z:
            for n, b in parts.items():
                z.writestr(n, b)
        r = score(truth(paragraphs=[], body_order=['The first paragraph of the test.'], headings=[], bullets=[],
                        tables=[], links=[], header=None, footer_page_numbers=False), f)
        self.assertEqual(r['bold'], 0)

    def test_a_cell_word_split_over_two_runs_still_matches(self):
        f = os.path.join(self.dir, 'cell.docx')
        write_docx(f, '<w:tbl><w:tr><w:tc><w:p><w:r><w:t>Fil</w:t></w:r><w:r><w:t>ing fee</w:t></w:r></w:p></w:tc></w:tr></w:tbl>')
        r = score(truth(tables=[{'cells': [['Filing fee']], 'ruled': True, 'merged_first_row': False}], paragraphs=[],
                        bold=[], bullets=[], headings=[], links=[], header=None, footer_page_numbers=False,
                        body_order=['Filing fee']), f)
        self.assertEqual(r['tables'], 1)

    def test_two_source_paragraphs_merged_into_one_are_not_kept_whole(self):
        f = os.path.join(self.dir, 'm.docx')
        write_docx(f, para(P1 + ' ' + P2))
        r = score(truth(bold=[], bullets=[], headings=[], tables=[], links=[], header=None, footer_page_numbers=False,
                        body_order=[P1, P2]), f)
        self.assertEqual(r['paragraphs'], 0)
        self.assertEqual(r['paragraphs_merged'], 1)

    def _styled(self, name, body, styles):
        f = os.path.join(self.dir, name)
        write_docx(f, body)
        with zipfile.ZipFile(f) as z:
            parts = {n: z.read(n) for n in z.namelist()}
        parts['word/styles.xml'] = (f'<w:styles {NSDECL}>' + styles + '</w:styles>').encode()
        with zipfile.ZipFile(f, 'w') as z:
            for n, b in parts.items():
                z.writestr(n, b)
        return f

    def bare(self, **kw):
        t = dict(paragraphs=[], bold=[], italic=[], bullets=[], numbered=[], headings=[], tables=[], links=[], header=None,
                 footer_page_numbers=False)
        t.update(kw)
        return truth(**t)

    def test_a_bold_phrase_split_by_an_unstyled_space_run_is_kept(self):
        f = os.path.join(self.dir, 'ws.docx')
        write_docx(f, '<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>executive,</w:t></w:r><w:r><w:t xml:space="preserve"> </w:t></w:r>'
                      '<w:r><w:rPr><w:b/></w:rPr><w:t>and supreme</w:t></w:r><w:r><w:t xml:space="preserve"> power.</w:t></w:r></w:p>')
        r = score(self.bare(bold=['executive, and supreme'], body_order=['executive, and supreme power.']), f)
        self.assertEqual(r['bold'], 1)

    def test_italic_from_a_character_style_counts(self):
        f = self._styled('em.docx', '<w:p><w:r><w:rPr><w:rStyle w:val="Emphasis"/></w:rPr><w:t>the whole people</w:t></w:r>'
                                    '<w:r><w:t xml:space="preserve"> agree.</w:t></w:r></w:p>',
                         '<w:style w:type="character" w:styleId="Emphasis"><w:name w:val="Emphasis"/><w:rPr><w:i/></w:rPr></w:style>')
        r = score(self.bare(italic=['the whole people'], body_order=['the whole people agree.']), f)
        self.assertEqual(r['italic'], 1)

    def test_a_direct_outline_level_9_beats_a_heading_style(self):
        f = os.path.join(self.dir, 'ol9.docx')
        write_docx(f, '<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:outlineLvl w:val="9"/></w:pPr><w:r><w:t>Scope</w:t></w:r></w:p>')
        r = score(self.bare(headings=[{'text': 'Scope', 'level': 1}], body_order=['Scope']), f)
        self.assertEqual(r['headings'], 0)

    def test_phrases_and_headers_match_whole_words_only(self):
        f = os.path.join(self.dir, 'wb.docx')
        write_docx(f, '<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>also far ask</w:t></w:r></w:p>' + para('Annual review 20215 text'),
                   header='Annual review 20215')
        r = score(self.bare(bold=['so far as'], header='Annual review 2021', body_order=['also far ask', 'Annual review 20215 text']), f)
        self.assertEqual(r['bold'], 0)
        self.assertEqual(r['header'], 0)
        self.assertEqual(r['header_in_body'], 0)

    def test_a_list_style_without_numbering_or_numid_0_is_not_a_word_list(self):
        f = os.path.join(self.dir, 'ls.docx')
        write_docx(f, para('One item here', style='ListBullet')
                   + '<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="0"/></w:numPr></w:pPr><w:r><w:t>Two item here</w:t></w:r></w:p>'
                   + para('Three item here', num=True))
        r = score(self.bare(bullets=['One item here', 'Two item here', 'Three item here'],
                            body_order=['One item here', 'Two item here', 'Three item here']), f)
        self.assertEqual(r['list_items_own_line'], 1)
        self.assertAlmostEqual(r['lists'], 0.3333)

    def test_a_list_style_with_numbering_is_a_word_list(self):
        f = self._styled('ln.docx', para('One item here', style='LB'),
                         '<w:style w:type="paragraph" w:styleId="LB"><w:name w:val="List Bullet"/>'
                         '<w:pPr><w:numPr><w:numId w:val="3"/></w:numPr></w:pPr></w:style>')
        r = score(self.bare(bullets=['One item here'], body_order=['One item here']), f)
        self.assertEqual(r['lists'], 1)


if __name__ == '__main__':
    unittest.main()
