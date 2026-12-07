# Claims: PNG vs JPG file size

`ours:` rows come from `results.csv`, `results-q90.csv` and `results-oxipng.csv`, merged by `analyze.mjs` (PNG and PNG-8 = smaller of libpng and OxiPNG). `summary.txt` = `node analyze.mjs results.csv results-q90.csv results-oxipng.csv`. "query" = the "size ratios per image" section of summary.txt (min / median / max of v[a].bytes / v[b].bytes per image, and how many images had a < b); per-image values are in the per-image lists and results*.csv.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | We saved 40 images (plus 10 screenshots at double density) | ours: `prepare.mjs`, `results.csv` | 50 masters: 10 photo, 10 shot, 10 shot2x, 10 graphic, 10 scan |
| 2 | Photos: PNG 11 to 19 times a quality-85 JPEG, median 14× | ours: query png/jpeg85, photo | 11.41 / 13.74 / 18.53 (min/median/max) |
| 3 | PNG never smaller than JPEG for photos, even at quality 95 | ours: summary.txt, photo | "PNG smaller than jpeg95: 0 of 10" |
| 4 | Lossless PNG smaller than q85 JPEG on 14 of 30 screenshots and graphics (4 + 6 + 4) | ours: summary.txt | shot 4/10, shot2x 6/10, graphic 4/10 |
| 5 | 256-colour PNG smaller than JPEG on all 30, even at quality 75 | ours: query png8<jpeg75 | shot 10, shot2x 10, graphic 10 |
| 6 | 256-colour PNG about half the q85 JPEG | ours: query png8/jpeg85 medians | 0.53, 0.53, 0.50 |
| 7 | 256-colour PNG SSIM 0.998 or higher (lowest 0.9985) on screenshots and graphics | ours: summary.txt min SSIM png8 | shot 0.9988, shot2x 0.9985, graphic 1.0000 |
| 8 | Scans: PNG 3 to 17 times the JPEG; 3.1 to 17, median 9× | ours: query png/jpeg85, scan | 3.14 / 9.23 / 17.12 |
| 9 | Table: median sizes (PNG 5.07 MB / 125 KB / 26 KB / 4.73 MB; PNG-8 1.62 MB / 64 / 12 / 2.79 MB; q75 231 / 87 / 19 / 315 KB; q85 354 / 115 / 24 / 480 KB; q95 816 / 184 / 36 KB / 1.01 MB) | ours: median bytes per kind / 1024 | as listed (1 KB = 1,024 bytes) |
| 10 | Photo 4.4 MP, graphic ≈1 MP, scan ≈7.7 MP | ours: summary.txt headers | median 4.41, 0.95, 7.67 MP |
| 11 | Photos cropped to 3:2 at 2571 × 1714 | ours: `prepare.mjs` (crop of 4096 × 1714 TIFF) | width = round(1714 × 1.5) = 2571 |
| 12 | Median photo PNG 5.07 MB, q85 JPEG 354 KB | ours: table row | see 9 |
| 13 | At quality 90, our converter's default, PNG 8.6 to 11.7 times the JPEG | ours: query png/jpeg90, photo; buffermint-tools `src/photo/_tools.json` png-to-jpg preset `quality: 0.9` | 8.56 / 9.75 / 11.70 |
| 14 | At quality 95 PNG about 6 times | ours: query png/jpeg95, photo | 5.79 / 6.10 / 6.73 |
| 15 | 256-colour photo still 3 to 8 times the JPEG, SSIM as low as 0.86 | ours: query png8/jpeg85 photo; summary min SSIM | 3.42–7.67; 0.8630 |
| 16 | Screenshots captured at 1440 × 900, again at double density | ours: `screenshots.mjs` | viewport 1440 × 900, deviceScaleFactor 1 and 2 |
| 17 | Graphics: five flags, our logo, three charts, a flow diagram, 1200 px wide | ours: `prepare.mjs` | as listed |
| 18 | Median PNG 10% bigger than q85 JPEG at normal density, about the same at double | ours: query png/jpeg85 shot, shot2x | medians 1.10 and 0.98 |
| 19 | JPEG stores colour at half resolution in each direction (4:2:0) | https://sharp.pixelplumbing.com/api-output ; https://www.w3.org/Graphics/JPEG/itu-t81.pdf | sharp: default chromaSubsampling '4:2:0'; T.81 defines per-component horizontal and vertical sampling factors |
| 20 | Tools screenshot: 80 KB PNG, 110 KB q85 JPEG, 42 KB 256-colour PNG | ours: shot-tools-index rows | 79.5 KB, 110.0 KB, 42.1 KB |
| 21 | Distinct colours 54 to 33,733 in screenshots and graphics; 94,000 to 849,000 in photos | ours: `colours` column | graphic-south_africa 54, shot2x-wikipedia-png 33,733; photos 94,176–848,729 |
| 22 | 256-colour PNG smallest PNG or JPEG file on all 30; Japanese flag tied with lossless PNG | ours: summary.txt "smallest … SSIM >= 0.98"; results-oxipng.csv | shot png8 10, shot2x png8 10, graphic png8 9 + png 1 (graphic-japan png_oxipng 5940 = png8_oxipng 5940) |
| 23 | q85 JPEG SSIM 0.954 to 0.997 on screenshots and graphics, lowest Nepal flag and logo | ours: per-image SSIM | graphic-nepal 0.9536, graphic-logo 0.9616; max graphic-diagram 0.9968 |
| 24 | Ten public-domain scans from archives (typed reports, handwritten letter drafts, newspaper pages and a layout sheet, a 1799 manuscript, printed book pages; corrected by the review from "typed letters … a poster") | ours: `scans.json` (Wikimedia Commons, licence "Public domain", NARA/DPLA/LOC sources) | 10 titles listed |
| 25 | Five scans greyscale; PNG-8 stores them losslessly; still 3 to 7 times the JPEG | ours: per-image (scan-2…6: 248–256 colours, png8 SSIM 1) | png/jpeg85 3.14–7.00 |
| 26 | On an enlarged crop of typed text from one scan, q85 JPEG smoothed the speckle, letters stayed sharp | ours: `compare.mjs` on scan-2 (600,700) viewed 2026-12-07 | visual check, one crop |
| 27 | Lossless WebP 45 to 52% smaller than best PNG on screenshots and graphics | ours: query webp_lossless/png medians | shot 0.55, shot2x 0.51, graphic 0.48 |
| 28 | About the same size as the 256-colour PNG | ours: query webp_lossless/png8 medians | 1.09, 0.93, 0.96 |
| 29 | On photos and scans lossless WebP saved 18% and 3% | ours: query webp_lossless/png medians | photo 0.82, scan 0.97 |
| 30 | Google: lossless WebP 42% smaller than libpng on web images | https://developers.google.com/speed/webp/docs/webp_lossless_alpha_study | "compresses 42% better than libpng" (default settings, web corpus) |
| 31 | WebP supported by every current browser (as of Dec 2026) | https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types | "All versions of Chrome, Edge, Firefox, Opera, and Safari" (Safari on macOS needs 14+ and Big Sur) |
| 32 | Lossy WebP q80 30 to 52% smaller than q85 JPEG (median per kind) | ours: query webp80/jpeg85 | shot 0.70, shot2x 0.67, graphic 0.58, photo 0.52, scan 0.48 |
| 33 | Lossy WebP scored lower SSIM than JPEG on the graphics | ours: summary.txt graphic | webp80 median 0.9758 vs jpeg85 0.9867 |
| 34 | Our WebP and AVIF test: WebP saved 16.6% of bytes at equal quality | https://buffermint.com/articles/webp-avif-real-site-lcp (ours: source/_posts/webp-avif-real-site-lcp.blade.md line 54) | "WebP saved 16.6% of total bytes" |
| 35 | Google's study: 25 to 34% | https://developers.google.com/speed/webp/docs/webp_study | "additional 25%-34% compression gains compared to JPEG at equal or slightly better SSIM index" |
| 36 | Tears of Steel, Blender Foundation, CC-BY 3.0, 16-bit TIFF on media.xiph.org | https://media.xiph.org/tearsofsteel/README.txt | CC-BY 3.0, Blender Foundation |
| 37 | Scans capped at 3300 px, 300 dpi for Letter | ours: `prepare.mjs`; 11 in × 300 = 3300 | arithmetic |
| 38 | sharp 0.35.5, libvips 8.18.7, libpng 1.6.58, libimagequant 2.4.1, libwebp 1.6.0, mozjpeg | ours: results.csv header line | "# sharp 0.35.5 libvips 8.18.7 libpng 1.6.58 … libwebp 1.6.0 libimagequant 2.4.1" |
| 39 | OxiPNG is the WebAssembly build our image tools run, level 2 | ours: buffermint-tools `src/assets/codecs-worker.js` lines 11–13, 28 | imports oxipng-2.3.0, `optimise(…, level ?? 2, …)` |
| 40 | FFmpeg 8.0.1 SSIM and PSNR; run 7 December 2026 | ours: `ffmpeg -version`; results.csv header timestamps | 8.0.1-3ubuntu2; 2026-12-07 |
| 41 | Photos scored a median SSIM 0.95 at quality 85 (a cleaner phone photo "may" score higher) | ours: summary.txt photo jpeg85 median SSIM 0.9506 | the phone-photo line is hedged as a possibility, not a finding |
| 42 | Compress PNG uses its own median-cut palette | ours: buffermint-tools `src/photo/_tools.json` compress-png about text | "picks the best 256 (or fewer) colors with a median-cut algorithm" |
| 43 | JPEG has no transparency; PNG and WebP keep it | https://www.w3.org/TR/png-3/ (truecolour with alpha types); MDN image types (WebP transparency) | PNG colour types 4 and 6 have alpha; MDN: WebP supports transparency; T.81 has no alpha channel |
| 44 | Nothing is uploaded by our converters | ours: buffermint-tools `src/photo/_tools.json` png-to-jpg desc | "Nothing is uploaded." |
| 45 | PNG is lossless (DEFLATE) — background | https://www.w3.org/TR/png-3/ | "lossless, portable, well-compressed storage"; compression method 0 = deflate |
