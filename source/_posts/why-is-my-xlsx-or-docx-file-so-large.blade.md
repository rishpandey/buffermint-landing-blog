---
featured_image: assets/img/uploads/why-is-my-xlsx-or-docx-file-so-large-cover-870e0d-1200.jpeg
featured_thumbnail: assets/img/uploads/why-is-my-xlsx-or-docx-file-so-large-cover-870e0d-600.jpeg
title: "Why is my .xlsx or .docx file so large? We unzipped 303"
seo_description: "Why is my .xlsx or .docx file so large? We took apart 303 files: most spreadsheets were saved with fast ZIP compression and shrank 17% just by rezipping."
keyword: why is my .xlsx or .docx file so large
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-24
extends: _layouts.post
---

Why is my .xlsx or .docx file so large? Usually not for the reason the advice pages give first. An .xlsx or .docx file is a ZIP archive of XML files and pictures, so you can open it and weigh every part.

We did that for 303 real files, 201 spreadsheets and 102 documents drawn at random from the open-data catalogues of Canada, the UK and Australia, and then applied each common fix to a copy to see what it saved.

- **The most common waste is the ZIP compression itself.** 186 of the 201 spreadsheets, and all 102 documents, record in their ZIP headers that they were packed with the "super fast" option. Rezipping those spreadsheets at full compression, with every part left byte for byte the same, made 175 of the 186 at least 10% smaller, 20% of their bytes in all.
- **Leftover formatting is rare, but it does the most damage.** It took a quarter or more of the file in 7 of the 201 spreadsheets. In the worst, a sheet of 2,074 values ran on for a million more rows that held nothing but a row height or an empty formatted cell, and removing them and rezipping took the file from 4.3 MB to 67 KB.
- **In documents, the bytes are pictures.** Pictures were the largest part in 10 of the 13 documents of 500 KB or more. Large pictures saved as PNG did most of the damage: 39 of them, photos and maps among them, held 52 MB that would be 16 MB as JPEG.
- **Several of the usual suspects barely showed up.** Pivot table caches were 0.2% of all spreadsheet bytes, and thumbnails, printer settings and the calculation chain together 0.4%.

## Why is my .xlsx or .docx file so large? Look inside it

Both formats are Office Open XML, standardised as ECMA-376 in 2006 and as ISO/IEC 29500 in 2008. The file is a ZIP package. In a spreadsheet, each sheet is an XML part (`xl/worksheets/sheet1.xml`), text that repeats across cells sits once in `xl/sharedStrings.xml`, the formats are in `xl/styles.xml`, and pictures sit in `xl/media/`. A document keeps its text in `word/document.xml` and its pictures in `word/media/`.

You can see this in your own file. Rename a copy from `.xlsx` to `.zip` and open it in any ZIP program, or drop it into our [Unzip tool](/tools/files/unzip/), and look for the biggest parts. Those tools show each part unpacked, and XML shrinks to a fraction of that inside the file while pictures barely shrink, so a big XML part counts for less than it looks next to a picture. The biggest part still points to the cause.

## Where a spreadsheet's bytes go

The 201 spreadsheets came to 81 MB. Most were small, with a median of 53 KB, and the 18 files of 1 MB or more held 80% of the bytes. Here is where those bytes were, by the compressed size each kind of part takes inside the files:

| Part of the file | Share of all spreadsheet bytes |
|---|---|
| Sheet data (the cells) | 85.6% |
| Shared strings (repeated text) | 2.8% |
| A data model (a packed copy of source data, in one file) | 2.4% |
| Pictures | 2.4% |
| Other small XML parts (relationships, properties, sheet settings) | 1.3% |
| Cached copies of linked workbooks | 0.7% |
| Styles | 0.7% |
| Everything else, ZIP headers included | 4.1% |

In 20 of the 22 spreadsheets of 500 KB or more, the cells were the biggest part. That sounds like "the file is big because the data is big", and often it is. The question is how much of those cell bytes the file really needs.

## Fast ZIP compression wastes about 17% of a typical spreadsheet

A ZIP header records the deflate option each part was packed with, and the ZIP specification lists four: normal, maximum, fast and super fast. 183 of our spreadsheets used super fast for every compressed part, 3 more for some parts, and 15 used normal. All 102 documents used super fast.

To see what that costs, we repacked every file with Python's `zipfile` at deflate level 9 (zlib's "best compression"), leaving every part exactly as it was. The table shows what that saved:

| Group | Files | Bytes saved by rezipping | Files at least 10% smaller |
|---|---|---|---|
| Spreadsheets marked super fast | 186 | 19.7% | 175 |
| Spreadsheets marked normal | 15 | 2.7% | 1 |
| Documents (all super fast) | 102 | 5.1% | 89 |

For the whole spreadsheet sample, that is 16.6% of all bytes, and the median file shrank 17.7%. Documents gained less in total because most of their bytes are pictures, which are already compressed; the median document still shrank 15.0%. Even zlib's default level 6 recovered most of it (14.2% of spreadsheet bytes), so the gap comes from the speed setting the files were written with, not from some exotic compressor.

Rezipping changes nothing in the document. We checked two files from the sample: every part came out byte-identical, and LibreOffice's export of the original and of the rezipped copy matched exactly.

Our script is [`rezip.py`](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/why-is-my-xlsx-or-docx-file-so-large/rezip.py), a few lines of Python: `python3 rezip.py report.xlsx report-smaller.xlsx`. Any ZIP program at its highest deflate setting does the same if you keep the part names; rename the result back to `.xlsx` or `.docx`. Do it last, because saving the file again in an office program packs it again.

Level 9 isn't always the smallest on very repetitive XML: in 11 of the 303 files level 6 came out smaller, by up to 12%. Across the whole sample level 9 was 1.4% smaller than level 6, so it is the sensible default.

## The rare files where formatting is the problem

Advice pages put "excess formatting" first. In our sample it mattered in few files, but in those it was enormous. We removed every cell and row that held nothing but a format, which is close to what clearing the formats below and to the right of your data does, and measured the file again on top of the rezip.

That took at least 10% off 22 of the 201 spreadsheets and at least a quarter off 7. 62 of the 795 sheets declared a used range (the `dimension` the format records for each sheet) at least 10 times larger than the cells that held data.

The worst was a 4.3 MB Australian classification table with 2,074 values in 303 rows. Its sheet ran to row 1,048,575. Of the 1,048,272 rows below the data, 61,516 held 430,802 cells with a format and nothing else, and the other 986,756 were empty except for a row height. Unzipped, the sheet was 78 MB of XML. Without those rows and cells, and rezipped, the file was 67 KB, 98% smaller.

Formatting can also pile up as styles rather than cells. A cell points to its format by number, and the format list sits in the styles part. Four spreadsheets carried between 1,334 and 14,908 named cell styles, which made up 29% to 78% of each file. In the 14,908-style file, a 136 KB budget table, the styles were 78% of the file, while its sheets used only 227 cell formats.

Links to other workbooks were the other big case. A linked workbook keeps a cache of the linked sheets' values (the format calls it "Cached Worksheet Data"). In 5 spreadsheets those copies were a quarter or more of the file, and in three of them, 76% to 79%. If the links don't need to update any more, replace them with values.

## Why a document is large: pictures, and how they were saved

The 102 documents were smaller, with a median size of 35 KB and a median of 4,794 characters of text. Pictures were the largest part in 10 of the 13 documents of 500 KB or more.

The size of a picture depends on two things: its pixel count and the format it was saved in. On pixel count, 18 of the 170 placed pictures we could measure were stored at more than 300 pixels per inch at the size they appear on the page, up to 3,270 for an icon shown an eighth of an inch wide. When we downscaled each picture to 220 pixels per inch at its printed size and re-saved it in its own format, 14 of the 102 documents got at least 10% smaller.

The format mattered more. PNG is lossless, which is right for screenshots and diagrams and wasteful for photographs. We found 39 opaque PNG pictures of 100 KB or more in 8 documents. Together they were 52.1 MB; saved as JPEG at quality 85 they were 16.0 MB. Most of that was one 49 MB marine survey report, 30 of whose pictures, seabed photos and shaded survey maps among them, were PNG: 45.6 MB as PNG, 12.3 MB as JPEG. Our [PNG vs JPG measurements](/articles/png-vs-jpg-file-size) show the same gap on photos.

The odd one out was fonts. One 1.9 MB fact sheet embedded two font files, 1.5 MB of its 1.9.

## Re-saving in another program shrinks files by changing them

We also opened and re-saved every file in LibreOffice 26.2. That made 177 of 200 spreadsheets (one more took over three minutes and was stopped) and 95 of 102 documents at least 10% smaller, with medians of 19% and 38%; 14 spreadsheets grew. Part of that saving is the file losing things. The re-saved fact sheet no longer embedded its fonts, and in a re-saved local government profile the linked workbook's cache was empty. Compare the result before you send it.

## How to find the cause in your own file, and fix it

1. **Look inside.** Open a copy in our [Unzip tool](/tools/files/unzip/) or rename it to .zip, and find the biggest parts (remember that XML packs much smaller than it unpacks).
2. **A sheet part is huge, but the sheet looks small:** select the empty rows and columns below and to the right of your data, clear their formats or delete them, and save.
3. **`styles.xml` is large:** the file has collected thousands of named styles. Delete the unused ones, or copy the data into a fresh workbook.
4. **`externalLinks` is large:** replace the links with values if they no longer need to update.
5. **`media` is large:** downsize photos to the size they appear at, and save photographs as JPEG, not PNG. Our [image resizer](/tools/photo/resize-image/) and [PNG to JPG converter](/tools/photo/png-to-jpg/) do both in your browser.
6. **`fonts` is large:** turn off font embedding unless the reader needs those exact fonts.
7. **Then rezip** at full compression, as the last step. On a typical spreadsheet in our sample this alone saved about 17%.

If what you share is the data and not the formatting, a CSV of the sheet is smaller still; our [Excel to CSV converter](/tools/files/excel-to-csv/) does that without uploading the file.

## How we measured

On 18 December 2026 we drew datasets at random from the CKAN catalogue APIs of open.canada.ca, data.gov.uk and data.gov.au, one file per dataset, open licences only (Open Government Licence, CC BY, CC0 and similar). We kept 67 spreadsheets from each country, and 34 documents from Canada, 61 from Australia and 7 from the UK, the only usable ones there: every UK dataset with a .docx was drawn, and most weren't openly licensed.

Each file had to be a real package and at most 50 MB (one was larger). Draws whose download failed were skipped; among them were 22 Canadian files linked by a path on the portal itself, which our sampler did not resolve, so files stored on that portal are under-represented. That gave 303 distinct files and 164.8 MB.

Our script read each file's ZIP directory and put every part's compressed size in a category, counted the cells and the format-only cells in each sheet, and read each picture's pixel size and its size on the page.

Then it applied one fix at a time to a copy and recorded the new size: the rezip, then (each on top of the rezip) removing format-only cells and rows, downscaling and re-saving pictures, and dropping the thumbnail, printer settings and calculation chain. The re-saves ran LibreOffice headless, one file at a time, with a three-minute limit. We used Python 3.14.4, Pillow 13.0.0 and LibreOffice 26.2.6.3. The scripts, the list of files with their licences and the results are in [the editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/why-is-my-xlsx-or-docx-file-so-large).

Limits: these are published files, often cleaned up before upload, so working files on someone's desk may carry more pivot caches and leftover formatting than ours did. The "super fast" flag is what the writer recorded; the savings are what we measured.

## Sources

- [ECMA-376, Office Open XML file formats](https://ecma-international.org/publications-and-standards/standards/ecma-376/), Ecma International
- [Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML), Wikipedia
- ECMA-376 element reference: [dimension](https://webapp.docx4java.org/OnlineDemo/ecma376/SpreadsheetML/dimension_1.html), [c (cell)](https://webapp.docx4java.org/OnlineDemo/ecma376/SpreadsheetML/c_1.html), [cellStyles](https://webapp.docx4java.org/OnlineDemo/ecma376/SpreadsheetML/cellStyles.html) and [externalBook](https://webapp.docx4java.org/OnlineDemo/ecma376/SpreadsheetML/externalBook.html), docx4java
- [ZIP File Format Specification (APPNOTE 6.3.11)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT), PKWARE
- [zlib manual](https://www.zlib.net/manual.html), zlib
- [zipfile: work with ZIP archives](https://docs.python.org/3/library/zipfile.html), Python documentation
- [Image file formats](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html), Pillow documentation
- [CKAN API guide](https://docs.ckan.org/en/latest/api/), CKAN project
