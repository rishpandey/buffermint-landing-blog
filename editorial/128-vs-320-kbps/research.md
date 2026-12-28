# Research: 128 vs 320 kbps (topic 50)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-28): "128 vs 320 kbps" band high, score 100, on Bing, Google and YouTube (16 lists, best rank 1); "128 vs 320 kbps mp3" high 100; "is 128 or 320 kbps better" high 65 (a question form); 20 phrasings in all, in English, German and Spanish. No Wikipedia article matches the phrase, so no page views are quoted.
- **Evergreen:** yes. MP3 (ISO/IEC 11172-3, 1993) and AAC are frozen formats, and human hearing by age doesn't change. Only the "what services stream at" paragraph dates; it is one section.
- **Our own research:** yes. 12 full-band, freely licensed music clips, each encoded 18 ways (MP3 CBR 96–320 and VBR V5/V2/V0, AAC 96–256, Opus 64–160), every encode scored against the lossless original with ViSQOL v3.3.3 (Google's open metric, the JAX port) and its lowpass cutoff measured from the spectrum; plus a control run that scores lossless audio with only a lowpass applied, and every encode again as heard by a listener with no hearing above 16 kHz. Scripts, clip list and every row are in this folder.
- **Something new:** ranking pages say "320 is better, but most people can't tell" and stop. Our control run shows *why*, with numbers: on an objective metric nearly all of the 128 → 320 gap is the encoder's lowpass (lossless audio cut at 16 kHz scores below a 128 kbps MP3), and once the content above 16 kHz is taken out of the comparison, the median 128-vs-320 gap falls from 0.40 to 0.06 MOS-LQO (85% of it gone), and 11 of 12 clips end within 0.08. Two hearing studies put a number on who hears above 16 kHz by age.

## Method
- **Clips (2026-12-28):** 12 lossless (FLAC) tracks with free licences from Wikimedia Commons (7) and the Internet Archive netlabels collection (5), listed with title, artist, licence, page and download URL in `clips.json`. From each, a 30 s excerpt starting at 40% of the track minus 15 s (`start_s`), as 44.1 kHz 16-bit stereo WAV: the reference.
- **Screening:** many "lossless" uploads were made from lossy files. Of 22 candidates downloaded, 10 were dropped and 12 kept by one rule (`screenrule.py`, applied to `screen-candidates.txt` from `screen.py` and `profile-candidates.txt` from `profile.py`, both on 30 s from 40% into the track): drop when the bandwidth (within 70 dB of the loudest band) is under 10 kHz (LEMMiNO – Cipher, Ehma – Prélude), when the 1 kHz-band profile has a cliff below 20 kHz, a fall of 20 dB or more within 2 kHz landing at −85 dB or lower (Fifty Seven, Haunted Castle, Tilted, Himno a Balao, Guadeloupean Cultural Expression, Gora Doneztebe, unfound88), or when noise rises with frequency above 14 kHz (Zortziko d'Albeniz, noise-shaped dither). The Bach piano clip is kept: it falls gradually into the recording's noise floor, which is how a piano sounds, not a filter. A first pass by eye had also dropped yarn014 (drum and bass); under the written rule it passes (its only cliff is above 20 kHz, like three other kept clips), so it was benchmarked and added (2026-12-28, same scripts).
- **Encoders (`bench.py`):** FFmpeg 8.0.1 (Ubuntu 7:8.0.1-3ubuntu2) with libmp3lame 3.101 beta 3 (Ubuntu 3.101~svn6525) for MP3 at CBR 96, 128, 160, 192, 256 and 320 kbps and VBR `-q:a` 5, 2, 0 (LAME V5, V2, V0); FFmpeg's native AAC encoder at 96, 128, 160, 192, 256 kbps; libopus 1.6.1 at 64, 96, 128, 160 kbps. Each encode is decoded back to 44.1 kHz WAV.
- **Scoring:** ViSQOL v3.3.3 audio mode via `visqol-jax` (google/visqol commit a1598b14, 2026-12-15; JAX 0.12.2, Python 3.14), which reproduces the C++ release within 0.01 MOS-LQO per its README. Reference and decoded encode are both resampled to 48 kHz with soxr (ViSQOL's audio mode requires 48 kHz) and downmixed to mono by ViSQOL. The reference against itself scores 4.73 on every clip: the metric's ceiling.
- **Cutoff:** the highest frequency where the encode's long-term spectrum (Hann-windowed FFT, 8,192 points, smoothed over ~100 Hz) stays within 20 dB of the reference's, counted only where the reference is within 70 dB of its loudest band.
- **Control run (`bench_hf.py`):** (a) the lossless reference scored against itself with every FFT bin above 16, 17, 18, 19 or 20 kHz set to zero, no codec involved; (b) every encode rescored with both sides cut at 16 kHz, as a listener who hears nothing above 16 kHz would receive them.
- **Run:** on the BufferMint VPS through `bin/heavy`, 2026-12-28 (228 scores, then 288 control scores, the drum and bass clip run after the first 11). Data: `results.csv`, `results-hf.csv`; tables: `summary.txt` (`python3 analyze.py results.csv results-hf.csv`, tested by `test_analyze.py`). `relabel.py` gave the clips their published ids after the run.
- **Planned vs done:** the plan named Free Music Archive clips; FMA serves MP3s, which can't be a lossless reference, so the clips came from Commons and the Internet Archive in FLAC. The plan named the C++ ViSQOL; its Bazel build pulls TensorFlow, so the official JAX port in the same repository ran instead.

## Question
- **Reader:** someone choosing a bitrate to rip, convert, download or stream music, or wondering whether a 320 kbps file is worth twice the space of 128. Is 320 audibly better, and for whom?
- **Keyword:** `128 vs 320 kbps` (Content studio: high, score 100, Bing, Google and YouTube). Autosuggest shows these phrases are searched; it gives no monthly volume, so none is claimed.
- **Intent:** a decision with a reason (Content studio labels it "commercial": people choosing a setting or a plan).

## Sources
- https://github.com/google/visqol (Google): ViSQOL is a full-reference objective metric for perceived audio quality; outputs MOS-LQO from 1 (worst) to 5 (best); audio mode needs 48 kHz input, downmixes to mono, maps similarity with support vector regression "with the maximum range at ~4.75". The `jax/` port reproduces C++ v3.3.3 within 0.01 MOS-LQO (its README).
- https://arxiv.org/abs/2004.09584 (Chinen, Lim, Skoglund, Gureev, O'Gorman, Hines; QoMEX 2020): "ViSQOL v3: An Open Source Production Ready Objective Speech and Audio Metric", the combined v3 release of ViSQOL and ViSQOLAudio.
- https://sources.debian.org/src/lame/3.100-6/libmp3lame/lame.c/ (LAME source, Debian archive): `optimum_bandwidth` freq_map: 96 kbps → 15,100 Hz, 128 → 17,000, 160 → 17,500, 192 → 18,600, 256 → 19,700, 320 → 20,500 Hz lowpass.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8394048/ (Wang et al., Journal of Otolaryngology – Head & Neck Surgery, 2021): 162 healthy adults aged 21–70; share responding at 16 / 18 / 20 kHz: 21–30: 100 / 78.3 / 52.2%; 31–40: 64.0 / 20.0 / 8.0%; 41–50: 38.6 / 2.3 / 2.3%; 51–60: 30.8 / 2.6 / 0%; 61–70: 16.1 / 0 / 0%.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9244329/ (Škerková et al., European Archives of Oto-Rhino-Laryngology, 2022/2023): 316 adults aged 18–64, tested to 16 kHz; thresholds worsen from age 35; share of ears responding at 16 kHz falls to 75–79% at 45–54 and 48–53% at 55–64.
- https://www.npr.org/sections/therecord/2015/06/09/412271433/audio-quality-quiz-results-y (NPR, 9 June 2015): online quiz, pick the WAV from a 128 kbps MP3, a 320 kbps MP3 and a WAV for six songs; users picked the WAV 36.0% of the time (chance 33.3%), 320 kbps 32–34% and 128 kbps 29–30% per song; 1.6% got all six.
- https://wiki.xiph.org/Opus_Recommended_Settings (Xiph.Org, edited 16 September 2026): music storage 96–128 kbps; "Opus at 128 KB/s (VBR) is pretty much transparent".
- https://www.itu.int/rec/R-REC-BS.1534 (ITU-R BS.1534-3, October 2015): "Method for the subjective assessment of intermediate quality level of audio systems" (MUSHRA), the listening-test standard objective metrics are trained against.

## Disagreements
- **Is there a plateau?** The plan expected ViSQOL to plateau at some bitrate. On the full range it doesn't for MP3: every CBR step gained (median +0.29, +0.10, +0.12, +0.06, +0.05 from 96 to 320), and only 2 clips were within 0.05 of their 320 score by 160 kbps. Up to 16 kHz it is flat from 160 kbps (medians 4.699 → 4.714 → 4.726 → 4.729). The plateau exists, but only for ears that stop at 16 kHz.
- **Can people hear 128 vs 320?** NPR's quiz (2015) found listeners barely above chance (WAV picked 36.0% vs 33.3% chance; 128 kbps 29–30%); the converter pages we link say 192+ is transparent for most music (our M4A to MP3 tool copy). Both fit our result: the gap is small and mostly above 16 kHz.
- **Hearing studies:** Wang et al. found no 18 kHz response in most people over 40 and a decline from the 30s; Škerková et al. say thresholds worsen from 35 and still found 75–79% of 45–54-year-old ears responding at 16 kHz. They tested different frequencies and populations (China vs Czech Republic) and agree on the direction; we quote each for what it measured.
- **LAME's lowpass:** the source table says 17,000 Hz at 128 kbps and 20,500 at 320; we measured 16.7 and 20.1 kHz (median). The difference is the filter's transition band and our 20 dB criterion, not a disagreement.

## New angle
On Google's ViSQOL, 85% of the score gap between a 128 and a 320 kbps MP3 (median 0.40 → 0.06 MOS-LQO, 12 lossless clips) is sound above 16 kHz, which LAME's 128 kbps setting cuts and which only 20% of 31–40-year-olds and 2% of 41–50-year-olds could hear at 18 kHz in Wang et al.'s audiometry; a lossless file cut at 16 kHz scores about the same as a full 128 kbps MP3 (4.35 vs 4.30).

## Outline
1. Opening: the answer in four bullets (full-range scores, 16 kHz scores, why: the lowpass, who hears up there).
2. Table: size per minute, both scores and cutoff for each setting; full range climbs to 320, 16 kHz flat from 160.
3. The score gap sits in the top octave: lossless-cut control, the 16 kHz listener control, the one exception (piano jazz) and the two clips with little treble.
4. Who can hear above 16 kHz: the two studies, and why a pure-tone test overstates hearing music's quiet top octave (our spectrum levels).
5. What people picked in a blind test: NPR quiz.
6. Other codecs and ViSQOL's treble bias: AAC 128, Opus, V0.
7. Which to use, with the tools.
8. How we measured, limits. Sources.

## New angle
(filled after the run)

## Outline
(filled after the run)
