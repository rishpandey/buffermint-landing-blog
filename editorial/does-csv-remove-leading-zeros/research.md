# Research: Does opening a CSV lose leading zeros? (topic 62)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-17, seed "does csv remove leading zeros"): the seed is band high, score 100, suggested on Google and Bing (12 lists, best rank 1); "csv removes leading zeros" (Bing, medium 59) and "why does csv remove leading zeros" (Google, medium 50) are the same question. This run returned 3 ideas; the 2026-12-11 run for the plan (`company/research/blog-topics-2026-12b.md`, candidate K) returned 44 (13 high), nearly all the same problem ("how to keep leading zeros in csv" 100, "csv drops leading zeros"). Wikimedia API: "Comma-separated values" 21,176 views a month, "Leading zero" 777 (from the plan; Content studio matched an off-topic article this time, "Climate change", and ignored it). The GOV.UK CSV guidance tells publishers to check for exactly this ("some spreadsheet tools remove leading zeros for values such as '0008'").
- **Evergreen:** yes. CSV has no column types (RFC 4180 defines only fields and quotes), so every program that opens one guesses, and has done for decades. The program version we tested sits in one dated method line; the script reruns on any later version.
- **Our own research:** yes. We downloaded 501 open-licensed CSV files at random from three government CKAN catalogues (Canada, UK, Australia), opened each in LibreOffice Calc 26.2 headless under three import settings, and compared every cell of the result with the text in the file (`sample.py`, `csvdiff.py`, tested by `test_csvdiff.py`; `results.json`, `summary.json`).
- **Something new:** see `## New angle`. Ranking pages explain why zeros go and how to keep them (import the column as text); none measures how often it happens in real files, what else changes beside the zeros, or which columns are at risk.

## Method
(filled in after the run)

## Question
- **Reader:** someone who opened a CSV (an export, a government data file, a list of postcodes, IDs or phone numbers) and found the zeros at the front gone; or someone about to, who wants to know whether their file is at risk and how to open it safely.
- **Keyword:** `does csv remove leading zeros` (Content studio band high, score 100, Google and Bing). Same-intent forms: "csv removes leading zeros", "why does csv remove leading zeros", "how to keep leading zeros in csv".
- **Search intent:** why it happens, whether the CSV itself is to blame, how to stop it.
- **Our own stats:** no evidence either way: GoatCounter has no counted human view of the CSV tools (from the plan, 2026-12-11).

## Sources
- https://www.rfc-editor.org/rfc/rfc4180 (IETF, RFC 4180, Oct 2005): the common CSV format. It says plainly that no formal specification existed and documents what most programs do: records, an optional header, fields, double quotes. Nothing about types: a field is text.
- https://www.gov.uk/guidance/using-csv-file-format (Government Digital Service and CDDO, 12 Mar 2021): guidance for UK government publishers. Recommends RFC 4180; under validation it tells publishers to check the data doesn't change when opened in common applications, giving leading zeros in '0008' as the example, and to check that dates and times are recognised.
- https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html (The Document Foundation, LibreOffice Help, Text Import dialog): "Detect special numbers" off means only numbers in decimal notation are converted and the rest stays text; on, dates, times and other formats are detected, depending on the chosen language. Scientific notation has its own option. Column type "Text" imports a column as text.
- https://help.libreoffice.org/latest/en-US/text/shared/guide/csv_params.html (same publisher): the CSV filter options string for `--infilter`, token by token, with defaults: quoted field as text false, detect special numbers false, trim spaces false, evaluate formulas false when the token is present (true when omitted, for old option strings), scientific notation true.
- https://www.w3.org/TR/tabular-metadata/ (W3C, Metadata Vocabulary for Tabular Data, 2015 Recommendation): a CSV can be published with a JSON metadata file that declares each column's datatype (for example "string" for an identifier), so a reader doesn't have to guess.
- https://genomebiology.biomedcentral.com/articles/10.1186/s13059-016-1044-7 (Ziemann, Eren and El-Osta, Genome Biology 17:177, 2016; abstract read through Europe PMC): another spreadsheet program's default settings turn gene names into dates and numbers; about one fifth of genomics papers with supplementary gene lists in that format had such errors.
- https://en.wikipedia.org/wiki/Double-precision_floating-point_format (Wikipedia): a 64-bit float holds 15 to 17 significant decimal digits; a decimal string with at most 15 significant digits survives the round trip.
- https://en.wikipedia.org/wiki/Postcodes_in_Australia (Wikipedia): Northern Territory postcodes run 0800–0899 (0900–0999 for PO boxes), so every NT postcode starts with a zero.
- https://docs.ckan.org/en/latest/api/ (CKAN project docs): `package_search` with `fq`, `rows`, `start` and `sort`, which `sample.py` uses to draw datasets.

## Disagreements
- LibreOffice's help says that with "Detect special numbers" off only decimal numbers are converted and "the rest will be imported as text". In our pilot and in the sample, ISO dates (2024-03-05) were still turned into dates with the option off. The help understates what the default converts.
- The options string's "evaluate formulas" default depends on whether the token is present: present and not "true" means off, omitted means on. A headless conversion with no options at all evaluated `=1+1` to 2 in our pilot; with the documented options string it stayed text. Which one a person meets depends on how the file is opened.
- GOV.UK says "some spreadsheet tools" remove leading zeros, without saying which or how often; the 2016 gene-name study measured one program's date conversions in published papers. Neither measures a sample of ordinary data files, which is what we did.

## New angle
(filled in after the run)

## Outline
(filled in after the run)
