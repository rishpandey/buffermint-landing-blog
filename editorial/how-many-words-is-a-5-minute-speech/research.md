# Research: how many words is a 5-minute speech (topic 49)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-10): "how many words is a 5 minute speech" and "how many words in a 5 minute speech" band high, score 100, on Google and Bing (9 and 6 lists, best rank 1); 28 ideas, 8 high, including the 3–5 and 5–7 minute forms, "on average" and "for a fast talker". Wikipedia "Words per minute" (the article matches the topic) averaged 4,101 views a month over Dec 2025–Nov 2026.
- **Evergreen:** yes. How fast people speak doesn't change in two years; the data reaches back to 1964. Nothing in the post dates.
- **Our own research:** yes. A timed data set of 211 speeches built for this post: 100 TED talks drawn at random from ted.com's catalogue, all 61 Supreme Court arguments of the October 2023 term (Oyez), and all 50 spoken State of the Union addresses since 1964 with a measured length (American Presidency Project). Words counted the way our word counter and Microsoft Word count them, divided by the time. Scripts and every row in this folder.
- **Something new:** the pages that rank quote one rate (130 or 150 wpm) or a range from a speech-coaching site, with no data. Our run shows the setting moves the answer by about 70%: on the clock, a 5-minute slot held a median of 523 words in a State of the Union (applause takes much of the time), 762 in a TED talk and 882 in a court argument, and 84 of 100 TED speakers went faster than the 130 wpm most calculators use.

## Method
- **TED (100 talks):** `collect.mjs ted`, 2026-12-10. ted.com's GraphQL catalogue (the list its talks page reads) returned 5,326 English videos; the 4,873 live talks (TED Stage, TEDx, TED Institute, TED Salon) were shuffled with a fixed seed (49, mulberry32) and taken in order. A talk was kept if spoken in English, 3–30 minutes long, not tagged music, performance, dance or poetry, and with an English transcript of 200+ words; 108 were opened to keep 100 (2 not spoken in English, 6 performances; `ted-sampling.json`). Mix: 75 TED Stage, 21 TEDx, 3 TED Institute, 1 TED Salon; recorded 2002–2026. Words: the transcript with audience notes ("(Laughter)", "(Applause)") and audience lines removed. Time: the video's length (`duration`), and separately the captioned span, from the first spoken cue to the start of the cue after the last one (laughter mid-talk stays inside it).
- **Supreme Court (61 arguments):** `collect.mjs oyez`. Every case of the October 2023 term in the Oyez API with an aligned transcript. Per argument: everyone's words over the recording's length (end of the last turn). Per turn of 30 s or more (3,159 turns): the turn's words over its own aligned time, split into advocates (1,912) and justices (1,247); one justice turn under 60 wpm (51 words over 857 s, an alignment across a silence) is left out of the turn figures.
- **State of the Union (50 addresses):** `collect.mjs sotu`. The American Presidency Project's tables of length in minutes (spoken addresses from 1964; the clock starts at "Mr. or Madam Speaker") and length in words (Microsoft Word's count, applause, audience notes and dashes between clauses removed), joined by date. Left out (review, 2026-12-10): the 7 first-year addresses the Project marks 'NOT a "State of the Union"' (1989, 1993, 2001, 2009, 2017, 2021, 2025) and 4 Reagan addresses with estimated lengths only ("apx. 46 min.", 1983, 1985, 1986, 1988).
- **Counting:** `lib.mjs` `countWords`: every run of non-space characters is one word, the rule our word counter (buffermint.com/tools/text/word-counter/) and Word use, except a dash standing alone, which the APP removes before its Word count; so all three sets count the same way (the change took 0.5% of TED words and 2.7% of court words, review 2026-12-10).
- **Analysis:** `analyze.mjs` → `summary.txt` (median, 10th and 90th percentiles, PERCENTILE.INC), tested by `analyze.test.mjs`. Run on the BufferMint VPS, Node 20.20, 2026-12-10. Network only, one request a second.
- **Limits:** TED and Oyez transcripts are lightly edited (fillers such as "um" mostly dropped), so they count the words a writer would put on the page, which is what the reader needs. TED videos include a few seconds before the first and after the last spoken line (median 8 s, 90th percentile 12 s), so the captioned-span rate is 1.3% higher than on the clock. Court arguments are questions and answers, not a monologue.
- **Planned vs done:** the plan named UK parliamentary speeches and a text-to-speech comparison. Hansard has minute-level time stamps only, too coarse for 5-minute speeches, so the Supreme Court's aligned turns took its place. The text-to-speech voices on the VPS's headless browser are not installed, and browser voices differ by device, so no TTS rate is claimed.

## Question
- **Reader:** someone writing a talk, toast, class presentation, wedding speech or video script, with a time limit. How many words do I write?
- **Keyword:** `how many words is a 5 minute speech` (Content studio: high, score 100, Google and Bing; 28 ideas). Autosuggest shows the phrases are searched; it gives no monthly volume, so none is claimed.
- **Intent:** a number to write to, and how much it depends on the speaker.

## Sources
- https://www.ted.com/talks (TED): talk pages give the video length and a transcript with a time on each cue; the catalogue at https://www.ted.com/graphql. Data source.
- https://www.oyez.org/ (Oyez, Cornell LII and Justia): Supreme Court argument audio with transcripts aligned turn by turn (start and stop times). Data source, through api.oyez.org.
- https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/annual-messages-congress-the-state-the-union-0 (American Presidency Project, UC Santa Barbara): lengths in minutes from 1964, clock starting at "Mr. or Madam Speaker". The words table (…-the-state-the-union-3) counts with Microsoft Word after removing applause notes, speaker prompts and audience comments.
- https://www.supremecourt.gov/filingandrules/2023RulesoftheCourt.pdf (Supreme Court of the United States), Rule 28: each side gets half an hour unless the Court says otherwise; reading from a prepared text is not favoured.
- https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.pdf (Yuan, Liberman, Cieri, University of Pennsylvania / Linguistic Data Consortium, Interspeech 2006): in the Switchboard telephone-conversation corpus, words of both speakers over elapsed time average 196 wpm (111–291 per conversation); with silences removed, 236 wpm.
- https://en.wikipedia.org/wiki/Words_per_minute (Wikipedia): audiobooks recommended at 150–160 wpm; slide presentations "closer to 100–125 wpm"; reading aloud in English measured at 228 ± 30 wpm (IReST study).
- https://virtualspeech.com/blog/average-speaking-rate-words-per-minute (VirtualSpeech, a speech-training company): presentations 100–150 wpm, conversation 120–150 wpm; cites the National Center for Voice and Speech for about 150 wpm in conversation. A vendor's figures: quoted as the common advice, not as data.
- https://www.buffermint.com/tools/text/word-counter/ (ours): uses 130 wpm for its speaking-time estimate and says a 5-minute speech is about 650 words.

## Disagreements
- **Conversation rate:** VirtualSpeech puts conversation at 120–150 wpm; Yuan et al. measured 196 wpm on the clock in recorded phone calls. Our court arguments, a formal exchange of questions and answers, ran 176 wpm on the clock and 186 wpm in advocates' own long turns: closer to the measured figure. The coaching range seems to describe a deliberate, presentational pace.
- **Presentation rate:** Wikipedia (from a study-skills book) gives 100–125 wpm for slide presentations and our own word counter uses 130; 84 of our 100 TED talks ran faster than 130 and the median was 152. Only the State of the Union, with its applause, sat in the 100–125 band (median 105).
- **What "rate" means:** sources mix the rate on the clock (pauses and applause included) with the rate while talking. For writing to a time limit, the clock is the one that matters; the two differ by under 2% for TED, and a lot for a speech that stops for applause.

## New angle
On the clock, a 5-minute slot holds about 520 words in an applause-heavy address, 760 in a TED talk and 880 in a live question-and-answer, so the setting changes the answer by about 70%, and the 130 wpm (650 words) most calculators use is slower than 84 of 100 TED speakers.

## Outline
1. **Answer first:** 650–750 words for most speeches; the table by setting with 5-minute word counts (p10, median, p90).
2. **TED talks: 762 words in 5 minutes.** Median 152 wpm, middle 80% 127–176; 84 of 100 faster than 130; stage vs TEDx nearly the same; only 8 s of a video is outside the spoken lines.
3. **Applause: the State of the Union's 104 wpm.** Words over time on the clock; why a speech with pauses for a room reaction needs fewer words; the same across six decades.
4. **Questions and answers run fastest.** 176 wpm per argument, advocates 186 in their own turns; closer to the conversation study than to the coaching range.
5. **How to use it:** pick the row for your setting, time one paragraph aloud, scale. Tools: word counter, teleprompter.
6. **How we measured.** Samples, tools, date, limits; data and scripts.
7. **Sources.**
