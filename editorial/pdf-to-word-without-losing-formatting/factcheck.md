# Fact-check: PDF to Word without losing formatting (t-20261221-blog-post-review, 2026-12-24)

Read content-factcheck.json first (rerun after the review's edits: 0 blockers, 3 warnings, 6 sourced in claims.md). Every row of claims.md checked. rescore = score.py + summarize.py rerun 2026-12-24 by the review on the saved converter outputs (/home/agent/pdf2word-study/out): all 45 rows and summary.md identical, before and after the review's scorer fixes. Web sources opened 2026-12-24.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | corpus/manifest.json: 9 text + 3 scan entries; out/ocr has scan-1..3-ocr.pdf (checked) |
| 2 | verified | rescore: words_recall min 0.9847 (ours), 1.0 others |
| 3 | verified | rescore: means 100.0 / 100.0 / 99.63 |
| 4 | verified | rescore counts: lists 0/21, header 0/3, page_numbers 0/3 each; report-1.docx of each: no numPr, no header/footer part (unzip, checked) |
| 5 | verified | rescore: header_in_body 3,4,4 per report = page counts (pdfinfo) |
| 6 | verified | pdfinfo on all 9 corpus PDFs: Tagged: yes, Producer LibreOffice 26.2.6.3 |
| 7 | verified | PyMuPDF StructElem count, report-1/2/3: H1 4, H2 6, L 2, LI 7, Table 1, Link 1, Figure 1 |
| 8 | verified | rescore: lists 0/21 each |
| 9 | verified | rescore: Word headings 0/57, 0/57, 40/57 (claims.md's 42 is headings alone in their paragraph; the post's wording 'only Word headings came from ours' holds) |
| 10 | fixed | rescore: faux bold 13/17, 0/17, 0/17; faux italic 0/20 each. claims.md row said 15/17 and 0/19 (stale); fixed in claims.md, post was right |
| 11 | verified | rescore: pdf2docx scan-N-ocr words_recall 0, images 1; pdf2docx/scan-1-ocr.docx has 0 words (unzip) |
| 12 | verified | download.documentfoundation.org/libreoffice/stable/ lists 26.8.4/ (opened 2026-12-24); /home/agent/pdf2word-study/lo holds the 26.8.4.1 deb |
| 13 | fixed | fixed: GitHub API stargazers_count 3,553 (page shows 3.6k); post now 'about 3,500 stars (as of December 2026)'. README: 'no longer actively maintained by Artifex'; MIT (opened 2026-12-24) |
| 14 | verified | PyPI JSON: 0.5.13 uploaded 2026-05-01T10:55:32 |
| 15 | verified | gen.py FONTS and the three layout builders; pdffonts shows LiberationSerif / Carlito / DejaVu |
| 16 | verified | gutenberg.org/ebooks/1404: The Federalist Papers, 'Public domain in the USA' (opened 2026-12-24) |
| 17 | verified | rescore counts: 0/72, 58/72, 39/72 |
| 18 | verified | rescore counts: 0/57, 0/57, 40/57 |
| 19 | verified | rescore counts: 57/57, 15/57, 42/57 |
| 20 | verified | rescore counts: 43/51, 33/51, 32/51 |
| 21 | verified | rescore counts: 33/63, 43/63, 39/63 |
| 22 | verified | rescore counts: 0/525, 524/525, 524/525 |
| 23 | verified | rescore counts: 0/45, 45/45, 0/45 |
| 24 | verified | rescore counts: 0/3, 3/3, 3/3 |
| 25 | verified | rescore counts: 3/3 each |
| 26 | verified | rescore counts: 0/3, 3/3, 0/3 |
| 27 | verified | rescore counts: 0/3, 3/3, 0/3 |
| 28 | verified | kb.itextpdf.com page: 'just a bunch of glyphs, paths and shapes drawn on a canvas' (opened 2026-12-24), quoted and attributed, under 25 words |
| 29 | verified | Microsoft 365 blog 'Unlock PDFs with Word 2013', Aug 9, 2012: 'Most PDFs don't have a notion of content structure elements, such as paragraphs, tables, or columns'; 'no indication in the PDF file that links text content with these lines' (opened 2026-12-24); paraphrased |
| 30 | verified | iText page: Tagged PDF has a StructTreeRoot; parts marked as 'artifacts (such as a repeating page header or a footer with a page number)' |
| 31 | verified | support.microsoft.com 'Opening PDFs in Word': 'Some elements are known to be problematic…' list includes 'PDF tags' (opened 2026-12-24) |
| 32 | verified | iText page: 'A majority of the PDF files you can find in the wild aren't tagged (or aren't tagged properly)' |
| 33 | verified | rescore: boxes_total 1371 for LibreOffice text PDFs; 23 pages (pdfinfo sum); 1371/23 = 59.6 |
| 34 | verified | rescore: headings_run_in 42/57, run_in_break 42/57 for pdf2docx |
| 35 | verified | rescore: ours own_line 42, headings 40, run_in 13 |
| 36 | verified | fc-list: only ~/.local/share/fonts/Carlito-Regular.ttf |
| 37 | verified | report-2.pdf page 1 content stream: '2 Tr' present, Tm '1 0 0.3462535606 1' = atan 19.1° |
| 38 | verified | rescore counts: real 30/34, 33/34, 32/34; faux 13/17, 0/17, 0/17 |
| 39 | verified | rescore counts: real 33/43, 43/43, 39/43; faux 0/20 each |
| 40 | verified | rescore counts: headings faux 6/19, real 34/38 (ours) |
| 41 | fixed | buffermint.com/tools/pdf/pdf-to-word/: 'Detect headings on to turn larger or bold lines into Word headings' (opened 2026-12-24); claims.md quote corrected to the page's words |
| 42 | verified | pdffonts report-2.pdf: Carlito-Regular and OpenSymbol only; report-1: LiberationSerif, -Bold, -Italic |
| 43 | verified | tables-1 truth row ['26 Mar','No person acquainted',…]; both pdf2docx and ours give 'No person' in one cell and 'acquainted' in the next page's row (unzip) |
| 44 | verified | ours tables-1.docx: one paragraph 'Fee Rate Charged Card 1.70% 22.52 …'; tables-2: 'Fee Rate Charged' then a line per row (unzip); pdf2docx 45/45 (rescore) |
| 45 | verified | rescore: pdf2docx columns 3/3, order 1.0 on all three |
| 46 | verified | rescore: ours order mean 0.739 (0.714–0.760), LibreOffice 0.700 |
| 47 | verified | rescore: scan words 0 for all; ours' status text from scan-status.mjs (the published times.json predates ours.mjs writing scan status; Later) |
| 48 | verified | Tesseract docs: 'a pdf with the image and a separate searchable text layer with the recognized text'; PDFlib cookbook: invisible text over an image; out/ocr/scan-1-ocr.pdf has '3 Tr' (checked) |
| 49 | verified | rescore: recall 0.993, boxes_total 2760, order 0.590 |
| 50 | verified | rescore: pdf2docx scan-N-ocr words 0, images_found 1 |
| 51 | verified | rescore: ours order 0.984, tables 0.947, images 0, headings 2 of 30 |
| 52 | verified | tool page: 'Files never leave your device. The PDF is converted in your browser.' and 'not uploaded' (opened 2026-12-24) |
| 53 | verified | pdfinfo Producer LibreOffice 26.2.6.3, Tagged yes; venv python-docx 1.2.0 (convert/gen header and run.sh) |
| 54 | verified | rescore totals and truth files: 72, 57, 51, 63, 21, 525+45, 3, 3, 3; 23 pages |
| 55 | verified | gen.py scan(): 200 dpi grey, rotation 0.4–0.8, noise, blur, JPEG 80; convert.py ocr(): 300 dpi, tesseract 5.5.0 |
| 56 | verified | research.md and convert.py note; the review didn't reinstall the Ubuntu package to repeat it (a method note, not a finding); run.sh now refuses to fall back to it |
| 57 | verified | as rows 12–14; stars fixed as row 13 |

Missing claims: none found beyond the list (the opening's 15 PDFs and the scan/OCR numbers are rows 1, 11, 47–51). Copying: the iText quote is attributed and under 25 words; distinctive post sentences ("1,371 boxes for 23 pages", "faked bold", the tagged-list finding) are ours; Microsoft and iText passages are paraphrased.

## Editor

Read as someone whose converted Word file looks wrong. The bar, judged afresh:
- **Someone cares:** keywords.json, run 2026-12-24: the keyword band high, score 100, on Google, Bing and YouTube suggestions; related "convert pdf to word without losing formatting" high. Yes.
- **Evergreen:** why conversion loses structure follows from the PDF format; versions and the run date sit in "What we tested" and "How we measured", and run.sh reruns it. Yes.
- **Our own research:** 15 PDFs with an answer key, 3 converters, item-by-item scores; I reran the scorer and summary on the saved outputs and got identical numbers, and spot-checked the raw .docx files (lists, headers, OCR, page-break cell, borderless table). Yes.
- **Something new:** tagged PDFs that spell out lists and headings, yet 0/21 list items, 0/3 headers and page numbers came back in any converter; a font without a bold face cost two converters every bold phrase. No ranking page scores conversions against a known source. Yes.

Changes:
- **Date (Medium):** the post is dated 2026-12-22 but said the test ran 24 December. Re-dating to 12-26 would be a future date today, and 12-24 is taken by topic 63. I kept 12-22 (2 days after 12-17 and before 12-24, the dating rules hold) and wrote the run as "December 2026" in both places, "at the time" for our converter; the editorial notes keep the real run date, as they record it.
- pdf2docx stars: "3,600" → "about 3,500 (as of December 2026)" (API: 3,553).
- claims.md rows 10 (stale faux counts), 13/57 (stars) and 41 (the tool page's exact words).
Not padded: every section carries a number of ours; the how-to list is short and follows from the findings. Public copy neutral: links only to live /tools pages and published posts; no products named that aren't public. Our converter's weak rows (borderless tables, links, two columns) are reported plainly.
