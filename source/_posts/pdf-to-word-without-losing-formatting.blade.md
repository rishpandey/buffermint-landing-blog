---
featured_image: assets/img/uploads/pdf-to-word-without-losing-formatting-cover-a62f2d-1200.jpeg
featured_thumbnail: assets/img/uploads/pdf-to-word-without-losing-formatting-cover-a62f2d-600.jpeg
title: "PDF to Word without losing formatting: 3 converters scored"
seo_description: "Can you convert PDF to Word without losing formatting? We scored 15 test PDFs in 3 converters: words survived; lists, headers and page numbers never did."
keyword: pdf to word without losing formatting
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-22
extends: _layouts.post
---

Can you convert a PDF to Word without losing formatting? The words, yes. The structure, rarely. We made 9 PDFs whose contents we knew exactly, plus 3 scans and 3 OCR'd copies of them, ran all 15 through three free converters, and scored each Word file item by item against the document it came from.

- **The words always survived.** Every converter kept between 98.5% and 100% of the words of every text PDF.
- **Three things never came back from any of them:** a real Word list (bullets you can continue by pressing Enter), the running page header, and page numbers. Each header came back as ordinary text, repeated once for every page.
- **Our PDFs said where their headings and lists were, and no converter used it.** All 9 were tagged PDFs: the file itself marks which lines are headings, list items and table cells. What the converters rebuilt was guessed from how the page looks.
- **Guessing from looks has a blind spot.** In the set written in a font with no real bold face, two of the three converters lost every bold phrase, and all three lost every italic one.
- **A scan has no words to convert.** Run it through OCR first. Even then, one converter in three gave back only a picture of each page.

## What we tested

We wrote each test document in Word format with a script, so we knew every heading, bold phrase, list item and table cell in it, then saved it as a PDF with LibreOffice's ordinary PDF export.

There were three layouts: a report (headings, lists, a link, a chart, a table, a running header and page numbers), a set of tables (one ruled table running over a page break, one with a merged title cell, one with no borders at all) and a two-column newsletter. Each was made three times, once per font: Liberation Serif, Carlito and DejaVu Sans. The text is from The Federalist Papers, which are in the public domain.

Three converters, run in December 2026:

- **LibreOffice 26.8.4**, opening the PDF in Writer and saving it as .docx.
- **pdf2docx 0.5.13**, an open-source Python library with about 3,500 stars on GitHub (as of December 2026). Its page now says Artifex, its developer, no longer actively maintains it.
- **Our own [PDF to Word converter](/tools/pdf/pdf-to-word/)**, in its "Editable text" mode, driven in a browser the way a person uses it.

We couldn't test Word's own PDF import or Acrobat's export, which need a licence and don't run on the Linux server we used. The scripts, the test PDFs and every score are published (see [How we measured](#how-we-measured)), so you can run the same files through any converter you use.

## PDF to Word without losing formatting: what survived

Counts are over the 9 text PDFs: found in the Word file / in the source.

| Item | LibreOffice | pdf2docx | Ours |
|---|---|---|---|
| Words (average per file) | 100% | 100% | 99.63% |
| Paragraphs kept whole | 0 / 72 | 58 / 72 | 39 / 72 |
| Headings as Word headings | 0 / 57 | 0 / 57 | 40 / 57 |
| Headings alone in their paragraph | 57 / 57 | 15 / 57 | 42 / 57 |
| Bold phrases | 43 / 51 | 33 / 51 | 32 / 51 |
| Italic phrases | 33 / 63 | 43 / 63 | 39 / 63 |
| Ruled table cells | 0 / 525 | 524 / 525 | 524 / 525 |
| Borderless table cells | 0 / 45 | 45 / 45 | 0 / 45 |
| Merged cells | 0 / 3 | 3 / 3 | 3 / 3 |
| Pictures | 3 / 3 | 3 / 3 | 3 / 3 |
| Links | 0 / 3 | 3 / 3 | 0 / 3 |
| Two columns as Word columns | 0 / 3 | 3 / 3 | 0 / 3 |
| List items as a Word list | 0 / 21 | 0 / 21 | 0 / 21 |
| Running header | 0 / 3 | 0 / 3 | 0 / 3 |
| Page numbers | 0 / 3 | 0 / 3 | 0 / 3 |

No converter won every row. pdf2docx kept the most paragraphs, tables, links and columns, but made no Word headings. Ours made Word headings but flattened the borderless table and dropped the links. LibreOffice kept the look of every line and none of the structure.

## Why a converter has to guess

A PDF is made for printing, not editing. As iText, who make a PDF library, put it, a page is "just a bunch of glyphs, paths and shapes drawn on a canvas": letters at positions, with no paragraphs, styles or tables. When Microsoft introduced PDF import in Word 2013, its announcement said the same: most PDFs have no notion of paragraphs, tables or columns, and a table is lines with nothing linking them to the text inside. So a converter rebuilds the structure from positions, sizes and fonts.

A tagged PDF is the exception. It carries a structure tree that names each part: this is a heading, this a list item, this a table cell, and this repeating header is page furniture. Our 9 PDFs had one. The report's tree listed 4 top-level headings, 6 subheadings, 7 list items, the table, the link and the chart, exactly what we wrote. None of the three converters turned the 21 tagged list items into a Word list, and the only Word headings came from our converter, which guesses headings from size and weight, as the next section shows. Microsoft's help page for opening PDFs in Word lists "PDF tags" among the elements known to convert badly.

iText adds that most PDFs found online are untagged or badly tagged, so guessing is the normal case.

## LibreOffice keeps the look by putting each line in a box

LibreOffice's Word files looked closest to the PDFs. That's because it put every line of text in its own positioned text box: 1,371 boxes for 23 pages, about 60 a page. Not one paragraph came back whole, because each line is a separate box; and no table came back as a table, because each cell is a box too.

That is fine for changing a word and saving straight back to PDF. It is no good for editing: retype a sentence and the next line does not move up.

## Headings, bold and italic are judged by appearance

pdf2docx made no Word headings at all. It also put 42 of the 57 headings in the same Word paragraph as the text after them, with only a line break between. The heading still starts its own line, but you can't make it a heading without restyling the paragraph under it. Ours kept 42 headings in paragraphs of their own and styled 40 as real Word headings, the kind that show in the navigation pane and a table of contents; it ran 13 of the other 15 straight into the text after them.

The font mattered more than we expected. Carlito, one of our three fonts, was installed only in its regular weight, so LibreOffice drew the bold by outlining the regular letters and the italic by slanting them about 19°. The result looks right on the page, but nothing in the file says "bold".

| Kept | LibreOffice | pdf2docx | Ours |
|---|---|---|---|
| Bold, fonts with a real bold face | 30 / 34 | 33 / 34 | 32 / 34 |
| Bold, faked bold | 13 / 17 | 0 / 17 | 0 / 17 |
| Italic, fonts with a real italic face | 33 / 43 | 43 / 43 | 39 / 43 |
| Italic, faked italic | 0 / 20 | 0 / 20 | 0 / 20 |

With faked bold, our converter also styled only 6 of 19 headings as Word headings, against 34 of 38 with a real bold face, because it uses weight to spot them. If a converted file has lost its bold in one document and not in another, check which font the PDF used: `pdffonts` or your PDF reader's document properties lists only a "Regular" face when the styles were faked.

## Tables: lines help, page breaks hurt

Tables drawn with lines survived well in pdf2docx and ours: 524 of 525 cells exact. The one miss was the same in both: a row cut by a page break, where the end of a cell that ran onto the next page went missing.

The table with no borders, a fee list lined up in columns the way many statements and invoices print them, is where they parted. pdf2docx rebuilt it as a table with all 45 cells right; ours turned it into lines of plain text, and in one file ran the whole table into a single paragraph. If your PDFs are statements or price lists, that row of the table matters more than any other. (Our [PDF to Excel converter](/tools/pdf/pdf-to-excel/) is the better choice when the table is all you need.)

## Two columns

pdf2docx was the only converter that rebuilt the newsletter as a real two-column Word section, with the text in exactly the right order: 1.00 on our word-order score, where 1 is perfect. Ours read across both columns in all three newsletters, mixing lines from the left and right, and scored 0.74; LibreOffice's boxes scored 0.70.

## Scanned PDFs: OCR first, and check what you got

A scan is a picture of a page. All three converters found no words in our three scans: LibreOffice and pdf2docx produced Word files holding only page pictures, and ours said "No text found" and pointed to OCR.

After [OCR](/tools/pdf/ocr-pdf/) (we used Tesseract 5.5, which adds the recognised text as an invisible layer over the page image), the results split:

- **LibreOffice** read the OCR'd text, 99% of the words, but as 2,760 tiny boxes for the three files, in an order that scored 0.59.
- **pdf2docx** found no words at all. Its Word file was the page pictures again: it ignored the invisible text layer.
- **Ours** read the OCR layer into paragraphs in the right order (0.98) and rebuilt the table, with 95% of its cells right, but the chart was lost and all but 2 of the 30 headings came back as plain text.

Our [OCR accuracy test](/articles/ocr-accuracy-scan-quality) covers what scan quality does to the words themselves. Our [scanned PDF to Word workflow](/tools/workflows/scanned-pdf-to-word/) runs both steps in one go.

## How to get the cleanest Word file

1. **Ask for the original.** If someone has the .docx the PDF came from, nothing here beats it.
2. **Pick by what is in the document.** For statements, invoices, borderless tables or two columns, use a converter that rebuilds tables and columns; pdf2docx did best here. For a report you will restructure, one that makes real headings saves the most work. For a one-word fix, LibreOffice's boxes will do.
3. **Fix the header and footer first.** Delete the header text repeated at the top of each page and put it back once in Word's header, with a page number field. No converter did this for us.
4. **Then the lists and headings.** Select the typed bullets and apply a list style; apply Heading 1 and 2 to the headings that came back as bold text. This is what makes the document editable again.
5. **For a scan, OCR first,** then convert the searchable PDF, and check the tables and headings by eye.

If the file is private (a contract, a payslip), note that our converter runs in your browser and doesn't upload the file; we tested what popular online converters do with your file in [are online PDF converters safe?](/articles/are-online-pdf-converters-safe)

## How we measured

In December 2026, on a Linux server (Ubuntu 26.04). We wrote the documents with python-docx 1.2.0 and exported them to PDF with LibreOffice 26.2.6.3, whose default export is tagged. Paragraphs of 300 to 700 characters were drawn from Project Gutenberg's text of The Federalist Papers; each document's contents were saved alongside it as the answer key.

The 9 text PDFs have 23 pages: 72 body paragraphs, 57 headings, 51 bold and 63 italic three-word phrases, 21 list items, 570 table cells, 3 merged cells, 3 pictures and 3 links.

The scans are the three reports rendered at 200 dpi in greyscale, tilted 0.4 to 0.8°, with light noise and blur, saved as JPEG. For the OCR'd copies, Tesseract 5.5.0 read each page at 300 dpi and wrote a searchable PDF.

LibreOffice 26.8.4 (The Document Foundation's own build; the Ubuntu package, 26.2.6, failed to open any PDF on this server), pdf2docx 0.5.13 with default settings, and our converter as live on buffermint.com at the time, through headless Chromium.

Our scoring script opened each Word file's XML and checked each item against the answer key: a paragraph counts if it is whole inside one Word paragraph, a heading if it has a Word heading style, a bold phrase if it sits in bold text, a table cell if it is in the right row and column. Word order is a sequence match between the converted text and the original, from 0 to 1.

Limits: these are 15 clean, computer-made PDFs in English with one page size; real documents with forms, footnotes or several languages will lose more. Fonts were used as the server had them, which is how the faked bold came about; we kept it because any computer missing a font's bold file can make the same kind of PDF. The scripts, test PDFs, answer keys and all scores are in [the editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/pdf-to-word-without-losing-formatting).

## Sources

- [Opening PDFs in Word](https://support.microsoft.com/en-us/word/opening-pdfs-in-word), Microsoft Support
- [Unlock PDFs with Word 2013](https://www.microsoft.com/en-us/microsoft-365/blog/?p=836), Microsoft 365 blog, 9 August 2012
- [Does a PDF file have styles, headers and footers?](https://kb.itextpdf.com/itext/does-a-pdf-file-have-styles-headers-and-footers), iText knowledge base
- [Command line usage: searchable PDF output](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html), Tesseract documentation
- [Invisible text](https://www.pdflib.com/pdflib-cookbook/text_output/invisible_text/), PDFlib cookbook
- [pdf2docx](https://github.com/ArtifexSoftware/pdf2docx), GitHub, and [pdf2docx 0.5.13](https://pypi.org/project/pdf2docx/), PyPI
- [LibreOffice stable releases](https://download.documentfoundation.org/libreoffice/stable/), The Document Foundation
- [The Federalist Papers](https://www.gutenberg.org/ebooks/1404), Project Gutenberg
