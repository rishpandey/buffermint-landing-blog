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
- First run 2026-12-07; results in `content-check.json` and `content-factcheck.json`. See the notes below for what was fixed and why anything left stays.
