---
featured_image: assets/img/uploads/png-vs-jpg-file-size-cover-fe6e81-1200.jpeg
featured_thumbnail: assets/img/uploads/png-vs-jpg-file-size-cover-fe6e81-600.jpeg
title: "PNG vs JPG file size: 40 images measured in 4 kinds"
seo_description: "PNG vs JPG file size, measured: photos were 14x bigger as PNG, screenshots a coin toss, and a 256-colour PNG beat JPEG on every screenshot and graphic."
keyword: png vs jpg file size
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-07
extends: _layouts.post
---

The usual rule is photos as JPG, screenshots and graphics as PNG. We saved 40 images both ways and measured the PNG vs JPG file size of each. The rule was right about photos, a coin toss for screenshots and graphics, and wrong about scanned documents.

- **Photos:** PNG was **11 to 19 times** the size of a quality-85 JPEG, median 14×. It was never smaller, even against JPEG at quality 95.

- **Screenshots and flat graphics:** a coin toss. A lossless PNG was smaller than the quality-85 JPEG on 14 of 30 (10 web pages, each captured at two pixel densities, and 10 graphics), but the JPEG blurred the edges of the text and greyed out coloured text.

- **The winner for screenshots and graphics was neither:** a PNG cut to **256 colours** was smaller than the JPEG on all 30, even at JPEG quality 75. It was about half the size of the quality-85 JPEG and looked the same as the original (SSIM 0.998 or higher, where 1 means identical).

- **Scanned documents** behave like photos, even though they're text: PNG was **3 to 17 times** the JPEG.

Here are the median sizes for each kind of image. All files are from the same masters, and 1 KB = 1,024 bytes.

| Format | Photo (4.4 MP) | Screenshot (1440 × 900) | Graphic (≈1 MP) | Scan (≈7.7 MP) |
|---|---|---|---|---|
| PNG (lossless) | 5.07 MB | 125 KB | 26 KB | 4.73 MB |
| PNG, 256 colours | 1.62 MB | **64 KB** | **12 KB** | 2.79 MB |
| JPEG, quality 75 | 231 KB | 87 KB | 19 KB | 315 KB |
| JPEG, quality 85 | **354 KB** | 115 KB | 24 KB | **480 KB** |
| JPEG, quality 95 | 816 KB | 184 KB | 36 KB | 1.01 MB |

## PNG vs JPG file size for photos: PNG is 14 times bigger

Our ten photos were frames of live-action camera footage from an open short film, cropped to 3:2 at 2571 × 1714 pixels. Saved losslessly as PNG, the median frame took 5.07 MB. As a quality-85 JPEG it took 354 KB. The ratio ran from 11× to 19×. Lossless compression has to store every speck of film grain exactly, and grain is close to random.

At quality 90, the default in our [PNG to JPG converter](/tools/photo/png-to-jpg/), PNG was 8.6 to 11.7 times the JPEG. Even at quality 95 it was about 6 times. Cutting the photo to 256 colours doesn't rescue PNG either: the files were still 3 to 8 times the JPEG, and SSIM fell as low as 0.86.

For a photo, the answer to "is PNG or JPG smaller" is always JPG, usually by an order of magnitude.

## Screenshots and graphics: the 256-colour PNG wins

Our ten screenshots were text-heavy web pages captured at 1440 × 900. We captured the same ten again at double pixel density, as a laptop with a high-resolution screen saves them. The ten graphics were five flags, our logo, three charts and a flow diagram, each rendered 1200 pixels wide.

Against a quality-85 JPEG, a lossless PNG won on 4 of 10 screenshots, 6 of 10 double-density screenshots and 4 of 10 graphics. The median PNG was 10% bigger at normal density and about the same size at double density. If file size were the only thing that mattered, it would be a coin toss.

It isn't, though, because the JPEG damages exactly what a screenshot is for:

![Three enlarged crops of the same tool card from a screenshot: lossless PNG and 256-colour PNG look identical with teal text, the quality 85 JPEG is softer and its teal text has turned grey](/assets/img/uploads/png-vs-jpg-file-size-text-compare.png)

JPEG stores colour at half the resolution of brightness in each direction (chroma subsampling, 4:2:0). On thin coloured strokes, the colour bleeds into the white around it. In the crop, the teal text turns greyish and every letter gets a soft halo. This screenshot was 80 KB as PNG, 110 KB as a quality-85 JPEG, and **42 KB** as a 256-colour PNG.

Screenshots and flat graphics use far fewer colours than photos. Ours had 54 to 33,733 distinct colours, most of them the in-between shades of anti-aliased edges, against 94,000 to 849,000 in the photos.

A palette of 256 covers them with almost no visible change. The 256-colour PNG was the smallest PNG or JPEG file on all 30 (on the Japanese flag it tied with the lossless PNG, which OxiPNG had already turned into a palette image). It beat JPEG at quality 75, a setting with visible artefacts, on every one. Its lowest SSIM was 0.9985. The quality-85 JPEGs scored 0.954 to 0.997, lowest on the Nepal flag and our logo, where saturated colours meet white.

The exception is a screenshot that is mostly photo, such as a photo gallery or a video frame. A 256-colour palette costs a photo visible quality, so treat that one as a photo.

## Scans: text that behaves like a photo

"Anything with text should be PNG" is common advice, and scans break it. We took ten public-domain scans from archives: typed reports, handwritten letter drafts, newspaper pages and a newspaper layout sheet, a 1799 manuscript, and printed book pages. Lossless PNG was 3.1 to 17 times the size of a quality-85 JPEG, median 9×.

The reason is the paper. A scan records paper grain, toner speckle and scanner noise, so to a compressor it looks like a photograph with letters on it. Five of our scans were greyscale, so a 256-colour PNG stored them losslessly, and they were still 3 to 7 times the JPEG. On an enlarged crop of typed text from one of them, the quality-85 JPEG smoothed the speckle in the paper, and the letters stayed sharp.

So if an upload portal wants a scanned form under a size limit, save it as JPEG. Our [guide to compressing a PDF to 100 KB](/articles/compress-pdf-to-100kb) covers the same trade-off inside a PDF.

## What about WebP?

WebP, which [every current browser supports](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types) as of December 2026, has a lossless mode that was **45 to 52% smaller** than our best PNG on screenshots and graphics. That made it about the same size as the 256-colour PNG, with no loss at all. On photos and scans it saved only 18% and 3%, because noise is just as hard to store losslessly in any format. [Google's own study](https://developers.google.com/speed/webp/docs/webp_lossless_alpha_study) found lossless WebP 42% smaller than libpng on web images, which is close to what we saw on screenshots and graphics.

Lossy WebP at quality 80 was 30 to 52% smaller than a quality-85 JPEG (median per kind), but it scored lower SSIM than the JPEG on the graphics. Quality numbers don't carry across formats, so compare at equal quality. When we did that on our own site's photos in our [WebP and AVIF test](/articles/webp-avif-real-site-lcp), WebP saved 16.6% of the bytes, less than the 25 to 34% in [Google's study](https://developers.google.com/speed/webp/docs/webp_study).

## How we measured

- **Images (40, plus the 10 screenshots again at double density):** 10 frames of *Tears of Steel* (Blender Foundation, CC-BY 3.0), from the 16-bit TIFF masters on media.xiph.org; 10 web pages captured in Chromium at 1440 × 900; 5 public-domain flags from Wikimedia Commons, our logo, and 4 charts and diagrams we drew; 10 uncompressed public-domain TIFF scans from Wikimedia Commons, capped at 3300 pixels on the long side (300 dpi for a Letter page). Each one became an 8-bit lossless master.

- **Encoders:** sharp 0.35.5 (libvips 8.18.7). PNG was the smaller of libpng 1.6.58 at compression level 9 and the same pixels passed through OxiPNG (the WebAssembly build our image tools run, level 2). The 256-colour PNG used libimagequant 2.4.1 with dithering, then OxiPNG. JPEG used mozjpeg at qualities 75, 85, 90 and 95, with 4:2:0 chroma. WebP used libwebp 1.6.0.

- **Scoring:** we decoded every file and compared it with its master using FFmpeg 8.0.1's SSIM and PSNR filters. We ran it on 7 December 2026.

- **Limits:** SSIM is a rough guide, not an eye test. Our photos are grainy film frames, which JPEG smooths away, and they scored a median 0.95 at quality 85; a cleaner phone photo may score higher at the same setting. A slower PNG optimiser can shave a few more percent off the lossless PNGs, but it couldn't close a gap of 10 times or more.

The scripts, the list of every image and its source, and every row of results are in our [editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/png-vs-jpg-file-size).

## Which to use

- **Photo:** JPEG at quality 80 to 90, or lossy WebP. Never PNG unless you need lossless editing.
- **Screenshot, chart, logo, diagram:** PNG cut to 256 colours, or lossless WebP. A plain PNG is fine but often twice the size. Avoid JPEG for anything with small or coloured text.
- **Scan:** JPEG at quality 85 or so.
- **Transparency:** only PNG and WebP keep it. JPEG has no transparency, so it fills transparent areas with a solid colour.

Our [Compress PNG](/tools/photo/compress-png/) tool makes the 256-colour version in your browser. It uses its own median-cut palette rather than the libimagequant one we tested, so its sizes will differ a little. [PNG to WebP](/tools/photo/png-to-webp/) and [PNG to JPG](/tools/photo/png-to-jpg/) do the other two conversions, and nothing is uploaded.

## Sources

- W3C, [Portable Network Graphics (PNG) Specification, Third Edition](https://www.w3.org/TR/png-3/), Recommendation, 24 June 2025.
- ITU (CCITT), [Recommendation T.81: Digital compression and coding of continuous-tone still images](https://www.w3.org/Graphics/JPEG/itu-t81.pdf), September 1992 (also ISO/IEC 10918-1).
- Mozilla, [Image file type and format guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types), MDN.
- Ilya Grigorik and Jeremy Wagner, [Choose the right image format](https://web.dev/articles/choose-the-right-image-format), web.dev.
- Google, [Lossless and transparency encoding in WebP](https://developers.google.com/speed/webp/docs/webp_lossless_alpha_study) and [WebP compression study](https://developers.google.com/speed/webp/docs/webp_study).
- Mozilla, [mozjpeg](https://github.com/mozilla/mozjpeg), GitHub.
- sharp, [Output options](https://sharp.pixelplumbing.com/api-output).
- Xiph.Org, [Tears of Steel data and licence](https://media.xiph.org/tearsofsteel/README.txt).
