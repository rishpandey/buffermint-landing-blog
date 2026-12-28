# Fact-check: 128 vs 320 kbps (review lane t-20261228-blog-post-review, 2026-12-28)

**Experiment rerun:** `bench.py` and `bench_hf.py` from this folder, on the piano-jazz and pop clips from `clips.json` (VPS, `bin/heavy`, the same venv): all 38 main scores and all 48 control scores equal `results.csv` / `results-hf.csv` to 4 decimals. The piano-jazz FLAC downloaded again from its `download` URL has the same SHA-256 as the file benchmarked (d55af3eb…). `python3 analyze.py results.csv results-hf.csv` gives `summary.txt` byte for byte; `screenrule.py` keeps exactly the 11 clips; `test_analyze.py`: 12 tests pass.

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | summary.txt 2.41 / 0.96 MB/min = 2.51 |
| 2 | verified | bench.py SETTINGS: 18 settings; clips.json 11 clips |
| 3 | verified | summary.txt "15% left" (0.061 / 0.408); reran analyze.py |
| 4 | verified | summary.txt wav lossless 4.732 on every clip |
| 5 | verified | summary.txt 4.296 / 4.703 |
| 6 | verified | summary.txt control (b) 4.668 / 4.729 |
| 7 | verified | summary.txt 0.408 → 0.061; results-hf.csv: only piano-jazz (0.184) over 0.08 |
| 8 | fixed | "inside FFmpeg" → "FFmpeg uses": FFmpeg links the external libmp3lame (`ffmpeg -h encoder=libmp3lame`); lame.sourceforge.io: "encoder licensed under the LGPL" (opened 2026-12-28) |
| 9 | verified | summary.txt cutoffs 16,656 / 20,139 Hz |
| 10 | verified | lame.c `optimum_bandwidth` freq_map {128, 17000}, {320, 20500} (sources.debian.org serves a bot check to scripts; read in a mirror of the same file, gypified/libmp3lame) |
| 11 | verified | summary.txt control (a) 17k: 4.522 |
| 12 | fixed | PMC8394048 Table 2 counts ears (46/50/88 ears), not people: now "78% of ears tested at ages 21–30"; 78.3 / 20.0 / 2.3% at 18 kHz match |
| 13 | verified | summary.txt MB/min column |
| 14 | verified | summary.txt MOS med column |
| 15 | verified | summary.txt control (b) column |
| 16 | verified | summary.txt cutoff column |
| 17 | verified | summary.txt CBR steps all positive (+0.296 … +0.059) |
| 18 | verified | 4.698 → 4.714 → 4.725 → 4.729, steps ≤ 0.016 |
| 19 | verified | summary.txt control (a) |
| 20 | verified | summary.txt "3 of 11" |
| 21 | verified | results-hf.csv per-clip gaps |
| 22 | verified | piano-jazz 0.1845, next 0.0753; reproduced in the rerun |
| 23 | fixed | the pop clip doesn't have "little treble to lose" (16–19 kHz at −61 dB, drum and bass is lower at −68 dB with a 0.18 gap); it has a 17 dB step at 15.99 kHz (screen-candidates.txt, profile-candidates.txt). Post now says that and that our screening missed it; Bach: bandwidth 13,781 Hz |
| 24 | fixed | "Everyone aged 21–30" → "Every ear tested at ages 21–30" (Table 2 is per ear); 100/78.3/52.2 and 64.0/20.0/8.0 match; 2.3 / 2.6 / 0% at 18 kHz from 41 on |
| 25 | verified | PMC9244329: 316 participants aged 18–64, EHF 9–16 kHz, thresholds decreasing "as soon as 35 years of age"; published online 28 Jun 2022 |
| 26 | verified | PMC9244329 table, 16 kHz: men 79% / women 75% at 45–54; 48% / 53% at 55–64 |
| 27 | verified | Wang: pulsed tones, HDA-200 earphones, modified Hughson-Westlake, threshold the lowest level heard; Škerková: Sennheiser HDA300, EN ISO 8253-1 |
| 28 | verified | screen-candidates.txt 16–19k: −34.6 to −67.9 dB on the 10 others, −91.0 on Goldberg |
| 29 | fixed | NPR asked listeners to guess "which one was the lossless file", not the best one: reworded |
| 30 | fixed | 36.0% vs 33.3% and 1.6% match; the 32–34% / 29–30% ranges hold for five songs only ("Speed of Sound": 128 kbps 35.6%, WAV 33.7%, 320 30.7%): now says so. npr.org denies scripts; read on the WUNC syndicated copy of the same 2015-06-09 article |
| 31 | verified | summary.txt aac 128 4.479, cutoff 17,286 Hz |
| 32 | verified | opus 64 cutoff 20,187 Hz; 4.572 vs 4.556 |
| 33 | verified | 4.663 vs 4.668 |
| 34 | verified | wiki.xiph.org: Music Storage 96–128; "Opus at 128 KB/s (VBR) is pretty much transparent" |
| 35 | verified | 262.8 / 320.7 = 0.82 |
| 36 | verified | 4.479 vs 4.296; 4.674 vs 4.668 |
| 37 | verified | buffermint-tools src/files/_tools.json how-to text names bitrate choice for both; all three tool pages and the linked article return 200 |
| 38 | verified | clips.json: 6 commons.wikimedia.org, 5 archive.org |
| 39 | verified | `python3 screenrule.py`: 11 keep, 8 filter edges, 2 bandwidth, 1 rising noise; lame320-edge.txt 54.2 dB @ 19.90 kHz |
| 40 | verified | `ffmpeg -version` 8.0.1; libmp3lame0 3.101~svn6525; libopus0 1.6.1 |
| 41 | verified | google/visqol README: "matches C++ ViSQOL v3.3.3 within 0.01 MOS-LQO" |
| 42 | verified | README: "input signals must have a 48kHz sample rate" |
| 43 | verified | README: 1 to 5; "maximum range at ~4.75" |
| 44 | verified | README: "down-mixed to mono" |
| 45 | verified | results files written 2026-12-28; rerun same day |
| 46 | verified | 209 + 264 rows |
| 47 | verified | itu.int: BS.1534-3 (10/2015), "Method for the subjective assessment of intermediate quality level of audio systems" |
| 48 | verified | analyze.py kbps × 60 / 8 / 1000 |
| 49 | verified | summary.txt per-clip median 16% left |
| 50 | verified | added by the review: medians without pop 0.4081 → 0.0633, 84.5% |
| 51 | verified | added by the review (replaces "most adults over 30 can't hear"): Wang Table 2 and Škerková's "as soon as 35 years" |

Copying: distinctive sentences (the NPR paragraph, the hearing-study paragraph, the method lines) are our own wording; the only quote is Xiph's "pretty much transparent" (4 words, attributed and linked).

ArXiv authors checked (Chinen, Lim, Skoglund, Gureev, O'Gorman, Hines).

## Editor

Read as someone deciding whether 320 is worth the space. The opening answers it with numbers in the first paragraph; the table carries the comparison; each section adds something (the lowpass control, who hears it, a human test, other codecs, advice, method). It isn't padded, and the finding (85% of the score gap is above 16 kHz, with a lossless 16 kHz cut scoring like a 128 kbps MP3) isn't on the pages that rank for the phrase, which stop at "most people can't tell". Neutral copy, tools linked where they help, nothing unreleased named, no competitor named. Dates: tool versions and the run date are in the method section.

Changes:
- **Headline hearing claim:** "the range most adults over 30 can't hear" (lede and SEO description) went past the studies, which find most people in their 30s still respond at 16 kHz. Now "where hearing fades from our 30s on", which both studies back; the 18 kHz numbers stay in the bullet.
- **Pop clip:** the "little treble to lose" explanation was wrong. Replaced with what the spectrum shows (a 17 dB step at 16 kHz, a possible sign of a filtered or lossy master), that our screening missed it, and the headline without it (84.5%), so a reader can weigh it.
- **Wang figures** are per ear: worded so.
- **NPR:** the task was to find the lossless file; the per-song ranges hold for five of six songs, and the sixth (more chose 128) is now mentioned, since it supports the post's point.
- **LAME** is the encoder FFmpeg uses, not part of FFmpeg.
