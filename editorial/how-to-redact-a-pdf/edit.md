# Edit: how-to-redact-a-pdf

Separate pass on 2026-12-25, after the draft was committed, reading the whole post as the reader who has to send a redacted PDF today.

- **Opening:** answers the question in the first paragraph and five bullets (which methods failed, and where); kept.
- **Sections:** each makes one point from the table (boxes, print, real redaction, saving, flattening, the steps). No section restates another; the steps at the end are the only list of advice and each step comes from a measured result.

## Changes
1. "the way most office documents become PDFs": cut, an unsourced generalisation; now "LibreOffice's ordinary PDF export".
2. "all of which the word processor made without being asked": wrong, we typed the title and wrote the comment. Now: we put them there the way people do while writing, and the export carried them into the file.
3. "A proper redaction tool … Ours did": "ours" read as our own tool; now "PyMuPDF's did".
4. Added why the comment survived the real redaction (its note icon sat two lines lower, outside every box; checked from the annotation's rectangle), from the file itself, so the reader knows why a box-based tool misses it.
5. "none of them removes the page text" (print drivers): overclaim from two engines; now "neither of ours".
6. Adobe paragraph: cut "our test shows why that second step exists"; replaced with the measured fact (PyMuPDF's sanitise skipped bookmarks and comments).
7. Saving: cut the advice to check that the result is no bigger than the original, a heuristic we didn't test (a full-save redaction can grow too); kept the measured fact that every file saved as new had no earlier version.
8. Step 5: said where the test script is.
9. Manafort: the draft said readers copied the text out; our source says the text stayed in the file and could be read, so the sentence now says that, and that reporters read it.
10. Title count checked: 11 methods in the table plus the control; research.md said 12, fixed there.

11. Opening sentence reworded to carry the keyword ("To find out how to redact a PDF …"), which Content studio's check asked for.
12. Split three long paragraphs (real redaction, glyph gap, flattening) so each makes one point.

## Content studio check
Last run 2026-12-25: SEO score 94, 0 failed (warnings: 21 words per sentence on average, and two long blocks, which are the results table and the bullet lists). Fact check: 0 blockers, 2 warnings, 3 findings sourced in claims.md. The warnings are links it may not fetch (ca7.uscourts.gov and github.com disallow robots); the NSA guide was opened and read with pdftotext on 2026-12-25 (research.md), and the GitHub link points at this folder once the branch is merged. An earlier run flagged the District of Minnesota PDF as unreachable; it answered on the next run and was read on 2026-12-25.

## After the check
13. The results table had 9 columns and overflowed a phone screen (tests/post-tables). Folded title, bookmark, comment and link into one "Hidden" column that names what was left, and the earlier-version result into the Copies cell of its row; shortened the method names and said in a line under the table which rows started from which file.

## After the code review (2026-12-25)
14. The link: the first measure read links only from the pages, so it missed that the redaction tool left the link object (with the e-mail address) in the file through the tagged PDF's structure tree. The measure now reads every object; the table, the bullets and the real-redaction section say the link stayed, as an orphan, in all three redaction-tool files.
15. "no copy, search or raw-byte scan found…": the raw scan can't read page text in subset fonts, so it proved nothing there; now "neither a copy and paste nor a text search", and "How we tested" says what the raw scan can't see.
16. "On 25 December 2026" in a post dated 20 December: now "In December 2026".
17. "written in a word processor": the letter was generated with python-docx; now "generated as a Word file".
18. Ghostscript: said it dropped the comment and link because of the setting we gave it (draw annotations into the page), not by itself.
