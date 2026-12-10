# Fact-check: how-many-words-is-a-5-minute-speech

Review lane t-20261209-blog-post-review, 2026-12-10. Every row of `claims.md` checked. `ours:` rows: `node analyze.mjs` rerun on buffermint-vps reproduced the lane's `summary.txt` exactly, and the data was spot-checked against the sources the same evening: both Presidency Project tables fetched fresh and parsed (all 57 lane rows matched on length and words), two TED transcripts recounted (alvin_irby: 437 s, 899 words, span 0.9–428.4 s; james_balog: 1,142 s, 2,986 words, as in ted.csv) and one Oyez argument recounted (media 25618: 7,497 words, 2,574.8 s, as in oyez.csv). `content-factcheck.json` read first: its 6 blockers are our own numbers or a link title (claims 3, 9, 12, 16, 31, and "1,000 words" in a related post's title) and its 2 warnings are the GitHub folder (robots.txt) and "the fastest" (claim 17); all checked below.

**Fixed in review (commit ad3408a), after the code review and my reading of the source pages:**
- The Presidency Project's minutes table marks the 7 first-year addresses (1989, 1993, 2001, 2009, 2017, 2021, 2025) 'NOT a "State of the Union"', and the lane's data counted them as State of the Union addresses. They are left out now (`collect.mjs` `apTable`, with a test).
- The table gives 4 Reagan addresses (1983, 1985, 1986, 1988) only as "apx. N min."; the lane left them out without saying so, while the post said "every address since 1964". The post now says what was left out and why.
- The Project removes "All 'em dashes' between clauses" before its Word count, but the lane counted lone dashes in TED and Oyez, so "the three sets match" was false. `countWords` now leaves out lone dashes (with a test); this took 0.5% of TED words and 2.7% of court words.
- TED (the same 100 talks, same 5,326/4,873 catalogue), Oyez and the SOTU data were collected again, and every number in the post, `claims.md`, `research.md`, BLOG-PLAN and STATUS was updated: 211 speeches; TED 152 wpm (762 words); court 176 (882); SOTU 105 (523, n=50). The title changed to "211 speeches", so the cover was drawn again (`bin/blog-cover`, hash 1629c5) and the old cover removed.

| # | Verdict | Evidence |
|---|---|---|
| 1 | fixed | was 218; now 100 + 61 + 50 = 211 (summary.txt last lines) |
| 2 | fixed | was 153/764; summary.txt now median 152 (152.41), 5 min 762 |
| 3 | fixed | was 637–887; p10 127 → 636, p90 176 → 881 |
| 4 | fixed | was 104/521; n=50, median 105, 5 min 523 |
| 5 | fixed | was 181/906; court median 176, 5 min 882 |
| 6 | verified | buffermint-tools src/text/word-counter.html:78 `time(s.words / 130)`, :104 "speaking time 130 words per minute" |
| 7 | verified | summary.txt "TED talks at or under 130 wpm, whole video: 16 of 100" (unchanged after the recount) |
| 8 | verified | 650 / 152.41 = 4.26 min ≈ 4 min 15 s ("about") |
| 9 | fixed | table updated to summary.txt "Words at the median rate": court 2/3/5/7/10 min = 350/530/880/1,230/1,760; TED 2 and 10 min = 300, 1,520; SOTU 10 min = 1,050 |
| 10 | verified | TED 3 min 460, 5 min 760 |
| 11 | fixed | 90th percentile now 176 → 880 (was 177 → 890); 10th 127 → about 640 |
| 12 | verified | ted-sampling.json catalogue 5,326, live 4,873 (same on my re-collection); ted.csv recorded 2002-02-02 to 2026-04-17 |
| 13 | verified | summary.txt below 117: 4%; at or under 130: 16 of 100 |
| 14 | fixed | Stage 153, TEDx 151 (were 154, 152) |
| 15 | fixed | n=22 median 156; n=78 now 150 (was 151) |
| 16 | fixed | lead median 8 s; captioned-span 154.36 vs clock 152.41 = +1.3%; post now "about 1% (to 154)" (was "under 2% (to 155)") |
| 17 | fixed | max now 206 (was 208); fastest row is serena_williams_and_gayle_king_on_tennis_love_and_motherhood, a conversation on stage; min 105 |
| 18 | verified | 523 / 762 = 0.69, 31% fewer: "a third" holds as a round figure |
| 19 | fixed | APP minutes page: "start time generally begins when the President states, 'Mr. or Madam Speaker...'"; words page removes "audience reaction notations such as 'applause'" (fetched 2026-12-10). "every address" changed to "the addresses", since 4 have only estimates |
| 20 | fixed | was 57 addresses, 104; now 50 addresses, median 105, with the 7 non-SOTU and 4 estimated rows named in the post |
| 21 | fixed | medians 101, 106, 105 (was 104 for 2000–2026) |
| 22 | verified | sotu.csv: 5 Feb 2019, 4,945 s, 5,540 words = 67.2; 20 Jan 1972, 1,735 s, 3,976 words = 137.5; both match the APP tables fetched today |
| 23 | verified | api.oyez.org case_media/oral_argument_audio/25618: every turn has `start` and `stop` |
| 24 | fixed | n=61, median now 176 (was 181) |
| 25 | fixed | advocates 186 (n=1,912), justices 156 (n=1,246) (were 190, 159) |
| 26 | verified | Yuan, Liberman, Cieri (Interspeech 2006) PDF: "an overall average rate of 196 words per minute (WPM)"; authors at Penn / LDC |
| 27 | verified | virtualspeech.com: "Conversational : between 120-150 wpm" |
| 28 | verified | 2023 Rules of the Court PDF, Rule 28.1: "Oral argument read from a prepared text is not favored." |
| 29 | verified | 150 × 60 / 70 = 128.6 → 129; × 5 = 643 → about 640 |
| 30 | verified | ted-sampling.json tried 108, kept 100 (2 language, 6 performance); filters in collect.mjs |
| 31 | verified | oyez-turns.csv 3,159 data rows after the re-collection |
| 32 | verified | APP words page: "word count feature in Microsoft Word" |
| 33 | fixed | the count now leaves out lone dashes, as the APP does ("All 'em dashes' between clauses in sentences" removed); "don't" and "state-of-the-art" are one word in Word and in our counter (word-counter.html:103) |
| 34 | verified | oyez-turns.csv media 25483 john_g_roberts_jr 857.00 s, 51 words (unchanged after the recount); summary.txt "left out: 1" |
| 35 | verified | lib.mjs cleanTed: the span runs from the first to after the last spoken cue, so mid-talk (Laughter) cues fall inside it |

**Copying:** the post quotes no source; I compared its State of the Union, Rule 28 and conversation-research sentences with the source pages: all paraphrased, nothing longer than a phrase in common.

## Editor

Read as someone with a 5-minute slot and a script to write. The opening answers the question with one number and the setting matters; the table covers the 3, 5 and 7 minute searches; each section adds a finding (TED rate, applause, Q&A, a method) and none restates another; "How we measured" and the published data let a reader check it. The new angle is real: no ranking page times real speeches, and the spread by setting (523 / 762 / 882 words) plus "84 of 100 TED speakers ran faster than 130 wpm" can't be had elsewhere. Neutral copy: only public free tools linked (word counter, teleprompter), no products named, no funnel. Dates: the data is dated (10 December 2026, the term, the years) and nothing in it goes stale.

Changes I made beyond the fact-check fixes above:
1. Applause section: added why 7 first-year addresses and 4 estimated ones are left out, in one sentence, and "every address since 1964" became "the addresses since 1964".
2. Q&A section: "That matches research on conversation better than the coaching advice does" → "That sits closer to research on conversation than to the coaching advice": at 176/186 wpm the court is nearer 196 than 120–150, but "matches" overstated it.
3. "How we measured": the SOTU bullet names the left-out rows; the counting bullet says lone dashes are left out, as the Presidency Project does, which is now what makes the three sets match.
4. Title and description: 218 → 211 speeches, 910 → 880 words in live Q&A; cover redrawn.
