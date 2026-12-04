# Edit: how many pages is 1,000 words?

Separate pass after the draft (2026-12-04), reading it as a student with a 1,000-word, double-spaced assignment, then checking every number against `summary.txt` and `results.csv`.

## Checks
- **Opening answers the question:** yes, the first sentence gives the essay figure for the common setup and the second the single-spaced one; the dialogue contrast follows.
- **Each section earns its place:** the setup table (the answer), method (how to trust it), what moves the count (the finding, ranked), Calibri vs Arial (the one surprise a reader can act on), formats (the MLA/APA/Word variants people search), why 4 pages sticks + how to get your own count (the practical end). No section restates another; the old "Here's what we found" signpost was cut.
- **Hype and hedging:** none found beyond one "still" and "quickest way"; cut.
- **Links:** two tools (words to pages, word counter; neither hidden in `src/hidden.json`), the script/data on GitHub, every source opened on 2026-12-04.

## Changes
- "about a third too high" → "about 50% too high": 4 pages against 2.66 measured is 50% more, not a third (a third is the drop the other way).
- "It's close for one kind of text: dialogue" → "It comes closer": 250 words a page is still under the 276–297 we measured for dialogue.
- Cut the signpost paragraph ("Here's what we found, then how we measured") to one line.
- Line spacing: removed my guess at why double is 1.98× and not 2× (the run doesn't test the cause).
- Font: "Times and Cambria the most compact; Arial the most room" was not true in every setup. Checked all 36 groups: Times is the most compact in all 36; Arial took the most room in 25, Calibri in 11. The post now says exactly that.
- MLA: "about a fifth of a page" → "a fifth to a quarter" (0.21, 0.28 and 0.21 pages over the plain Times 12 double setup).
- Word: dropped the remark that newer Word moved to Aptos (I had no primary source for the new default's size and spacing, so the 2023 preset was also taken out of the run); the row is labelled "Word 2013–2021".
- Calculator: "within 5% of the novel" → "5% high for the novel on average" (mean +5.1%, range −8.8% to +17.0%).
- Rules of thumb recomputed from the data (12 pt double, Letter): essay/science in Times 376/359 → "about 365"; Arial/Calibri 318–352 → "about 335" (was 360/345, too high for the science text); dialogue Times 297, Arial 276, Calibri 277 → "295" and "275".
- "add a fifth" for 11 pt → "add about a fifth" (measured 1.185×).
- Tightened the closing instructions to one sentence.

## Content studio check
- First run (score 79, 1 failed): keyword not in the title. Fixed: title and description now start with "How many pages is 1000 words?" (the form people type; the body keeps "1,000"), one `##` heading uses a close variant, and the opening links the results file. Second run: score 91, 0 failed. The one remaining warning (a paragraph over 120 words) is the numbered list of five factors, read by the checker as one paragraph; kept as a list.
- Fact check, 16 blockers stay, for two reasons. (1) Two "dead links": `pages.py` and `results.csv` on GitHub `blob/main` answer 404 until this branch merges; the repo is public (the churn post's `blob/main/editorial/.../churn-math.py` answers 200). (2) Fourteen "unsupported claim" rows are our own measurements (page counts, ratios, percentages); each is a row of `claims.md` with its `ours:` source in `results.csv`/`summary.txt`, which the checker doesn't read. The four warnings are links it may not fetch (github.com tree, gutenberg.org robots), opened by hand on 2026-12-04.

## Code review (medium, inline, 2026-12-04): 8 findings, 7 fixed
- The post said our calculator "used the same 250 and 500 rule"; it uses 500/560/580 by font. Now says 500 to 580 (250 to 290 double), present tense.
- No test for `pages.py`: added `test_pages.py` (tool formula, the page-fraction maths, every quoted ratio and count recomputed from the committed `results.csv`), run by `tests/editorial-scripts.test.mjs`.
- `summary` needed the gitignored PDFs: `run` now stores `words_page1` in `results.csv`, so `summary` works on a fresh clone; usage lists `summary` and the test. Rerun: every figure unchanged.
- `measure()` crashed on a last page with no text: now steps back over empty trailing pages and `measured_pages()` raises a clear error (tested).
- Texts described as whole chapters: now "the opening of chapter 1" and "chapter 1 and the start of chapter 2".
- "250 isn't reached" read backwards: now "every text fit more than 250 ... none came close to 500".
- MLA "a fifth to a quarter" missed the science text's 0.276: now "a fifth to more than a quarter".
- Not changed: naming Grammarly, Reedsy and WPS as sources. BLOG-PLAN's public-copy rule lets a post name what it tests and cites, every fact must link its source, and earlier posts name the sites they cite; flagged for the reviewer in the handoff.
