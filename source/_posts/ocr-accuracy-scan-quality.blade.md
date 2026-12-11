---
featured_image: assets/img/uploads/ocr-accuracy-scan-quality-cover-ebd29e-1200.jpeg
featured_thumbnail: assets/img/uploads/ocr-accuracy-scan-quality-cover-ebd29e-600.jpeg
title: "OCR accuracy: 1,064 test runs show what really breaks it"
seo_description: "OCR accuracy, measured on 1,889 page images of known text: letter height in pixels, a 2° tilt and shadows decided the error rate; JPEG barely mattered."
keyword: ocr accuracy
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-11-19
extends: _layouts.post
---

We typeset 24 documents of known text, damaged them in controlled ways, and ran 1,889 page images through Tesseract, the open-source OCR engine our in-browser tools use. Then we scored every result against the original, character by character. Here is what decided OCR accuracy.

- **Resolution only matters up to a point, and that point is letter height in pixels, not dpi.** Once lowercase letters were about 8 pixels tall, prose came back with about 1 word in 100 wrong. Below 6 pixels it fell apart. Past 10 pixels, more resolution bought nothing.
- **A page tilted 2° lost 39% of its text.** It wasn't garbled; it was missing, with no warning. At 1° the error rate was still under 1%.
- **A shadow across the page caused 18% word errors** with Tesseract's default settings, and 0.7% with one setting changed.
- **JPEG compression barely mattered.** A 300 dpi page saved at JPEG quality 5, which looks awful, scored almost the same as the clean one.
- **A small image is better enlarged than relabelled.** Enlarging a 100 dpi image 2× before OCR cut its word errors tenfold. Telling Tesseract the same image was 300 dpi made its character errors 15 times worse.

## OCR accuracy on a good scan

On clean printed pages at 150 dpi or more, Tesseract got **0.12% of characters and 0.71% of words wrong** across our three prose texts, pooled over both fonts and all three sizes. That's about 1 character in 800, or 1 word in 140.

The two figures measure different things. The character error rate (CER) counts the letters you'd have to fix. The word error rate (WER) counts the words with any mistake in them, and it is the one you notice when you search the text. A single wrong letter makes a whole word wrong, so WER always runs higher.

Most of what was left was one font problem. With the serif font (metrics of Times New Roman), only 0.09% of words were wrong at 300 dpi. With the sans-serif (metrics of Arial) it was 1.2%, and 91 of the 107 words missing from the output were the word "I". Arial's capital I is a plain vertical stroke, and Tesseract read it as "|" or "l". If your documents are in Arial or Helvetica, search for "|" after OCR.

## Resolution: count pixels, not dpi

The usual advice is to scan at 300 dpi. The Tesseract docs say the engine "works best" at 300 dpi or more, and US federal rules for digitizing permanent paper records set a minimum of 300 ppi. That's safe advice, but the threshold we found depends on how tall the letters end up in pixels, and that depends on the font size as much as the scan resolution.

Word error rate on our prose texts (both fonts pooled):

| Scan resolution | 8 pt text | 10 pt text | 12 pt text |
|---|---|---|---|
| 72 dpi | 97.5% | 49.5% | 9.5% |
| 100 dpi | 19.1% | 3.2% | 1.6% |
| 150 dpi | 1.3% | 0.75% | 0.65% |
| 200 dpi | 0.72% | 0.65% | 0.60% |
| 300 dpi | 0.65% | 0.58% | 0.70% |

Sorted by the height of a lowercase "x" in pixels, the same results show a single threshold across fonts, sizes and resolutions:

| x-height | Word error rate |
|---|---|
| under 5 px | 84–99% |
| 5–6 px | 22% |
| 6–7 px | 5.9% |
| 7–8 px | 1.7% |
| 8–10 px | 1.3% |
| 10 px and over | 0.5–0.8% |

To check your own scan, zoom in until you can count pixels and measure a lowercase x. In 10 pt Times it is about 6 pixels at 100 dpi and 10 at 150 dpi. Below 8 pixels, scan again at a higher resolution or enlarge the image (see below). We found no penalty for letters that were too big. A 2018 test on Tesseract 4.0 by a member of its mailing list saw errors rise for large letters. On version 5.5, an x-height of up to 35 pixels (12 pt Arial at 400 dpi) scored the same as 10 pixels.

**Black-and-white scanning mode** needs more resolution. At 100 dpi, a black-and-white scan had 27% word errors against 8% for greyscale; at 150 dpi, 1.6% against 0.9%. At 300 dpi they were the same. The US federal digitization guidelines (FADGI) also ask for more resolution for black-and-white than for greyscale. If your scanner offers greyscale, use it.

## A tilted page loses text without telling you

At 300 dpi, tilting the page by 0.5° or 1° changed almost nothing (0.83% and 0.88% word errors). At 2° the word error rate jumped to 39%, at 3° to 55%, and at 5° to 81%.

When we opened the output, the text that came back was mostly right. The rest simply wasn't there. At 2° only 61% of the characters came out, at 3° 47%, and at 5° a quarter. Whole paragraphs, including the first one on a page, were dropped. Nothing in the output says anything is missing.

Running paragraphs suffered most. Our ledger text, with one short line per entry and space between entries, came through a 2° tilt with no errors at all. Long, closely spaced lines drift into each other as the page turns, and that seems to be where Tesseract's line finding loses them. The Tesseract docs warn that line segmentation gets "significantly" worse on skewed pages; we hadn't expected it to fail by dropping text.

So straighten every page before OCR, by eye if you have to. Our [Rotate Image](/tools/photo/rotate-image/) tool turns a photo by any angle, and [Scan to PDF](/tools/pdf/scan-to-pdf/) straightens phone photos of documents automatically.

## Shadows: change one setting

Phone photos and book scans often have a shadow on one side. We darkened one edge of each page to half brightness, fading to normal across the page.

| Thresholding method | Word errors, 300 dpi | Word errors, 150 dpi |
|---|---|---|
| Otsu (the default) | 17.6% | 28.0% |
| Adaptive Otsu | 35.2% | 13.8% |
| Sauvola | 0.72% | 0.82% |
| No shadow, default | 0.58% | 0.75% |

Tesseract's docs say its default, a single Otsu threshold for the whole page, can be "suboptimal" when the background is of uneven darkness. Version 5.0 added two methods that set the threshold locally, adaptive Otsu and Sauvola. On our pages, Sauvola removed almost all of the damage and cost nothing on pages without a shadow (0.78% against 0.75% at 150 dpi). On the command line it is `-c thresholding_method=2`.

We couldn't photograph printouts from a server, so curved pages, glare and perspective weren't tested. For phone photos, straightening the page and evening the light first (which [Scan to PDF](/tools/pdf/scan-to-pdf/) does) deals with the two problems we did measure, tilt and uneven light.

## What barely matters

- **JPEG quality.** At 300 dpi, quality 5 gave 0.72% word errors against 0.58% clean. At 150 dpi, quality 20 and up matched the clean scan (0.73–0.77% against 0.75%), quality 10 nearly doubled the word errors (1.3%) and quality 5 made them seven times worse (5.3%). For OCR, any JPEG quality from 20 up is plenty.
- **Mild blur.** A Gaussian blur with a sigma of 2 pixels on a 300 dpi page changed nothing; at sigma 3 word errors rose to 4.6%.
- **Light noise.** Light speckle did nothing at 300 dpi. Heavy noise did: 13% word errors at our middle level, and the page was unreadable at the strongest.
- **The language model.** The small "fast" English model that Linux distributions ship did better than the "best" model on 100 dpi pages (5.8% against 8.0% word errors) and slightly worse at 300 dpi (0.84% against 0.64%).

## Small images: enlarge them, don't relabel them

A screenshot or an image saved from the web often has text only a few pixels tall. Enlarging such images before OCR helped a lot:

| Original | As it is | Enlarged 2× | Enlarged 3× |
|---|---|---|---|
| 100 dpi | 8.0% | 0.77% | 0.74% |
| 72 dpi | 52% | 7.5% | 5.6% |
| 50 dpi | 99% | 52% | 44% |

(Word error rates on prose, enlarged with Lanczos resampling in FFmpeg.) A 2× enlargement made a 100 dpi image about as readable as a 200 dpi scan (0.77% against 0.66%). It can't recover detail that isn't there: 72 dpi stayed well behind a real 150 dpi scan, and 50 dpi stayed unusable. Our [Resize Image](/tools/photo/resize-image/) tool enlarges an image by percent in your browser (set 200%). It uses the browser's own high-quality smoothing rather than Lanczos, so its results may differ a little from ours.

**Don't just change the dpi number.** Telling Tesseract that a 100 dpi image is 300 dpi (`--dpi 300`) raised its character errors from 1.7% to 26% (word errors from 8.0% to 30%), and at 72 dpi from 33% to 80%. When an image has no dpi tag, leaving it out and letting Tesseract estimate gave fewer errors on prose at every resolution we tried (72, 100 and 150 dpi). Our [Image to Text](/tools/pdf/image-to-text/) tool enlarges any image under 2,400 pixels on its long side, up to 3×, before it runs Tesseract, so a 100 dpi page is read at about 300 dpi.

## Tables and forms: the layout step

Our fourth text was 60 ledger lines of dates, invoice numbers and amounts. Tesseract read the characters well, but in its default page layout mode it sometimes split the lines into two columns. It returned "U" from the start of a run of lines, then later "nit 132.39 Total 4,104.09" and the rest of each. That happened on 5 of the 18 ledger documents at 150 to 300 dpi, and put 11 to 19% of the ledger's words out of place at each of those resolutions. In the mode that treats the page as one block of text (`--psm 6`), all 18 came back with no errors at all. On prose the two modes scored the same. For receipts, invoices and anything in columns, single-block mode is the safer choice.

## How we measured

- **Texts:** three 1,000-word public-domain excerpts from Project Gutenberg (*Pride and Prejudice*, *Civil Disobedience*, *On the Origin of Species*) and 60 generated ledger lines.
- **Pages:** typeset with LibreOffice 26.2 in Liberation Serif and Liberation Sans at 8, 10 and 12 pt on US Letter: 24 PDFs, 43 pages. We rendered them in greyscale with Poppler at 50 to 400 dpi. Then FFmpeg 8.0.1 added tilt, blur, noise, shadow, the black-and-white threshold and enlargement, and Poppler saved the JPEG copies. Tilt, blur, JPEG, noise and shadow ran on the 10 pt pages at 150 and 300 dpi.
- **Engine:** Tesseract 5.5.0 with the English "best_int" model from tessdata 4.0.0, the same model file our [Image to Text](/tools/pdf/image-to-text/) and [OCR PDF](/tools/pdf/ocr-pdf/) tools run in the browser, and the default automatic layout mode. We ran the native engine for speed; the browser tools run the same model in tesseract.js 5.1.1, a WebAssembly build of Tesseract 5.
- **Scoring:** edit distance between the OCR text and the true text, in characters (CER) and in words (WER). Curly quotes, dashes and line breaks were folded first. The ISRI OCR evaluation tools count character accuracy the same way: their accuracy is 100% minus our CER. All 1,064 runs took 146 minutes of single-threaded Tesseract time, on our server, in late 2026.
- **Limits:** these are clean, digitally rendered pages, so a real scanner adds its own blur and noise on top. We tested one engine, English and printed text only, with no handwriting.

The scripts, texts, every OCR output and every row of results are in our [editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/ocr-accuracy-scan-quality).

## A checklist for fewer OCR errors

1. Lowercase letters at least 8 pixels tall: 150 dpi for 10 pt text, 200 for 8 pt, more for small print. Greyscale, not black-and-white.
2. Straighten the page to within 1°.
3. If there's a shadow, use Sauvola thresholding or even out the light first.
4. Enlarge small images 2× before OCR, and don't set a false dpi.
5. For tables and receipts, use single-block layout.
6. Any JPEG quality from 20 up is fine.

## Sources

- Tesseract OCR, [Improving the quality of the output](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html), Tesseract documentation.
- Tesseract OCR, [Traineddata files](https://tesseract-ocr.github.io/tessdoc/Data-Files.html), Tesseract documentation.
- Willus Dotkom, [Optimal image resolution (dpi/ppi) for Tesseract 4.0.0 and eng.traineddata?](https://www.mail-archive.com/tesseract-ocr@googlegroups.com/msg17203.html), tesseract-ocr mailing list, 29 December 2018, and [follow-up](https://www.mail-archive.com/tesseract-ocr@googlegroups.com/msg17212.html), 31 December 2018.
- Federal Agencies Digital Guidelines Initiative, [Content categories: textual and printed matter](https://www.digitizationguidelines.gov/guidelines/ccdo-subcat-T1.html).
- US Code of Federal Regulations, [36 CFR § 1236.50, digitizing permanent paper records](https://www.law.cornell.edu/cfr/text/36/1236.50), via Cornell Law School's Legal Information Institute.
- Eddie Antonio Santos, [ocreval: the ISRI Analytic Tools for OCR Evaluation, ported](https://github.com/eddieantonio/ocreval), GitHub.
- Project Gutenberg, [free ebooks](https://www.gutenberg.org/) (the source texts).
