# Research: how many pages is 1,000 words?

_Stage 1 notes, before the draft. Where they differ, the post and `claims.md` are current._

## Bar
- **Someone cares:** Content studio (`keywords.json`, run 2026-12-04): `how many pages is 1000 words` band high, score 100, suggested on Google and Bing (12 lists); 38 variants, 10 of them band high (single spaced, double spaced, MLA, APA, handwritten, "in a book", "on google docs"). People ask it for their own setup, again and again.
- **Evergreen:** fonts, paper sizes and the MLA/APA rules move on a scale of decades; the one dated part is Word's default style, kept to one table row.
- **Our own research:** 153 PDFs typeset with LibreOffice 26.2 from three 1,000-word public-domain texts (48 setups each, plus MLA, APA and Word's old default), pages measured to a hundredth from where the last line ends; script and data in this folder.
- **Something new:** the ranking pages give one rule of thumb (2 pages single, 4 double) or contradict each other (one says 2 pages double); none measures, and none says that the kind of text moves the count more than the font does.

## Method
- **Texts** (Project Gutenberg plain text, fetched 2026-12-04 from the gutenberg.pglaf.org mirror; `texts/*.txt`): the first 1,000 whitespace-separated words of the body of *Pride and Prejudice* ch. 1–2 (ebook 1342; 39 paragraphs, mostly dialogue), Thoreau's *Civil Disobedience* (71; 6 paragraphs) and *On the Origin of Species* ch. 1 (1228; 5 paragraphs). Headings and illustration captions removed. Word count = whitespace-separated tokens, as Word counts.
- **Setups:** 4 fonts (Liberation Serif 2.1 = Times New Roman metrics, Liberation Sans 2.1 = Arial, Carlito 1.10 = Calibri, Caladea 1.00 = Cambria) × 11 and 12 pt × single, 1.5 and double line spacing × US Letter and A4 = 48 per text, 144 in all. 1-inch margins all round, 0.5-inch first-line indent, no space between paragraphs, ragged right, no hyphenation, widow/orphan control 2 lines (Word's defaults for these). Presets: MLA 9 (Times 12, double, four-line heading and centred title, no title page), APA 7 student paper (Times 12, double, title page, bold title on page 2), Word 2013–2021 Normal style (Calibri 11, multiple 1.08, 8 pt after, no indent).
- **Tools:** `pages.py` writes a flat ODT per setup, converts with LibreOffice 26.2.6.3 headless (`soffice --convert-to pdf`), and measures with poppler 26.01 (`pdfinfo`, `pdftotext -bbox-layout`): pages = full pages before the last + the fraction of the text area above the last line's bottom. Python 3.14. Run on the VPS on 2026-12-04 through `bin/heavy` (18 s). `results.csv` has every PDF; `summary.txt` the figures quoted.
- **Our calculator:** `tool_estimate()` copies the formula in buffermint.com/tools/education/words-to-pages/ (500 words per single-spaced page for Arial, 560 Times, 580 Calibri; × (12/size)²; ÷ spacing; × 1.02 for A4) and compares it with each measured setup (Cambria has no option there).
- **Limits:** LibreOffice, not Word or Google Docs; line breaking can differ by a word or so per line between programs, so a page count can shift by a line or two. Real essays add headings, quotes and references; these are body text only.

## Question
Reader: a student (or a writer) with a word limit, usually "1,000 words, double spaced, 12 pt", who wants to know how many pages it fills in their setup and why the answers online differ (2 pages? 4?). Target keyword `how many pages is 1000 words`: band high, score 100, Google and Bing, 12 lists (Content studio, 2026-12-04). Variants in the same run: `... single spaced` (100), `... double spaced` (99), `... in mla format` (98), `... handwritten` (97), `... in apa format` (96), `... in a book` (95), `... on google docs` (91), `... in a4 paper` (47). Autosuggest shows people type these, never how often; the Wikipedia match ("List of last words") is wrong, so no views are quoted.

## Sources
- https://www.grammarly.com/blog/frequently-asked-questions/how-many-pages-is-1000-words/ (Grammarly, updated 5 June 2025; read 2026-12-04): "about 2 pages single-spaced or 4 pages double-spaced", letter-size, 12-pt Times New Roman or Arial; no margins stated. Implies 500 and 250 words per page.
- https://reedsy.com/blog/how-many-pages-is-1000-words (Reedsy, 30 March 2025; read 2026-12-04): Times or Georgia 12 pt, 2 pages single and 4 double "(A4)"; elsewhere on the same page "4 single-spaced pages" and 2.2 in a table, so it contradicts itself; says sans-serif fonts take more room; nothing on dialogue.
- https://www.wps.com/blog/how-many-pages-is-a-1000-word-essay-length-guide/ (WPS, 7 July 2026; read 2026-12-04): "about 2 pages double-spaced", 1 single-spaced, ~500 words per double-spaced page, and calls 250 a book figure.
- https://owl.purdue.edu/owl/research_and_citation/mla_style/mla_formatting_and_style_guide/mla_general_format.html (Purdue OWL, MLA; read 2026-12-04): 12 pt, double-spaced, 1-inch margins, half-inch first-line indent, the four-line heading on page 1, centred title, no title page unless asked.
- https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/general_format.html (Purdue OWL, APA 7; read 2026-12-04): double-spaced, 8.5 × 11 in, 1-inch margins, fonts such as 12-pt Times New Roman or 11-pt Calibri, a title page for student papers.
- https://www.trentu.ca/academicskills/node/5235 (Trent University Academic Skills, APA 7; read 2026-12-04): the title goes on the first line of the first page of text, bold and centred.
- https://www.dummies.com/article/technology/software/microsoft-products/word/how-to-update-the-normal-style-in-word-2016-140293 (Dummies / Wiley; read 2026-12-04): Word's Normal style: Calibri 11, "multiple line spacing at 1.08 lines", "8 points of space after every paragraph".
- https://github.com/liberationfonts/liberation-fonts (Liberation fonts project; read 2026-12-04): aims at metric compatibility with Arial, Times New Roman and Courier New; SIL OFL 1.1.
- https://github.com/googlefonts/carlito (Google Fonts; read 2026-12-04): "metric-compatible with Calibri"; OFL 1.1. 
- https://packages.fedoraproject.org/pkgs/google-crosextra-caladea-fonts/google-crosextra-caladea-fonts (Fedora packages; read 2026-12-04): Caladea, "Serif font metric-compatible with Cambria font". The foundry's repo (github.com/huertatipografica/Caladea) names only Cambo as its base, so Cambria compatibility rests on the distro and ChromeOS packaging.
- https://www.gutenberg.org/ebooks/1342, /71, /1228 (Project Gutenberg): the texts, public domain in the US.

Publishers: Grammarly, Reedsy, WPS, Purdue OWL, Trent University, Wiley, the Liberation project, Google Fonts, Fedora, Project Gutenberg.

## Disagreements
- **Words per double-spaced page:** Grammarly and Reedsy imply 250 (so 4 pages); WPS says ~500 (so 2 pages). We measured 276–376 at 12 pt on Letter: neither. Grammarly's 250 is close for dialogue (276–297), WPS's 500 isn't reached by any text.
- **Paper:** Reedsy quotes A4 and Grammarly Letter for the same numbers; A4 holds 5% more on average in our run (Letter pages / A4 pages = 1.048, range 0.995–1.093).
- **Sans vs serif:** Reedsy says sans-serif takes more room. True of Arial against Times (up to 14% more pages), but Calibri, a sans, lands with Arial only because its single line is taller: it fits 5–7% more words per line than Arial and 2–3 fewer lines per page.

## New angle
Measured on 144 typesettings, 1,000 words in the usual 12-pt double-spaced setup fill 2.7–2.9 pages of essay prose but 3.4–3.6 pages of dialogue: the kind of text moves the count by 26% on average (up to 35%), more than the font (9.5%, up to 14%), and both the "4 pages" and the "2 pages" answers online are wrong for an essay. Our own calculator, which used the 250/500 rule, was 32% high for the essay.

## Outline
1. The answer first: a small table for the common setups (12 pt, Letter: single / 1.5 / double) by text, and the one-line answer (essay ≈ 2.75 double, ≈ 1.4 single; dialogue ≈ 3.5 / 1.75).
2. How we measured: the texts, the 48 setups, the tool and the measure; the script.
3. What moves the count, in order: spacing (×1.98, not quite 2), size (11 → 12 pt ×1.19), the text (+26%), the font (+9.5%), paper (A4 5% fewer pages). Why the text matters: short paragraphs leave part-empty lines (12.5 vs 16.3 words per line on a full page).
4. Calibri vs Arial: narrower but taller lines, the same pages.
5. MLA, APA and Word's default: MLA essay 2.87 (3 pages), APA 3.70 with the title page (4 pages), Word default 1.34.
6. Why the 4-page answer persists, and our calculator was high too (an upper bound for essays); how to get your own count in 30 seconds (paste into the calculator/word counter, or set up the doc and look).
7. Sources.
