# Fact-check: how to redact a PDF (t-20261224-blog-post-review, 2026-12-25)

Read content-factcheck.json first (0 blockers, 2 warnings: robots-blocked links, opened by hand below). Every row of claims.md checked. **rerun** = the review rebuilt everything from scratch in /tmp/redact-review on 2026-12-25 (gen.py, methods.py, measure.py, gap.py, then the live tool through ours.mjs under bin/one-chrome; then once more with the fixed run.sh): results/table.md identical both times; only file sizes moved by a few bytes (timestamps). **probe** = the review's own PyMuPDF/pdftotext script on the rerun files, separate from measure.py. Web sources opened 2026-12-25 (curl, Adobe through a fetcher after a 403).

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | rerun: 11 redacted files plus the original, 7 place columns |
| 2 | verified | rerun rows 01–04: copy 6/6 |
| 3 | verified | rerun rows 05, 06: copy 6/6 |
| 4 | verified | probe 08: title "Final response: Marguerite Okonkwo-Vale, account 4417-2290-6631", toc holds the name, Text annot "Checked 4417-2290-6631…", object 21 holds the mailto URI, no page lists a link; probe 10: title empty, toc, annot and mailto object still there |
| 5 | verified | probe: 09 cut at its first %%EOF, pdftotext gives the name 4× and the account 2× |
| 6 | verified | rerun rows 07, 11: all places no, 0% other words; pdftotext of 11 gives 2 bytes |
| 7 | verified | rerun methods.json boxes {0: 5, 1: 1} |
| 8 | verified | rerun row 00: title, bookmark, comment, link yes |
| 9 | verified | rerun KB column: 37, 190, 55, 243, 35 |
| 10 | fixed | Oakley: the response filed in January to the special counsel's allegations about Manafort; boxes drawn over the text; in a free reader's text view every redacted character is visible. The source doesn't say reporters read it: post now says any PDF reader's text view showed every redacted word, and "a court filing for Paul Manafort" replaces "Manafort's lawyers" |
| 11 | verified | mnd.uscourts.gov PDF: "methods NOT to use: Changing the font to white…; Placing black boxes over text in a word processor…" |
| 12 | verified | nsa-redact.pdf: Report # I333-015R-2005, Date 12/13/2005, "The most common mistake is covering text with black." |
| 13 | verified | rerun rows 05 (no/no/no/no) and 06 (yes/yes/no/no); methods.py gs flags -dPrinted -dPreserveAnnots=false |
| 14 | verified | rerun row 08 copy 0/6; probe: pdftotext of 08 has no "okonkwo" or "4417" |
| 15 | verified | probe 08: mailto in Link annot object 21, page link lists empty; its only reference is StructElem 11 (/S /Link, /K OBJR /Obj 21 0 R) |
| 16 | verified | rerun row 10; PyMuPDF scrub defaults include metadata and remove_links |
| 17 | verified | Adobe page: "Sanitize the PDF by leaving the toggle button on"; Remove Hidden Information can "find and remove content such as hidden text, metadata, comments, and attachments" |
| 18 | verified | rerun gap.json: 281.24 → 367.24, gap 86.0 pt in original and redacted; account 79.99, space 3.0, digit widths [6.0] |
| 19 | verified | arXiv abstract: "We examine 11 popular PDF redaction tools, including Adobe Acrobat, and find that they leak information about redacted text"; deredacts first and last names in OIG reports and FOIA responses; DOI popets-2023-0069 |
| 20 | verified | Stevens: incremental updates appended "leaving the original content intact"; deleting everything after the first %%EOF restores the original |
| 21 | verified | Stevens post dated Wednesday 7 May 2008 |
| 22 | verified | rerun row 09: 55 KB, earlier revision 6/6 |
| 23 | verified | rerun: earlier "–" for every row except 09 |
| 24 | verified | rerun 190 and 243 KB vs 35 KB (5.4×, 6.9×); pages with text 0 |
| 25 | fixed | src/pdf/redact-pdf.html:261 copies pages without boxes (copyPages); but the tool also removes matching comments there and clears the title (its help text), so "as they were" became "copies the other pages with their text intact" |
| 26 | fixed | versions verified from run.sh and methods.json; pdffonts shows Carlito-Regular (headings) as well as LiberationSerif: post now says body Liberation Serif, headings Carlito, and "one body font" |
| 27 | verified | rerun ours.json: "Added 6 boxes. Check each page, then apply.", boxes 6, Done |
| 28 | verified | rerun "other words kept" column |
| 29 | verified | rerun place columns |
| 30 | verified | methods.py builds 07 in a new pymupdf document; redact-pdf.html builds outDoc anew |

Also found and fixed: the print section said "the account number was still under the box in both engines, 6 copies out of 6"; the letter holds the account number twice (6 = name 4 + account 2, results.json rows 05–06). Now "the name and the account number were still under the boxes in both engines, all 6 copies". Copying: searched five distinctive sentences of the post against the seven sources; nothing longer than the short attributed NSA quote matches.

## Editor

Read as someone who must send a redacted PDF today, without Acrobat. The opening answers it in five bullets, the table carries the evidence, and each section explains one row group; no section restates another, no padding. The new angle is real and not on the ranking pages: a genuine redaction tool clears the page yet leaves the title, bookmark, comment and an orphaned link, its sanitise step leaves three of those, and an incremental save keeps the whole original. Public copy is neutral (our Redact PDF and two other tools linked where they help; no unreleased products). Dates: dated 2026-12-20 under the house date rule (no future dates, posts 2+ days apart; 12-26 would be in the future), run written as "December 2026", versions in "How we tested".
Changes: (1) Manafort sentence matched to its source; (2) print section's copy count corrected; (3) our tool's other pages "with their text intact"; (4) fonts stated precisely; (5) flattening: both flattened files were written as new files, and step 6 now says to flatten into a new file and still check the title and bookmarks, because flattening pages inside the same document would leave them; (6) "the files and scripts" → "the test letter and scripts" (redacted files aren't committed; run.sh makes them).
