# Fact-check: Does CSV remove leading zeros? (topic 62)

Review lane t-20261216-blog-post-review, 2026-12-17. `content-factcheck.json` read first: 1 blocker (the Genome Biology link's cookie redirect, explained in edit.md; the paper's record was checked through PubMed instead, below) and a robots.txt warning on our GitHub folder.

## The bar, judged again
- **Someone cares:** yes. `keywords.json` has the seed at band high (100) on Google and Bing, with same-intent forms; the GOV.UK publisher guidance names this exact problem.
- **Evergreen:** yes. CSV has no types (RFC 4180), so the question lasts; the one dated part is the LibreOffice version in "How we measured".
- **Our own research:** yes. 501 random catalogue files, three import settings, every cell diffed. Spot-checked by rerunning three files (ca-0064, ca-0065, ca-0143) through LibreOffice 26.2.6.3 under A, B and C: the counts came back identical to the lane's (e.g. 164,567 leading-zero cells in the Quebec file, 909 in ca-0064), apart from the class fix below. `python3 -I -B test_csvdiff.py`: 20 tests OK. `ourrule.py` rerun over all files: same classes and examples.
- **Something new:** yes. How often zeros actually go in real files (1 in 25), that the settings don't change it, which columns lose them, and that "detect special numbers" swaps dates in a way no language setting gets right. No ranking page measures any of it.

## Two problems found and fixed in the data
1. **Codes that look like E-notation were counted as "same value".** Under every setting LibreOffice turned map-sheet codes (32E03 to 32000), road-section numbers (000550307131E0 to 550307131) and hex colours (426E40 to 4.26E+42; 072E47 to 7.2E+48, a zero lost too) into numbers, and `classify()` filed them as `scientific`. Every such cell in the sample (1,156 in 3 files) is a code, and every real number in E-form has a dot or a sign, so `csvdiff.py` now has a lost class `code_as_number` for E-form text with neither. Setting A goes from 21 to 22 files lost (B and C already counted those files). The post gains a paragraph on them and the definition in "How we measured".
2. **Three pairs of draws were the same file** (same SHA-256 under two catalogue entries: uk-0021/uk-0101, uk-0072/uk-0156, au-0100/au-0125). `summarize.py` (new `dedupe()`, tested) and `ourrule.py` now count each file once: 498 files, 67,008,130 cells, 25 truncated. Only setting C changed: 34 to 33 files lost, 7 to 6 swapped, so local English broke 4 files (not 5) and 41 files (not 42) swapped under one setting or the other. The post says the counts are over 498 different files.

## Claims
| # | Verdict | Evidence |
|---|---|---|
| 1 | fixed | summary.json draws 501 (167 each), files 498, by_catalogue 167/165/166, duplicates listed; the post now says 498 different files |
| 2 | fixed | summary.json cells 67,008,130 over the 498 files; post changed from 69 to 67 million (title and description too) |
| 3 | verified | leading_zero files 20; 20/498 = 4.0%, 1 in 25 |
| 4 | verified | leading_zero cells 305,305, 29 columns (no duplicate among them) |
| 5 | verified | sets of files with leading_zero identical under A, B and C (checked in Python) |
| 6 | verified | the 29 columns in summary.json leading_zero_columns; postcode au-0018, phones au-0070, au-0097, uk-0029, others ca-0050, ca-0101; the header-word count (14 code, 10 other…) is the automatic sort, the post's 23/3/1/2 is the hand sort, as the post says |
| 7 | verified | B date_swapped 37 files |
| 8 | fixed | C date_swapped 6 distinct files, 2 also in B: fixed 35, new 4; post and lead now say 4 |
| 9 | fixed | as row 8: broke 4 |
| 10 | fixed | union 41 of 498; post changed from 42 of 501 |
| 11 | verified | ourrule.json (rerun, 498 files): only number_format, no lost class |
| 12 | verified | ca-0009 DISTRICT_NUMBER 005 -> 5 (stored example); ca-0004 HS10-SH10 0101210000 -> 101210000 |
| 13 | verified | results.json au-0070 phone_number 0470615192 -> 470615192 |
| 14 | verified | au-0018 BD_PER_ADD_PCODE 0800 -> 800; Wikipedia lists Darwin NT 0800 (opened 2026-12-17) |
| 15 | verified | ca-0050 Protected Date 0000 -> 0; ca-0101 VALR_PROP2 0,732 -> 732 |
| 16 | verified | Wikipedia "Postcodes in Australia": NT 0800—0899, 0900—0999 (LVRs and PO Boxes only) (opened 2026-12-17) |
| 17 | verified | ca-0065 columns cod_sous_t 55,597 + cod_type_d 55,308 + cod_niv_2 50,860 + num_refrn_ 2,802 = 164,567; URL ws.mapserver.transports.gouv.qc.ca |
| 18 | verified | ca-0009 DISTRICT_NUMBER 71,766 + SCHOOL_NUMBER 59,441 = 131,207; URL catalogue.data.gov.bc.ca |
| 19 | verified | plus_sign 2 files (uk-0029, uk-0035), +441442228263 -> 441442228263 |
| 20 | fixed | 198 of 498 (39.8%, still 40%); the duplicates had no change under A; post says 498 |
| 21 | verified | A date 94 files; ca-0013 2014-02-11 -> 41681 |
| 22 | verified | LibreOffice Help Text Import page: "Calc will detect and convert only numbers in decimal notation … The rest will be imported as text." (opened 2026-12-17) |
| 23 | verified | A number_format 51 files; 398.0 -> 398, 1436.60 -> 1436.6 |
| 24 | verified | A thousands 35 files; 7,060 -> 7060 |
| 25 | verified | A rounded_decimal 15 files; ca-0025 Shape__Length 31443.218517677207 -> 31443.2185176772 |
| 26 | verified | Wikipedia double-precision page: "from 15 to 17 significant decimal digits precision" (opened 2026-12-17) |
| 27 | fixed | 22 files, 22/498 = 4.4% after the code_as_number class; post changed from 21, 4.2% |
| 28 | verified | LibreOffice Help: "detect all number formats, including special number formats such as dates and time … The selected language influences how such special numbers are detected"; the pilot test passes |
| 29 | fixed | table now 22 / 58 / 33 files lost and 0 / 37 / 6 swapped |
| 30 | verified | au-0022 first row: Award contract date 1/07/2019; column swapped under B (2,141 cells) |
| 31 | verified | ca-0015 holds 21/04/2010 (103 rows) in its Date and Time column |
| 32 | verified | now 4 files: au-0064 (Melbourne Water ArcGIS hub), au-0067 (Canning IoT open-data API), uk-0012 and uk-0021 (DAERA NI ArcGIS hub); uk-0012 row 1 beginLife 10/27/2006 12:00:00 AM |
| 33 | verified | RFC 4180 section 2 (text version): records, header, fields, commas, double quotes; no data types (opened 2026-12-17) |
| 34 | verified | test_csvdiff.py test_quotes_alone_dont_keep_zeros passes |
| 35 | verified | GOV.UK page: "some spreadsheet tools remove leading zeros for values such as '0008'" (opened 2026-12-17) |
| 36 | verified | PubMed 27552985 abstract: Excel with default settings converts gene names to dates and floating-point numbers; "approximately one-fifth of papers with supplementary Excel gene lists" affected (the BMC page itself loops on cookies for curl) |
| 37 | verified | test_csvdiff.py test_text_column_type passes |
| 38 | verified | quoted.json: files_saved 5 (au-0018, ca-0004, ca-0009, ca-0065, uk-0006 go to 0); A 305,305, Q 2,342; ca-0101 12 -> 11 |
| 39 | fixed | buffermint-tools origin/main src/files/excel-viewer.html line 67: `/^-?\d+(\.\d+)?$/.test(v) && !/^0\d/.test(v) && v.length < 16` ; code review: "plain digits" was loose and the rule passes -007 (becomes -7, the lane\'s own test says so); the post now states the rule exactly and names that gap, none of which was in the sample (ourrule.json has no leading_zero) |
| 40 | fixed | ourrule.json rerun over the 498 files: number_format 50 files, nothing lost; post says 498 |
| 41 | verified | _tools.json csv-to-excel (engine files/excel-viewer): "Conversion happens on your device."; /tools/files/csv-to-excel/ answers 200 |
| 42 | fixed | json-csv.html line 50: `typed()` returns the string unless `/^-?(0|[1-9]\d*)(\.\d+)?([eE][-+]?\d+)?$/` matches and it is under 16 characters; unchecked returns s; /tools/dev/csv-to-json/ answers 200 ; code review: the same regex takes 32E03 as 32000, so the post now says to turn the option off for code columns |
| 43 | verified | W3C tabular-metadata: column descriptions with a `datatype`, "string" among the examples (opened 2026-12-17) |
| 44 | verified | summary.json rejected 941 (639 download/format, 302 licence); CKAN API docs list package_search |
| 45 | fixed | 25 distinct files truncated (26 draws); post says 25 |
| 46 | verified | B trailing_sign 5 files; ca-0108 Age 90+ -> 90 |
| 47 | verified | B overflow 2 files (ca-0143 RGB HEX 9E1052, ca-0065) -> 1.7976931348623157E+308 |
| 48 | verified | no rounded_integer or formula class in A, B or C |
| 49 | verified | added by the review: code_as_number 3 files, 1,156 cells under A, B and C; 32E03 -> 32000, 000550307131E0 -> 550307131, 426E40 -> 4.26E+042 |
| 50 | verified | added by the review: ca-0143 072E47 -> 7.2E+048 |
| 51 | verified | added by the review: summary.json duplicates, three SHA-256 pairs in manifest.json |

Copying: the quoted sentences (GOV.UK, LibreOffice Help) are under 25 words, attributed and linked; the rest of the post describes our own data, and distinctive sentences of it don't appear in the sources read.

## Editor
Read as someone whose postcodes just turned into 800, then as a data publisher.
- The new angle is real and reproducible: frequencies from a random sample, rerun in part here with identical counts. Nothing generic; each section carries our numbers, and the how-to section gives each fix's measured effect.
- Changed after the code review: the lead bullet names "Detect special numbers" (ISO dates change even with it off), the CSV to Excel rule is stated exactly with its -007 gap, and the CSV to JSON bullet says to switch number detection off for code columns.
- Changed: the E-form code paragraph (a finding the lane's classifier hid), the defaults' loss count (22, 4.4%), the counts over 498 distinct files (67 million cells, 4 files broken by local English, 41 swapped in all, 25 truncated) and a sentence saying why it is 498.
- Public copy: neutral; links only to live /tools pages (both 200) and the public editorial folder; no competitor or unreleased product named. The 2016 study's own abstract names a spreadsheet program; the post keeps to "spreadsheets", which is fine.
- Dates: the run date and LibreOffice version sit in "How we measured"; nothing else dates.
- Length: not padded; no section restates another.
