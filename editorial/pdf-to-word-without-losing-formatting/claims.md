# Claims: PDF to Word without losing formatting

`ours:` paths are in this folder. `summary.md` = `results/summary.md` (counts in its last table), `results.json` = `results/results.json`, `truth` = `corpus/<name>.truth.json`. All runs 2026-12-24 on buffermint-vps.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | We made 9 PDFs whose contents we knew exactly, plus 3 scans and 3 OCR'd copies | ours: gen.py, corpus/manifest.json, convert.py | 12 manifest entries (9 text, 3 scans); convert.py writes 3 `-ocr` PDFs |
| 2 | Every converter kept between 98.5% and 100% of the words of every text PDF | ours: results.json `words_recall` | min 1.0 (LibreOffice, pdf2docx), 0.9847 (ours); max 1.0 |
| 3 | Words (average per file) 100% 100% 99.63% (LibreOffice, pdf2docx, ours) | ours: results.json, mean of `words_recall` over the 9 text PDFs | 100.0, 100.0, 99.63 |
| 4 | a real Word list, the running page header, and page numbers never came back from any of them | ours: summary.md counts | lists 0/21, header 0/3, page_numbers 0/3 for all three |
| 5 | Each header came back as ordinary text, repeated once for every page | ours: results.json `header_in_body` | 3, 4, 4 in report-1/2/3 for each converter; pdfinfo pages 3, 4, 4 |
| 6 | All 9 were tagged PDFs | ours: `pdfinfo corpus/*.pdf` | "Tagged: yes", Producer LibreOffice 26.2.6.3 |
| 7 | The report's tree listed 4 top-level headings, 6 subheadings, 7 list items, the table, the link and the chart | ours: PyMuPDF scan of StructElem /S in report-1/2/3 | H1 4, H2 6, LI 7, Table 1, Link 1, Figure 1 in each report |
| 8 | None of the three converters turned the 21 tagged list items into a Word list | ours: summary.md `lists` | 0 / 21 for each |
| 9 | the only Word headings came from our converter | ours: summary.md `headings` | 0/57, 0/57, 42/57 |
| 10 | two of the three converters lost every bold phrase, and all three lost every italic one (font with no real bold face) | ours: summary.md "faux, Carlito" rows | bold 13/17, 0/17, 0/17; italic 0/20 all |
| 11 | Even then, one converter in three gave back only a picture of each page | ours: results.json scan-N-ocr, pdf2docx | words_recall 0, images_found ≥1 |
| 12 | LibreOffice 26.8.4 | https://download.documentfoundation.org/libreoffice/stable/ | 26.8.4 listed; tarball sha256 85f94dd9… matched; `soffice --version` |
| 13 | pdf2docx 0.5.13, an open-source Python library with about 3,500 stars on GitHub (as of December 2026); Artifex, its developer, no longer actively maintains it | https://github.com/ArtifexSoftware/pdf2docx | 3,553 stars (GitHub API `stargazers_count`, 2026-12-24; the page rounds to "3.6k"); "pdf2docx is no longer actively maintained by Artifex"; MIT |
| 14 | pdf2docx 0.5.13 | https://pypi.org/project/pdf2docx/ | 0.5.13 uploaded 2026-05-01 |
| 15 | Three layouts: report, tables, two-column newsletter; fonts Liberation Serif, Carlito and DejaVu Sans | ours: gen.py FONTS, report/tables_doc/columns_doc | as written |
| 16 | The text is from The Federalist Papers, in the public domain | https://www.gutenberg.org/ebooks/1404 | Project Gutenberg eBook #1404; public domain in the USA |
| 17 | Paragraphs kept whole 0/72, 58/72, 39/72 | ours: summary.md `paragraphs` | as written |
| 18 | Headings as Word headings 0/57, 0/57, 40/57 | ours: summary.md `headings` | as written |
| 19 | Headings alone in their paragraph 57/57, 15/57, 42/57 | ours: summary.md `headings_own_line` | as written |
| 20 | Bold phrases 43/51, 33/51, 32/51 | ours: summary.md `bold` | as written |
| 21 | Italic phrases 33/63, 43/63, 39/63 | ours: summary.md `italic` | as written |
| 22 | Ruled table cells 0/525, 524/525, 524/525 | ours: summary.md `tables_ruled` | as written |
| 23 | Borderless table cells 0/45, 45/45, 0/45 | ours: summary.md `tables_borderless` | as written |
| 24 | Merged cells 0/3, 3/3, 3/3 | ours: summary.md `merged` | as written |
| 25 | Pictures 3/3 for all | ours: summary.md `images` | 3 / 3 each |
| 26 | Links 0/3, 3/3, 0/3 | ours: summary.md `links` | as written |
| 27 | Two columns as Word columns 0/3, 3/3, 0/3 | ours: summary.md `columns` | as written |
| 28 | a page is "just a bunch of glyphs, paths and shapes drawn on a canvas" (iText) | https://kb.itextpdf.com/itext/does-a-pdf-file-have-styles-headers-and-footers | "just a bunch of glyphs, paths and shapes drawn on a canvas"; regular PDFs don't have styles |
| 29 | When Microsoft introduced PDF import in Word 2013, its announcement said most PDFs have no notion of paragraphs, tables or columns, and a table is lines with nothing linking them to the text | https://www.microsoft.com/en-us/microsoft-365/blog/?p=836 | "Most PDFs don't have a notion of content structure elements, such as paragraphs, tables, or columns"; no indication linking text with table lines; 9 Aug 2012 |
| 30 | A tagged PDF carries a structure tree that names each part, including repeating headers as page furniture | https://kb.itextpdf.com/itext/does-a-pdf-file-have-styles-headers-and-footers | StructTreeRoot; paragraphs, tables; repeating header/footer marked as artifacts |
| 31 | Microsoft's help page lists "PDF tags" among the elements known to convert badly | https://support.microsoft.com/en-us/word/opening-pdfs-in-word | "Some elements are known to be problematic…": … "PDF tags" |
| 32 | iText adds that most PDFs found online are untagged or badly tagged | https://kb.itextpdf.com/itext/does-a-pdf-file-have-styles-headers-and-footers | most PDFs online are untagged or improperly tagged |
| 33 | 1,371 boxes for 23 pages, about 60 a page | ours: summary.json `boxes_total` (text PDFs, LibreOffice); pdfinfo page counts 2+2+2+3+4+4+2+2+2 | 1371; 23 pages; 59.6 |
| 34 | pdf2docx put 42 of the 57 headings in the same Word paragraph as the text after them, with only a line break between | ours: summary.md `headings_run_in`, `headings_run_in_break`; out/pdf2docx/report-1.docx | 42 / 57 and 42 / 57 (`1.1 Scope </w:t>…<w:br/>…This provision`) |
| 35 | Ours kept 42 headings in paragraphs of their own and styled 40 as real Word headings; it ran 13 of the other 15 straight into the text after them | ours: summary.md `headings_own_line`, `headings`, `headings_run_in`, `headings_run_in_break` | 42, 40, 13, 0 with a break |
| 36 | Carlito was installed only in its regular weight | ours: `fc-list \| grep -i carlito` | only Carlito-Regular.ttf |
| 37 | LibreOffice drew the bold by outlining the regular letters and the italic by slanting them about 19° | ours: report-2.pdf content stream | `2 Tr` (fill then stroke); Tm `1 0 0.3462535606 1 …` = atan(0.346) ≈ 19.1° |
| 38 | Bold, real faces 30/34, 33/34, 32/34; faked 13/17, 0/17, 0/17 | ours: summary.md | as written |
| 39 | Italic, real faces 33/43, 43/43, 39/43; faked 0/20 all | ours: summary.md | as written |
| 40 | our converter styled only 6 of 19 headings as Word headings with faked bold, against 34 of 38 with a real bold face | ours: summary.md "headings, faux/real" | 6/19, 34/38 |
| 41 | because it uses weight to spot them | https://buffermint.com/tools/pdf/pdf-to-word/ | the page says "Detect headings on to turn larger or bold lines into Word headings" |
| 42 | `pdffonts` lists only a "Regular" face when the styles were faked | ours: `pdffonts corpus/report-2.pdf` | Carlito-Regular (and OpenSymbol) only; report-1 lists Bold and Italic faces |
| 43 | 524 of 525 cells exact; the one miss, the same in both, a row cut by a page break | ours: miss listing on tables-1 | "no person acquainted" → "no person" in pdf2docx and ours; the word ran onto the next page |
| 44 | pdf2docx rebuilt the borderless table with all 45 cells right; ours turned it into lines of plain text, and in one file ran the whole table into a single paragraph | ours: summary.md; out/buffermint/tables-1..3.docx | 45/45; tables-1 one paragraph "Fee Rate Charged Card 1.70% 22.52 …", tables-2 and -3 one line per row |
| 45 | pdf2docx rebuilt the newsletter as a two-column Word section; order 1.00 | ours: summary.md two-column | columns 3/3; order 1.0 in all three |
| 46 | Ours read across both columns in all three newsletters and scored 0.74; LibreOffice 0.70 | ours: out/buffermint/columns-1..3.docx; summary.md | lines from both columns mixed; order 0.714, 0.744, 0.760 (mean 0.739); LibreOffice 0.700 |
| 47 | All three found no words in our three scans; ours said "No text found" and pointed to OCR | ours: results.json scan-N; scan-status.mjs run | words 0; status "No text found. This looks like a scanned PDF: run it through OCR first, or use "Exact look"…" |
| 48 | Tesseract 5.5 adds the recognised text as an invisible layer over the page image | https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html ; https://www.pdflib.com/pdflib-cookbook/text_output/invisible_text/ ; ours: `3 Tr` in out/ocr/scan-1-ocr.pdf | "a pdf with the image and a separate searchable text layer"; invisible text = textrendering 3, used for OCR text over a scan |
| 49 | LibreOffice read the OCR'd text, 99% of the words, as 2,760 boxes, order 0.59 | ours: summary.md "scans after Tesseract OCR" | recall 0.993; boxes_total 2760; order 0.590 |
| 50 | pdf2docx found no words at all after OCR; its Word file was the page pictures | ours: results.json scan-N-ocr pdf2docx | words_recall 0; images_found 1 per file |
| 51 | Ours read the OCR layer in the right order (0.98), table 95% of cells, chart lost, all but 2 of the 30 headings plain text | ours: summary.md / results.json | order 0.984; tables 0.947; images 0; headings 0, 0.2, 0 of 10 each |
| 52 | our converter runs in your browser and doesn't upload the file | https://buffermint.com/tools/pdf/pdf-to-word/ ; ours: /articles/are-online-pdf-converters-safe | "Everything happens in your browser: your document is never uploaded"; our Playwright run saw no upload |
| 53 | python-docx 1.2.0, LibreOffice 26.2.6.3 export (default is tagged), Ubuntu 26.04 | ours: `pip show python-docx`, `pdfinfo` Producer and Tagged, `soffice --version` | 1.2.0; LibreOffice 26.2.6.3; Tagged: yes with default settings |
| 54 | 23 pages: 72 body paragraphs, 57 headings, 51 bold and 63 italic phrases, 21 list items, 570 table cells, 3 merged cells, 3 pictures and 3 links | ours: summary.md totals; truth files | 72, 57, 51, 63, 21, 525+45, 3, 3, 3 |
| 55 | scans: 200 dpi greyscale, tilted 0.4 to 0.8°, light noise and blur, JPEG; OCR at 300 dpi with Tesseract 5.5.0 | ours: gen.py `scan`, convert.py `ocr`; `tesseract --version` | as written |
| 56 | the Ubuntu package, 26.2.6, failed to open any PDF on this server | ours: convert.py first run, times.json history | "source file could not be loaded" for all 15 |
| 57 | LibreOffice 26.8.4, opening the PDF in Writer and saving it as .docx; pdf2docx 0.5.13, an open-source Python library with about 3,500 stars on GitHub | https://github.com/ArtifexSoftware/pdf2docx ; https://download.documentfoundation.org/libreoffice/stable/ | rows 12–14: 26.8.4 stable; pdf2docx 0.5.13, 3,553 stars |
