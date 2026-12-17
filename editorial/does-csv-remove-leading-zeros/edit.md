# Edit: Does CSV remove leading zeros?

A separate pass on 2026-12-17, after the draft was finished. I reread the post as the reader (someone whose zeros just vanished, or who is about to open a file of codes) and checked every number against `summary.json`, `results.json`, `quoted.json` and `ourrule.json`.

## Changes
- **Quoted field as text:** the draft said "most files quote only cells that contain a comma, so this rarely helps". That was a guess. I measured it instead (`quoted.py`, setting Q on the 20 zero-losing files): it saved 5 files but 99% of the lost cells. The bullet now gives those numbers, which turn a throwaway tip into a finding of its own.
- **Lead bullet on our rule:** "if a cell that starts with 0 always stays text" described only half the rule. It now states the rule (plain digits, not starting with 0, under 16 characters), the same wording as the fixes section.
- **Table:** "school number 005" was a district number (ca-0009 DISTRICT_NUMBER); "a year column filled with 0000" is a column named Protected Date; the phone row now shows a real example (0470615192) instead of a description.
- **Invented examples out:** "1,250 became 1250" and "3.50 became 3.5" were made up for illustration. Both are now values from the files (7,060; 1436.60).
- **Mapping and monitoring systems** overstated what we know about the 5 files that local English broke. It now says what the URLs show: map-data portals and a sensor feed.
- **"A lost zero leaves a number one digit short"** was wrong (00 and 0000 become 0). Cut; the paragraph now ends on why a swapped date is invisible.
- **"A spreadsheet stores / guesses"** became "LibreOffice": we tested one program and say nothing about others.
- **CSV to JSON:** the draft said it keeps every cell as text. Its "Detect numbers & booleans" is on by default; the code (`json-csv.html` line 50) keeps leading-zero and `+` values as text, and everything as text with the option off. The sentence says that now.
- **Gene study:** "turned into dates" became "dates or numbers", as the abstract says.
- **SEO:** the title was 62 characters (now 57); the keyword is now in the description and a heading variant ("Why a CSV seems to remove leading zeros"). Two long list items and a long method paragraph split.
- **Padding and repetition:** none found. The "What else changed" list stays because each item is a count from the run that ranking pages don't give; the fixes section is the only how-to and each fix carries its measured effect.

## Content studio check
- First run: score 85, 0 failed; 7 blockers, 6 of them our own numbers whose claims.md rows didn't hold every figure the checker quoted. Rows 2, 3, 15, 17, 24 and 27 reworded to the post's sentence. Second run: score 91, 0 failed, 1 blocker, 8 sourced.
- **Blocker that stays:** "Dead link: genomebiology.biomedcentral.com … too many redirects". The page redirects through link.springer.com and sets a cookie; curl with cookies gets 200 after 4 redirects (checked 2026-12-17). The checker doesn't keep cookies. It is the publisher's canonical URL, so it stays.
- **Warnings that stay:** github.com robots.txt blocks the checker on our editorial folder (the repo is public). "Keyword in a ## heading" still warns: the heading uses a close variant, and forcing the exact phrase would read badly. "3 paragraphs over 120 words" and 21 words per sentence: the remaining long blocks are the lead list and the two tables, which read better whole.

## After the code review (2026-12-17)
- Lead bullet said local English "swapped the dates in 7 other files"; 2 of the 7 were already swapped in US English, so it now says it fixed 35 and swapped 5 others (as the body and claims 8–9 do).
- "The converter lost nothing" overstated what `ourrule.py` tests: it applies the tool's number rule to the cells, not the tool's own decoding (UTF-8 only; the 82 Windows-1252 files would show replacement characters in the tool). The post now says the rule lost no values; the decoding gap is a Later task. The lead and the fix heading now state the rule exactly (a 0 followed by another digit), since 0.50 still becomes 0.5.
- Scripts: `csvdiff.py` keeps settings it wasn't asked to redo, adds up swap counts for columns sharing a header, reads integers with thousands separators as integers when rounded, and knows the built-in date/time format ids; `quoted.py` records a failed conversion instead of crashing; `sample.py` stops when a catalogue runs out. New tests for each in `test_csvdiff.py` (19). None changes a published number: the swap fix touches only per-column counts, every rounded value in the sample is a decimal (coordinates, areas, lengths), and LibreOffice writes its own format ids (164+), which the existing map already read.
- Checked and left: decimal-comma values in the 8 semicolon files. None of them had a thousands-separator change; a comma-decimal with exactly three decimals in a comma file can't be told from a thousands separator, which the Method limits already cover by testing one program's reading.
