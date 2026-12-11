# Fact-check: OCR accuracy (topic 52)

Review lane t-20261211-blog-post-review, 2026-12-11. `content-factcheck.json` read first (1 blocker, 1 warning, 28 sourced after the rerun): the blocker is Content studio reading "4,104.09" as "4,104" (row 44 verifies the figure); the warning is our GitHub editorial folder, unreadable to its fetcher.

## The experiment, rerun
- Every saved OCR output (`ocr-text.tar.gz`, 1,064 files) rescored with `score.mjs`: 1,064 of 1,064 rows match `results.csv` to 5 decimals. Every derived figure in the post (pooled rates, x-heights, characters kept under tilt, the 91 "I" words, the 5 split ledgers) recomputed from those files.
- From scratch in a scratch copy: `node ocr.mjs prepare` (24 PDFs, text verified, `numbers.txt` byte-identical), then 9 runs through Tesseract 5.5.0 with the same model (sha256 matches the tools' file): skew2-300 ×2, dpitag300-100, shadow Otsu and Sauvola, gray-300 ×2, psm6-300 ledger, up2-100. All 9 rows identical to the lane's.

## Claims
| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | results.csv: 1,064 rows, pages sum 1,889; docs() = 4 texts × 2 fonts × 3 sizes |
| 2 | verified | tesseract-ocr is the Apache-2.0 engine; buffermint-tools src/pdf/ocr.html loads tesseract.js 5.1.1 from assets/vendor |
| 3 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 4 | verified | recomputed: prose characters out/in at skew2-300 = 0.612 |
| 5 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 6 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 7 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 8 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 9 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 10 | verified | recomputed from results.csv: prose, gray ≥150 dpi, 72 rows, pooled CER 0.125%, WER 0.713% |
| 11 | verified | 1/0.00125 = 803; 1/0.00713 = 140 |
| 12 | verified | recomputed: serif 300 dpi WER 0.089%, sans 1.20%; Liberation fonts are metric-compatible with Times New Roman and Arial |
| 13 | verified | recomputed multiset diff of gray-300 sans prose: 107 missing, 91 are "I" |
| 14 | verified | ImproveQuality page: "Tesseract works best on images which have a DPI of at least 300 dpi" (opened 2026-12-11) |
| 15 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 16 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 17 | verified | results.csv xheight_px: serif 10 pt 6.37 px at 100 dpi, 9.56 at 150 |
| 18 | verified | msg17203 (Willus Dotkom, 29 Dec 2018, v4.0.0): "the most common errors when the letter height got too large…", "there is an optimum letter size" (opened 2026-12-11) |
| 19 | verified | max xheight_px 35.22 (sans 12 pt 400 dpi); 30–99 px bin 0.70% WER vs 10–12 px 0.70% |
| 20 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 21 | verified | FADGI T.1: 1-bit 600 ppi vs 8-bit 400 ppi for 1.0 mm characters; alternates 300 ppi at 2.0 mm (1-bit) vs 1.5 mm (8-bit) (opened 2026-12-11) |
| 22 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 23 | verified | recomputed: 0.612, 0.465, 0.244 |
| 24 | verified | ocr/skew2-300/novel-serif-10.txt starts at “My dear Mr. Bennet,”; texts/novel.txt starts with two earlier paragraphs |
| 25 | verified | results.csv skew2-300 numbers-serif-10 and numbers-sans-10: CER 0, WER 0 |
| 26 | verified | ImproveQuality: "The quality of Tesseract’s line segmentation reduces significantly if a page is too skewed" (opened 2026-12-11) |
| 27 | verified | buffermint-tools src/photo/_tools.json rotate-image "any angle up to 45°"; scan-to-pdf finds edges automatically and straightens perspective, "evens out shadows" (src/pdf/scan-to-pdf.html) |
| 28 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 29 | verified | ImproveQuality: "the result can be suboptimal, particularly if the page background is of uneven darkness" (opened 2026-12-11) |
| 30 | verified | ImproveQuality: "Tesseract 5.0.0 added two new Leptonica based binarization methods: Adaptive Otsu and Sauvola" (opened 2026-12-11) |
| 31 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 32 | verified | tesseract 5.5.0 --print-parameters: "thresholding_method 0 … 0 = Otsu, 1 = LeptonicaOtsu, 2 = Sauvola" |
| 33 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 34 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 35 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 36 | verified | summary.txt 5.78 vs 7.97, 0.84 vs 0.64; Data-Files: "Most users will want tessdata_fast and that is what will be shipped as part of Linux distributions" (opened 2026-12-11) |
| 37 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 38 | fixed | post said "as readable as a 200 dpi scan"; now "about as readable … (0.77% against 0.66%)": 0.77 sits between 150 dpi (0.91) and 200 dpi (0.66) |
| 39 | verified | resize-image.html: percent mode; src/assets/resample.js: Lanczos3 for downscaling, "Upscaling … uses the browser's own smoothing" |
| 40 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 41 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 42 | fixed | post said "Our own OCR tools currently set 300, and we've filed that for a fix": misleading (ocr.html:124–129 enlarges images under 2,400 px up to 3× first, PDFs render at 300 dpi at line 190, so the tag is roughly right) and no task was filed. Now states what the tool does |
| 43 | verified | recomputed: PSM 3 ledger docs with WER > 5% at 150–300 dpi = 5 (gray-150 ×2, gray-200 ×1, gray-300 ×2); pooled WER 10.6/12.2/18.8%; PSM 6 all 18 at 0; rerun psm6-300 numbers-serif-10 from scratch: 0 |
| 44 | verified | ocr/gray-300/numbers-serif-10.txt contains "Qty 31 U" and "nit 132.39 Total 4,104.09 Ref 139284"; rerun from scratch gives the same row |
| 45 | verified | texts/ match the Gutenberg texts of post 48 (how-many-pages-is-1000-words/texts); ebooks 1342, 71, 1228 |
| 46 | verified | soffice --version 26.2.6.3; gray-300 page counts sum to 43; prepare rerun in a scratch copy: 24 PDFs, text verified |
| 47 | fixed | post said FFmpeg added the JPEG damage; JPEG copies come from pdftoppm -jpeg (ocr.mjs renderPages). Wording fixed; ffmpeg 8.0.1, pdftoppm 26.01.0 confirmed |
| 48 | fixed | "Damage ran on the 10 pt pages" followed a list that included black-and-white and enlargement (all 24 docs); now names tilt, blur, JPEG, noise and shadow only (conditions() in ocr.mjs) |
| 49 | verified | sha256 of the unzipped buffermint-tools tessdata-4.0.0_best_int/eng.traineddata.gz = the run's file (5dc5d8d6…); tesseract 5.5.0 |
| 50 | verified | buffermint-tools src/assets/vendor/tesseract.js-5.1.1; tesseract.js wraps a WebAssembly port of Tesseract |
| 51 | verified | ocreval: "a modern port of the ISRI Analytic Tools for OCR Evaluation" (opened 2026-12-11); character accuracy = (n − errors)/n, errors = edit distance, so 1 − CER |
| 52 | fixed | "146 CPU-minutes" was the summed wall time of single-threaded tesseract calls (ocr.mjs ocrOne, hrtime); now "146 minutes of single-threaded Tesseract time" |
| 53 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 54 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 55 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 56 | verified | as rows 12–13, recomputed |
| 57 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 58 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 59 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 60 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 61 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 62 | verified | summary.txt row as quoted; rescored from ocr-text.tar.gz with score.mjs (1,064 of 1,064 rows match results.csv); summary.txt regenerates from results.csv |
| 63 | verified | percent mode scales by the percentage; the claims note on the "Don't enlarge" option corrected (it applies to long-edge mode only) |
| 64 | verified | as row 44 |
| 65 | fixed | as row 52; run 2026-12-11 |
| 66 | verified | added by review: 36 CFR 1236.50(d) "produce image files at a minimum of 300 ppi sized to the source document" (opened 2026-12-11); the post's Sources listed it without a sentence citing it |

## Copying
Searched three distinctive sentences ("Arial's capital I is a plain vertical stroke", "Long, closely spaced lines drift into each other as the page turns", "A small image is better enlarged than relabelled"): no matches. Quotes from the Tesseract docs are under 25 words, attributed and in Sources.

## Editor
Read as someone whose OCR output has errors and wants to know whether the scan is to blame.
- **New angle is real:** the post gives the error rate per change and the letter-height threshold in pixels, from 1,064 runs we published. The ranking pages say "300 dpi" and list fixes without numbers. The silent text loss at a 2° tilt and the Otsu vs Sauvola result on a shadow are findings a reader can act on today.
- **Not generic or padded:** each section is one finding with its table; the "What barely matters" list saves readers effort rather than listing tips; the checklist turns the findings into six actions with the numbers attached. Nothing to cut.
- **Changes:** (1) the sentence about our OCR tools said they mislabel images and that a fix was "filed"; the tool enlarges small images first, so that was misleading and the promise untrue: now it says what the tool does. (2) "as readable as a 200 dpi scan" made precise. (3) Method: JPEG came from Poppler, not FFmpeg, and the "10 pt at 150/300 dpi" sentence now names only the damage types it covers. (4) "CPU-minutes" → "minutes of single-threaded Tesseract time" (it was measured as wall time). (5) The CFR source was listed but cited nowhere: one clause added where the post discusses the 300 dpi advice.
- **Public copy:** neutral; links only to live /tools pages (Rotate Image, Scan to PDF, Resize Image, Image to Text, OCR PDF) where they help; no funnel, no unreleased products, no competitor named.
- **Dates:** dated 2026-11-19, backdated as earlier posts were (12-11 is 1 day after 12-10, 12-12 is in the future; the owner accepted backdates on topics 20 and 53). The text says only "late 2026" for the run, and the version-bound part (engine, model) sits in How we measured.
