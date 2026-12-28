# Claims: 128 vs 320 kbps

Every checkable claim in the post. `ours:` rows come from `summary.txt` (`python3 analyze.py results.csv results-hf.csv`), the CSVs, `screen-candidates.txt` or `clips.json` in this folder.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | Is a 320 kbps MP3 worth 2.5 times the space of a 128 kbps one? | ours: summary.txt | MB/min 2.41 (cbr320) / 0.96 (cbr128) = 2.51 |
| 2 | we encoded 12 lossless music clips both ways, plus 16 other settings | ours: bench.py SETTINGS, clips.json | 18 settings (6 MP3 CBR, 3 MP3 VBR, 5 AAC, 4 Opus) on 12 clips |
| 3 | when we took the sound above 16 kHz out of the comparison, 85% of the difference went with it | ours: summary.txt control (b) | "median gap at 16 kHz over the median full-band gap (0.400): 15% left"; "per clip, share of its own gap left at 16 kHz: median 15%" |
| 4 | a perfect copy of our clips scores 4.73 | ours: summary.txt | wav lossless median 4.732, min 4.73, max 4.73 |
| 5 | the median 128 kbps MP3 scored 4.30 and the median 320 kbps MP3 scored 4.71 | ours: summary.txt | mp3 cbr128 4.299; mp3 cbr320 4.706 |
| 6 | the same files scored 4.67 and 4.73 | ours: summary.txt control (b) | mp3 cbr128 4.670; mp3 cbr320 4.729 |
| 7 | The median gap fell from 0.40 to 0.06, and 11 of the 12 clips ended within 0.08 | ours: summary.txt; results-hf.csv | full-band median gap 0.400; at 16 kHz median 0.060, range 0.012–0.184; only piano-jazz (0.184) is over 0.076 |
| 8 | LAME, the open-source MP3 encoder inside FFmpeg | https://lame.sourceforge.io/ ; ours: `ffmpeg -h encoder=libmp3lame` | "high quality MPEG Audio Layer III (MP3) encoder licensed under the LGPL"; FFmpeg's libmp3lame encoder wraps it |
| 9 | cuts everything above about 16.7 kHz at 128 kbps and about 20.1 kHz at 320 (our measurements) | ours: summary.txt | median cutoff 16,654 Hz (cbr128), 20,147 Hz (cbr320) |
| 10 | LAME's own table sets 17 and 20.5 kHz | https://sources.debian.org/src/lame/3.100-6/libmp3lame/lame.c/ | freq_map {128, 17000}, {320, 20500} |
| 11 | A lossless file with nothing removed except the sound above 17 kHz scored 4.54 | ours: summary.txt control (a) | cut at 17k: 4.538 |
| 12 | in one hearing study of 162 healthy adults, 78% of those aged 21–30 responded to an 18 kHz tone, but only 20% at 31–40 and 2% at 41–50 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8394048/ | 162 participants; Table 2 response at 18 kHz: 21–30 78.3%, 31–40 20.0%, 41–50 2.3% |
| 13 | Size per minute: MP3 96 0.72 MB … AAC 128 1.00 MB … Lossless 10.58 MB (table column) | ours: summary.txt | MB/min column |
| 14 | ViSQOL full range: 4.03, 4.30, 4.41, 4.57, 4.66, 4.71, 4.71, 4.50, 4.59, 4.73 (table column) | ours: summary.txt | MOS med column: 4.032, 4.299, 4.413, 4.573, 4.660, 4.706, 4.712, 4.500, 4.592, 4.732 |
| 15 | ViSQOL up to 16 kHz: 4.39, 4.67, 4.70, 4.71, 4.73, 4.73, 4.73, 4.68, 4.67, 4.73 (table column) | ours: summary.txt control (b) | 4.392, 4.670, 4.699, 4.714, 4.726, 4.729, 4.726, 4.678, 4.667, 4.732 |
| 16 | Cutoff: 15.3, 16.7, 17.4, 18.7, 19.4, 20.1, 21.1, 17.3, 20.2 kHz (table column) | ours: summary.txt | cutoff Hz column: 15,294, 16,654, 17,356, 18,748, 19,447, 20,147, 21,090, 17,286, 20,193 |
| 17 | the score kept climbing all the way to 320, with no plateau | ours: summary.txt | median gain per CBR step +0.294, +0.101, +0.118, +0.057, +0.046 |
| 18 | Counting only up to 16 kHz, it was flat from 160 kbps on: no MP3 step above that moved the median by more than 0.02 | ours: summary.txt control (b) | 4.699 → 4.714 → 4.726 → 4.729 |
| 19 | Lossless cut at 16/17/18/19/20 kHz: 4.35, 4.54, 4.66, 4.70, 4.72 | ours: summary.txt control (a) | 4.355 (4.35455), 4.538, 4.661, 4.699, 4.725 (4.7248) |
| 20 | A perfect copy that stops at 16 kHz scored 4.35, about the same as a full 128 kbps MP3 (4.30), and on 4 of the 12 clips it scored lower | ours: summary.txt control (a) | "clips where lossless cut at 16k scores below the full 128 kbps MP3: 4 of 12" |
| 21 | a 128 kbps MP3 scored within 0.08 of a 320 kbps MP3 on 11 of the 12 clips | ours: results-hf.csv | per-clip gaps at 16 kHz: all ≤ 0.0753 except piano-jazz 0.1845 |
| 22 | a piano jazz track, where the gap stayed at 0.18; the only clip of the 12 where they mattered this much | ours: results-hf.csv | piano-jazz: listener16k cbr320 − cbr128 = 0.1845; next largest baroque 0.0753 |
| 23 | a Bach piano piece and a pop song, scored almost the same at 128 and 320 (gaps of 0.01 and 0.07) even with the full range counted | ours: results.csv | solo-piano 4.7194 vs 4.7316 (0.012); pop 4.66 vs 4.73 (0.070) |
| 24 | Wang and colleagues (2021) tested 162 healthy adults up to 20 kHz. Everyone aged 21–30 responded at 16 kHz, 78% at 18 kHz and 52% at 20 kHz. At 31–40 it was 64%, 20% and 8%. From 41 on, almost nobody responded at 18 kHz | https://pmc.ncbi.nlm.nih.gov/articles/PMC8394048/ | 9–20 kHz tested; Table 2: 21–30 100/78.3/52.2%; 31–40 64.0/20.0/8.0%; 41–50 2.3%, 51–60 2.6%, 61–70 0% at 18 kHz |
| 25 | Škerková and colleagues (2022) tested 316 adults up to 16 kHz and found thresholds worsening from age 35 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9244329/ | 316 participants aged 18–64, EHF 9–16 kHz; thresholds decrease "as soon as 35 years of age" |
| 26 | At 16 kHz, 75–79% of ears in the 45–54 group still responded, and about half at 55–64 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9244329/ | 45–54: men 79%, women 75%; 55–64: men 48%, women 53% |
| 27 | Those studies played single tones through headphones and found the quietest level each person could hear | https://pmc.ncbi.nlm.nih.gov/articles/PMC8394048/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9244329/ | Wang: pulsed tones, HDA-200 earphones, modified Hughson-Westlake, threshold = "the lowest decibel level at which the subject responded"; Škerková: pure tones through Sennheiser HDA300 headsets in an acoustic chamber, EN ISO 8253-1 |
| 28 | in our clips, the band from 16 to 19 kHz sat 35 to 68 dB below the loudest part of the spectrum, and 91 dB below on the solo piano | ours: screen-candidates.txt (kept clips) | "16-19k" column: −34.6 to −67.9 dB on 11 clips; −91.0 dB on the Goldberg clip |
| 29 | In 2015 NPR ran an online quiz: six songs, each as a 128 kbps MP3, a 320 kbps MP3 and a WAV | https://www.npr.org/sections/therecord/2015/06/09/412271433/audio-quality-quiz-results-y | "offered that clip three ways: as a 128 kbps MP3 file, a 320 kbps MP3 file and a higher-quality lossless WAV file"; six songs |
| 30 | People picked the WAV 36% of the time, the 320 kbps file 32–34% and the 128 kbps file 29–30%, against 33% for a random guess. Only 1.6% picked the WAV on all six | https://www.npr.org/sections/therecord/2015/06/09/412271433/audio-quality-quiz-results-y | WAV 36.0%; chance 33.3%; per song 35–37% WAV, 32–34% 320, 29–30% 128; 1.6% identified all six |
| 31 | AAC at 128 kbps (FFmpeg's encoder) scored 4.50, between MP3 at 160 and 192. Its cutoff was a little higher than MP3's (17.3 kHz) | ours: summary.txt | aac 128 4.500 (mp3 cbr160 4.413, cbr192 4.573); cutoff 17,286 Hz vs 16,654 |
| 32 | It kept everything up to about 20 kHz even at 64 kbps, so on the full-range score Opus at 96 kbps (4.59) beat MP3 at 192 (4.57) | ours: summary.txt | opus 64 cutoff 20,198 Hz; opus 96 4.592 vs mp3 cbr192 4.573 |
| 33 | Up to 16 kHz, Opus at 96 kbps and MP3 at 128 both scored 4.67 | ours: summary.txt control (b) | opus 96 4.667; mp3 cbr128 4.670 |
| 34 | Xiph's own guidance is 96–128 kbps for music storage, and calls 128 kbps VBR "pretty much transparent" | https://wiki.xiph.org/Opus_Recommended_Settings | Music storage "96 - 128" Kb/s; "Opus at 128 KB/s (VBR) is pretty much transparent" |
| 35 | MP3 V0 matched 320 kbps on the score (both 4.71) at a median 263 kbps, about 18% smaller | ours: summary.txt | mp3 V0 4.712 at 263.4 kbps; cbr320 4.706 at 320.7 kbps; 263.4/320.7 = 0.82 |
| 36 | AAC at 128 scored higher than MP3 at 128 on the full range (4.50 vs 4.30), and about the same up to 16 kHz | ours: summary.txt | full 4.500 vs 4.299; 16 kHz 4.678 vs 4.670 |
| 37 | M4A to MP3 and Video to MP3 tools let you pick the bitrate and convert in your browser, with no upload | ours: buffermint-tools src/files/_tools.json (m4a-to-mp3: "choose 128 kbps for voice or 192+ for music"; video-to-mp3: "choose 256–320 kbps for music"); tools run client-side | bitrate choice in both tools' how-to text |
| 38 | 12 lossless (FLAC) tracks with free licences, 7 from Wikimedia Commons and 5 from the Internet Archive's netlabel collection | ours: clips.json | 7 commons.wikimedia.org pages, 5 archive.org pages; licences CC0, CC BY, CC BY-SA, CC BY-ND |
| 39 | We first checked 22 candidates and dropped 10: nine whose spectrum stopped dead below 20 kHz … and one with hiss rising toward the top. A dark recording that fades out gradually, like the solo piano, stayed in | ours: screenrule.py on screen-candidates.txt and profile-candidates.txt | 12 keep; 7 "cliff" + 2 "bandwidth" under 10 kHz + 1 "noise rising above 14 kHz"; Goldberg falls gradually (no cliff); test_analyze.py checks the keep set equals clips.json |
| 40 | FFmpeg 8.0.1 with LAME 3.101, FFmpeg's built-in AAC encoder, libopus 1.6.1 | ours: `ffmpeg -version`; `dpkg -l libmp3lame0 libopus0` | ffmpeg 8.0.1-3ubuntu2; libmp3lame0 3.101~svn6525; libopus0 1.6.1-1 |
| 41 | ViSQOL 3.3.3 in audio mode, through the JAX version in Google's ViSQOL repository, which matches the original within 0.01 | https://github.com/google/visqol | README: visqol-jax "matches C++ ViSQOL v3.3.3 within 0.01 MOS-LQO" |
| 42 | Both files are resampled to 48 kHz, as audio mode requires | https://github.com/google/visqol | "When running in audio mode, input signals must have a 48kHz sample rate" |
| 43 | Its scale runs from 1 to about 4.75 | https://github.com/google/visqol | "MOS-LQO scores range from 1 (the worst) to 5"; "Audio mode uses support vector regression, with the maximum range at ~4.75" |
| 44 | It mixes stereo down to mono | https://github.com/google/visqol | "they will be down-mixed to mono for performing the comparison" |
| 45 | We ran it on 28 December 2026 | ours: results.csv, results-hf.csv | files written 2026-12-28 on the VPS |
| 46 | all 516 scores | ours: results.csv (228 rows), results-hf.csv (288 rows) | 228 + 288 = 516 |
| 47 | MUSHRA, ITU-R BS.1534 | https://www.itu.int/rec/R-REC-BS.1534 | "Method for the subjective assessment of intermediate quality level of audio systems", BS.1534-3 (10/2015) |
| 48 | Size is per minute of stereo music (1 MB = 1,000,000 bytes) | ours: analyze.py `table()` | mb_per_min = kbps × 60 / 8 / 1000, i.e. 1 MB = 1,000,000 bytes (1 kbps = 1,000 bit/s) |
| 49 | The 85% compares the median gap between 128 and 320 with and without that cut; taken clip by clip, the median is also 85% | ours: summary.txt control (b) | 15% left by both measures (ratio of medians; per-clip median share 15%, range 7–100%) |
