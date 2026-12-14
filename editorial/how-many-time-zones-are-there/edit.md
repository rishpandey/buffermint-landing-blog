# Edit: how-many-time-zones-are-there

Read the whole draft as an editor on 2026-12-14, after drafting, checking it against `results.json` and `summary.txt`.

## Changes
- **Opening promised "when to use each" and didn't deliver.** Each of the five bullets now says what the number is good for (quiz answer, scheduling apps, past timestamps, accepted names).
- **The 38 that readers see everywhere** was added in the edit pass, then removed after code review: its only source is a competitor's page, which public copy doesn't name (owner rule, 2026-11-19).
- **Corrected a causal claim.** The draft said rule changes fall "because fewer places use daylight saving time each decade". The script's new `countries_with_dst` count shows DST use peaked around 1990 (60 codes in 1980, 93 in 1990, 76 in 2020, 68 planned for 2027), so it isn't "each decade". Now: "one reason", with those numbers.
- **Removed an unsourced aside:** Ramadan "moves about 11 days earlier each year" became "falls on different dates each year".
- **Non-whole-hour list:** "+9:30 and +10:30 (central and southern Australia)" was loose: +10:30 is Adelaide's summer time and Lord Howe Island's standard time. Split and named.
- **France:** the draft said the 12/13 counts "add Clipperton and Adélie Land". Wikipedia's 12 already includes Clipperton and adds Adélie Land for 13; reworded to match, with the source linked, and moved into the notes list (now "four numbers need a note").
- **Python row:** "the legacy names live in a separate package" was a claim about Ubuntu packaging we didn't verify; replaced by what we measured (113 old aliases not installed on our server).
- **Tense:** Cuba "didn't fall back" became "decided not to fall back on 1 November" (the source is the 27 October release note). Palestine "as they do every year" was wrong (no change in 2017 in our data): now "changed again".
- **Small fixes:** "eight months" → "about eight months a year"; "Most of the 39" → "37 of the 39"; "65 countries" → "65 countries and territories" (the codes include territories); the −12 remark now links the page that says it (Wikipedia).
- **Show the work:** the How we counted section links the editorial folder with the script, tests and results, as earlier posts do.

## Content studio check
- First run (2026-12-14): score 91, 0 failed; warnings: keyword not in a `##` heading, not in the opening paragraph, 3 paragraphs over 120 words. Fact-check: 0 blockers, 1 warning.
- Fixed: the opening now asks the question in the keyword's words; the country heading is "How many time zones are there in each country".
- Second run: score 97, 0 failed, 0 blockers. What stays:
  - "3 paragraphs over 120 words": all three are bulleted lists (the five answers, the four country notes, How we counted) that the checker reads as one block; each item is under 50 words, and splitting a list would break it.
  - The one fact-check warning is the GitHub link to this folder, which Content studio can't fetch (github.com robots.txt). The folder is on the branch; it resolves once merged to main.

## Code review fixes (2026-12-14)
- Vancouver and Phoenix matched in summer and differed in winter before 2026; the draft said "every summer". Fixed.
- The lead's "about 7 a year since 2016" contradicted the table's 8.8; now "about 9 (under 7 without Morocco and Western Sahara)". Decades labelled 1971–1980 and 2011–2020, as computed.
- "Grouped by offset and name" was by abbreviation; reworded. Python's 486 explained (485 names + `localtime`).
- Rule-change counts rerun on the default build: identical, now said in How we counted.
