# Fact-check: png-vs-jpg-file-size

Review lane t-20261207-blog-post-review, 2026-12-07, a fresh session that didn't write the post. `content-factcheck.json` read first: every link it could fetch is 200; its 13 blockers are our own numbers, each checked below. `summary.txt` was regenerated from the three CSVs (`node analyze.mjs results.csv results-q90.csv results-oxipng.csv`) and matches the committed file byte for byte. The experiment was spot-rerun on four masters (graphic-nepal, shot-tools-index, photo-11200, scan-3) with sharp 0.35.5 and bench.mjs's settings: png, png8, jpeg75, jpeg85, webp_lossless sizes are byte-identical to results.csv, and a partial bench.mjs rerun reproduced every SSIM/PSNR it reached. Every URL below was fetched today.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | results.csv: 50 masters, 10 each of photo, shot, shot2x, graphic, scan; ~/pngbench/masters lists the same 50 |
| 2 | verified | summary.txt photo png/jpeg85 11.41/13.74/18.53 |
| 3 | verified | summary.txt photo "PNG smaller than jpeg95: 0 of 10" |
| 4 | verified | shot 4/10, shot2x 6/10, graphic 4/10. Post now says the 30 are 10 pages at two densities plus 10 graphics (see Editor) |
| 5 | verified | png8<jpeg75: 10, 10, 10 |
| 6 | verified | png8/jpeg85 medians 0.53, 0.53, 0.50 |
| 7 | verified | min SSIM png8: shot 0.9988, shot2x 0.9985, graphic 1.0000 |
| 8 | verified | scan png/jpeg85 3.14/9.23/17.12 |
| 9 | verified | medians in summary.txt / 1024: 5189→5.07 MB, 4840→4.73 MB, 1663→1.62 MB, 2858→2.79 MB, 1032→1.01 MB; KB columns as in the table |
| 10 | verified | summary headers: 4.41, 0.95, 7.67 MP |
| 11 | verified | ffprobe of raw/photos/graded_edit_01200.tif: 4096 × 1714 rgb48le; 1714 × 1.5 = 2571 |
| 12 | verified | as row 9 |
| 13 | verified | png/jpeg90 8.56/9.75/11.70; buffermint-tools d6b7c8f src/photo/_tools.json png-to-jpg preset `"quality": 0.9` |
| 14 | verified | png/jpeg95 5.79/6.10/6.73 |
| 15 | verified | png8/jpeg85 photo 3.42–7.67; min png8 SSIM 0.8630 |
| 16 | verified | screenshots.mjs: viewport 1440 × 900, deviceScaleFactor 1 and 2 |
| 17 | verified | prepare.mjs: 5 flags, logo, bar/line/pie chart, diagram, width 1200 |
| 18 | verified | png/jpeg85 medians 1.10 (shot), 0.98 (shot2x) |
| 19 | verified | sharp output docs: JPEG chromaSubsampling default '4:2:0'; T.81 defines per-component H/V sampling factors |
| 20 | verified | results-oxipng/results.csv: png 81,436 B (79.5 KB), jpeg85 112,607 B (110 KB), png8 43,074 B (42.1 KB); rerun matched |
| 21 | verified | colours column: graphic-south_africa 54, shot2x-wikipedia-png 33,733; photos 94,176–848,729 |
| 22 | verified | "smallest … SSIM >= 0.98": png8 10/10/9, png 1 = graphic-japan, png_oxipng 5,940 = png8_oxipng 5,940 (tie; stable sort lists png) |
| 23 | verified | jpeg85 SSIM over the 30: min graphic-nepal 0.9536, next graphic-logo 0.9616, max graphic-diagram 0.9968 |
| 24 | fixed | scans.json titles are two typed reports, two handwritten Reagan letter drafts, two newspaper articles, a newspaper layout sheet, a 1799 manuscript report, an 1832 printed page and a book title page. The post said "typed and handwritten letters … and a poster": now "typed reports, handwritten letter drafts, newspaper pages and a newspaper layout sheet, a 1799 manuscript, and printed book pages". All 10 licence "Public domain" |
| 25 | verified | scan-2…6: 248–256 colours, png8 SSIM 1.0000, png/jpeg85 3.14–7.00 |
| 26 | verified | compare.mjs exists for the crop; the post now says one crop from one scan (an observation, not a measurement) |
| 27 | verified | webp_lossless/png medians 0.55, 0.51, 0.48 → 45–52% smaller |
| 28 | verified | webp_lossless/png8 medians 1.09, 0.93, 0.96 |
| 29 | verified | webp_lossless/png photo 0.82, scan 0.97 |
| 30 | verified | Google lossless study: "When WebP is run with default settings, it compresses 42% better than libpng, and 23% better than ZopfliPNG" |
| 31 | verified | MDN image types, WebP: "All versions of Chrome, Edge, Firefox, Opera, and Safari" (Safari on macOS needs 14+ and Big Sur); "as of December 2026" in the post |
| 32 | verified | webp80/jpeg85 medians 0.70, 0.67, 0.58, 0.52, 0.48 → 30–52% |
| 33 | verified | graphic webp80 median SSIM 0.9758 vs jpeg85 0.9867 |
| 34 | verified | source/_posts/webp-avif-real-site-lcp.blade.md line 54: "WebP saved 16.6% of total bytes" |
| 35 | verified | Google WebP study: "average WebP file size is 25%-34% smaller compared to JPEG file size at equivalent SSIM index" |
| 36 | verified | media.xiph.org/tearsofsteel/README.txt: Creative Commons Attribution 3.0, Blender Foundation; the directory has tearsofsteel-4k-tiff/; the frames used are 16-bit (rgb48le) |
| 37 | verified | prepare.mjs cap 3300; 11 in × 300 dpi = 3300 |
| 38 | verified | results.csv header: sharp 0.35.5, libvips 8.18.7, libpng 1.6.58, mozjpeg, libwebp 1.6.0, libimagequant 2.4.1 |
| 39 | verified | buffermint-tools src/assets/codecs-worker.js imports oxipng-2.3.0 and calls `optimise(…, level ?? 2, …)` |
| 40 | verified | `ffmpeg -version` on the VPS: 8.0.1-3ubuntu2; CSV timestamps 2026-12-07 (the version isn't in the CSV header: Later item) |
| 41 | verified | photo jpeg85 median SSIM 0.9506; the phone-photo line is hedged |
| 42 | verified | buffermint-tools src/photo/_tools.json compress-png text mentions a median-cut algorithm |
| 43 | verified | W3C PNG-3: colour types with alpha; MDN: WebP supports transparency (lossless ARGB); T.81 has no alpha component |
| 44 | verified | png-to-jpg desc "Nothing is uploaded."; png-to-webp and compress-png are listed (not in src/hidden.json) |
| 45 | verified | W3C PNG-3 (Recommendation 24 June 2025): "lossless, portable, well-compressed storage"; "PNG compression method 0 is deflate compression" |

Missing claims looked for: the Sources list (W3C date 24 June 2025 verified; T.81 approved 18 September 1992; web.dev authors Ilya Grigorik and Jeremy Wagner verified on the page) and the figure (the crop shows the JPEG's teal text greyed and haloed, the two PNGs identical). Copying: no passage from MDN, web.dev or Google's studies appears in the post; the only quoted figures are paraphrased with links.

## Editor

Read as the target reader: someone deciding what to save a screenshot, logo, scan or photo as.
- The opening gives the rule and all three verdicts before the bullets; the median table answers "how much" at a glance. Kept.
- Changed: "14 of 30 images" and "all 30 screenshots and graphics" made the sample read as 30 distinct images. It is 10 pages captured at two densities plus 10 graphics; the bullet now says so, and the description says "every screenshot and graphic".
- Changed: the scan list (row 24), to match scans.json.
- The new angle is real and not on the ranking pages: the measured 256-colour PNG beating JPEG q75 on every screenshot and graphic at SSIM ≥ 0.9985, plain PNG vs q85 being a coin toss, and text scans going the photo way. Own data (50 masters × 9 variants, scripts and CSVs public), 6 outside publishers. Not generic, not padded: every section carries numbers the others don't.
- Public copy: neutral; tool links (PNG to JPG, Compress PNG, PNG to WebP) are practical next steps, with an honest note that Compress PNG uses a different palette method. No funnel language, no unreleased product.
- Dates: front matter 2026-12-07 is the run day; the one dating line (browser support) says "as of December 2026".
