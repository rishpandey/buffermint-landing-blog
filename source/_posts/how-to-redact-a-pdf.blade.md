---
featured_image: assets/img/uploads/how-to-redact-a-pdf-cover-f26389-1200.jpeg
featured_thumbnail: assets/img/uploads/how-to-redact-a-pdf-cover-f26389-600.jpeg
title: "How to redact a PDF: we tested 11 methods for leftovers"
seo_description: "How to redact a PDF so the text is really gone: we redacted one letter 11 ways and searched each file. Most kept the name and number somewhere."
keyword: how to redact a pdf
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-20
extends: _layouts.post
---

To find out how to redact a PDF so the hidden text is really gone, we wrote a two-page letter with a name, an account number and an e-mail address in it, redacted it 11 different ways, and searched every file for the secrets in seven places: the page text, earlier saved versions, the document title, the bookmarks, the comments, the links and the raw bytes.

- **Black boxes, black highlight and white text hid nothing.** In all four ways of covering the text, select-all and paste gave back every one of the 6 visible copies.
- **"Print to PDF" didn't help.** Both print engines we tried kept all 6 copies as copyable text under the boxes.
- **A real redaction tool removed the page text, but not the rest.** The name and number were still in the document title, the bookmark and a reviewer's comment, and the e-mail address was still in the file as a link target. Its sanitise step cleared the title and left the other three.
- **An incremental save undid everything.** Redacted and then saved over the same file, the letter still held the whole original one revision back, and cutting the file at its first end marker gave it back.
- **Only flattening the pages to images left the secrets nowhere in the file,** and it cost every other word on those pages, which could no longer be searched or copied.

## What we tested

The letter is fictional: a reply to a complaint, generated as a Word file (.docx) and exported to PDF with LibreOffice's ordinary PDF export. The secrets show 6 times on the pages: the heading, the greeting, the account number twice, the e-mail address and the name again on page 2.

They also sit in 4 places you don't see on the page. We put them there the way people do while writing, and the PDF export carried all four into the file without asking:

- the **document title** in the file's properties (which we had typed as "Final response: [name], account [number]");
- the **bookmark** the PDF export made from the heading;
- a **reviewer's comment** ("Checked [number] against the ledger; refund approved."), exported as a PDF note;
- the **link** behind the e-mail address, whose target holds the address.

Every method covered the same 6 visible copies. Then a script looked for the name and the account number everywhere, as text, inside compressed data and in older revisions of the file.

## The results

"Copies" is how many of the 6 visible copies came back with an ordinary copy and paste. "Hidden" is which of the 4 hidden places still held a secret. "Kept" is the share of the letter's other words that could still be copied or searched.

| Method | Copies | Hidden | Kept | Size |
|---|---|---|---|---|
| Black highlight | 6/6 | all 4 | 100% | 35 KB |
| White text | 6/6 | all 4 | 100% | 35 KB |
| Rectangle drawn on the page | 6/6 | all 4 | 100% | 36 KB |
| Rectangle annotation | 6/6 | all 4 | 100% | 37 KB |
| Print to PDF (cairo) | 6/6 | none | 100% | 53 KB |
| Print to PDF (Ghostscript) | 6/6 | title, bookmark | 100% | 28 KB |
| Print as image | 0/6 | none | 0% | 190 KB |
| Redaction tool, new file | 0/6 | all 4 | 100% | 35 KB |
| Redaction tool, saved over the file | 0/6, but 6/6 in the earlier version | all 4 | 100% | 55 KB |
| Redaction tool and sanitise | 0/6 | bookmark, comment, link | 100% | 29 KB |
| Our [Redact PDF](/tools/pdf/redact-pdf/) tool | 0/6 | none | 0% | 243 KB |

The highlight and white text were set in the Word file before export; the print and image rows started from the rectangle annotation. The unredacted original, our control, had the secrets in every column. The redaction tool is PyMuPDF, an open-source PDF library whose redaction removes the text under each box. We couldn't test Adobe Acrobat Pro, Apple Preview or Microsoft Word on our Linux server; the test letter and scripts are linked below, so anyone can run the same check on those.

## A box only covers the text

A black rectangle, a black highlight and white type all change what the page looks like, not what it holds. The letters are still in the file, in order, and any PDF reader's copy, search or text export finds them. That's what happened to a court filing for Paul Manafort in January 2019: black boxes were drawn over the text, the [text underneath stayed in the file](https://eclecticlight.co/2019/03/11/pdf-without-adobe-17-unredacting-manaforts-documents-and-recovering-pdf-versions/), and any PDF reader's text view showed every redacted word. The [District of Minnesota's guide for filers](https://www.mnd.uscourts.gov/sites/mnd/files/Best_Practices-Redaction_of_Information.pdf) warns against white text and black boxes for this reason, and the [NSA's 2005 guide](https://www.ca7.uscourts.gov/assets/pdf/nsa-redact.pdf) calls covering text with black "the most common mistake".

## "Print to PDF" isn't a redaction

Printing to a new PDF is often suggested as the free way to make a box permanent. It does draw the box into the page, so it can't be clicked away. But a PDF printer keeps text as text, so the name and the account number were still under the boxes in both engines, all 6 copies.

What the two engines did to the hidden places differed. The cairo engine dropped the title, bookmark, comment and link; Ghostscript, told to draw annotations into the page as a printer does, dropped the comment and link objects with that setting, but kept the title and the bookmark. So the result depends on which print driver your computer happens to use, and neither of ours removed the page text.

## A real redaction tool cleans the page, not the file

A proper redaction tool removes the letters under each box from the page itself. PyMuPDF's did: neither a copy and paste nor a text search found any of the 6 visible copies afterwards.

But the tool works on what is drawn on the page. The title, the bookmark and the comment are stored elsewhere in the file, so the name and account number were all still there, one click away in the reader's Properties, Bookmarks and Comments panels. The comment's note icon sat two lines lower, outside every box.

The link was subtler. It sat under a box, and the tool took it off the page, so nothing on the page could be clicked. But the PDF was tagged for accessibility, and its tag for the link still pointed at the link object, so the object, with the e-mail address as its target, stayed in the file.

Its sanitise step, which clears metadata, links and hidden text, removed the title too. The bookmark, the comment and the orphaned link survived it. Adobe's own [guide to redacting](https://www.adobe.com/acrobat/resources/how-to-redact-a-pdf.html) tells Acrobat users to keep the sanitise option on and to run Remove Hidden Information, which it says covers metadata, comments and attachments. PyMuPDF's sanitise step skipped the bookmarks, the comments and the orphaned link, so check what any such step took out.

One more trace stays even after a clean redaction. The words after the account number didn't move: they still started 86 points to the right of the word before it, exactly the width of the number plus two spaces.

In our font every digit is the same width, so the gap gives away the number's length. A [2023 study](https://arxiv.org/abs/2206.02285) found that 11 redaction tools, Acrobat among them, leak information about redacted text through character positions like these, and used the tiny shifts to recover names from real redacted reports.

## Save as a new file

The worst result in the table came from the right tool used the wrong way. Many editors save changes by adding them to the end of the file, an incremental save, rather than rewriting it. The redacted page is then the latest revision, and the original page is still in the file underneath. [Didier Stevens](https://blog.didierstevens.com/2008/05/07/solving-a-little-pdf-puzzle/) described the risk in 2008. Our redacted letter, saved this way, was 55 KB instead of 35 KB, and cutting it at its first end-of-file marker gave back all 6 visible copies.

Use Save As, to a new file name, after redacting. Every file we saved that way had no earlier version in it.

## Flattening: nothing left, and nothing to search

Turning each page into a picture removes everything the page held as text, data or notes. Our print-as-image file and our own tool, which flattens every page that has a box, both wrote the pages into a new file, and left the secrets nowhere in it. The cost is the rest of the text: neither file could be searched, copied or read aloud by a screen reader, and both were 5 to 7 times bigger than the original.

On a long document where only one page needs a redaction, our tool copies the other pages with their text intact; on this letter both pages had a box, so both became images.

## How to redact a PDF so it stays redacted

1. **Fix the source if you have it.** Replace the name or number with "[REDACTED]" in the original document, including the document title and comments, then make the PDF.
2. **Use a tool that removes the text,** not one that draws shapes. If you are not sure which kind you have, assume it draws shapes.
3. **Search the hidden places.** Open the PDF's properties, the bookmarks panel and the comments list and look for the name, and remember that a link's target can stay after its text is gone; delete the comments and bookmarks that hold it, and clear the title with a sanitise step or a [metadata cleaner](/tools/pdf/pdf-metadata/).
4. **Save as a new file,** never over the one you redacted.
5. **Check the result.** Select all, copy and paste into a text editor, or run it through [PDF to text](/tools/pdf/pdf-to-text/), and search for the secret. Our test script, linked below, does all seven checks at once.
6. **When it must be certain, flatten** into a new file, and still check the title and bookmarks as in step 3. Accept that the redacted pages lose their searchable text.

If the file is private, the tool you redact with shouldn't keep a copy; we tested [what popular online PDF tools do with your file](/articles/are-online-pdf-converters-safe).

## How we tested

In December 2026, on a Linux server (Ubuntu 26.04). We generated the letter with python-docx 1.2.0 with the body in Liberation Serif 12 pt (headings in Carlito, LibreOffice's stand-in for Calibri) and exported it with LibreOffice 26.2.6.3, comments and bookmarks on. Boxes were placed with PyMuPDF 2.3's text search, 1 point larger than the text on each side.

The two "print" engines were poppler 26.01's pdftocairo and Ghostscript 10.06.0's PDF writer. Print as image rendered each page at 150 dpi. The redaction tool was PyMuPDF 2.3's redaction, saved fully, saved incrementally, and with its scrub step. Our own tool ran as live on buffermint.com, in headless Chromium, using its search for the name plus its e-mail and long-number patterns at the default 150 dpi.

The check used pdftotext from poppler 26.01 for the page text, PyMuPDF for the metadata, bookmarks, comments and every link object in the file, and a scan of every string in the raw file and its compressed streams (that scan can't read page text drawn in embedded font subsets, which is what pdftotext is for). Earlier versions were tested by cutting the file at each earlier end-of-file marker.

Limits: one letter, one body font, one export path. Acrobat, Preview and Word may do better or worse at each step; the method is what carries over. The scripts, the test letter and the results are in our [blog repository](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-to-redact-a-pdf).

## Sources

- [Best Practices: Redaction of Information](https://www.mnd.uscourts.gov/sites/mnd/files/Best_Practices-Redaction_of_Information.pdf), US District Court, District of Minnesota
- [Redacting with Confidence: How to Safely Publish Sanitized Reports Converted From Word to PDF](https://www.ca7.uscourts.gov/assets/pdf/nsa-redact.pdf), National Security Agency, report I333-015R-2005, 13 December 2005 (copy hosted by the US Court of Appeals for the Seventh Circuit)
- [How to redact a PDF](https://www.adobe.com/acrobat/resources/how-to-redact-a-pdf.html), Adobe
- [Story Beyond the Eye: Glyph Positions Break PDF Text Redaction](https://arxiv.org/abs/2206.02285), Maxwell Bland, Anushya Iyer and Kirill Levchenko, Proceedings on Privacy Enhancing Technologies 2023(3)
- [Solving a little PDF puzzle](https://blog.didierstevens.com/2008/05/07/solving-a-little-pdf-puzzle/), Didier Stevens, 7 May 2008
- [Unredacting Manafort's documents and recovering PDF versions](https://eclecticlight.co/2019/03/11/pdf-without-adobe-17-unredacting-manaforts-documents-and-recovering-pdf-versions/), Howard Oakley, The Eclectic Light Company, 11 March 2019
- [Page reference](https://pymupdf.readthedocs.io/en/latest/page.html), PyMuPDF documentation
