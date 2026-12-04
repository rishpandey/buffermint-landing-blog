---
featured_image: assets/img/uploads/how-many-pages-is-1000-words-cover-32c66c-1200.jpeg
featured_thumbnail: assets/img/uploads/how-many-pages-is-1000-words-cover-32c66c-600.jpeg
title: "How many pages is 1000 words? We typeset it 144 ways"
seo_description: "How many pages is 1000 words? Typeset 144 ways, an essay fills 2.7–2.9 pages double spaced and dialogue 3.4–3.6. By font, size, MLA and APA."
keyword: how many pages is 1000 words
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-04
extends: _layouts.post
---

In 12-point Times New Roman, double spaced, on US Letter with 1-inch margins, 1,000 words of essay prose fill **2.7 pages** in [our measurement](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/how-many-pages-is-1000-words/results.csv): the third page about two-thirds full. Single spaced, the same words fill **1.3 pages**. The answer most pages give, 4 pages double spaced and 2 single, is about 50% too high for an essay.

It comes closer for one kind of text: dialogue. Typeset the same way, 1,000 words from a novel's opening chapters filled 3.4 pages. That gap between kinds of text, 26% on average, was bigger than the gap between fonts.

We typeset three 1,000-word texts in 48 setups each and measured every page.

## How many pages 1,000 words fill, by setup

US Letter, 12 pt, 1-inch margins, half-inch paragraph indents. Each cell is pages, measured to where the last line ends.

| Text | Font | Single | 1.5 | Double |
|---|---|---|---|---|
| Essay | Times New Roman | 1.34 | 2.05 | 2.66 |
| Essay | Arial | 1.47 | 2.21 | 2.92 |
| Essay | Calibri | 1.43 | 2.19 | 2.84 |
| Essay | Cambria | 1.36 | 2.05 | 2.70 |
| Science writing | Times New Roman | 1.41 | 2.12 | 2.79 |
| Science writing | Arial | 1.55 | 2.31 | 3.15 |
| Novel (dialogue) | Times New Roman | 1.66 | 2.53 | 3.36 |
| Novel (dialogue) | Arial | 1.81 | 2.69 | 3.62 |

Across all 144 typesettings (both sizes and both paper sizes included), 1,000 words ran from **1.07 pages** (the essay, 11-point Times, single spaced, A4) to **3.62 pages** (the novel, 12-point Arial, double spaced, Letter). The full table, with Calibri and Cambria for every text, is in [results.csv](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/how-many-pages-is-1000-words/results.csv).

Put as words per page, the way rules of thumb are usually stated: a double-spaced 12-point page on Letter held 343–376 words of the essay, 318–359 of the science writing and 276–297 of the novel. Every text fit more than the common figure of 250 words per double-spaced page, and none came close to the 500 that some guides give.

## How we measured

On 4 December 2026 we took the first 1,000 words of three public-domain texts from Project Gutenberg, chosen because they're built differently:

- **Essay:** Thoreau's *Civil Disobedience*, 6 paragraphs, close to how a student essay is built.
- **Science writing:** the opening of chapter 1 of Darwin's *On the Origin of Species*, 5 long paragraphs of longer words.
- **Novel:** chapter 1 and the start of chapter 2 of Austen's *Pride and Prejudice*, 39 paragraphs, mostly short lines of dialogue.

Each was set in 4 fonts × 11 and 12 point × single, 1.5 and double spacing × US Letter and A4: 48 setups per text, 144 PDFs. We used the free fonts built to match the widths of the usual ones: Liberation Serif for Times New Roman, Liberation Sans for Arial, Carlito for Calibri and Caladea for Cambria. Paragraphs had a half-inch first-line indent and no gap between them, with no hyphenation, as in a typical essay.

LibreOffice 26.2 turned each one into a PDF, and poppler's `pdftotext` read where the last line ends, so 2.66 means two full pages and 66% of the third page's text area. A Python script does it all in under a minute: [pages.py](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/how-many-pages-is-1000-words/pages.py), with the texts beside it. Word or Google Docs can break a line a word earlier or later than LibreOffice, so your own page count may differ from ours by a line or two.

## What moves the page count, biggest first

1. **Line spacing.** Double spacing gave 1.98 times the pages of single spacing (1.92–2.04).
2. **The kind of text.** In the same setup the novel always took the most pages and the essay the fewest. The novel needed 26% more pages on average, and up to 35% more.
3. **Font size.** Going from 11 to 12 point added 19% on average. Each line holds fewer words *and* each page holds fewer lines, so size counts roughly as its square: (12 ÷ 11)² is 1.19.
4. **The font.** The widest font in the same setup took 9.5% more pages than the narrowest, at most 14%. Times New Roman was the most compact in all 36 comparisons (level with Cambria in 18 of them); Arial took the most room in 25 and Calibri in the other 11.
5. **Paper.** A4 is taller and narrower than Letter, and held about 5% more text (up to 9%).

The text beats the font because of short paragraphs. Every paragraph ends in a part-empty line, and dialogue is made of short paragraphs. On a full single-spaced page in 12-point Times, the essay averaged 16.3 words per line and the novel 12.5. Long words matter less: the science writing has the longest words of the three and still came out between the other two.

## Calibri is narrower than Arial, and fills the same pages

Calibri is a narrow font, so it should fit more. It does fit 5–7% more words on each line than Arial. But Calibri's "single" line is taller, so a single-spaced Letter page held 43 or 44 lines of Calibri against 45 or 46 of Arial. The two effects cancel. The essay came out at 2.84 pages double spaced in Calibri and 2.92 in Arial.

## MLA, APA and Word's default style

We also set the three texts the way the usual formats ask.

| Format | Setup | Essay | Science | Novel |
|---|---|---|---|---|
| MLA | Times 12, double, four-line heading and a centred title on page 1 | 2.87 | 3.06 | 3.58 |
| APA 7 student paper | Times 12, double, a title page, the bold title again on page 2 | 3.70 | 3.87 | 4.49 |
| Word 2013–2021 Normal style | Calibri 11, line spacing 1.08, 8 pt after each paragraph, no indents | 1.34 | 1.43 | 2.10 |

So a 1,000-word essay in MLA ends on page 3, and in APA on page 4, because the title page counts. MLA's heading and title add a fifth to more than a quarter of a page. Word's Normal style of 2013–2021 fits the essay on 1.34 pages, but its gap after every paragraph costs the novel more: 2.1 pages, since it has 39 paragraphs to the essay's 6.

## Why "4 pages" sticks, and how to get your own count

The 4-page answer comes from 250 words per double-spaced page, a figure that comes closest to dialogue and other text with many short paragraphs. Grammarly gives it for 12-point Times or Arial on Letter. Reedsy gives the same numbers for A4. WPS says the opposite: 2 pages, at 500 words per double-spaced page. For an essay we measured 343–376.

Our own [words to pages calculator](/tools/education/words-to-pages/) works from close to the same rule: 500 to 580 words per single-spaced 12-point page for Arial, Times New Roman and Calibri, so 250 to 290 double spaced. Across 108 of our setups (it has no Cambria option) it is 5% high for the novel on average but 32% high for the essay and 25% high for the science writing. For essay prose, read its result as an upper limit.

For an exact count, paste your text into your word processor with the assignment's settings and look at the last page. If you only have a word count, divide by these, measured double spaced at 12 point on Letter:

- **Essay or report, normal paragraphs:** about 365 words per page in Times New Roman, 335 in Arial or Calibri.
- **Lots of dialogue, lists or short paragraphs:** about 295 in Times, 275 in Arial or Calibri.
- **Single spaced:** double those. **11 point:** add about a fifth. **A4:** add 5%.

Our [word counter](/tools/text/word-counter/) gives the word count of a text you paste, without uploading it.

## Sources

- Our measurement: [pages.py, results.csv and the three texts](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-many-pages-is-1000-words) (LibreOffice 26.2.6.3, poppler 26.01, Liberation fonts 2.1, Carlito 1.10, Caladea 1.00; run 4 December 2026).
- Project Gutenberg: [Pride and Prejudice](https://www.gutenberg.org/ebooks/1342), [On the Duty of Civil Disobedience](https://www.gutenberg.org/ebooks/71), [On the Origin of Species](https://www.gutenberg.org/ebooks/1228).
- Grammarly, [How many pages is 1,000 words?](https://www.grammarly.com/blog/frequently-asked-questions/how-many-pages-is-1000-words/) (updated June 2025).
- Reedsy, [How many pages is 1,000 words?](https://reedsy.com/blog/how-many-pages-is-1000-words) (March 2025).
- WPS, [How many pages is a 1000-word essay?](https://www.wps.com/blog/how-many-pages-is-a-1000-word-essay-length-guide/) (July 2026).
- Purdue OWL, [MLA general format](https://owl.purdue.edu/owl/research_and_citation/mla_style/mla_formatting_and_style_guide/mla_general_format.html) and [APA general format](https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/general_format.html).
- Trent University Academic Skills, [APA 7 student paper format](https://www.trentu.ca/academicskills/node/5235).
- Dummies (Wiley), [How to update the Normal style in Word 2016](https://www.dummies.com/article/technology/software/microsoft-products/word/how-to-update-the-normal-style-in-word-2016-140293).
- [Liberation fonts](https://github.com/liberationfonts/liberation-fonts), [Carlito](https://github.com/googlefonts/carlito) and Fedora's [Caladea package](https://packages.fedoraproject.org/pkgs/google-crosextra-caladea-fonts/google-crosextra-caladea-fonts) (the metric-compatible fonts).
