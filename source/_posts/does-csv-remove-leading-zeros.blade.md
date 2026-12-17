---
featured_image: assets/img/uploads/does-csv-remove-leading-zeros-cover-8a5800-1200.jpeg
featured_thumbnail: assets/img/uploads/does-csv-remove-leading-zeros-cover-8a5800-600.jpeg
title: "Does CSV remove leading zeros? We opened 501 files to see"
seo_description: "Does CSV remove leading zeros? We opened 501 government CSV files and compared 67 million cells: zeros went from 1 file in 25, dates did worse."
keyword: does csv remove leading zeros
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-17
extends: _layouts.post
---

Does CSV remove leading zeros? The file doesn't: a CSV is plain text, and "02134" is still "02134" inside it. The zeros go when a spreadsheet opens the file and decides that the text looks like a number. To see how often that happens to real data, we downloaded 501 CSV files at random from the open-data catalogues of Canada, the UK and Australia, opened each one in LibreOffice Calc, and compared all 67 million filled cells with the text in the file. Three of the files turned out to be listed twice under different catalogue entries, so the counts below are over 498 different files.

- **Leading zeros went from 20 files, 1 in 25.** That was 305,305 cells in 29 columns. The import settings made no difference: the same 20 files lost the same zeros under all three settings we tried.
- **Most were codes and ID numbers, not postcodes.** Only one of the 29 columns was a postcode. School and district numbers, tariff and industry codes, geographic codes and transaction numbers made up most of the rest.
- **Dates did more damage.** With "Detect special numbers" switched on, the import option that reads day/month dates, 37 files had day and month swapped. Switching the language to the country's own English fixed 35 of them, but swapped the dates in 4 others. No single setting read every file right.
- **A stricter rule lost nothing.** Turning a cell into a number only when it is a plain number that doesn't begin with a 0 followed by another digit, and is under 16 characters, kept every value in every file.

## Which columns lost their zeros

Here is what the 29 columns held, sorted by hand from their headers and values:

| Kind of column | Columns | Example from the files |
|---|---|---|
| Codes and ID numbers | 23 | district number 005 became 5; tariff code 0101210000 became 101210000 |
| Phone numbers | 3 | mobile number 0470615192 became 470615192 |
| Postcodes | 1 | Darwin's 0800 became 800 |
| Other | 2 | a date column holding 0000 became 0; one decimal written with a comma, 0,732, became 732 |

The postcode case is the one people expect. Every postcode in Australia's Northern Territory starts with 0 ([0800 to 0899, and 0900 to 0999 for PO boxes](https://en.wikipedia.org/wiki/Postcodes_in_Australia)), so an address list from there loses every one. But codes were far more common in the sample. One Quebec file lost zeros from about 160,000 cells across four code columns, a British Columbia school file from about 130,000 school and district numbers.

Two files lost something else: a `+` at the front of a phone number. "+441442228263" became the number 441442228263, which no longer says it is an international number.

Three files lost codes that happen to look like numbers in scientific notation, under every setting: map-sheet codes such as 32E03 became 32000, road-section numbers such as 000550307131E0 became 550307131, and colour codes such as 426E40 became 4.26×10⁴². That was 1,156 cells, and the code can't be read back from the number. We counted them apart from the zeros above, though some lost a zero too (072E47 became 7.2×10⁴⁸).

## What else changed when the files were opened

With LibreOffice's defaults, 198 of the 498 files (40%) had at least one cell change in some way. Most of those changes keep the value and only change how it is written:

- **Dates in year-month-day form** (2014-02-11) became date cells in 94 files, even though LibreOffice's help says that with "Detect special numbers" off, only plain decimal numbers are converted and ["the rest will be imported as text"](https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html). The day and month stay right, but the cell is no longer the text the file held.
- **Trailing decimal zeros** went from 51 files: 1436.60 became 1436.6, 398.0 became 398.
- **Thousands separators** were read in 35 files: "7,060" became 7060.
- **Long decimals** were cut to 15 significant digits in 15 files, mostly map coordinates and shape lengths (31443.218517677207 became 31443.2185176772). LibreOffice stores a number as a [64-bit float, which keeps 15 to 17 significant digits](https://en.wikipedia.org/wiki/Double-precision_floating-point_format). That is information lost, but rarely information anyone needed, so we didn't count it as lost.

Counting only changes that lose information (zeros, a dropped `+`, swapped dates and the others in "How we measured"), the defaults damaged 22 files, 4.4%.

## Dates: no language setting was right for every file

The import dialog has an option, "Detect special numbers", that also turns dates, times, percentages and currency into numbers, and reads dates by the language you choose. We tried it twice: in US English, and in the English of each file's country.

| Setting | Files that lost information | Files with day and month swapped |
|---|---|---|
| Defaults (US English, special numbers off) | 22 | 0 |
| Special numbers on, US English | 58 | 37 |
| Special numbers on, the country's own English | 33 | 6 |

In US English, a date written 1/07/2019 (1 July, in an Australian contract list) is read as 7 January. We could only catch a swap when the same column also held a date that can't be month-first, such as 21/04/2010, so these counts are a floor. A column whose days never pass 12 shows no sign of the error.

The country's own English fixed 35 of the 37, and broke 4 files it had read correctly before. Those files came from map-data portals and a sensor feed that write dates month-first ("10/27/2006 12:00:00 AM") even for UK and Australian data. In total, 41 of the 498 files had dates swapped under one setting or the other. Which language is "right" depends on the program that wrote the file, not on the country that published it.

Swapped dates are worse than lost zeros because they look right: 7 January is a valid date, and nothing in the cell shows it was 1 July.

## Why a CSV seems to remove leading zeros

CSV has no column types. [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), the closest thing to a standard, defines records, fields, commas and double quotes, and nothing about numbers or dates. So every program that opens a CSV has to guess what each cell is, and LibreOffice guesses one cell at a time.

Quotes don't help by default. `"02134"` in quotes and `02134` without them are the same field to the format, and our test file lost the zero in both. The UK government's own guidance tells publishers to check that ["some spreadsheet tools remove leading zeros for values such as '0008'"](https://www.gov.uk/guidance/using-csv-file-format) before releasing a file. The problem isn't new either: a [2016 study in Genome Biology](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-016-1044-7) found that about a fifth of genomics papers with gene lists in spreadsheets had gene names turned into dates or numbers.

## How to open a CSV without losing leading zeros

What we tested, and what each one did:

- **Set the column type to Text when you import.** In LibreOffice's Text Import dialog, click the column and choose Text. That kept both 02134 and +4420. It is the one fix that works whether or not the file uses quotes.
- **"Format quoted field as text"** keeps the zeros only in cells the file put in quotes. We reopened the 20 files with it on: it saved 5 of them, but those 5 held 99% of the lost cells (all but 2,342 of 305,305), because those files put their codes in quotes. The other 15 don't, and it saved 1 cell across all of them.
- **Leave "Detect special numbers" off** unless you need dates read, and if you do, check one date with a day above 12 in each date column.
- **Use a converter that leaves leading zeros alone.** Our [CSV to Excel converter](/tools/files/csv-to-excel/) turns a cell into a number only if it is a plain number (digits, with an optional minus and decimal part) that doesn't start with a 0 followed by another digit, and is under 16 characters. One gap: a negative with a zero after the minus, such as -007, still becomes -7; there was none in the sample. Applied to every cell of the same 498 files, that rule lost no values; the only change was dropping trailing decimal zeros (1436.60 to 1436.6) in 50 files. It runs in your browser, so the file isn't uploaded.
- **For JSON,** our [CSV to JSON](/tools/dev/csv-to-json/) converter leaves a value with a leading zero or a `+` as text, and keeps every value as text with "Detect numbers & booleans" off. Turn that option off for code columns: with it on, codes like 32E03 become numbers.

If you publish CSV files, the W3C's [Metadata Vocabulary for Tabular Data](https://www.w3.org/TR/tabular-metadata/) lets you ship a small JSON file that declares a column as a string, so tools that read it don't have to guess.

## How we measured

On 17 December 2026 we drew datasets at random from the CKAN catalogues of open.canada.ca, data.gov.uk and data.gov.au, using the [CKAN search API](https://docs.ckan.org/en/latest/api/), one CSV file per dataset, 167 from each. Three pairs of datasets pointed to the very same file (the same SHA-256), so each of those counts once: 498 different files, 167 from Canada, 165 from the UK and 166 from Australia. We kept only files under an open licence and skipped zipped files and anything that wasn't a CSV. Files over 20 MB (25 of them) were tested on their first 20 MB.

Each file was opened with LibreOffice 26.2.6.3 headless, converted to `.xlsx` under the three settings above, and every cell of the result was compared with the text Python's `csv` module read from the file.

Information lost means a dropped leading zero, `+` or trailing sign ("90+" in an age column became 90, in 5 files with special numbers on), swapped day and month, a code that looks like scientific notation read as a number (3 files, above), a value too large for a number ("9E1052", a colour code, became the largest number LibreOffice can store, in 2 files), a 16th digit lost from an integer (none in the sample) or a formula evaluated (none).

The limits: one spreadsheet program in one version, government data from three English-speaking countries, and column kinds sorted by hand. Other programs make their own guesses, and we didn't test them. The scripts, the list of files with their licences and the results are in our [editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/does-csv-remove-leading-zeros).

## Sources

- [RFC 4180: Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180), IETF, 2005
- [Using CSV file format](https://www.gov.uk/guidance/using-csv-file-format), GOV.UK, 2021
- [Text Import dialog](https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html) and [CSV filter options](https://help.libreoffice.org/latest/en-US/text/shared/guide/csv_params.html), LibreOffice Help
- [Metadata Vocabulary for Tabular Data](https://www.w3.org/TR/tabular-metadata/), W3C, 2015
- [Gene name errors are widespread in the scientific literature](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-016-1044-7), Ziemann, Eren and El-Osta, Genome Biology, 2016
- [Double-precision floating-point format](https://en.wikipedia.org/wiki/Double-precision_floating-point_format) and [Postcodes in Australia](https://en.wikipedia.org/wiki/Postcodes_in_Australia), Wikipedia
- [CKAN API guide](https://docs.ckan.org/en/latest/api/), CKAN project
