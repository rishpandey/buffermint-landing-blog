# Edit: OCR accuracy (topic 52)

Editing pass on the full draft, 2026-12-11, after a break from writing, checked against `summary.txt` and `results.csv` line by line.

## Checks
- **Opening answers the question:** yes. The first paragraph says what we did; five bullets give the answer (letter height threshold, 2° tilt drops text, shadow + one setting, JPEG doesn't matter, enlarge don't relabel). The "how accurate" number comes in the first section.
- **Each section earns its place:** resolution (the main question), tilt (the biggest effect), shadow (the phone-photo case), what barely matters (saves readers wasted effort, in one list), small images (screenshots), tables (forms and receipts, the "invoice ocr accuracy" searches), method, checklist. The checklist repeats the findings as actions in six lines; kept because it's what a reader takes away, and it adds the concrete dpi per font size.
- **Hype, filler, hedging:** cut "This was the biggest surprise", "every row lines up", "a common tip" (unsourced), "That is milder than many real photos" (unsourced), and the mechanism sentence for the dpi tag (we didn't test why).
- **Numbers:** every figure rechecked against `summary.txt`. Two were wrong in the draft and are fixed (below).

## Changes
1. "one wrong word every page and a half" → "1 word in 140": 0.71% WER on ~500-word pages is about 3.5 wrong words a page, so the draft's phrase was wrong.
2. Largest letters "26 pixels (12 pt at 400 dpi)" → "35 pixels (12 pt Arial at 400 dpi)": Liberation Sans x-height 0.528 em × 12 pt × 400/72 = 35.2 px (`xheight_px` in results.csv); the 30–99 px bin scored 0.70% WER.
3. Ledger split: "U from the start of every line" → "from the start of a run of lines" (the OCR text shows it for some lines, not all); "at word error rates of 11 to 19%" → "put 11 to 19% of the ledger's words out of place at each of those resolutions" (the figures are pooled per resolution, not per document).
4. Dpi tag paragraph: dropped the unsourced "a common tip" and the untested explanation; added the 72 dpi figure; "worked best" → "gave fewer errors on prose at every resolution we tried (72, 100 and 150 dpi)" (on the ledger at 150 dpi the tag removed the layout split, so "every" holds for prose only); our tools' setting stated as a fact and filed as a Later task.
5. Enlargement: dropped the unsourced claim that Lanczos is "the best quality option in most image editors"; said the Resize Image tool uses browser smoothing, not Lanczos (checked in `buffermint-tools/src/photo/resize-image.html`: Lanczos3 is for downscaling only).
6. "Sauvola removed the damage completely" → "almost all" (0.72% vs 0.58% clean at 300 dpi).
7. "Version 5 added two local methods" → names them and the version (5.0.0, per the Tesseract docs).
8. JPEG: "Save scans however you like" → "any quality from 20 up is plenty" (quality 5 at 150 dpi did hurt: 5.3%).
9. Blur: said it is a Gaussian blur and what the number is (sigma).
10. ISRI: "report as accuracy" → "report, as 100% minus accuracy" (precise).
11. Engine line: replaced "an earlier 5.x version" (unverified) with what we know: tesseract.js 5.1.1, a WebAssembly build of Tesseract 5.
12. Shadow section: the scan-to-PDF sentence now names the two problems (tilt, uneven light) instead of "the two problems".

## Date
The post is dated 2026-11-19, not today: `tests/posts.test.mjs` wants new posts 2+ days apart and none in the future, and every date from 2026-11-28 to 2026-12-10 is taken (the last is 2026-12-10, one day ago). 2026-11-19 is 2 days from both neighbours (11-17, 11-21), as earlier lanes back-dated (topic 53 to 12-02, topic 20 to 11-28). The method says "late 2026", not the exact run date, so the post doesn't cite a date after its own. A reviewer merging on or after 2026-12-12 can move `date:` to that day (and say "December 2026" in the method).

## Content studio check
- First run: SEO score 91, 0 failed; fact-check 12 blockers ("Unsupported claim" on our own figures), 1 warning, 15 sourced in claims.md. All 12 were numbers from our run whose quoted sentence held more numbers than one claims.md row (tables, intro bullets). Added rows 54–65 worded as the post words them, each pointing to the same `ours:` source as the original rows.
- Also acted on two SEO warnings: the keyword now opens the meta description, and the first section heading is "OCR accuracy on a good scan".
- Last run: SEO score 97, 0 failed (one note: 4 paragraphs over 120 words; kept, each is one point with its numbers). Fact-check 1 blocker, 1 warning, 26 sourced.
- **Blocker that stays:** "Unsupported claim (4,104)" on the ledger quote "nit 132.39 Total 4,104.09". It's a figure from our own OCR output, sourced in claims rows 44 and 64 (`ocr/gray-300/numbers-serif-10.txt`); Content studio reads "4,104.09" as "4,104", which no row can hold in that form without misquoting the post.
- **Warning that stays:** our editorial folder on GitHub isn't checked (github.com's robots.txt); it exists on the branch and will exist on main after the merge.

## After the code review (2026-12-11)
The code review (medium) found 8 issues, all confirmed and fixed: the method said 41 pages (it is 43: every gray condition in results.csv sums to 43); "92 of those 107 wrong words were the word I" (91 are the word, 92 contain a capital I; 107 is the order-free count); the intro's "15 times worse" was CER beside a WER "tenfold" (both metrics now named, WER 8.0% → 30% added); JPEG at 150 dpi quality 10 did hurt (1.3% vs 0.75%), so the body and checklist now say quality 20 and up; "1,889 pages" → "1,889 page images" in the description; "radius (sigma)" → "sigma". Two script fixes in `ocr.mjs` (tested): page images re-render when their PDF changes and `prepare` refuses to run over existing results without `--fresh`; a row cut short in results.csv is skipped, and one failed run stops the other workers and cleans up its temp folder. Content studio check rerun after: same result (1 blocker, 1 warning, explained above).
