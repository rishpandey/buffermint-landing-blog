# Claims: how many words is a 5-minute speech

`ours:` rows come from `summary.txt` (`node analyze.mjs`, data in `ted.csv`, `oyez.csv`, `oyez-turns.csv`, `sotu.csv`, collected 2026-12-10 by `collect.mjs`).

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | We timed 218 real speeches | ours: summary.txt last lines | 100 TED + 61 court arguments + 57 State of the Union = 218 |
| 2 | TED: median 764 words in 5 minutes, 153 wpm | ours: summary.txt "TED talks, whole video" | median 153 (152.8), 5 min median 764 |
| 3 | Middle 80% of TED speakers between 637 and 887 words | ours: summary.txt | p10 127 → 637, p90 177 → 887 |
| 4 | State of the Union: 521 words in 5 minutes, 104 wpm | ours: summary.txt "State of the Union, on the clock" | median 104, 5 min 521 |
| 5 | Supreme Court: 906 words in 5 minutes, 181 wpm | ours: summary.txt "Supreme Court arguments, clock" | median 181, 5 min 906 |
| 6 | Our word counter uses 130 wpm for speaking time | https://www.buffermint.com/tools/text/word-counter/ (buffermint-tools src/text/word-counter.html:104) | "speaking time 130 words per minute" |
| 7 | 130 wpm was slower than 84 of 100 TED speakers | ours: summary.txt "TED talks at or under 130 wpm" | 16 of 100 at or under 130 |
| 8 | 650 words at a typical TED pace takes about 4 min 15 s | ours: calculation | 650 / 152.8 = 4.25 min = 4 min 15 s |
| 9 | Table of words for 1–10 minutes by setting | ours: summary.txt "Words at the median rate" | values as in the table, rounded to 10 |
| 10 | 3–5 minute talk is 460 to 760 words | ours: summary.txt table | TED 3 min 460, 5 min 760 |
| 11 | 10th percentile 127 wpm → about 640 words; 90th 177 → 890 | ours: summary.txt | p10 127 (637), p90 177 (887) |
| 12 | 100 talks drawn from 4,873 live talks in TED's English catalogue, recorded 2002–2026 | ours: ted-sampling.json, ted.csv | catalogue 5,326, live 4,873; recorded years 2002–2026 |
| 13 | Only 4 of 100 under 117, 16 at or under 130 | ours: summary.txt | below 117: 4%; 16 of 100 |
| 14 | Stage 154, TEDx 152 median wpm | ours: summary.txt by type | TED Stage Talk 154, TEDx Talk 152 |
| 15 | 22 talks of 8 min or less: median 156; 78 longer: 151 | ours: summary.txt | n=22 median 156; n=78 median 151 |
| 16 | Video before the first and after the last spoken line: median 8 s; leaving it out raises the rate under 2% (to 155) | ours: summary.txt | outside the captioned span median 8 s; captioned-span median 155.05 vs clock 152.81 (+1.5%) |
| 17 | Slowest talk 105 wpm, fastest 208, an on-stage conversation | ours: summary.txt min/max; ted.csv | fastest row: serena_williams_and_gayle_king_on_tennis_love_and_motherhood (a conversation) |
| 18 | With applause, a third fewer words | ours: calculation | 521 / 764 = 0.68, 32% fewer |
| 19 | APP records spoken length since 1964, clock starts at "Mr. Speaker" or "Madam Speaker", words with applause notes removed | https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-0 and …-3 | "start time generally begins when the President states, 'Mr. or Madam Speaker...'"; words table removes "audience reaction notations such as 'applause'" and counts with Microsoft Word |
| 20 | 57 addresses, median 104 wpm | ours: summary.txt | n=57, median 104 |
| 21 | 101 for 1964–1979, 106 for 1980–1999, 104 for 2000–2026 | ours: summary.txt | medians 101, 106, 104 |
| 22 | Single addresses ranged from 67 (2019) to 137 (1972) | ours: sotu.csv | 5 Feb 2019: 67.2; 20 Jan 1972: 137.5 |
| 23 | Oyez aligns argument audio to transcripts turn by turn | https://www.oyez.org/ (api.oyez.org case_media) | each turn has start and stop times |
| 24 | 61 arguments of the October 2023 term, median 181 wpm on the clock | ours: summary.txt, oyez.csv | n=61, median 181 |
| 25 | Advocates in turns of 30 s+: 190; justices 159 | ours: summary.txt | advocates median 190 (n=1,912), justices 159 (n=1,246, one under 60 wpm left out) |
| 26 | Penn study of phone conversations: 196 wpm on the clock | https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.pdf | "an overall average rate of 196 words per minute (WPM)" (Switchboard) |
| 27 | A speech-training site puts conversation at 120 to 150 | https://virtualspeech.com/blog/average-speaking-rate-words-per-minute | "Conversational: between 120-150 wpm" |
| 28 | Rule 28 discourages reading a prepared text | https://www.supremecourt.gov/filingandrules/2023RulesoftheCourt.pdf | "Oral argument read from a prepared text is not favored." |
| 29 | 150 words in 70 s = 129 wpm; 5 minutes ≈ 640 words | ours: calculation | 150 × 60 / 70 = 128.6; × 5 = 643 |
| 30 | TED sample rules: English, 3–30 min, not music/dance/poetry/performance; 108 opened to keep 100 | ours: collect.mjs, ted-sampling.json | tried 108, kept 100 |
| 31 | 3,159 turns of 30 s or more | ours: oyez-turns.csv | 3,159 data rows |
| 32 | Presidency Project counts with Word | https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-3 | "computed by using the word count feature in Microsoft Word" |
| 33 | Word and our word counter count "don't" and "state-of-the-art" as one word | https://www.buffermint.com/tools/text/word-counter/ (buffermint-tools src/text/word-counter.html:103) | "'state-of-the-art', … and 'don't' … are one word"; the tool splits on whitespace only (wordList), so a lone dash counts too, as in Word |
| 34 | One turn left out: 51 words in 857 seconds | ours: oyez-turns.csv (media 25483, john_g_roberts_jr), summary.txt "turns under 60 wpm left out: 1" | 857 s, 51 words |
| 35 | Laughter mid-talk stays in both TED figures | ours: lib.mjs cleanTed (span from first to last spoken cue) | mid-talk notes are inside the span |
