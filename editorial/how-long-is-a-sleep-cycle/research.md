# Research: How long is a sleep cycle? Measured in 153 recorded nights (topic 64)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-30, seed "how long is a sleep cycle"): the seed is band high, score 100, suggested on Google, Bing and YouTube (17 lists, best rank 1); 11 of the 37 ideas are band high ("… for adults" 100, "how long is a typical sleep cycle" 100, "how long does a sleep cycle last" 99, "how long is a full sleep cycle" 62, plus baby, nap and 4-month-old forms). Wikipedia "Sleep cycle" (Content studio, matched as the broader article): 2,898 views a month, Dec 2025–Nov 2026 between 2,719 and 5,104. Autosuggest shows the phrases are searched, not how often.
- **Evergreen:** yes. The dataset is fixed (recorded 1987–1991, published 2013) and the question is physiology, which doesn't date. The only dated part is the method line (dataset version, Python version, run date).
- **Our own research:** yes. We measured every complete NREM–REM cycle in the 153 expert-scored home recordings of Sleep-EDF Expanded (78 healthy people aged 25–101), with our own script (`sleepcycles.py`, tested by `test_sleepcycles.py`), under three cycle rules, and tested what our own sleep calculator's wake-up times land on in those nights.
- **Something new:** see `## New angle`. Ranking pages repeat "about 90 minutes" or give a range (70–110, 90–120); none publishes the measured distribution with its script, how much one person's cycle moves from night to night, or what a 90-minute wake-up calculator's times actually land on.

## Method
- **Data:** Sleep-EDF Expanded 1.0.0 (PhysioNet, ODC-By 1.0), the 153 `SC*-Hypnogram.edf` files of the sleep-cassette study (1987–1991, healthy people aged 25–101, two roughly 20-hour home recordings each, no sleep medication; three nights were lost, so 78 people have 153 nights). Scored by technicians in 30-second epochs to the 1968 Rechtschaffen and Kales manual (stages W, 1, 2, 3, 4, R, movement, unscored). Downloaded from PhysioNet's open S3 mirror on 2026-12-30; SHA-256 checked against the release's `SHA256SUMS.txt` (all 153 match). Ages, sex and lights-off times from `SC-subjects.xls`, converted once to `data/SC-subjects.csv` (xlrd 2.0.1 in a throwaway venv; the script reads the CSV). The 44 sleep-telemetry nights (hospital, half on temazepam) are not used.
- **Tool:** Python 3.14.4 standard library only. `python3 -I sleepcycles.py` writes `results.json` (all three rule sets, per-night cycle lists) and prints `summary.txt`; runs in under a second. `python3 -I test_sleepcycles.py`: 16 tests (rules on synthetic nights, and the headline numbers on the real data).
- **Rules (main):** night from lights off; sleep onset = first epoch of stage 1–4 or R (in 7 nights the person was already asleep when lights-off was logged: onset is then the start of that sleep, after the last 10+ min of wake; review fix); the night ends at the last sleep epoch before the first 60-minute run of wake/movement/unscored. REM runs less than 15 minutes apart are one REM period; REM periods after the first must span at least 5 minutes, otherwise they stay inside the NREM period; every REM period needs 15 minutes of NREM before it, so REM within 15 minutes of sleep onset doesn't end a cycle (no night here once onset is fixed, below) (all after Feinberg and Floyd 1979, as the SleepCycles R package documents them). Cycle 1 = sleep onset to end of the first REM period; cycle k = end of REM period k−1 to end of REM period k. The NREM stretch after the last REM period isn't a complete cycle and isn't counted. Wake inside a cycle stays in it (clock time, what a wake-up calculator counts).
- **Checks:** reruns with any REM epoch counting (no 5-minute minimum) and with a 30-minute merge gap. Per person: the median of each person's cycles, and the share within 80–100 min averaged over people, beside the pooled figures. Nine nights had sleep again after the 60-minute end rule within 12 h of lights off (naps or a late return to sleep); they're left out of the cycle count after that point.
- **Calculator test:** our sleep calculator (`buffermint-tools/src/health/sleep-calculator.html`; the wake-up time calculator is the same engine in bedtime mode) uses 90-minute cycles and 15 minutes to fall asleep, and offers wake-up times 3, 4, 5 or 6 cycles after falling asleep (5 "recommended", 6 "ideal"). For each night we looked up the stage scored at those four times, (a) from the real sleep onset (the best case) and (b) from lights off + 15 min (what the calculator assumes). A time after the night's main sleep counts as "after the night"; how many of those find the person asleep again is counted apart. Baseline (matched for time of night, after code review): the same four times from the real onset, shifted by every 30 s from 45 min early to 44.5 min late (an alarm with a random phase), only for cycle counts whose time is inside the night; both columns count only times inside the main sleep.
- **Not done:** the SleepCycles R package (Blume and Cajochen, CRAN) implements the full Feinberg–Floyd criteria including the 120-minute NREM split; R isn't on the VPS, and the split is for analysing cycle content, so we wrote the cycle rules we need in 100 lines of stdlib Python and state them.

## Question
- **Reader:** someone who read "sleep in 90-minute cycles" or uses a sleep calculator and wants to know how long a cycle really is, and whether timing an alarm to it works.
- **Keyword:** `how long is a sleep cycle` (Content studio band high, score 100; Google, Bing, YouTube). Cluster: "… for adults", "… typical", "how long does a sleep cycle last", "how long is a full sleep cycle".
- **Intent:** a number, then whether it holds.

## Results (main rules; `results.json` key `main_gap15_minrem5`; after the review lane's onset fix, 2026-12-30)
- 573 complete cycles in 153 nights (3.7 a night). Median 100.5 min; middle half 82–125; 10th–90th percentile 67–155.8.
- Within 80–100 min: 26.7% pooled (25.4% averaged over people). Under 80: 23.0%. Over 100: 50.3%. Within 70–120: 59.9%.
- First cycle median 92.5 (74–120.5, 151 cycles); later cycles median 103 (85.5–127.5, 422).
- Per person (78): median of people's medians 104.2 (92.5–117.2); lowest 69.5, highest 193.5; 40% of people have a median within 80–100.
- Within one night (134 nights with 3+ cycles): longest minus shortest cycle, median 64.5 min (46.6–92.4).
- Night to night (69 people with 2+ cycles both nights): the person's median moved by a median 12.8 min; more than 15 min for 42%.
- By age: 25–34 median 97 (30.6% in 80–100), 50–64 103 (30.8%), 65–79 101.5 (19.9%), 80–101 95.5 (24.3%).
- Rules check: any REM counts → 603 cycles, median 98, 26.4% in 80–100; 30-min gap → 560, median 103, 26.1%.
- 77% of deep sleep (stages 3+4) fell in the first half of the night (onset to end).
- Calculator (from the real onset; 612 suggested times): 213 after the night's main sleep had ended; of the 399 inside it, wake 13.5%, N1 16.0%, N2 44.4%, deep 3.3%, REM 22.8%. Matched baseline (same four times shifted by every 30 s from −45 to +44.5 min, for the cycle counts whose time is inside the night, shifted times past the end left out; 67,950 epochs in 399 night-and-cycle-count groups, shares taken in each group and averaged equally): wake 14.4%, N1 15.3%, N2 45.0%, deep 3.8%, REM 21.5%. (Pooling the epochs instead gave 14.0/15.0/45.5/3.9/21.6; changed in BM-1928.) From lights off + 15: wake 11.9%, N1 13.7%, N2 49.5%, deep 3.3%, REM 21.6%. After the night's end: 6 cycles (9 h) in 133 of 153 nights (5 of them asleep again by then); 5 cycles (7.5 h) in 60 (5). (Numbers after the review lane's onset fix.)
- Sleep latency (lights off to onset, 0 when already asleep) median 10 min (4.5–21); sleep period median 464.5 min (423–498).

## Sources
- https://physionet.org/content/sleep-edfx/1.0.0/ (PhysioNet): 153 SC files from a 1987–1991 study of age effects in healthy Caucasians aged 25–101, two ~20-hour home recordings, no sleep medication; scored to the 1968 Rechtschaffen and Kales manual with Fpz-Cz/Pz-Oz EEG; ODC-By 1.0; nights lost for subjects 36, 52 (first) and 13 (second); telemetry study = 22 people, temazepam vs placebo, in hospital.
- https://doi.org/10.1109/10.867928 (IEEE, Kemp et al. 2000, the citation PhysioNet asks for; abstract read via Europe PMC): slow-wave microcontinuity paper on the same recordings' programme.
- https://en.wikipedia.org/wiki/Sleep_cycle (Wikipedia): "this cycle takes 70 to 110 minutes"; other sources 90–110 or 80–120; the 90-minute figure was popularised by Nathaniel Kleitman around 1963; cycle boundaries are defined inconsistently (end of REM to end of REM, or other start points).
- https://www.sleepfoundation.org/how-sleep-works/stages-of-sleep (Sleep Foundation, updated 25 Jul 2025): cycles "on average … about 90 minutes"; first cycle often 70–100 min, later cycles 90–120 min; four to six cycles a night.
- https://doi.org/10.2147/NSS.S392038 (Dove Medical Press, Kishi and Van Dongen 2023, Nature and Science of Sleep; full text via Europe PMC PMC10305769): the cycle is "90 to 100 min on average", but "in reality it varies widely within and between individuals from 70 min to 150 min"; cycle characteristics show stable between-person differences in a controlled lab study.
- https://doi.org/10.1016/j.mex.2021.101318 (Elsevier MethodsX, Blume and Cajochen 2021; PMC8374325): the SleepCycles R package; criteria largely after Feinberg and Floyd (1979): NREM periods at least 15 min; REM periods after the first at least 5 min, the first with no minimum; the original criteria were "sometimes underspecified" for code.
- https://doi.org/10.1111/j.1469-8986.1979.tb02991.x (Wiley, Psychophysiology; Feinberg and Floyd 1979, "Systematic trends across the night in human sleep cycles"): the original criteria, as summarised by Blume and Cajochen (the paper itself is paywalled; its record and DOI confirmed via Europe PMC).

## Disagreements
- **The number:** 90 (Sleep Foundation's average, Wikipedia's "standard figure"), 90–100 (Kishi and Van Dongen), 70–110 / 80–120 / 90–110 (Wikipedia's ranges). Our median is 100.5 with the main rules and 98–103 with the checks; the averages agree with ours within about 10 minutes. The ranges are what differ: the 70–120 range many pages give holds 60% of the cycles we measured.
- **First vs later:** Sleep Foundation (first 70–100, later 90–120) matches our direction: first median 92.5, later 103.
- **Definition:** Wikipedia notes boundaries vary; we use end-of-REM to end-of-REM, the Feinberg–Floyd convention the SleepCycles package follows, and show how much two other rule choices move the numbers (median 98–103, share in 80–100 stays 26.1–26.7%).
- **Scoring rules:** the dataset uses the 1968 R&K manual (stages 3 and 4), not today's AASM rules (N3). For cycle boundaries only REM matters, and REM scoring is close between the two; stage 3+4 is reported as "deep".

## New angle
In 153 recorded home nights, only about a quarter of sleep cycles last 80–100 minutes, one person's cycles differ by about an hour within a single night, and the wake-up times a 90-minute sleep calculator (ours) suggests land in light sleep, deep sleep and REM at the same rates as an alarm set at a random point up to 45 minutes either side of them.

## Outline
1. Opening: the answer (median about 100 min, but only 1 in 4 cycles within 80–100) with the key numbers as bullets.
2. What we measured: dataset, rules, script (short).
3. How long cycles really are: distribution table (10-minute bins grouped), first vs later, by age.
4. One person, one night, two nights: within-night spread and night-to-night change.
5. What this does to a sleep calculator: the stage table against the baseline; the "after waking" counts; what we'll change in ours (stated as fact: our tool's assumption doesn't hold; the fix is separate).
6. Where the 90 comes from, and why pages disagree (Kleitman; definitions).
7. Limits.
8. How we measured (method line, script link), Sources.
