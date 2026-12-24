# Fact-check: why-is-my-xlsx-or-docx-file-so-large

Review lane t-20261218-blog-post-review, 2026-12-24, a fresh session that didn't write the post. content-factcheck.json read first (its one blocker, the rezip.py link, resolves once the branch is on main). Every `ours:` row was checked against results.json/summary.json, and the review reran the experiment: flags.py (same tally), summarize.py (same summary from the writer's results), an independent rezip of all 303 files, and then officesize.py in full after fixing its rezip measure (the first run counted zip64 extras and data descriptors on every part, about 44 bytes each, so every saving was slightly understated). Every URL was fetched today; all answered 200 and say what the rows cite.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | Wikipedia: "is a zipped, XML-based file format" (opened 2026-12-24); also seen in every sample file |
| 2 | verified | manifest.json: 303 files; 67 xlsx per catalogue, docx ca 34 / uk 7 / au 61 |
| 3 | verified | flags.py rerun on the 303 files: tally xlsx super fast 183, normal+super fast 3, normal 15; docx super fast 102 (identical to flags.json) |
| 4 | verified | APPNOTE 4.4.4 line 800: "Super Fast (-es) compression option was used"; 00/01/10 normal, maximum, fast (opened 2026-12-24) |
| 5 | fixed | fixed: rerun after the review's measuring fix: 19.7%, 175 of 186 (was 19.3%, 172: zip64 extras and data descriptors counted per part); independent rezip.py-style rerun by the review gave the same 19.7% / 175 |
| 6 | verified | summary.json and the review's independent rerun: 15 files, 2.7%, 1 |
| 7 | fixed | fixed: 5.1%, 89 (was 4.9%, 76); independent rerun 5.1% / 89 |
| 8 | verified | summary.json empty_formatted_25pct: 7 files (unchanged by the rerun) |
| 9 | fixed | fixed: 66,968 bytes → "67 KB", 98.4%; wording: rows held a height or format-only cells (see 52) |
| 10 | verified | zipfile on au-xlsx-005: sheet1.xml file_size 77,704,712 (review rerun) |
| 11 | verified | manifest.json au-xlsx-005: data.gov.au asgs-sa4-2021-modified-monash-model-2023, CC BY |
| 12 | verified | summary.json docx files_500k_plus 13, main cause media 10 |
| 13 | fixed | fixed wording: "39 of them, photos and maps among them" (only two viewed); summary.json 52,114,124 → 15,998,250, 8 files |
| 14 | verified | summary.json share "pivot cache" 0.24 |
| 15 | fixed | fixed: 0.4%, the share of bytes (printer settings 0.38 + calc chain 0.02); the 0.5% was a fix saving inflated by ZIP overhead |
| 16 | verified | Wikipedia: Ecma December 2006, ISO/IEC 29500:2008 November 2008; Ecma page: ISO/IEC number 29500, 1st edition December 2006 (opened 2026-12-24) |
| 17 | verified | zipfile listings of sample files (au-xlsx-005, au-docx-031) show the part names |
| 18 | verified | summary.json bytes 81,150,924, median 53,090, 18 files ≥1 MB, 79.8% (unchanged) |
| 19 | fixed | fixed: table now has the data model row 2.4% (ca-xlsx-037 xl/model/item.data 1,933,312 bytes; it was filed under "other XML"), other XML 1.3%, everything else 4.1% incl. ZIP headers; recomputed from results.json by_category |
| 20 | verified | summary.json main_cause_500k_plus sheet data 20 of 22 (the 22nd and 21st: media, data model) |
| 21 | verified | flags.py rerun tally (as 3) |
| 22 | verified | zlib manual: "1 gives best speed, 9 gives best compression, 0 gives no compression at all" (opened 2026-12-24) |
| 23 | fixed | fixed: 16.6% of bytes, median 17.7% (were 16.2%, 15.8%) |
| 24 | fixed | fixed: median document 15.0% (was 12.4%) |
| 25 | fixed | fixed: 14.2% (was 13.9%); zlib manual "equivalent to level 6" (opened 2026-12-24) |
| 26 | verified | review rezipped au-xlsx-018, au-docx-027 and ca-xlsx-041 with rezip.py: every part byte-identical, testzip clean, flags reset to 0 |
| 27 | verified | results.json rerun: 11 files with level 6 smaller, worst 12.2% ("up to 12%"), level 9 1.4% smaller over the sample |
| 28 | verified | summary.json empty files_10pct 22, 25%+ 7 (unchanged) |
| 29 | verified | summary.json sheets 795, sheets_range_10x_data 62 |
| 30 | verified | docx4java dimension: "specifies the used range of the worksheet" (opened 2026-12-24) |
| 31 | verified | docx4java c: "The index of this cell's style. Style records are stored in the Styles Part." (opened 2026-12-24) |
| 32 | verified | summary.json xlsx.styles 14,908/2,178/1,976/1,334, 77.8/60.4/28.9/31.9%; docx4java cellStyles "contains the named cell styles" (opened 2026-12-24) |
| 33 | verified | results.json au-xlsx-008: 136,490 bytes, cell_formats_used 227 |
| 34 | verified | docx4java externalBook: "Cached Worksheet Data" (opened 2026-12-24) |
| 35 | verified | summary.json cache_heavy 79.4, 77.2, 76.3, 46.8, 29.3 |
| 36 | verified | summary.json docx median 34,901 bytes, text_chars_median 4,794 |
| 37 | verified | results.json rerun: 18 of 170 over 300 ppi; max 3,270 (ca-docx-004, shown 0.12 in); cropped pictures now sized whole (one example, au-docx-031, fell 908 → 409 ppi, still >300) |
| 38 | verified | summary.json docx images files_10pct 14 (unchanged by the rerun) |
| 39 | verified | our png-vs-jpg post's measurements (live at /articles/png-vs-jpg-file-size, 200) |
| 40 | verified | results.json uk-docx-001: 49,388,426 bytes; zipfile: 41 media parts, 30 PNG; 45,558,614 → 12,325,473 |
| 41 | verified | zipfile on au-docx-031: font1.odttf 776,937 + font2.odttf 762,303 bytes; file 1,936,082 |
| 42 | fixed | fixed: "about 17%" (median 17.7%); heading likewise |
| 43 | verified | buffermint.com/tools/files/excel-to-csv/ 200; client-side like every /tools page |
| 44 | verified | manifest.json: 1 "over 50 MB", 164,793,283 bytes; CKAN API guide package_search (opened 2026-12-24) |
| 45 | verified | claimed versions as recorded by the writer on the VPS 2026-12-18; Pillow 13 in /home/agent/officestudy-venv ran the review's tests |
| 46 | verified | summary.json libreoffice_resave unchanged: xlsx 200/177/18.8%/14 grew, uk-xlsx-010 over 180 s; docx 102/95/37.5% |
| 47 | verified | writer's re-save check recorded in claims (au-docx-031 367,080 bytes, no word/fonts; au-xlsx-028 cache 0 cells); not rerun (LibreOffice re-save output not kept), consistent with resave.json sizes |
| 48 | fixed | fixed: 0.4% (as 15) |
| 49 | fixed | fixed: table 19.7%/175, 2.7%/1, 5.1%/89 (as 5–7) |
| 50 | verified | as 28–29 |
| 51 | verified | as 9, 11 |
| 52 | fixed | fixed: review counted the sheet XML: rows above 303 are 986,756 self-closing and 61,516 with format-only cells (430,802 cells); the post said all 1,048,272 were empty but for a height |
| 53 | fixed | fixed: as 13 and 15 |
| 54 | verified | added by the review: buffermint-tools src/files/unzip.html lists kb(e.size), the unpacked size, unsorted; post now says to look for the biggest parts and that XML packs much smaller |
| 55 | verified | added by the review: manifest.json 22 ca "unknown url type" rejections; disclosed in How we measured |
| 56 | verified | added by the review: results.json ca-xlsx-037 xl/model/item.data 1,933,312 bytes, share 2.4% |

Copy check: distinctive sentences searched (e.g. "PNG is lossless, which is right for screenshots and diagrams and wasteful for photographs"): no match; the rest of the text describes our own data.

## Editor

Read as someone whose spreadsheet is suddenly far too big. The finding (fast ZIP compression, not formatting, is the commonest waste; formatting is rare but enormous) is real, our own, and not on the ranking pages; the post isn't generic or padded, holds to the neutral-copy rule (no program brands beyond LibreOffice, which we tested; only live /tools links) and keeps the dated details (versions, sample date) in How we measured. Changes:
- Date 2026-11-26 → 2026-12-24, the merge day (the sample was drawn 18 December, so the old date preceded its own research).
- All rezip numbers from the corrected rerun (16.6% / median 17.7%; super fast 19.7%, 175; documents 5.1%, 89, median 15.0%; level 6 14.2%; worst file 67 KB); heading, description and step 7 now "about 17%".
- The worst file's rows described as they are (61,516 rows of format-only cells, 986,756 with only a height).
- Lead bullet on pictures no longer says all 39 PNGs were photos or maps; the 0.4% for thumbnails/printer settings/calc chain is now a share of bytes like the 0.2% beside it.
- Share table: the packed data model (2.4%, one file) split out of "other XML"; ZIP headers named in "everything else".
- Unzip advice matches the tool (it lists unpacked sizes and doesn't sort); method states the 22 Canadian portal-hosted files the sampler skipped.
