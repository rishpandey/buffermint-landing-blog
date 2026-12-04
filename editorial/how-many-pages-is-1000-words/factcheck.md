# Fact-check: how-many-pages-is-1000-words

Review lane t-20261202-blog-post-review, 2026-12-04, a fresh session that didn't write the post. I read content-factcheck.json first: its blockers are our own figures (all in claims.md as `ours:` rows) and the two GitHub `blob/main` links, which 404 until this merge (the files are on the branch, and the landing repo is public). I reran the experiment from scratch (`pages.py run` in a copy, through bin/heavy): all 153 rows of results.csv came out identical. `test_pages.py` passes. I fetched every URL today. Copying: I compared the post with the three ranking pages I read; no sentence is shared, and the figures are our own.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | results.csv essay times-12-2.0-letter 2.66, pdf_pages 3; reran pages.py run on 2026-12-04: all 153 rows identical |
| 2 | verified | results.csv essay times-12-1.0-letter 1.341 (rerun identical) |
| 3 | verified | Grammarly page (fetched 2026-12-04): "about 2 pages single-spaced or 4 pages double-spaced"; Reedsy gives the same (row 30) |
| 4 | verified | 4 ÷ 2.66 = 1.50, 2 ÷ 1.34 = 1.49 |
| 5 | verified | results.csv novel times-12-2.0-letter 3.362 |
| 6 | verified | summary.txt longest/shortest text mean 1.259 vs widest/narrowest font mean 1.095 |
| 7 | verified | pages.py setups(): 4 × 2 × 3 × 2 = 48; 144 grid rows in results.csv (test_every_setup_is_there) |
| 8 | verified | summary.txt letter 12 pt table, every figure matches the post table |
| 9 | verified | summary.txt grid line: 1.072 essay times-11-1.0-a4, 3.618 novel arial-12-2.0-letter |
| 10 | verified | summary.txt words per page at 2.0: essay 343–376, science 318–359, novel 276–297 |
| 11 | verified | Grammarly: 4 pages double for 1,000 words, so 250 per page |
| 12 | verified | WPS (fetched 2026-12-04): "~500 words fits one double-spaced page with standard settings" |
| 13 | verified | gutenberg.org ebooks 1342, 71, 1228; texts/*.txt open with the start lines in pages.py TEXTS |
| 14 | verified | texts/*.txt non-empty lines: novel 39, essay 6, science 5 |
| 15 | verified | characters per word from texts/*.txt: science 4.97, essay 4.62, novel 4.27 |
| 16 | verified | liberation-fonts README: "aims at metric compatibility with Arial, Times New Roman, and Courier New" |
| 17 | verified | googlefonts/carlito README: "metric-compatible with Calibri", OFL 1.1 |
| 18 | verified | Fedora package page: "Serif font metric-compatible with Cambria font" |
| 19 | verified | Purdue OWL MLA: "Indent the first line of each paragraph one half-inch from the left margin" |
| 20 | verified | soffice 26.2.6.3 and poppler 26.01 on the VPS; my rerun took well under a minute |
| 21 | verified | pages.py measured_pages(): pages − 1 + (last line bottom − top margin) ÷ text area; unit-tested |
| 22 | verified | summary.txt double / single (1.916, 1.98, 2.042) |
| 23 | verified | summary.txt 12 pt / 11 pt mean 1.185 |
| 24 | verified | (12/11)² = 1.190 |
| 25 | verified | summary.txt novel / essay equals longest / shortest (1.195, 1.259, 1.353) |
| 26 | verified | summary.txt widest / narrowest font (1.063, 1.095, 1.139) |
| 27 | fixed | recounted over results.csv: Times the narrowest in 36, but level with Cambria (equal to 3 decimals) in 18; Arial widest in 25, Calibri in 11. The post now says "(level with Cambria in 18 of them)"; claims row and test updated |
| 28 | verified | summary.txt letter / a4 (0.995, 1.048, 1.093) |
| 29 | verified | summary.txt page-1 lines: essay times 46 × 16.3, novel times 46 × 12.5 |
| 30 | verified | Reedsy (fetched 2026-12-04): 1,000 words single spaced "2 pages (A4)", double about 4 pages (A4). The same page also says 4 single-spaced pages in two places and 2.2 in a table; the post cites only its headline figures, which is fair |
| 31 | verified | summary.txt words per line Calibri/Arial 12.2/11.6, 15.8/14.8, 15.1/14.1 = 1.05–1.07 |
| 32 | verified | summary.txt page-1 lines: Calibri 43, 44, 43; Arial 45, 46, 46 |
| 33 | verified | summary.txt essay calibri 2.84, arial 2.92 (double) |
| 34 | verified | Purdue OWL MLA: 12 pt, double, 1-inch margins, name/instructor/course/date heading, centred title, no title page unless requested |
| 35 | verified | Purdue OWL APA: double spaced, 8.5 × 11 in, 1-inch margins, 12-pt Times New Roman among the fonts; Trent: student papers have a title page |
| 36 | verified | Trent Academic Skills: title on the first line of the first page of text, bold and centred |
| 37 | verified | Dummies: "Calibri font", "11 points", "multiple line spacing at 1.08 lines", "8 points of space after every paragraph" |
| 38 | verified | summary.txt presets: MLA 2.87/3.06/3.58, APA 3.70/3.87/4.49, Word 1.34/1.43/2.10 |
| 39 | verified | results.csv pdf_pages essay mla 3, essay apa 4 |
| 40 | verified | mla − times-12-2.0-letter: 0.213, 0.276, 0.213 |
| 41 | verified | WPS: "about 2 pages double-spaced", ~500 per double-spaced page |
| 42 | fixed | buffermint-tools src/education/words-to-pages.html line 17: BASE arial 500, times 560, calibri 580 (but georgia 480, verdana 430, courier 350). The post said "depending on the font"; it now names Arial, Times New Roman and Calibri |
| 43 | verified | summary.txt tool error: novel +5.1%, essay +32.1%, science +25.2%, 36 setups each (108) |
| 44 | verified | summary.txt words per page at 2.0: essay/science Times 376/359 (≈365); Arial/Calibri 343/352/318/326 (≈335); novel Times 297, Arial 276, Calibri 277 |
| 45 | verified | ratios 1.98, 1.185, 1.048 from summary.txt |
| 46 | verified | buffermint-tools src/text/word-counter.html counts in the page; all tools are client-side |
| 47 | verified | Grammarly "Updated on June 5, 2025"; Reedsy "Posted on March 30, 2025"; WPS 2026-07-07 |

No checkable claim was missing from the list; the ranking order of the effects (see Editor) was the one error a per-row check couldn't catch.

## Editor

I read it as the target reader: a student with a 1,000-word limit who has seen "2 pages" and "4 pages" and wants their own count.
- **Opening:** it answers the keyword in the first paragraph (2.7 pages double, 1.3 single) and says why the usual answer is wrong. Kept.
- **Changed:** "What moves the page count, biggest first" listed font size (+19% on average) before the kind of text (+26%). Swapped, so the list matches its heading and the post's own opening. A new test in test_pages.py reads the list from the post and checks its order against the ratios in the data.
- **Changed:** "Times New Roman was the most compact in all 36" now says it was level with Cambria in 18 of them (claims row 27), and the calculator sentence names the three fonts its 500–580 range covers (row 42).
- **Script:** `run()` now stops when fontconfig would swap one of the four fonts (LibreOffice substitutes silently, which would change every figure on a rerun elsewhere), and a test checks that every PDF holds the 1,000 words (±2 for pdftotext's dash splits; plus the MLA/APA heading words).
- **Bar** (judged myself):
  - people care: `how many pages is 1000 words` is band high on Google and Bing, with 10 high variants (single/double spaced, MLA, APA, Google Docs);
  - evergreen: fonts, paper and MLA/APA rules move over decades; Word's default style is one table row;
  - own research: 153 typeset PDFs, script, texts and data in the repo, and I reproduced them exactly;
  - new: the ranking pages give one rule (or contradict each other); none measures, and none shows that the kind of text moves the count more than the font. That finding is the post.
  It passes all four.
- **Not generic or padded:** about 1,300 words of body (1,500 with the tables and sources), every section carries a measured number; 9 publishers plus our own measurement.
- **Public copy:** neutral. Our calculator is linked and the post says honestly it runs high for essays (a Later task to recalibrate it is in the handoff). Grammarly, Reedsy and WPS are named only as the cited sources of the claims the post tests (BLOG-PLAN: "a post may name what it tested"); none is a free-tool site, and they are needed for the never-invent rule.
- **Dates:** dated 2026-12-04, the day the measurement ran; the sources are all older. Nothing in it is in the future.
