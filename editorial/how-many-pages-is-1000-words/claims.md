# Claims: how many pages is 1,000 words?

`ours:` rows come from `pages.py` (run 2026-12-04): `results.csv` holds every measured PDF, `summary.txt` the derived figures (`python3 -I pages.py summary`). Setup keys are `<font>-<size>-<spacing>-<paper>`.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | Essay, 12-pt Times, double, Letter, 1-inch margins: 2.7 pages, third page about two-thirds full | ours: results.csv, essay times-12-2.0-letter | 2.66 measured pages, 3 PDF pages |
| 2 | Same essay single spaced: 1.3 pages | ours: results.csv, essay times-12-1.0-letter | 1.341 |
| 3 | Most pages give 4 pages double spaced and 2 single | https://www.grammarly.com/blog/frequently-asked-questions/how-many-pages-is-1000-words/ | "about 2 pages single-spaced or 4 pages double-spaced" (also Reedsy, row 30) |
| 4 | That answer is about 50% too high for an essay | ours: calculation 4 ÷ 2.66 = 1.50; 2 ÷ 1.34 = 1.49 | |
| 5 | Novel opening, same setup: 3.4 pages | ours: results.csv, novel times-12-2.0-letter | 3.362 |
| 6 | Gap between kinds of text 26% on average, bigger than between fonts | ours: summary.txt "longest text / shortest text" mean 1.259 vs "widest font / narrowest font" mean 1.095 | |
| 7 | Three texts, 48 setups each, 144 typesettings | ours: pages.py setups(); results.csv has 144 grid rows | 4 fonts × 2 sizes × 3 spacings × 2 papers |
| 8 | Table: essay Times 1.34/2.05/2.66, Arial 1.47/2.21/2.92, Calibri 1.43/2.19/2.84, Cambria 1.36/2.05/2.70; science Times 1.41/2.12/2.79, Arial 1.55/2.31/3.15; novel Times 1.66/2.53/3.36, Arial 1.81/2.69/3.62 | ours: summary.txt "letter, 12 pt (single, 1.5, double)" | same figures, rounded to 2 decimals |
| 9 | Range 1.07 (essay, 11-pt Times, single, A4) to 3.62 (novel, 12-pt Arial, double, Letter) | ours: summary.txt "grid" line | 1.072 essay times-11-1.0-a4; 3.618 novel arial-12-2.0-letter |
| 10 | Double-spaced 12-pt Letter page held 343–376 words of the essay, 318–359 science, 276–297 novel; every text above 250, none close to 500 | ours: summary.txt "average words per page" (1,000 ÷ measured pages) | essay 343–376, science 318–359, novel 276–297 |
| 11 | 250 words per double-spaced page is the common figure | https://www.grammarly.com/blog/frequently-asked-questions/how-many-pages-is-1000-words/ | 4 pages double for 1,000 words = 250 per page |
| 12 | Some guides give 500 for a double-spaced page | https://www.wps.com/blog/how-many-pages-is-a-1000-word-essay-length-guide/ | "~500 words fits one double-spaced page with standard settings" |
| 13 | Texts from Project Gutenberg, public domain, measured 4 December 2026 | https://www.gutenberg.org/ebooks/1342 | ebooks 1342, 71, 1228; run date in research.md Method |
| 14 | Civil Disobedience excerpt 6 paragraphs; opening of Origin ch. 1, 5 paragraphs; Pride and Prejudice ch. 1 and the start of ch. 2, 39 paragraphs | ours: pages.py cut output; texts/*.txt line counts | novel 39, essay 6, science 5 |
| 15 | The science text has the longest words of the three | ours: pages.py cut output (characters per word incl. punctuation) | science 4.97, essay 4.62, novel 4.27 |
| 16 | Liberation Serif/Sans match Times New Roman/Arial widths | https://github.com/liberationfonts/liberation-fonts | "aims at metric compatibility with Arial, Times New Roman, and Courier New" |
| 17 | Carlito matches Calibri | https://github.com/googlefonts/carlito | "metric-compatible with Calibri" |
| 18 | Caladea matches Cambria | https://packages.fedoraproject.org/pkgs/google-crosextra-caladea-fonts/google-crosextra-caladea-fonts | "Serif font metric-compatible with Cambria font" |
| 19 | Half-inch first-line indent, as in a typical essay | https://owl.purdue.edu/owl/research_and_citation/mla_style/mla_formatting_and_style_guide/mla_general_format.html | indent the first line of paragraphs a half inch |
| 20 | LibreOffice 26.2, poppler pdftotext, Python script in under a minute | ours: soffice --version 26.2.6.3; pdfinfo -v 26.01.0; the run took 18 s | |
| 21 | 2.66 means two full pages and 66% of the third page's text area | ours: pages.py measure() | pages − 1 + (last line bottom − top margin) ÷ text area height |
| 22 | Double spacing 1.98× single (1.92–2.04) | ours: summary.txt "double / single" | (1.916, 1.98, 2.042) |
| 23 | 11 → 12 point added 19% on average | ours: summary.txt "12 pt / 11 pt" | mean 1.185 |
| 24 | (12 ÷ 11)² is 1.19 | ours: calculation | 1.190 |
| 25 | Novel took the most pages and the essay the fewest in every setup; 26% more on average, up to 35% | ours: summary.txt "longest/shortest" equals "novel / essay" | (1.195, 1.259, 1.353) |
| 26 | Widest font 9.5% more pages than narrowest, at most 14% | ours: summary.txt "widest font / narrowest font" | (1.063, 1.095, 1.139) |
| 27 | Times most compact in all 36 comparisons (level with Cambria in 18); Arial most room in 25, Calibri in 11 | ours: count over results.csv grid grouped by text, size, spacing, paper (edit.md) | narrowest times 36 (Cambria equal to 3 decimals in 18: novel 8, essay 4, science 6); widest arial 25, calibri 11 |
| 28 | A4 held about 5% more text (up to 9%) | ours: summary.txt "letter / a4" | (0.995, 1.048, 1.093) |
| 29 | Full single-spaced 12-pt Times page: essay 16.3 words per line, novel 12.5 | ours: summary.txt "12 pt single, letter, page 1" (results.csv words_page1 / lines_page1) | times 46 lines × 16.3 (essay), × 12.5 (novel) |
| 30 | Reedsy gives the same numbers for A4 | https://reedsy.com/blog/how-many-pages-is-1000-words | 2 pages single "(A4)", about 4 pages double spaced |
| 31 | Calibri fits 5–7% more words per line than Arial | ours: summary.txt page-1 words per line | 12.2/11.6, 15.8/14.8, 15.1/14.1 = 1.05–1.07 |
| 32 | Single-spaced Letter page held 43 or 44 lines of Calibri against 45 or 46 of Arial | ours: summary.txt page-1 lines | Calibri 43, 44, 43; Arial 45, 46, 46 |
| 33 | Essay 2.84 double in Calibri, 2.92 in Arial | ours: summary.txt | calibri 2.84, arial 2.92 |
| 34 | MLA: Times 12, double, four-line heading, centred title, no title page | https://owl.purdue.edu/owl/research_and_citation/mla_style/mla_formatting_and_style_guide/mla_general_format.html | 12 pt, double-spaced, 1-inch margins, name/instructor/course/date, centred title, no title page unless requested |
| 35 | APA 7 student paper: Times 12, double, title page | https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/general_format.html | double-spaced, 1-inch margins, 12-pt Times New Roman among the fonts, title page |
| 36 | APA: the bold title again on page 2 | https://www.trentu.ca/academicskills/node/5235 | title on the first line of the first page of text, bold and centred |
| 37 | Word 2013–2021 Normal style: Calibri 11, 1.08, 8 pt after | https://www.dummies.com/article/technology/software/microsoft-products/word/how-to-update-the-normal-style-in-word-2016-140293 | Calibri 11 pt, "multiple line spacing at 1.08 lines", "8 points of space after every paragraph" |
| 38 | MLA 2.87/3.06/3.58; APA 3.70/3.87/4.49; Word 1.34/1.43/2.10 | ours: summary.txt presets | same; PDF pages MLA 4/3/4, APA 5/4/4 (essay 3 and 4 sheets) |
| 39 | MLA essay ends on page 3, APA on page 4 | ours: results.csv pdf_pages essay mla 3, essay apa 4 | |
| 40 | MLA heading and title add a fifth to more than a quarter of a page | ours: mla − times-12-2.0-letter | essay 0.213, science 0.276, novel 0.213 |
| 41 | WPS: 2 pages at 500 words per double-spaced page | https://www.wps.com/blog/how-many-pages-is-a-1000-word-essay-length-guide/ | "about 2 pages double-spaced"; ~500 per page |
| 42 | Our calculator works from 500 to 580 words per single-spaced 12-pt page for Arial, Times New Roman and Calibri, 250 to 290 double | ours: buffermint-tools src/education/words-to-pages.html (2026-10-20), BASE arial 500, times 560, calibri 580; FAQ says 2 single / 4 double | |
| 43 | Across 108 setups the calculator is 5% high for the novel, 32% high for the essay, 25% high for science | ours: summary.txt "tool error" | novel +5.1%, essay +32.1%, science +25.2% over 36 each |
| 44 | Rules: essay ~365 (Times), ~335 (Arial/Calibri); dialogue ~295 (Times), ~275 (Arial/Calibri) | ours: summary.txt average words per page, 2.0 | essay/science Times 376, 359; Arial/Calibri 343, 352, 318, 326; novel 297, 276, 277 |
| 45 | Single spaced: double; 11 pt: add about a fifth; A4: add 5% | ours: summary.txt ratios 1.98, 1.185, 1.048 | |
| 46 | Word counter counts without uploading | ours: buffermint-tools src/text/word-counter.html runs in the browser (all tools are client-side) | |
| 47 | Grammarly updated June 2025, Reedsy March 2025, WPS July 2026 | https://www.grammarly.com/blog/frequently-asked-questions/how-many-pages-is-1000-words/ | "Updated on June 5, 2025"; Reedsy posted 30 March 2025; WPS dated 2026-07-07 |
