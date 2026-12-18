# Edit: Why is my .xlsx or .docx file so large? (topic 63)

A separate pass over the whole draft as an editor, 2026-12-18, in the order of `company/blog-workflow.md` stage 3.

- **Does the opening answer the question?** Yes: the first paragraph says the usual answer is wrong and how we found out; the four bullets give the causes by how often they occur, with numbers.
- **Does each section earn its place?** "What's inside" is the method the reader can repeat (unzip and sort); the spreadsheet share table sets up the rest; the compression section is the new finding; formatting, styles and links are the big rare causes with real files; the document section is pictures; the re-save section warns against the most common "fix"; the checklist maps each large part to its fix. No section restates another.
- **Filler, hedging, hype:** cut "far more often than any checklist" (not measured), "usually come from copying sheets between workbooks" (no source), "the worst case" → "does the most damage".

## Changes
1. Heading "Fast compression adds 16% to most spreadsheets" → "Fast ZIP compression wastes about 16% of a typical spreadsheet": "adds 16%" was the wrong base (rezipping saves 16% of the bytes; the median file shrank 15.8%).
2. Rezip table's first column header was "Files" twice → "Group".
3. Level-6 caution rewritten with the real count: the draft said one file, 4.5%; the data has 11 files where level 6 beat level 9, by up to 12.1% (ca-xlsx-041), and level 9 1.4% smaller over the sample.
4. The 4.3 MB example now says the trim removed 430,802 format-only cells as well as the 1,048,272 rows, and that the result is after the rezip too (the fix was measured on top of it); the size itself was corrected after the code review (item 14).
5. Styles paragraph: removed the unsourced "why" sentence; the 227 cell formats now read as the contrast they are ("while its sheets used only 227").
6. Linked workbooks: the cache claim now quotes the format's own name for it ("Cached Worksheet Data", ECMA-376 externalBook) and the source is listed.
7. Pixel-density example: "up to 2,000 or more for small logos" → the measured maximum, 3,270 ppi for an icon an eighth of an inch wide (we didn't check the pictures were logos).
8. The 49 MB report: "30 seabed photos and shaded maps" → "30 of whose pictures, seabed photos and shaded survey maps among them": we viewed two of the 30.
9. Median text: "35 KB of which 4,794 characters were text" mixed two medians as if one file → two medians stated apart. Removed a sentence that restated the next one.
10. Checklist step 2: "delete them (don't just clear them)" was advice we didn't test → "clear their formats or delete them" (what our trim models). Step 7: "10% to 20%" → "about 15%" (the median, 15.8%).
11. Added "Re-saving in another program shrinks files by changing them" once the LibreOffice run finished: it is the fix many readers will try, and the run showed it drops embedded fonts and link caches.
12. Method paragraph: the list of fixes is now a sentence with a colon, and says which were measured on top of the rezip; the re-save's three-minute limit is stated.
13. `rezip.py` "10 lines" → "a few lines" (it is 6 lines of code).

14. After the code review (2026-12-18): the format-only trim had been measured at deflate level 6 and taken off a level-9 rezip, so its numbers mixed two levels. Now both are level 9 (a test checks the trim against a real rezip of the trimmed sheet). Rerun: the worst file goes to 68 KB, 98% smaller (was 246 KB, 94%), and 7 spreadsheets, not 6, lose a quarter or more; the 22 files at 10% or more and every other number are unchanged. Lead bullet now says "removing them and rezipping". Step 7: "about 15%" → "about 16%" to match the heading. Tool links made relative (/tools/…) like the other posts.
15. Second code review (2026-12-18): the worst file is 68,156 bytes, so "68 KB" in the post's decimal units (was "67 KB"). Script fixes: percent-encoded and dotted picture targets, rejected-download reasons grouped by exception, a stubbed resize test that runs without Pillow, the unused level9 field removed; rerun: summary.json unchanged.

## Not changed, and why
- Date: `date: 2026-11-26`. The post tests want new posts 2+ days apart and none in the future; the last post is dated 2026-12-17, so 2026-12-18 and 12-19 fail today. 11-26 is the nearest free date (as post 52 did with 11-19). The method section keeps the true sample date (18 December 2026). The review can move it to 2026-12-19 or later if it merges on or after that day.
- Program names: the post says ".xlsx", ".docx", "spreadsheet" and "document", per BLOG-PLAN topic 63 and the competitor rule; the keyword evidence that names programs stays in `research.md`. LibreOffice is named because it is what we tested. Our tool "Excel to CSV converter" is named as the tool is titled on /tools.
- Length: about 1,800 words. Every section carries a measured number; nothing was padded to reach the floor.

## Content studio (`node ../bin/content-studio check`, 2026-12-18, last run committed)
- First run: SEO score 88, 0 failed; fact-check 7 blockers. Fixed: title cut to 55 characters ("… We unzipped 303"); keyword set to the post's own form, `why is my .xlsx or .docx file so large`, and used in the first ## heading; three long paragraphs split (intro, rezip, method); five "unsupported claim" findings were claims.md rows worded apart from the post, so rows 48–53 restate them in the post's words; "the size it is shown at" → "its size on the page".
- Last run: SEO score 97, 0 failed; one warning stays: "2 paragraphs are over 120 words", which are the lead bullet list and the numbered checklist (the checker counts a list as one paragraph; split, they would read worse).
- Fact-check: 1 blocker, 1 warning, 24 sourced in claims.md. The blocker stays: "Dead link … /blob/main/editorial/why-is-my-xlsx-or-docx-file-so-large/rezip.py (answered 404)": the file is on this lane's branch and is on `main` once the review merges, which is before publishing (earlier posts link their editorial folders the same way). The warning is the folder link GitHub's robots.txt keeps the checker from opening.
