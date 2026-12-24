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

## Code review (medium, 2026-12-24) and the rerun
10 findings, all fixed:
- Scorer: line breaks (`w:br`, `w:cr`) and tabs now split words. This changed the heading finding's wording: pdf2docx puts the heading, a `<w:br/>` and the next text in one Word paragraph, so the heading shows on its own line but can't be styled apart; the post now says that instead of "became the first two words of a paragraph". Outline level 9 (body text) no longer counts as a heading; style bold honours `w:val="0"`, `basedOn` and character styles; each output table row stands for one source row; a merge counts only on the title cell itself; a failed conversion is no longer scored from an old file, and counts as 0 in the summary. Tests: 7 in `test_score.py`, standard library only, so the repo's check runs them.
- Corpus: the three layouts in a font set had drawn from one pool of paragraphs, so the first paragraphs repeated; each layout now gets its own 40. Everything was regenerated and every converter rerun the same day. New numbers in the post: paragraphs 0/58/39 of 72, Word headings 0/0/40, italic of 63, ruled cells 524/525, LibreOffice 1,371 boxes for 23 pages, our converter mixes columns in all three newsletters (0.74), pdf2docx's columns perfect (1.00); the borderless table in ours is plain lines (one paragraph in one file). The findings themselves did not change.
- Rerun path: `ours.mjs` and `scan-status.mjs` resolve Playwright from the working folder; `run.sh` runs the browser step under `bin/one-chrome`; outputs are deleted before each conversion.
- **For the review: the date.** The post says the test ran on 24 December 2026 but is dated 2026-12-22 because 2026-12-24 is taken (topic 63) and the date rule allows no future date. Re-date it to the merge day (2026-12-26 or later, 2+ days after 12-24), as the topic 63 review did.

## Code review, second pass (medium, on bdb0535)
10 findings (3 important, 2 pre-existing, 5 minor), all fixed: style inheritance keeps an explicit bold-off or outline level 9; table cells join a word split over two runs; the Playwright fallback really falls back; OCR is redone when a scan is rebuilt; "kept whole" no longer counts a paragraph merged with another source paragraph (new `paragraphs_merged`, 0 for every converter here); the post's "the other 13" headings is now "13 of the other 15"; run.sh sets the 30 s timeout the run used and our converter's status is recorded on a failed file; scorer exceptions are kept apart from converter failures; a merged title must span the output table's full grid (hMerge accepted); a heading wrapped over a line break still counts as broken off. Rescored: every published number unchanged. 10 scorer tests.
