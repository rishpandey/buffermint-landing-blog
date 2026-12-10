# Edit: how many words is a 5-minute speech

Separate pass on 2026-12-10, after the draft, reading the whole post as the reader (someone with a time limit and a script to write).

## Checks
- **Opening answers the question:** now yes, with one number (760 words) and the three settings in the first screen. The draft opened with "650 to 750 words for most speakers", a range our data doesn't support: 650 is near the 10th percentile of the TED sample, not typical.
- **Each section earns its place:** table (the variants people search: 3, 5, 7 minutes), TED (the main finding and the 130 wpm check), applause (why a formal speech needs fewer words), Q&A (the fast end and the conversation research), how-to (turns the numbers into a method), method and sources. No section restates another.
- **Unsourced generalisations removed:** "most calculators use 130" (we checked one, ours), "volunteer-run TEDx", "read from a teleprompter".
- **Headings say what the section finds:** yes.
- **Links:** two tools that help (word counter, teleprompter), one related post (pages per 1,000 words), the editorial folder, seven sources.

## Changes
1. Opening: "650 to 750 words for most speakers" → "about 760 words at a typical TED pace, not the 650 a 130-wpm rule gives" (matches the data).
2. "The figure most calculators use" → "the 130 words per minute our own word counter uses" (we can source ours only).
3. Dropped "volunteer-run" for TEDx and "read from a teleprompter" for the State of the Union: true in general but not sourced here, and not needed.
4. "Mr. Speaker" → "Mr. Speaker" or "Madam Speaker", as the Presidency Project's note says.
5. The State of the Union extremes: replaced a sentence that called them "the spread within each period" (they span periods) with one plain range, 67 (2019) to 137 (1972).
6. Court paragraph: "everyone in the room together averaged a median" → "the median argument ran at … counting everyone who spoke" (a median, not an average); "speech-training sites" → "a speech-training site" (one source); "told not to read" → Rule 28 "discourages" it (its word is "not favored").

## Content studio check

**Run 1** (score 88, 0 failed): the keyword phrase was missing from the opening and the headings, and three lists counted as paragraphs over 120 words. Fixed: the opening now asks the question in the reader's words, the table heading carries it, and list items are separate paragraphs. **Run 2:** score 97, 0 failed.

**Fact-check blockers that stay (6), and why:** all six are our own measurements or a link title, each sourced in `claims.md` as `ours:` (the checker can't read `summary.txt` or `claims.md`): the 80% range (claim 3), the minutes table (9), 4,873 live talks (12), the 2% talking-time gap (16), "1,000 words" in the title of our related post (a link, not a claim), and 3,159 turns (31). **Warnings:** the GitHub folder isn't fetched (GitHub's robots.txt), and "the fastest" is from our data (claim 17).

## Changes after the code review (2026-12-10)
The review of the scripts found that the word count dropped lone dashes (Word and our word counter count them), that the TED "talking" span ended at the start of the last line, and that the copy credited laughter mid-talk to the 9 seconds outside it. Fixed in `lib.mjs`, `analyze.mjs` (also one 857-second Oyez turn left out, NaN-safe shares) and `collect.mjs`; TED (same 100 talks) and Oyez collected again and every number updated: TED 153 wpm (764 words), court 181 (906), advocates 190, justices 159; State of the Union unchanged. Copy: the TED bullet now says "before the first and after the last spoken line" (8 s, under 2%), and says laughter mid-talk stays in; the applause section no longer states the cause as measured ("much of the gap is likely the time the room takes"); its heading became "With applause, a third fewer words".
