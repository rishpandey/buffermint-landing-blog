# Claims: Does CSV remove leading zeros?

`ours:` rows come from this folder: `results.json` (per file and setting: counts, columns, examples, from `csvdiff.py`), `summary.json` (`python3 -I summarize.py results.json manifest.json`), `quoted.json` (`quoted.py`, setting Q on the 20 zero-losing files), `ourrule.json` (`ourrule.py`), `manifest.json` (URL, licence, size of each file) and `test_csvdiff.py` (the test file and the fixes, through LibreOffice). Run 2026-12-17, LibreOffice 26.2.6.3, Python 3.14.4.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | 501 CSV files at random from the catalogues of Canada, the UK and Australia, 167 from each | ours: summary.json `files`, `by_catalogue` | 501; ca 167, uk 167, au 167 |
| 2 | we downloaded 501 CSV files at random from the open-data catalogues and compared all 69 million filled cells | ours: summary.json `cells` | 69,047,507 |
| 3 | Leading zeros went from 20 files, 1 in 25. That was 305,305 cells in 29 columns | ours: summary.json settings.A.classes.leading_zero.files | 20 (20/501 = 4.0%) |
| 4 | 305,305 cells in 29 columns | ours: summary.json leading_zero cells, columns | 305,305; 29 |
| 5 | The same 20 files lost the same zeros under all three settings | ours: results.json, per-file leading_zero counts A = B = C | identical lists (checked 2026-12-17) |
| 6 | Only one of the 29 columns was a postcode; 23 codes and IDs, 3 phone numbers, 2 other | ours: summary.json settings.A.leading_zero_columns, sorted by hand | postcode: au-0018 BD_PER_ADD_PCODE; phone: au-0070, au-0097, uk-0029 telephone; other: ca-0050 Protected Date, ca-0101 VALR_PROP2; the remaining 23 are codes/IDs |
| 7 | With special numbers on, 37 files had day and month swapped (US English) | ours: summary.json settings.B.classes.date_swapped.files | 37 |
| 8 | Switching the language to the country's own English fixed 35 of them, but swapped the dates in 5 others (7 under that setting in all) | ours: summary.json settings.C.classes.date_swapped.files; results.json B and C sets | C 7; in B and C 2, so 35 fixed and 5 new |
| 9 | The country's own English fixed 35 of the 37 and broke 5 it had read correctly | ours: results.json, sets of files with date_swapped under B and C | B 37, C 7, both 2 |
| 10 | 42 of the 501 files had dates swapped under one setting or the other | ours: results.json, union of B and C | 42 |
| 11 | A stricter rule (a plain number that doesn't begin with a 0 followed by another digit, under 16 characters) kept every value in every file | ours: ourrule.json | only class: number_format (50 files); no lost class |
| 12 | district number 005 became 5; tariff code 0101210000 became 101210000 | ours: summary.json settings.A.examples.leading_zero | ca-0009 DISTRICT_NUMBER 005 -> 5; ca-0004 HS10-SH10 0101210000 -> 101210000 |
| 13 | mobile number 0470615192 became 470615192 | ours: results.json au-0070 examples | phone_number 0470615192 -> 470615192 |
| 14 | Darwin's 0800 became 800 | ours: results.json au-0018 examples; https://en.wikipedia.org/wiki/Postcodes_in_Australia | BD_PER_ADD_PCODE 0800 -> 800; Wikipedia lists Darwin NT 0800 |
| 15 | Other (2 columns): a date column holding 0000 became 0; one decimal written with a comma, 0,732, became 732 (the table row under Codes and ID numbers, 23: district number 005 became 5) | ours: results.json ca-0050, ca-0101 examples | Protected Date 0000 -> 0; VALR_PROP2 0,732 -> 732 |
| 16 | Every NT postcode starts with 0: 0800 to 0899, 0900 to 0999 for PO boxes | https://en.wikipedia.org/wiki/Postcodes_in_Australia | NT 0800—0899, 0900—0999 (LVRs and PO Boxes only) |
| 17 | One Quebec file lost zeros from about 160,000 cells across four code columns, a British Columbia school file from about 130,000 | ours: quoted.json ca-0065 and ca-0009 A; manifest.json URLs (ws.mapserver.transports.gouv.qc.ca, catalogue.data.gov.bc.ca) | 164,567 cells (cod_niv_2, cod_sous_t, cod_type_d, num_refrn_); 131,207 cells (DISTRICT_NUMBER, SCHOOL_NUMBER) |
| 18 | a British Columbia school file from about 130,000 school and district numbers | ours: quoted.json ca-0009 A; manifest.json URL (catalogue.data.gov.bc.ca) | 131,207 cells; DISTRICT_NUMBER, SCHOOL_NUMBER |
| 19 | Two files lost a `+`: "+441442228263" became 441442228263 | ours: summary.json settings.A.classes.plus_sign, examples | 2 files; uk-0029 telephone |
| 20 | With LibreOffice's defaults, 198 of the 501 files (40%) had at least one cell change | ours: summary.json settings.A.files_with_any_change | 198 (39.5%) |
| 21 | Dates in year-month-day form (2014-02-11) became date cells in 94 files | ours: summary.json settings.A.classes.date.files; every stored example is YYYY-MM-DD | 94; ca-0013 2014-02-11 -> 41681 |
| 22 | LibreOffice help: with Detect special numbers off only decimal numbers converted, "the rest will be imported as text" | https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html | "When this option is disabled, Calc will detect and convert only numbers in decimal notation … The rest will be imported as text." |
| 23 | Trailing decimal zeros went from 51 files: 1436.60 became 1436.6, 398.0 became 398 | ours: summary.json settings.A.classes.number_format.files, examples | 51; ca-0005 1436.60, ca-0003 398.0 |
| 24 | Trailing decimal zeros went from 51 files; thousands separators read in 35 files: "7,060" became 7060 | ours: summary.json settings.A.classes.thousands, examples | 35; 7,060 |
| 25 | Long decimals cut to 15 significant digits in 15 files: 31443.218517677207 became 31443.2185176772 | ours: summary.json settings.A.classes.rounded_decimal, examples | 15 files; ca-0025 Shape__Length |
| 26 | A 64-bit float keeps 15 to 17 significant digits | https://en.wikipedia.org/wiki/Double-precision_floating-point_format | "15 to 17 significant decimal digits precision" |
| 27 | Counting only changes that lose information, the defaults damaged 21 files, 4.2% | ours: summary.json settings.A.files_with_lost_information | 21 (21/501 = 4.19%) |
| 28 | Detect special numbers also turns dates, times, percentages and currency into numbers, by the language chosen | https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html ; ours: test_csvdiff.py test_special_numbers | help: "detect all number formats, including special number formats such as dates and time … The selected language influences how such special numbers are detected"; pilot: dates, times, percent, currency converted |
| 29 | Files that lost information: 21 / 58 / 34 | ours: summary.json settings.{A,B,C}.files_with_lost_information | 21, 58, 34 |
| 30 | 1/07/2019 in an Australian contract list read as 7 January in US English | ours: results.json au-0022 B date_swapped; the file's first row | Award contract date 1/07/2019; column swapped under B (2,141 cells) |
| 31 | 21/04/2010 is a date that can't be month-first | ours: ca-0015 first data row | Date and Time 21/04/2010 17:00 |
| 32 | The 5 files broke under local English came from map-data portals and a sensor feed writing month-first ("10/27/2006 12:00:00 AM") | ours: manifest.json URLs of au-0064, au-0067, uk-0012, uk-0021, uk-0101; uk-0012 first row | ArcGIS open-data hubs (melbournewater, daerani) and a Canning IoT open-data API; beginLife 10/27/2006 12:00:00 AM |
| 33 | RFC 4180 defines records, fields, commas and double quotes, nothing about numbers or dates | https://www.rfc-editor.org/rfc/rfc4180 | section 2: records, header, fields, commas, double quotes; no data types |
| 34 | Quoted and unquoted "02134" both lost the zero in our test file | ours: test_csvdiff.py test_quotes_alone_dont_keep_zeros | both read as 2134 under setting A |
| 35 | GOV.UK guidance: check "some spreadsheet tools remove leading zeros for values such as '0008'" | https://www.gov.uk/guidance/using-csv-file-format | "check the data does not change when opening the file in common applications - for example, some spreadsheet tools remove leading zeros for values such as '0008'" |
| 36 | 2016 Genome Biology study: about a fifth of genomics papers with gene lists in spreadsheets had gene names turned into dates or numbers | https://genomebiology.biomedcentral.com/articles/10.1186/s13059-016-1044-7 | abstract: gene names converted to dates and floating-point numbers; approximately one-fifth of papers with supplementary gene lists affected |
| 37 | Column type Text kept both 02134 and +4420 | ours: test_csvdiff.py test_text_column_type | 02134, +4420 kept |
| 38 | Quoted field as text saved 5 of the 20 files, 99% of the lost cells (all but 2,342 of 305,305); 1 cell across the other 15 | ours: quoted.json | files_saved 5; cells_A 305,305; cells_Q 2,342; ca-0101 12 -> 11, others unchanged |
| 39 | Our CSV to Excel converter's rule: plain digits, not 0 followed by a digit, under 16 characters | ours: buffermint-tools src/files/excel-viewer.html line 67 (main 3b2ee2d) | `/^-?\d+(\.\d+)?$/.test(v) && !/^0\d/.test(v) && v.length < 16 ? +v : v` |
| 40 | Applied to every cell of the same 501 files, that rule lost no values; only trailing decimal zeros dropped (1436.60 to 1436.6) in 50 files | ours: ourrule.json | number_format 50 files; example ca-0005 1436.60 -> 1436.6 |
| 41 | The converter runs in the browser; the file isn't uploaded | ours: buffermint-tools src/files/_tools.json (excel-to-csv about, same engine excel-viewer) | "Your workbook is read in your browser and never uploaded." |
| 42 | CSV to JSON leaves a leading-zero or `+` value as text; every value as text with "Detect numbers & booleans" off | ours: buffermint-tools src/dev/json-csv.html line 50 | `typed()` returns the string unless `/^-?(0|[1-9]\d*)…$/` matches; unchecked returns s |
| 43 | The W3C Metadata Vocabulary lets a publisher declare a column's datatype in a JSON file | https://www.w3.org/TR/tabular-metadata/ | column descriptions with a `datatype` property, e.g. "string" |
| 44 | Datasets drawn with the CKAN search API, one CSV per dataset, open licences only, zipped files and non-CSV skipped | ours: sample.py, manifest.json `rejected`; https://docs.ckan.org/en/latest/api/ | 941 draws rejected (639 download/format, 302 licence) |
| 45 | 26 files over 20 MB tested on their first 20 MB | ours: summary.json `truncated` | 26 |
| 46 | "90+" became 90, in 5 files with special numbers on | ours: summary.json settings.B.classes.trailing_sign, examples | 5 files; ca-0108 Age 90+ |
| 47 | "9E1052", a colour code, became the largest number LibreOffice can store, in 2 files | ours: summary.json settings.B.classes.overflow, examples | 2 files; ca-0143 RGB HEX 9E1052 -> 1.7976931348623157E+308 |
| 48 | No 16th digit lost from an integer, no formula evaluated | ours: summary.json (no rounded_integer or formula class in A, B or C) | absent |
