# Research: Why is my .xlsx or .docx so large? (topic 63)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-18, seed "why is my excel file so large"): the seed is band high, score 100, suggested on Google, Bing and YouTube (16 lists, best rank 1); 21 ideas, among them "… all of a sudden" (high, 100), "… for no reason" (high, 65), "… without formulas" and "… with little data" (medium, 61–63). The plan's run for the document side (`company/research/blog-topics-2026-12b.md`, candidate L) had "why is my word document so large" at band high, 100, Google and Bing, 13 ideas. Wikimedia API "Office Open XML" 6,211 views a month (from the plan). The keywords name programs; the post says ".xlsx" and ".docx", the format.
- **Evergreen:** yes. The format is ECMA-376 / ISO/IEC 29500, a ZIP of XML parts since 2006, and the causes we measure (data, empty formatted rows, named styles, link caches, pictures, ZIP compression) are part of the format, not of one program version. The program versions and the sample date sit in one method section; the scripts rerun on any later sample.
- **Our own research:** yes. 303 open-licensed files (201 .xlsx, 102 .docx) drawn at random from three government CKAN catalogues and taken apart part by part with Python's `zipfile`; every fix applied one at a time to a copy and the new size measured (`sample.py`, `officesize.py` tested by `test_officesize.py`, `resave.py`, `summarize.py`; `manifest.json`, `results.json`, `resave.json`, `summary.json`).
- **Something new:** see `## New angle`. The top results for the question (read 2026-12-18: an office-suite vendor's help pages, a data-training site, two spreadsheet-tips blogs, a file-repair vendor, a community forum) list the same causes (leftover formatting, pictures, pivot caches, external links, used range) and fixes; none measures how often each cause occurs in real files, and none mentions the ZIP compression level the files are written with.

## Method
- **Sample (`sample.py`, run 2026-12-18):** open.canada.ca (2,267 datasets with an XLSX resource, 499 with DOCX), the UK's data.gov.uk catalogue API at ckan.publishing.service.gov.uk (2,959 and 165) and data.gov.au (5,574 and 1,384). Random offsets into `package_search?fq=res_format:<FORMAT>&sort=name asc` (seed `63-<catalogue>-<FORMAT>`), one dataset per offset, one resource of that format at random. Open licences only (OGL, CC BY, CC0, ODC, public domain; no NC/ND; no licence = dropped). Whole files only, up to 50 MB (a cut ZIP can't be read; one file was over the cap). Each had to be a real package ([Content_Types].xml plus xl/workbook.xml or word/document.xml). 67 .xlsx per catalogue; .docx 34 from Canada, 7 from the UK (every UK dataset with a DOCX was drawn; only 7 were usable, the rest mostly not openly licensed) and 61 from Australia to bring the total near 300. 303 distinct files (SHA-256), 164.8 MB; 1,587 draws rejected (1,422 licence, 118 failed downloads, 22 not a ZIP, 22 duplicates, 3 another format), all listed with the reason in `manifest.json`. Files kept on the VPS in `/home/agent/officestudy-data`.
- **Break-down (`officesize.py`, Python 3.14.4, Pillow 13.0.0):** each ZIP entry's compressed size (its cost on disk) goes in one category (sheet data, shared strings, styles, media, embedded objects, embedded fonts, pivot cache, external links, document text, charts and drawings, calc chain, printer settings, thumbnail, custom XML, theme, other). Sheets are streamed: cells written, cells that hold only a format (an empty `<c …/>`), the last row with a value and the last row written, the declared used range (`<dimension ref>`). Styles: cell formats (`cellXfs`), named styles (`cellStyles`), formats the sheets use. .docx: text characters, each picture's pixel size against the size it's shown at (`wp:extent`, in EMU) as pixels per inch.
- **Fixes, one at a time on a copy, new size of the whole file:** rezip (every part at deflate level 9, and at zlib's default 6); empty (remove every cell and row that holds only a format); images (downscale to 220 ppi at the size shown, or 2,000 px on the long side where the size isn't known, re-encode in the same format: JPEG q85, PNG optimise); drop_meta (thumbnail, printer settings, calc chain). The images, empty and drop_meta savings are counted on top of the rezip. Measured but not applied: each opaque PNG/BMP/TIFF of 100 KB or more as a quality-85 JPEG. Separately, `resave.py` re-saves each file with LibreOffice 26.2.6.3 headless (fresh profile, 180 s cap).
- **ZIP flags:** the general-purpose flag bits 1–2 of every deflated entry, which record the compression option the writer used (APPNOTE 4.4.4).
- **Check of the rezip:** two files rezipped with `rezip.py`; every part byte-identical, and LibreOffice's CSV/text exports of original and rezip identical (SHA-256), 2026-12-18.

## Question
Reader: someone whose spreadsheet or document is far bigger than what's in it, often "all of a sudden" or "with little data", and who needs it under an email or upload limit. They want the cause and the fix. Target keyword `why is my xlsx file so large` in the post's terms; demand evidence is the program-named family above (band high, score 100, three engines; autosuggest proves the phrase is searched, not how often).

## Sources
- https://ecma-international.org/publications-and-standards/standards/ecma-376/ (Ecma International): ECMA-376, Office Open XML file formats, 5th edition (Part 1 December 2016, Part 2 December 2021); "vocabularies and document representation and packaging"; ISO/IEC 29500.
- https://en.wikipedia.org/wiki/Office_Open_XML (Wikipedia): a zipped, XML-based format; Ecma approved ECMA-376 in December 2006; ISO/IEC 29500:2008 published November 2008.
- https://webapp.docx4java.org/OnlineDemo/ecma376/SpreadsheetML/dimension_1.html , …/c_1.html , …/cellStyles.html (docx4java's online copy of the ECMA-376 text): `dimension` "specifies the used range of the worksheet"; a cell's `s` is "the index of this cell's style"; `cellStyles` holds "the named cell styles".
- https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT (PKWARE, ZIP APPNOTE 6.3.11): for deflate, flag bits 2–1 = 11 means "Super Fast (-es) compression option was used"; 00 normal, 01 maximum, 10 fast.
- https://www.zlib.net/manual.html (zlib): level 1 best speed, 9 best compression, 0 none; the default is level 6.
- https://docs.python.org/3/library/zipfile.html (Python Software Foundation): `compress_size` vs `file_size`; `compresslevel` 0–9 for ZIP_DEFLATED.
- https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html (Pillow): JPEG quality 0–95, default 75, 100 disables parts of the compression; PNG optimize forces level 9.
- https://docs.ckan.org/en/latest/api/ (CKAN): `package_search` with `fq`, `rows`, `start`, `sort`, used to draw datasets.

## Disagreements
- Advice pages put leftover formatting first; in our sample it is the largest cause in only 6 of 201 spreadsheets (25% or more of the file), but there it is huge (94% in the worst). The commonest "extra" bytes are the writer's own fast ZIP compression, which none of the pages mention.
- Pivot caches are a standard item on those lists; in published open-data spreadsheets they were 0.2% of all bytes. Published files are often cleaned up before upload, so a working file on someone's desk may differ (stated as a limit).
- The zlib manual calls 9 "best compression", but on very repetitive XML level 6 can lose to level 1 (our unit test caught it); level 9 was the smallest in the sample overall, not for every file.

## New angle
In 303 real government .xlsx and .docx files, the commonest cause of extra size is one nobody lists: the program wrote every file with the ZIP "super fast" compression flag, and simply rezipping at full compression, with every part unchanged, made 173 of 201 spreadsheets at least 10% smaller (16% of all spreadsheet bytes); the famous causes are rare but enormous where they hit (one sheet of 2,074 values carried a million empty formatted rows, 94% of its 4.3 MB), and in documents the bytes are pictures, mostly photos and maps saved as PNG (39 such pictures held 52 MB that would be 16 MB as JPEG).

Numbers (summary.json, run 2026-12-18): see the post's tables; all from `summary.json` and `results.json`.

## Outline
1. Lead: what we did, the four findings in a list.
2. A .xlsx or .docx is a ZIP: what's inside, how to look (our Unzip tool).
3. Spreadsheets: where the bytes are (table of shares), the fast-compression finding and the rezip fix, then the rare big causes with real cases: empty formatted rows, named styles, linked-workbook caches; what didn't matter (pictures, pivot caches, thumbnails).
4. Documents: pictures; PNG photos; pictures stored at far more pixels than shown; embedded fonts as the odd case.
5. How to find the cause in your own file (unzip, sort by size) and the fix for each.
6. How we measured (dated), limits.
7. Sources.
