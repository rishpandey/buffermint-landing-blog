---
featured_image: assets/img/uploads/how-long-is-a-sleep-cycle-cover-2beaf1-1200.jpeg
featured_thumbnail: assets/img/uploads/how-long-is-a-sleep-cycle-cover-2beaf1-600.jpeg
title: "How long is a sleep cycle? Measured in 153 recorded nights"
seo_description: "How long is a sleep cycle? In 153 expert-scored nights the median was 100 minutes, but only 1 in 4 cycles lasted 80–100. Data, script and a calculator test."
keyword: how long is a sleep cycle
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-30
extends: _layouts.post
---

How long is a sleep cycle? The usual answer is 90 minutes. We measured every complete cycle in 153 nights of sleep recorded at home and scored by sleep technicians, from 78 healthy adults aged 25 to 101. The typical cycle came out close to the usual answer. The cycles themselves didn't.

- **The median cycle lasted 100.5 minutes.** Half of all 570 cycles fell between 82 and 125 minutes.
- **Only 26% lasted 80–100 minutes.** About as many were shorter than 80 minutes (23%), and half were longer than 100.
- **One night holds very different cycles.** In a typical night with three or more cycles, the longest was about an hour longer than the shortest.
- **The same person changes from night to night.** A person's median cycle moved by about 13 minutes, typically, between their two recorded nights, and by more than 15 minutes for 42% of the 69 people we could compare.
- **A 90-minute wake-up calculator does no better than chance.** We checked the wake-up times our own [sleep calculator](/tools/health/sleep-calculator/) suggests against these nights. They landed in light sleep, deep sleep and REM sleep at the same rates as an alarm set at a random point up to 45 minutes either side of them.

So "about 90 to 100 minutes" is a fair answer for an average. It's a poor guide to any one cycle, which is what a wake-up time depends on.

## What we measured

The nights come from Sleep-EDF Expanded, an open data set on [PhysioNet](https://physionet.org/content/sleep-edfx/1.0.0/). Its sleep-cassette study recorded healthy people at home in 1987–1991, two nights each, with no sleep medication. Technicians scored each 30-second stretch of each night as awake, sleep stage 1 to 4, or REM (rapid eye movement) sleep. A few nights were lost, which leaves 153.

A sleep cycle is one round of non-REM sleep followed by a REM period. We measured each cycle from the end of one REM period to the end of the next, and the first one from falling asleep. That follows the criteria Feinberg and Floyd set out in 1979, which many sleep researchers have adopted since (they are described, and turned into code, in [Blume and Cajochen's paper on the SleepCycles package](https://doi.org/10.1016/j.mex.2021.101318)):

- REM stretches less than 15 minutes apart count as one REM period.
- A cycle needs at least 15 minutes without REM before its REM period (brief waking included), so REM in the first 15 minutes of sleep doesn't end one (this happened on 2 nights).
- After the first one, a REM period must last at least 5 minutes to end a cycle.
- The non-REM sleep after the last REM period of the night isn't a complete cycle, so it isn't counted.

We also ran the numbers with two other choices: counting any REM at all, and merging REM stretches up to 30 minutes apart. The median moved between 98.5 and 103 minutes. The share of cycles within 80–100 minutes stayed at 26% under all three.

## How long is a sleep cycle in recorded nights

Here is how the 570 complete cycles spread out (main rules):

| Cycle length | Cycles | Share |
|---|---|---|
| Under 60 min | 37 | 6% |
| 60 to under 80 min | 95 | 17% |
| 80 to under 100 min | 148 | 26% |
| 100 to under 120 min | 131 | 23% |
| 120 to under 150 min | 86 | 15% |
| 150 min or more | 73 | 13% |

The most common lengths do sit around 90 to 100 minutes, but the peak is low and wide. Even the 70–120 minute range in our own calculator's notes, wider than either range on [Wikipedia](https://en.wikipedia.org/wiki/Sleep_cycle) (70–110 or 80–120 minutes), held only 60% of the cycles we measured. One cycle in ten was shorter than 67 minutes, and one in ten was longer than 156.

The first cycle of the night was shorter than the rest, as the [Sleep Foundation](https://www.sleepfoundation.org/how-sleep-works/stages-of-sleep) says: a median of 94 minutes, against 102.5 for later cycles. Both still spread widely. The middle half of first cycles ran from 73 to 121 minutes.

Age changed less than we expected:

| Age | People | Median cycle | Cycles within 80–100 min |
|---|---|---|---|
| 25–34 | 20 | 97 min | 31% |
| 50–64 | 22 | 103 min | 30% |
| 65–79 | 20 | 101.5 min | 20% |
| 80–101 | 16 | 97 min | 23% |

Older people's cycles were no longer on average. From 65 on they were more scattered (the middle half spanned 52 to 55 minutes, against 35 to 38 below 65), and the nights held fewer complete cycles (3.4 a night at 80 and over, against 4.1 at 25–34).

## One person, one night, two nights

If cycles vary only between people, you could learn your own length and set an alarm by it. The data says that wouldn't work.

- **Within a night:** in the 134 nights with at least three complete cycles, the longest cycle was a median 64.5 minutes longer than the shortest. For a quarter of those nights, the gap was more than an hour and a half.
- **Between two nights:** for the 69 people with at least two cycles on both nights, the median of their cycles moved by 12.8 minutes, typically, from one night to the other.
- **Between people:** each person's own median ranged from 69.5 to 193.5 minutes. Only 40% of people had a median within 80–100 minutes.

A [2023 laboratory study by Kishi and Van Dongen](https://doi.org/10.2147/NSS.S392038) found the same pattern under strict lab conditions. It calls the 90 minutes anecdotal, and says real cycles vary widely within and between people, from 70 to 150 minutes. Our nights add the home setting, and an age range up to 101.

## What this does to a sleep calculator

Sleep calculators, ours included, count whole cycles of a fixed length from the moment you fall asleep and suggest waking at the end of one. The idea is that the end of a cycle finds you in light sleep or waking, not deep in sleep. Our [sleep calculator](/tools/health/sleep-calculator/) and its bedtime mode, the [wake-up time calculator](/tools/health/wake-up-time-calculator/), use 90-minute cycles and 15 minutes to fall asleep. They offer times 3, 4, 5 or 6 cycles after falling asleep.

We put those four times on each of the 153 nights and looked up the stage the technicians had scored there. To give the calculator its best case, we counted from the moment each person actually fell asleep. Then we did the same for an alarm that ignores cycles: the same four times, shifted by every step of 30 seconds from 45 minutes early to 45 minutes late. That compares the calculator's times with others at the same time of night:

| Stage at the time | Calculator's times | Same times, shifted up to 45 min |
|---|---|---|
| Awake | 13.7% | 14.0% |
| Stage 1 (lightest sleep) | 15.7% | 15.1% |
| Stage 2 | 44.1% | 45.5% |
| Deep sleep (stages 3 and 4) | 3.3% | 3.8% |
| REM sleep | 23.3% | 21.6% |

The two columns match within two points everywhere. Timing the alarm to 90-minute cycles found light sleep no more often than an alarm set at random. Counting from lights-off plus 15 minutes, as the calculator assumes, gave the same picture (12% awake, 14% stage 1, 50% stage 2, 3% deep, 22% REM). Both columns count only times inside the night's main sleep.

Deep sleep was rare at all of these times, but not because of the cycle timing. In these nights, 77% of deep sleep came in the first half of the night, and every suggested time is at least four and a half hours in.

The longer suggestions often came after the night was over. Six cycles, nine hours after falling asleep, which our calculator labels "ideal", came after the night's main sleep had ended in 134 of the 153 nights: after the first hour or more without sleep, or after scoring stopped. In 5 of those nights the person had fallen asleep again by then. Five cycles, 7.5 hours, labelled "recommended", came after the main sleep in 63 nights (again 5 of them asleep again). These people slept their normal nights at home, a median of 7.6 hours from falling asleep to the end of their main sleep.

Our calculator's assumption doesn't hold, and its page says too little about that. We'll change what it promises.

## Why pages disagree about the number

The 90-minute figure was popularised by the sleep researcher Nathaniel Kleitman around 1963, [Wikipedia notes](https://en.wikipedia.org/wiki/Sleep_cycle). Pages that cite it differ for two reasons. First, they mix an average with a range: averages of 90 to 100 minutes and ranges such as 70–110 or 80–120 are all quoted as "the" length. Second, the boundaries of a cycle aren't defined the same way everywhere. Some count from the end of REM, some from the start of REM or of stage 2.

## Limits

- One data set: 78 people, recorded 1987–1991. The people were healthy and took no sleep medication. We left out the data set's hospital nights, where half the nights followed a sleeping pill.
- The nights were scored to the 1968 Rechtschaffen and Kales rules, which split deep sleep into stages 3 and 4. Since 2007 the standard rules [merge them into one stage](https://en.wikipedia.org/wiki/Non-rapid_eye_movement_sleep). Only REM sets the cycle boundaries here.
- We count clock time. A brief awakening inside a cycle stays in it, as it does for a wake-up calculator.
- This describes what the recordings show. It isn't medical advice. Long-running sleep problems are a question for a doctor.

## How we measured

- **Data:** Sleep-EDF Expanded 1.0.0 (PhysioNet, Open Data Commons Attribution licence), the 153 sleep-cassette hypnograms, downloaded and checksum-verified on 30 December 2026. Ages and lights-off times from the data set's subject table.
- **Tool:** our own script, Python 3.14 standard library only, with tests. It reads the scored stages from the files, finds sleep onset after lights-off, ends the night at the first hour-long awakening, and applies the rules above.
- **Files:** the script, its tests, the data and the full results (every night's cycles, all three rule sets, the calculator test) are in our [editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-long-is-a-sleep-cycle). It runs in under a second.

## Sources

- [Sleep-EDF Expanded database, version 1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/), PhysioNet: the recordings, how they were made and scored, and the licence.
- Kemp B. et al., [Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG](https://doi.org/10.1109/10.867928), IEEE Transactions on Biomedical Engineering, 2000: the citation the data set asks for.
- Blume C. and Cajochen C., ['SleepCycles' package for R](https://doi.org/10.1016/j.mex.2021.101318), MethodsX, 2021: the Feinberg and Floyd cycle criteria, as code.
- Feinberg I. and Floyd T. C., [Systematic trends across the night in human sleep cycles](https://doi.org/10.1111/j.1469-8986.1979.tb02991.x), Psychophysiology, 1979: the original criteria.
- Kishi A. and Van Dongen H. P. A., [Phenotypic interindividual differences in the dynamic structure of sleep in healthy young adults](https://doi.org/10.2147/NSS.S392038), Nature and Science of Sleep, 2023.
- [Sleep cycle](https://en.wikipedia.org/wiki/Sleep_cycle), Wikipedia: the quoted ranges and the history of the 90-minute figure.
- [Stages of sleep](https://www.sleepfoundation.org/how-sleep-works/stages-of-sleep), Sleep Foundation, updated July 2025: first and later cycle lengths.
