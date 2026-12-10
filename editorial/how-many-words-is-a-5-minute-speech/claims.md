# Claims: how many words is a 5-minute speech

`ours:` rows come from `summary.txt` (`node analyze.mjs`, data in `ted.csv`, `oyez.csv`, `oyez-turns.csv`, `sotu.csv`, collected 2026-12-10 by `collect.mjs`).

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | We timed 211 real speeches | ours: summary.txt last lines | 100 TED + 61 court arguments + 50 State of the Union = 211 |
| 2 | TED: median 762 words in 5 minutes, 152 wpm | ours: summary.txt "TED talks, whole video" | median 152 (152.4), 5 min median 762 |
| 3 | Middle 80% of TED speakers between 636 and 881 words | ours: summary.txt | p10 127 → 636, p90 176 → 881 |
| 4 | State of the Union: 523 words in 5 minutes, 105 wpm | ours: summary.txt "State of the Union, on the clock" | median 105, 5 min 523 |
| 5 | Supreme Court: 882 words in 5 minutes, 176 wpm | ours: summary.txt "Supreme Court arguments, clock" | median 176, 5 min 882 |
| 6 | Our word counter uses 130 wpm for speaking time | https://www.buffermint.com/tools/text/word-counter/ (buffermint-tools src/text/word-counter.html:104) | "speaking time 130 words per minute" |
| 7 | 130 wpm was slower than 84 of 100 TED speakers | ours: summary.txt "TED talks at or under 130 wpm" | 16 of 100 at or under 130 |
| 8 | 650 words at a typical TED pace takes about 4 min 15 s | ours: calculation | 650 / 152.4 = 4.26 min ≈ 4 min 15 s |
| 9 | Table of words for 1–10 minutes by setting | ours: summary.txt "Words at the median rate" | values as in the table, rounded to 10 |
| 10 | 3–5 minute talk is 460 to 760 words | ours: summary.txt table | TED 3 min 460, 5 min 760 |
| 11 | 10th percentile 127 wpm → about 640 words; 90th 176 → 880 | ours: summary.txt | p10 127 (636), p90 176 (881) |
| 12 | 100 talks drawn from 4,873 live talks in TED's English catalogue, recorded 2002–2026 | ours: ted-sampling.json, ted.csv | catalogue 5,326, live 4,873; recorded years 2002–2026 |
| 13 | Only 4 of 100 under 117, 16 at or under 130 | ours: summary.txt | below 117: 4%; 16 of 100 |
| 14 | Stage 153, TEDx 151 median wpm | ours: summary.txt by type | TED Stage Talk 153, TEDx Talk 151 |
| 15 | 22 talks of 8 min or less: median 156; 78 longer: 150 | ours: summary.txt | n=22 median 156; n=78 median 150 |
| 16 | Video before the first and after the last spoken line: median 8 s; leaving it out raises the rate about 1% (to 154) | ours: summary.txt | outside the captioned span median 8 s; captioned-span median 154.36 vs clock 152.41 (+1.3%) |
| 17 | Slowest talk 105 wpm, fastest 206, an on-stage conversation | ours: summary.txt min/max; ted.csv | fastest row: serena_williams_and_gayle_king_on_tennis_love_and_motherhood (a conversation) |
| 18 | With applause, a third fewer words | ours: calculation | 523 / 762 = 0.69, 31% fewer |
| 19 | APP records spoken length of the addresses since 1964, clock starts at "Mr. Speaker" or "Madam Speaker", words with applause notes removed | https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-0 and …-3 | "start time generally begins when the President states, 'Mr. or Madam Speaker...'"; words table removes "audience reaction notations such as 'applause'" and counts with Microsoft Word |
| 20 | 50 addresses left, median 105 wpm; 7 first-year addresses marked not a State of the Union and 4 Reagan addresses with estimated lengths left out | ours: summary.txt; collect.mjs apTable and its stderr; APP minutes table | n=50, median 105; APP rows "1989 NOT a \"State of the Union\"" (also 1993, 2001, 2009, 2017, 2021, 2025) and "apx. 46 min." (1983), "apx. 40 min." (1985), "apx. 31 min." (1986), "apx. 44 min." (1988) |
| 21 | 101 for 1964–1979, 106 for 1980–1999, 105 for 2000–2026 | ours: summary.txt | medians 101, 106, 105 |
| 22 | Single addresses ranged from 67 (2019) to 137 (1972) | ours: sotu.csv | 5 Feb 2019: 67.2; 20 Jan 1972: 137.5 |
| 23 | Oyez aligns argument audio to transcripts turn by turn | https://www.oyez.org/ (api.oyez.org case_media) | each turn has start and stop times |
| 24 | 61 arguments of the October 2023 term, median 176 wpm on the clock | ours: summary.txt, oyez.csv | n=61, median 176 |
| 25 | Advocates in turns of 30 s+: 186; justices 156 | ours: summary.txt | advocates median 186 (n=1,912), justices 156 (n=1,246, one under 60 wpm left out) |
| 26 | Penn study of phone conversations: 196 wpm on the clock | https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.pdf | "an overall average rate of 196 words per minute (WPM)" (Switchboard) |
| 27 | A speech-training site puts conversation at 120 to 150 | https://virtualspeech.com/blog/average-speaking-rate-words-per-minute | "Conversational: between 120-150 wpm" |
| 28 | Rule 28 discourages reading a prepared text | https://www.supremecourt.gov/filingandrules/2023RulesoftheCourt.pdf | "Oral argument read from a prepared text is not favored." |
| 29 | 150 words in 70 s = 129 wpm; 5 minutes ≈ 640 words | ours: calculation | 150 × 60 / 70 = 128.6; × 5 = 643 |
| 30 | TED sample rules: English, 3–30 min, not music/dance/poetry/performance; 108 opened to keep 100 | ours: collect.mjs, ted-sampling.json | tried 108, kept 100 |
| 31 | 3,159 turns of 30 s or more | ours: oyez-turns.csv | 3,159 data rows |
| 32 | Presidency Project counts with Word | https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-3 | "computed by using the word count feature in Microsoft Word" |
| 33 | Word and our word counter count "don't" and "state-of-the-art" as one word; the Presidency Project takes out dashes between clauses, so we leave out lone dashes too | https://www.buffermint.com/tools/text/word-counter/ (buffermint-tools src/text/word-counter.html:103); https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-3; ours: lib.mjs countWords | "'state-of-the-art', … and 'don't' … are one word"; APP removes "All \"em dashes\" between clauses in sentences" before counting |
| 34 | One turn left out: 51 words in 857 seconds | ours: oyez-turns.csv (media 25483, john_g_roberts_jr), summary.txt "turns under 60 wpm left out: 1" | 857 s, 51 words |
| 35 | Laughter mid-talk stays in both TED figures | ours: lib.mjs cleanTed (span from first to last spoken cue) | mid-talk notes are inside the span |
