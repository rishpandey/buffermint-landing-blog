# Edit: how big is a 1-minute video

Reread the whole draft as an editor on 2026-12-05, in the order the workflow asks.

- **Does the opening answer the question?** Yes: 42 MB per 1080p minute in H.264, the scene range, 720p and 1440p, in the first paragraph; the matched-quality numbers and the defaults finding in the second.
- **Does each section earn its place?** Table (the answer), defaults (the new finding), content (why your file differs from ours), method (show the work and limits), which format (the decision the reader came for). The method sits after the findings so the answer comes first.
- **Filler, repetition, hedging, hype:** cut a speculative explanation and an unsourced compatibility claim (below). No hype words.
- **Links:** 4 live tool pages (checked in `/var/www/buffermint-tools/files/`), one related post, the data folder; all Sources URLs opened during research.

## Changes
- HEVC compatibility: "not every browser or Windows PC plays it without an add-on" had no source; replaced with Apple's own statement that H.264 is the more broadly compatible format.
- "Changing the format saved at most a half on any scene" was loose (SSIM gives AV1 up to 77% on one scene); now says "at most about half (52% on XPSNR, for AV1 on the conversation)" and the scene range sentence leads with the numbers.
- Cut "Larger frames have more smooth areas per detail, and every format packs those cheaply": an explanation we didn't test. Replaced with the practical point (don't scale per-minute figures by pixel count).
- Bitrate rule: dropped "a video player or file inspector gives you the size straight away" (filler) and said MB means a million bytes, as in every table.
- "Most people who compress a video never touch the quality setting": an unsourced claim about people; now "Many comparisons, and many people … leave the quality setting alone", and "mostly measures" softened to "partly measures" (half of HEVC's apparent saving is quality, not all of it).
- Compressor paragraph: "The preset is a bitrate, not a quality level" → "sets a bitrate, not a quality".
- Second pass after Content studio: "the most common format" (unsourced) → "the format nearly every device plays" (MDN: broadly compatible); "visibly lower quality" → "measurably" (we measured scores, not viewers); split the four paragraphs over 120 words; keyword phrase into the description and one H2.
- Code review fixes: run date "5 December 2026" → "December 2026" (the post is dated 12-02, and a later day in the body breaks the owner's date rule); "We traced where that figure comes from" → our defaults "show how a gap that size can appear in a test" (we didn't trace MDN's figure); VP9/SSIM on the street scene now gives the numbers (−7%, +4%, +11%) instead of "slightly ahead … a tie at best"; encode times labelled as each ladder's midpoint CRF.

## Date
`date: 2026-12-02`, not today (2026-12-05): the newest post is dated 2026-12-04 and `tests/posts.test.mjs` wants no future dates and 2+ days between posts, so no date from 12-03 to today passes; 12-02 is free and keeps 11-30, 12-02, 12-04 two days apart. The review may redate to 12-06 or later if it merges then.


## Content studio check
- `content-check.json`: score 94, 0 failed (was 85 with 5 warnings; keyword and paragraph warnings fixed; "keyword in the first paragraph" left, as the exact phrase reads badly there and the H2 and description carry it).
- `content-factcheck.json`: the dead ITU handle link (404) is replaced with the authors' XPSNR page. The 16 blockers left (after the code-review edits) are all "unsupported claim" on numbers from our own run (percentages, MB, ratios, "4K", 1,714 lines); each is a row in `claims.md` with its `ours:` source or calculation, which the checker doesn't read. The 2 warnings are robots.txt blocks on GitHub and media.xiph.org (both opened by hand during research).
