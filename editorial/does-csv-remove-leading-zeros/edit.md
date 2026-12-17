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
