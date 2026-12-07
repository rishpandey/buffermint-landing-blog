# Research: PNG vs JPG file size (topic 55)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-07): "png vs jpg file size" band high, score 100, on Google and Bing (10 lists, best rank 1); "png or jpg file size" (64) and "jpg vs png file size" (60) high; four question forms ("is png or jpg smaller file size", "is png smaller file size than jpg", …) medium or low. Wikipedia "PNG" averaged 17,180 views a month (the article matches the topic).
- **Evergreen:** yes. PNG (W3C Recommendation, 3rd edition 2025, same DEFLATE core since 1996) and baseline JPEG (ITU-T T.81, 1992) are frozen formats; the encoders we used only refine them. Nothing in the post dates except the WebP/AVIF support line.
- **Our own research:** yes. 40 images in four kinds (plus the 10 screenshots again at 2×), each saved 9 ways (lossless PNG, 256-colour PNG, JPEG at q75/85/90/95 and q85 without chroma subsampling, WebP lossless and lossy), every file scored against its master with FFmpeg SSIM and PSNR. Scripts, corpus list and every row in this folder.
- **Something new:** the ranking pages give the rule "photos → JPG, screenshots and graphics → PNG" with no numbers. Our run shows the rule is half wrong in both directions: screenshots are a coin toss between PNG and JPEG q85, the format that won every screenshot and graphic was a 256-colour PNG, and scanned documents (text!) belong with photos.

## Method
- **Corpus (2026-12-07):** `prepare.mjs` builds 8-bit lossless masters.
  - **Photos (10):** frames of *Tears of Steel* (Blender Foundation 2012, CC-BY 3.0; 16-bit TIFF from media.xiph.org, live-action footage with VFX, per its README), centre crop to 3:2 at native resolution, 2571 × 1714 (4.4 MP). Grainy real-camera footage: harder for JPEG than a denoised phone photo.
  - **Screenshots (10):** 10 text-heavy public pages (our tools index and one article, two Wikipedia pages, MDN, an RFC in plain text, two GitHub pages, Hacker News, Python docs) at 1440 × 900, Chromium (Playwright) at device pixel ratio 1; the same 10 at ratio 2 (2880 × 1800) as an extra set (`screenshots.mjs`, URLs inside).
  - **Graphics (10):** 5 public-domain flag SVGs from Wikimedia Commons (Japan, South Africa, Nepal, Brazil, Bhutan), the BufferMint logo, and a bar chart, line chart, pie chart and flow diagram drawn in `prepare.mjs`, rendered 1200 px wide on white (librsvg via sharp).
  - **Scans (10):** uncompressed public-domain TIFF scans from Wikimedia Commons (`scans.json`: NARA and DPLA letters, a typed report, two newspaper pages, a 1799 manuscript, a book title page, a poster, an 1832 printed page, a Japanese title page), longest side capped at 3300 px (300 dpi Letter). 5 are 8-bit greyscale, 5 colour.
- **Encoders (`bench.mjs`):** sharp 0.35.5 on libvips 8.18.7: PNG = the smaller of libpng 1.6.58 (zlib-ng 2.3.3, level 9, with and without adaptive filtering) and OxiPNG (jSquash 2.3.0 WebAssembly, level 2, the build our free image tools run; `oxipng.mjs`); 256-colour PNG = libimagequant 2.4.1 at quality 100, dither 1.0, then the same OxiPNG pass; JPEG = mozjpeg (trellis, progressive) at q75, 85, 90 (our PNG to JPG converter's default) and 95 with 4:2:0 chroma, plus q85 at 4:4:4; WebP = libwebp 1.6.0 lossless (effort 6) and lossy q80.
- **Scoring:** each file decoded back to PNG and compared with its master by FFmpeg 8.0.1's `ssim` (all planes) and `psnr`. Size = file bytes. Run on the BufferMint VPS through `bin/heavy`, 2026-12-07. Data: `results.csv`, `results-q90.csv`, `results-oxipng.csv`; tables: `summary.txt` (`node analyze.mjs results*.csv`, tested by `analyze.test.mjs`).
- **Planned vs done:** the plan named oxipng and mozjpeg; maintained native oxipng wrappers weren't available, so OxiPNG ran as the WebAssembly build our tools ship, and mozjpeg through sharp's bundled build.

## Question
- **Reader:** someone choosing a format for an image: a screenshot to share or put in docs, a logo, a scanned form for an upload portal, a photo. Which gives the smaller file, and when does PNG win?
- **Keyword:** `png vs jpg file size` (Content studio: high, score 100, Google and Bing). Autosuggest shows these phrases are searched; it gives no monthly volume, so none is claimed.
- **Intent:** a rule by image type, with numbers.

## Sources
- https://www.w3.org/TR/png-3/ (W3C): PNG 3rd edition, Recommendation 24 June 2025; lossless ("reconstruction of the original data exactly"); compression method 0 is deflate (LZ77-derived); five row filters; indexed-colour images hold 1–256 palette entries.
- https://www.w3.org/Graphics/JPEG/itu-t81.pdf (ITU, CCITT T.81, approved 18 September 1992, identical to ISO/IEC 10918-1): the JPEG standard; defines lossy and lossless processes and per-component sampling factors (chroma subsampling).
- https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types (Mozilla, MDN): photos tolerate lossy compression; for screenshots, diagrams, logos and line art prefer lossless, because blurring and coloured fringes around text are very visible; prefer WebP/AVIF where possible.
- https://web.dev/articles/choose-the-right-image-format (Google, web.dev; Ilya Grigorik and Jeremy Wagner): puts "a photo, screenshot, or a similar image asset" under JPEG, lossy WebP or AVIF; PNG only for fine detail, at a "significantly higher file size".
- https://developers.google.com/speed/webp/docs/webp_lossless_alpha_study (Google): WebP lossless 42% smaller than libpng and 23% smaller than ZopfliPNG on a web corpus, default settings.
- https://developers.google.com/speed/webp/docs/webp_study (Google): lossy WebP 25–34% smaller than JPEG at equal SSIM on Kodak, Tecnick and a web crawl.
- https://github.com/mozilla/mozjpeg (Mozilla): mozjpeg improves JPEG compression with trellis quantisation and progressive scans while staying standard-compatible.
- https://sharp.pixelplumbing.com/api-output (sharp docs): `mozjpeg: true` turns on trellis quantisation, overshoot deringing, optimised scans and progressive with quantisation table 3; JPEG default chroma 4:2:0; PNG palette options (quality, effort, colours, dither).
- https://media.xiph.org/tearsofsteel/README.txt (Xiph.Org): Tears of Steel data, CC-BY 3.0.

## Disagreements
- **Screenshots:** MDN says lossless (PNG); web.dev groups screenshots with photos under JPEG. Our run: both half right. At q85 JPEG was smaller on 6 of 10 screenshots but visibly blurred text (SSIM 0.97–0.99); PNG was smaller than JPEG q95 on 9 of 10. A 256-colour PNG beat both on all 20 screenshots.
- **"Text means PNG":** common advice puts anything with text in PNG. Scanned pages are text but behave like photos: paper grain and scanner noise make lossless files 3.1–17× bigger than JPEG q85 (median 9×; figures from the final summary.txt, corrected by the review).
- **WebP savings:** Google's lossless study says 42% vs libpng on web images; ours was 45–52% smaller than our best PNG on screenshots and graphics (median per set), but only 18% on photos and 3% on scans; on screenshots it matched the 256-colour PNG's size with no loss at all.

## New angle
On all 30 screenshots and graphics, a 256-colour PNG was smaller than JPEG even at quality 75 (median about half of a quality-85 JPEG) while staying visually identical (SSIM ≥ 0.998), where plain lossless PNG against JPEG q85 was a coin toss (smaller on 14 of 30). Scanned text pages went the photo way: lossless PNG was 3–17× a quality-85 JPEG (median 9×), and even the 5 greyscale scans, which a 256-colour PNG stores losslessly, were still 3–7× larger as PNG than as JPEG.

## Outline
1. **Answer first:** the rule in four lines, with the numbers; the 256-colour PNG is the finding.
2. **Table:** median size per kind and format.
3. **Photos:** PNG 11–19× JPEG q85 (8.6–11.7× at our converter's q90), never smaller; PNG-8 doesn't save photos (banding, SSIM 0.86–0.97).
4. **Screenshots and graphics:** plain PNG vs JPEG q85 is a coin toss, and JPEG blurs and greys coloured text (crop figure); 256-colour PNG wins 30 of 30. Where it can fail: photos inside a screenshot, gradients.
5. **Scans:** text, but noise makes them photos; numbers; the exception (clean 1-bit scans aren't in our set).
6. **WebP:** lossless WebP halves PNG on screenshots; lossy WebP smaller still; support line (the only dated section).
7. **How we measured:** corpus, tools and versions, metric, caveats (SSIM on grainy film; libpng+OxiPNG level 2 isn't the best possible PNG; one machine's encoders).
8. **What to do:** short rule, with our tools linked.
9. Sources.
