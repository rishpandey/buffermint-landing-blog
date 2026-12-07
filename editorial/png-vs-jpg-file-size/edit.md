# Edit: PNG vs JPG file size

A separate pass on 2026-12-07, after the draft was finished. I reread the whole post as the reader (someone choosing a format for one image) and checked every number against `summary.txt` and the per-image query in `analyze.mjs`.

## Changes
- **Opening:** the first line ("held for only half of them") didn't say which half. It now gives the rule and the three verdicts (right for photos, a coin toss for screenshots and graphics, wrong for scans), so the reader has the answer before the bullets.
- **Photos:** cut "the frames with the most film grain had the biggest ratios". We never measured grain per frame, so it was a guess. It's now the general reason (grain is close to random, and lossless has to keep it).
- **Photos, 256 colours:** cut "skies and skin showed banding". I didn't look at those crops; the SSIM figure stays.
- **Screenshots:** "rarely use more than a few thousand colours" was wrong for our own set (up to 33,733). It now gives the measured range against the photos' range.
- **Screenshots:** "the smallest file on every one" now says the Japanese flag was a tie with the lossless PNG (OxiPNG had made both a palette image), and gives the JPEG SSIM range exactly (0.954–0.997), with the two lowest images named.
- **Exception paragraph:** "bands a photo" became "costs a photo visible quality", which is what our photo SSIMs show.
- **WebP:** the lossy saving was "30 to 58%". The medians per kind are 30–52%, so it now says that. Dropped the vague "our WebP test found the saving smaller than the usual claim" for its actual figure (16.6% at equal SSIM) and Google's 25–34%, both linked. Browser support now links MDN with "as of December 2026", the one line that dates.
- **How we measured:** "all 500 rows" was wrong (550). It now says "every row".
- **Hype and hedging:** none found. No section repeats another. The rule list at the end is the only summary, and it adds what to use for transparency.

## Content studio check
- First run 2026-12-07: content-check score 92, three warnings (keyword not in a `##` heading or the opening paragraph; two blocks over 120 words). Fixed: the keyword is in the opening and the photo heading, and the long lists and the colour paragraph are split. Second run: score 100, 0 failed.
- `content-factcheck.json`: every link it could fetch is 200. Its first run's blocker on Google's 42% is fixed with an in-text link to the lossless study. The 13 blockers left are all "unsupported claim" on numbers from our own run (ratios, KB, percentages, colour counts, "1 KB = 1,024 bytes"). Each one is a row in `claims.md` with its `ours:` source in `summary.txt` or `results*.csv`, and the checker doesn't read those files.
- Warnings that stay: GitHub and media.xiph.org block the checker by robots.txt (both opened by hand on 2026-12-07: the repo is public, and the README says CC-BY 3.0, Blender Foundation). "The cited page doesn't show 52%" is our own lossless WebP figure (claims 27), next to an MDN link that backs only the browser-support part of the sentence. "Doesn't show 16.6%, 34%": 16.6% is in our own WebP post (an internal link the checker doesn't fetch, claim 34), and Google writes the range as "25%-34%" (claim 35).

## After the code review (2026-12-07)
- The figure was saved as a 256-colour PNG, so its "lossless" and JPEG panels were quantised again. It's now saved losslessly (`compare.mjs`), re-rendered.
- "On the enlarged crops of typed text we looked at" overstated one crop: it now says one crop from one scan (claims 26).
- Scripts: a page that fails to load stops `screenshots.mjs` (none failed in our run: all 20 captures logged); `oxipng.mjs` records the size of the PNG-8 it re-made and `analyze.mjs` refuses a mismatch with the PNG-8 bench scored (re-run: all 50 match, OxiPNG sizes identical to the first run); `analyze.mjs` copes with a partial CSV; 2-channel colour counts fixed (no such master in this corpus). `analyze.test.mjs` now runs in `npm test` via `tests/editorial-scripts.test.mjs`, and checks `summary.txt` still comes out of the CSVs.
