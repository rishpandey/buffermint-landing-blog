# Edit: PDF to Word without losing formatting (topic 33)

Second pass on the draft of 2026-12-24, read top to bottom as the reader (someone whose converted file looks wrong), then each number checked against `results/summary.md` and `results/results.json`.

## Does the opening answer the question?
Yes: the first line answers it ("the words, yes; the structure, rarely"), and the five bullets give the finding before any method. The tags point (the new angle) is the third bullet, with the faux-bold consequence right after it.

## Changes
- **Words row:** the draft said "100% / 100% / 99.6%". The averages are 99.96%, 99.96% and 99.59% (min 99.63%, 99.63%, 98.58%), so the table now gives those and the bullet says "between 98.6% and 100%" instead of "99 to 100%".
- **Header claim:** "at the top of every page" became "repeated once for every page": we counted the header text in the body (3, 4 and 4 times for 3, 4 and 4 pages in every converter), not where it sits.
- **Faux bold:** cut "as programs do when a font has no bold or italic of its own", which we hadn't sourced; the post now says only what LibreOffice did here (stroke outline, `2 Tr`; slant, text matrix 0.346). "The font made the biggest difference" was an overclaim (tables and scans differ more) and now reads "mattered more than we expected".
- **iText on tags:** "most PDFs you receive have no tags at all" became iText's own wording, "untagged or badly tagged".
- **Page-break table rows:** "the last word of the description went missing" was not exact; it is the part of a cell that ran onto the next page ("the argument under" → "the argument").
- **Columns:** the draft said ours mixed columns in one newsletter; rereading the output, it mixed lines on page one of two of them (columns-2 and columns-3). Fixed. The 0.70 order score for LibreOffice was in two sections; kept only in the columns section, and the score is now explained once ("where 1 is perfect").
- **OCR headings:** "all but one" was wrong; our converter styled 2 of the 30 (0, 2 and 0 per file). Fixed.
- **pdf2docx line:** "widely used" had no source; replaced with its 3,600 GitHub stars and the README's note that Artifex no longer actively maintains it, which a reader picking a tool should know.
- **Word and Acrobat:** "they need Windows or a paid licence" was partly wrong (Word also runs on a Mac); now "need a licence and don't run on the Linux server we used".
- **Advice list:** step 2 repeated the LibreOffice section's "one-word fix" sentence at length; shortened to one clause.
- **Opening:** tightened the second sentence (one "ran all 15 through", one "against the document it came from").
- Considered and kept: the "How to get the cleanest Word file" steps. They aren't generic tips: each comes from a row of the results (no converter rebuilt the header, page numbers or lists, so those are the fixes to do by hand, in that order).

## Hype, hedging, links
- No hype words found ("best" appears only as "did best here", a measured comparison).
- Internal links: /tools/pdf/pdf-to-word/, /tools/pdf/pdf-to-excel/, /tools/pdf/ocr-pdf/, /tools/workflows/scanned-pdf-to-word/, /articles/ocr-accuracy-scan-quality, /articles/are-online-pdf-converters-safe; each answered 200 on 2026-12-24.
- Our own converter is one of the three tested and its losses (links, borderless table, mixed columns, faux bold) are reported as plainly as the others'.

## Content studio check
- First run (2026-12-24): SEO score 85; fact-check 2 blockers, 3 warnings, 4 sourced in claims.md. SEO warnings fixed: title cut from 61 to 58 characters ("… 3 converters scored"); the keyword put in the description and in one `##` heading ("PDF to Word without losing formatting: what survived"); the two long paragraphs (What we tested, How we measured) split. Blockers: "3,600" (GitHub stars) and "99.96% …" (words row) were sourced but worded differently in claims.md; rows 3 and 13 reworded and row 57 added with the post's exact sentence (it also names 26.8.4).
- Last run: SEO score 94, 0 failed; fact-check **0 blockers**, 3 warnings, 6 sourced in claims.md.
- Warnings that stay: three links not fetched because robots.txt disallows them (the Microsoft 365 blog post, TDF's download listing, our GitHub editorial folder); we opened the first two ourselves on 2026-12-24 (see research.md) and the third is this repo. Readability: 21 words per sentence on average (aim 20), and "2 paragraphs over 120 words", which are the five-bullet findings list and the results table, not prose paragraphs; left as they are.
