# Research: how to redact a PDF, 11 methods tested (topic 34)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-25, seed "how to redact a pdf"): the seed is band high, score 100, suggested on Bing, Google and YouTube (10 lists, best rank 1); 85 ideas, among them "how to redact a pdf document" (high, 100, 11 lists), "how to redact a pdf for free" (high, 100, 13 lists), "how to redact a pdf in adobe" (high, 99), "how to redact a pdf without adobe pro" (high, 98), "how best to redact a pdf" (high, 90), "how to redact a pdf on mac" (high, 63). Autosuggest shows these are typed, not how often. The plan's 2026-10-31 run had the phrase at level 4 and Wikipedia "Redaction" at 2,591 views/month (Appendix C).
- **Evergreen:** yes. Why a box over text isn't a redaction, and where else a PDF keeps text (metadata, bookmarks, annotations, earlier revisions), comes from the PDF format itself and has been the advice since the NSA guide of 2005. Tool versions and the test date sit in "How we tested"; `run.sh` reruns it.
- **Our own research:** yes. One two-page test letter with a planted name, account number and e-mail address in 6 visible places and 4 hidden ones, redacted 11 ways (Word highlight and white text, drawn box, box annotation, two print-to-PDF engines, print as image, a real redaction tool saved three ways, and our own tool), then searched for the secrets in 7 places with pdftotext, PyMuPDF and a raw byte scan (`gen.py`, `methods.py`, `ours.mjs`, `measure.py`, `gap.py`, `run.sh`; `results/`).
- **Something new:** see `## New angle`. The pages that rank are vendor how-tos ("use our redact tool") and court guides that list wrong methods. None counts where a real redaction tool still leaves the text: our real redaction removed every visible copy and still left the name and number in the title, the bookmark and a comment, and the e-mail address in an orphaned link object; its sanitise step cleared the title but kept the other three; saved with an incremental save, the whole original was still in the file.

## Method
- **Test letter (`gen.py`, 2026-12-25):** a two-page complaint response generated with python-docx 1.2.0 in Liberation Serif 12 pt and exported with LibreOffice 26.2.6.3 (`writer_pdf_Export`, comments exported as PDF annotations, bookmarks on, tagged). Fictional secrets: the name "Marguerite Okonkwo-Vale", account "4417-2290-6631", e-mail "m.okonkwo-vale@example.com". Visible 6 times (heading, salutation, account twice, the e-mail address, the name on page 2). Hidden 4 ways that LibreOffice (and Word) make without being asked: the document title (Info dictionary and XMP `dc:title`), the bookmark made from the heading, a reviewer's comment ("Checked 4417-2290-6631 against the ledger; refund approved."), and the `mailto:` target of the e-mail link.
- **Methods (`methods.py`, `ours.mjs`):** every method covers the same 6 visible copies (found by PyMuPDF `search_for`, 1 pt padding; our tool found its own 6 boxes).
  1. Black highlight in Word (w:highlight black), exported to PDF.
  2. White text in Word, exported.
  3. A filled black rectangle drawn into the page (PyMuPDF `draw_rect`), like a shape tool.
  4. A filled black rectangle annotation (PyMuPDF `add_rect_annot`), like a viewer's comment/markup rectangle.
  5. 4, then "printed to PDF" with poppler's pdftocairo 26.01 (`-pdf`).
  6. 4, then "printed to PDF" with Ghostscript 10.06.0 pdfwrite (`-dPrinted -dPreserveAnnots=false`).
  7. 4, rendered at 150 dpi and rebuilt as an image-only PDF ("print as image").
  8. Real redaction: PyMuPDF 2.3 `add_redact_annot` + `apply_redactions`, saved as a new file (`garbage=4`).
  9. 8, saved over the same file with an incremental save (`incremental=True`), what "Save" does in many editors.
  10. 8 plus PyMuPDF's sanitise pass `Document.scrub()` with its defaults.
  11. BufferMint Redact PDF (buffermint.com/tools/pdf/redact-pdf/, live 2026-12-25), driven in headless Chromium by Playwright: typed the name, ticked Emails and Long numbers, Redact matches (6 boxes), Apply redactions at the default 150 dpi.
  A 12th file, the unredacted original, is the control.
- **Where we looked (`measure.py`):** copy (pdftotext of the file, visible copies counted after removing case, dashes and spaces), earlier (pdftotext of each earlier revision, the file cut at each earlier `%%EOF`), title (Info fields and XMP), bookmark (outline), comment (annotation text), link (every object holding a /URI action, whether a page still lists it or not), anywhere (raw bytes and every Flate stream: literal strings unescaped, hex strings, UTF-16 decoded; it can't read page text in subset fonts, which pdftotext covers). Code review 2026-12-25: the first run read links only from the pages and missed the orphaned link in files 8–10, and the raw scan didn't unescape literal strings; both fixed and rerun, only the link column changed. Second review pass: the raw scan skipped stream bodies wrongly (the "stream" inside "endstream" matched, and uncompressed streams such as XMP were dropped) and a "(" in binary data could swallow later strings; fixed with tests, the raw counts now equal the expected places in the original (name 4: Info, XMP, bookmark, link; account 3: Info, XMP, comment), and the table is unchanged. Plus the share of the letter's other words still extractable, and the size. Results: `results/results.json`, `results/table.md`; unit tests `test_measure.py`.
- **Glyph positions (`gap.py`):** in file 8 the word after the first account number still starts at x = 367.24 pt, as in the original; the gap is 86.0 pt = space 3.0 + account 79.99 + space 3.0 (every digit of Liberation Serif is 6.0 pt wide). `results/gap.json`.
- Not tested: Adobe Acrobat Pro, Apple Preview, Microsoft Word's own PDF export and LibreOffice's Redact command (no Acrobat, Mac or Windows on the VPS; LibreOffice's Redact is an interactive Draw workflow). The post says so.

## Question
Reader: someone who must send a PDF with a name, account number or ID hidden (a court filing, an HR file, a FOI reply, a statement for a landlord) and wants to know which way of hiding it actually works, especially without Acrobat Pro. Target keyword `how to redact a pdf`: Content studio band high, score 100, on all three engines it checks, 10 lists, best rank 1. Related in the same run: "how to redact a pdf for free" and "… without adobe pro" (high), which the free-methods part of the post answers.

## Sources
- https://www.mnd.uscourts.gov/sites/mnd/files/Best_Practices-Redaction_of_Information.pdf (US District Court, District of Minnesota, "Best Practices: Redaction of Information"): white font "does make it look like the words disappear, but they don't"; black boxes in a word processor may leave text recoverable after conversion; metadata can reveal revisions and notes; recommends replacing the text in the source, then flattening and sanitising.
- https://www.ca7.uscourts.gov/assets/pdf/nsa-redact.pdf (NSA, "Redacting with Confidence: How to Safely Publish Sanitized Reports Converted From Word to PDF", report I333-015R-2005, 13 Dec 2005; hosted by the US Court of Appeals, 7th Circuit): converting Word to PDF "does not remove all metadata automatically"; covering text with black rectangles or black highlight is "not effective, in general" for files; "The most common mistake is covering text with black."
- https://www.adobe.com/acrobat/resources/how-to-redact-a-pdf.html (Adobe): redaction can "permanently remove text and graphics"; marked items aren't removed until applied and saved; recommends leaving the sanitise toggle on, and Remove Hidden Information for "hidden text, metadata, comments, and attachments". (helpx page 403 to our fetcher.)
- https://arxiv.org/abs/2206.02285 (Bland, Iyer, Levchenko, "Story Beyond the Eye: Glyph Positions Break PDF Text Redaction", PoPETs 2023(3), DOI 10.56553/popets-2023-0069): character positions left in the file leak redacted text; 11 redaction tools tested, including Acrobat, all leak information about redacted text; used to deredact names in real OIG and FOIA documents.
- https://blog.didierstevens.com/2008/05/07/solving-a-little-pdf-puzzle/ (Didier Stevens): an incremental update appends changes and leaves the original content in the file; "previous versions of your document could be included in the final document".
- https://eclecticlight.co/2019/03/11/pdf-without-adobe-17-unredacting-manaforts-documents-and-recovering-pdf-versions/ (Howard Oakley, The Eclectic Light Company, 11 Mar 2019): the January 2019 Manafort filing had black boxes drawn over the text, which stayed in the file; earlier versions remain in PDFs saved incrementally and can be recovered.
- https://pymupdf.readthedocs.io/en/latest/page.html (PyMuPDF documentation): `apply_redactions` "process the redactions of the page"; `Document.scrub` "remove sensitive data". We measured what each removes ourselves.

## Disagreements
- Adobe's page says redaction removes content "permanently"; the PoPETs paper says Acrobat's redactions (among 11 tools) still leak through glyph positions. Both hold: the letters go, the spacing around them stays. Our file 8 shows the same: the gap is exactly the account number's width.
- The court guide's fix is to replace the text in the source document before making the PDF. That handles the page and Word's own metadata only if the title and comments are also changed; our letter's title and comment were written in Word and went into the PDF with the export, which no PDF-side box touches.
- Common advice online says "print to PDF" flattens a redaction. In our test it removed the hidden places in one engine (cairo dropped title, bookmark, comment, link) but kept all 6 visible copies as copyable text in both.

## New angle
A real redaction tool removed all 6 visible copies of the name and account number from our test letter and still left the secrets in all 4 places a reader never sees (the document title, the bookmark, a reviewer's comment, and the link it took off the page, which the tagged PDF's structure tree kept in the file with the e-mail address as its target); its own sanitise step cleared the title but kept the other three, an incremental save kept the entire unredacted letter one revision back, and "print to PDF", the usual free advice, kept every visible copy as copyable text; only flattening the pages to images (print as image, or our tool) left the secrets nowhere in the file, at the cost of every other word on those pages.

## Outline
1. Opening: the answer (which methods failed where, in 5 bullets), with the 3-line method.
2. What we tested: the letter, its 10 copies (6 visible, 4 hidden), the 12 files, the 7 places.
3. The results table.
4. Boxes, highlights and white text: the text is still there (copy test).
5. "Print to PDF" doesn't redact: what each engine dropped and kept.
6. A real redaction tool removes the page text, not the rest: title, bookmark, comment; the sanitise step; the gap width (glyph positions).
7. Saving: incremental save keeps the original; how to tell; save as a new file.
8. Flattening to images: what it removes and what it costs (searchable text, size).
9. How to redact a PDF safely: the steps, including the check readers can run (search the file for the secret; open bookmarks, comments, properties).
10. How we tested; Sources.
