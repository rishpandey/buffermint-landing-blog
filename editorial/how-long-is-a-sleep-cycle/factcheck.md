# Fact-check: how-long-is-a-sleep-cycle

Review lane t-20261230-blog-post-review, 2026-12-30, a fresh session that didn't write the post. I read content-factcheck.json first: its warnings are our own figures (`ours:` rows), doi.org/Wiley 403s and the GitHub `tree/main` editorial link (the landing repo is public; it resolves once this merge is pushed). Experiment: all 153 hypnograms match PhysioNet's SHA256SUMS.txt (`sha256sum -c`, 153 ok); a clean rerun of `python3 -I sleepcycles.py` reproduced the lane's results.json byte for byte. The code review then found that in 7 nights the person was already asleep when lights-off was logged (SC4121EC 47 min, SC4332FC 58, SC4482FJ 2, SC4612EA 56, SC4621EV 18, SC4651EP 54, SC4811GG 27): the script started those nights at lights-off, so their first cycle began mid-sleep, and the post's "REM in the first 15 minutes happened on 2 nights" was false (both were REM in the middle of sleep). I fixed `night_bounds` (onset = start of that sleep, after the last 10+ min of wake), made a sleep-onset REM run never merge into the first REM period, reran (573 cycles, small shifts everywhere, no headline changed), and updated every number in the post, claims.md, research.md, STATUS and BLOG-PLAN; 18 tests (3 new) pass, and the saved-results test now also checks `per_night`. Every URL below fetched today. Copying: the prose is built on our own figures; the one Kishi and Van Dongen quote idea is paraphrased and attributed.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | results.json: nights 153, people 78, ages 25–101; PhysioNet: "healthy Caucasians aged 25-101", "recorded … at the subjects homes", scored by "well-trained technicians" |
| 2 | fixed | rerun after the onset fix: 573 cycles, [82.0, 100.5, 125.0]; post 570 → 573 |
| 3 | fixed | 0.267, 0.23, 0.503; post 26% → 27% |
| 4 | verified | 134 nights, [46.6, 64.5, 92.4]: Q3 still over 90 min |
| 5 | verified | 69 people, median 12.8, share over 15 0.42 (unchanged by the fix) |
| 6 | fixed | 13.5/16.0/44.4/3.3/22.8 vs 14.4/15.3/45.0/3.8/21.5 (after BM-1928; was 14.0/15.0/45.5/3.9/21.6); largest gap 1.3 points; table updated |
| 7 | verified | PhysioNet: "1987-1991 study", two ~20-hour recordings, "without any sleep-related medication", nights of subjects 36, 52 (first) and 13 (second) lost |
| 8 | verified | PhysioNet: R&K 1968 manual, technicians; the files' annotations are 30 s multiples (the script refuses anything else) |
| 9 | verified | Blume and Cajochen (PMC8374325): Feinberg and Floyd "were the first to propose formal criteria", "adopted and applied by many researchers" |
| 10 | fixed | Blume and Cajochen: NREMPs at least 15 min ("can include wakefulness and up to <5 min of REM"), later REMPs at least 5 min, first REMP no minimum; the 15-min merge follows from the NREMP minimum (Feinberg and Floyd; also stated as an F&F-derived rule in PMC10869260). Removed "(this happened on 2 nights)": false, see above; after the fix no night has REM in its first 15 min |
| 11 | fixed | medians 98.0, 100.5, 103.0; shares 0.264, 0.267, 0.261; post "98.5" → "98", "26%" → "26–27%" |
| 12 | fixed | histogram summed: 37, 95, 151, 130, 89, 71 of 573; table updated (16%, 12%) |
| 13 | verified | share_70_120 0.599 → 60% |
| 14 | fixed | Wikipedia: "70 to 110 minutes", "Other sources give 90–110 minutes" or "80–120 minutes": three ranges, so "either range" → "any of the ranges … (70–110, 90–110 or 80–120)"; our tool page says "about 70 to 120 minutes" |
| 15 | verified | p10/p90 [67.0, 155.8] |
| 16 | fixed | Sleep Foundation: "The first sleep cycle is often the shortest, ranging from 70 to 100 minutes"; ours now [73.8, 92.5, 120.5] vs later 103; post 94/102.5/73 → 92.5/103/74 |
| 17 | fixed | by_age medians 96.8, 103.0, 101.5, 95.5; shares 0.306, 0.308, 0.199, 0.243; table updated |
| 18 | fixed | IQRs 37.7, 34.9, 50.4, 53.0; cycles a night 4.1, 3.63, 3.74, 3.47. "From 65 the nights held fewer cycles" was misleading (65–79 has more than 50–64): now "the oldest group's nights held the fewest" |
| 19 | verified | per_person_median min 69.5, max 193.5, share 0.397 |
| 20 | fixed | PMC10305769: "has been anecdotally described as '90 minutes', in reality it varies widely within and between individuals from 70 min to 150 min", citing Feinberg and Floyd; the range is background, not the study's own finding (it measured REM-onset intervals in 17 young adults over 11 lab nights). Post no longer says the study "found the same pattern"; it says the paper, citing earlier work, says so, and what their study was |
| 21 | verified | buffermint-tools src/health/sleep-calculator.html: cycle 90, fall 15, plan [6,5,4,3], "recommended" 5, "ideal" 6; _tools.json wake-up-time-calculator = same engine, bed mode |
| 22 | verified | from_lights_off_plus_15 0.119/0.137/0.495/0.033/0.216 (unchanged: it uses logged lights-off) |
| 23 | verified | 0.77 |
| 24 | verified | 3 × 90 = 270 min = 4.5 h |
| 25 | fixed | 6 cycles: 133 (5 asleep again); 5 cycles: 60 (5); post 134/63 → 133/60 |
| 26 | fixed | sleep_period_min median 464.5 = 7.7 h; post 7.6 → 7.7 |
| 27 | verified | Wikipedia: "popularized by Nathaniel Kleitman around 1963" |
| 28 | verified | Wikipedia: ranges and "from the end of one REM period to the end of the next" or "from the beginning of REM, or from the beginning of non-REM stage 2"; Kishi: 90–100 min average (intro) |
| 29 | verified | PhysioNet: telemetry study in hospital, "one of which was after temazepam intake, and the other of which was after placebo intake" |
| 30 | verified | PhysioNet R&K 1968; Wikipedia NREM: "In 2007, these were combined into just stage 3" |
| 31 | verified | PhysioNet: Open Data Commons Attribution License v1.0; 153 sums match (rerun today) |
| 32 | verified | Python 3.14.4; rerun 0.43 s |
| 33 | verified | Sleep Foundation: "Updated July 25, 2025" |
| 34 | fixed | as rows 2, 3 and 5 |
| 35 | fixed | as row 17 |
| 36 | fixed | as row 6 |
| 37 | verified | added by review: SC-subjects.csv ages are 25–34 and 50–101, none 35–49; the post now says so above the age table |
| 38 | verified | added by review: results.json `nights_asleep_at_lights_off` 7; the post says how those nights are counted |

Also checked: the Kemp et al. 2000 and Feinberg and Floyd 1979 DOIs resolve (IEEE, Wiley) and match their titles in Europe PMC; the Blume and Kishi DOIs resolve.

## Editor

Read as someone who heard "90-minute cycles" or uses a sleep calculator. The first paragraph answers (about 90–100 on average), and the bullets give the finding that matters: only about a quarter of cycles sit in 80–100 minutes, cycles swing within a night and between nights, and a 90-minute alarm does no better than one at a random point nearby. Each section earns its place: method (short, rules stated), distribution, within-person spread, the calculator test against a matched baseline, why pages disagree, limits, method line. No filler, no tip list, honest about our own tool. Neutral copy: only public /tools pages are linked; no products, no funnel. Dates: no prices; the run date and dataset version sit in "How we measured".
- Changed: every number moved by the onset fix (rows 2–6, 11–12, 16–18, 25–26), the "2 nights" sleep-onset REM line removed, and one sentence added on the 7 nights asleep at lights-off.
- Changed: the Kishi and Van Dongen paragraph (row 20) no longer credits their lab study with a finding it cited; the Wikipedia ranges (row 14); the age sentence (row 18); a note that the study had no one aged 35–49; seo_description "median was 100 minutes" → "about 100 minutes" (the body says 100.5).
- Fixed later (BM-1928, lane t-20261230-landing-sleepcycles-laters, 2026-12-30): the baseline weighted each cycle count by its in-night shifted samples, so counts near the end of sleep weighed less than in the calculator column. It now takes shares within each night and cycle count and averages those 399 groups equally; the baseline column moved by at most 0.5 points (now 14.4/15.3/45.0/3.8/21.5), the largest gap to the calculator is 1.3 points (REM), and "within two points" still holds. SC-subjects.csv is now pinned to the source XLS by a test: the XLS checksum against SHA256SUMS.txt, the CSV's own checksum as verified (all 153 rows matched the XLS read with LibreOffice), and five rows checked value by value.
- Date: 2026-12-30 (2 days after the 2026-12-28 post), true for the post and the run.
