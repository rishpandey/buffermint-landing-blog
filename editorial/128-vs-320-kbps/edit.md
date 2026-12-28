# Edit: 128 vs 320 kbps

A separate pass on 2026-12-28, after the draft was finished. I reread the post as the reader (someone choosing a bitrate, or wondering if 320 is worth the space) and checked every number against `summary.txt`, `results*.csv` and `screen-candidates.txt`.

## Changes
- **Opening:** it began with a statement of sizes. It now asks the reader's question ("Is a 320 kbps MP3 worth 2.5 times the space…?") and answers it in the same paragraph (85% of the gap is above 16 kHz), with the keyword in the first lines.
- **"LAME, the MP3 encoder almost everything uses":** I can't source "almost everything". Now "the open-source MP3 encoder inside FFmpeg", which LAME's site (LGPL) and FFmpeg's encoder list back.
- **Piano jazz exception:** the draft blamed pre-echo. We never isolated it, so that was a guess dressed as a finding. Now it says the losses below 16 kHz made the difference and that we didn't isolate which.
- **Hearing studies:** "played single tones as loud as the test equipment allows" wasn't what the papers describe. Both find the quietest level heard (Wang: Hughson-Westlake with pulsed tones; Škerková: pure tones in an acoustic chamber). Reworded to that.
- **Which to use:** "AAC at 128 is the better of the two" overstated it: AAC scored higher on the full range (4.48 vs 4.30) but the same up to 16 kHz (4.67 vs 4.67). It now says both.
- **MUSHRA line in Sources:** "the listening test objective metrics are judged against" was a claim I hadn't checked; now just what the standard is for.
- **Lists:** bullets now sit as separate paragraphs so none runs past 120 words (Content studio's warning).
- **Title:** shortened to 55 characters ("…most of the difference is above 16 kHz") so it isn't cut in results; the cover was drawn after this.
- **Checked and kept:** the NPR section, because it is the only human blind test in the post and its numbers match ours (small, mostly not heard). No section restates another; the table is the one summary, and "Which to use" adds the advice. No hype words or hedging found.

## Content studio check
- First run 2026-12-28: content-check score 85, 0 failed, 5 warnings (title 61 characters; keyword not in a `##` heading or the opening paragraph; 21 words per sentence; 4 blocks over 120 words). Fixed all but sentence length: title, keyword in the opening and in the table heading, lists split. Second run: score 97, 0 failed.
- Sentence length stays at 21 words on average: the long ones are the method lines with tool names and versions, which a reader checking the work needs together.
- `content-factcheck.json`: the one blocker (the 1 MB = 1,000,000 bytes definition) is now a row in `claims.md` (48) and moved to sourced; 0 blockers, 9 sourced.
- Warnings that stay: npr.org's robots.txt couldn't be read and GitHub disallows the editorial folder, so the checker fetched neither. I read the NPR results page through a syndicated copy (WUNC, same article, 2015-06-09) and its figures are claims 29–30; the editorial folder goes public when the lane merges. "The cited page doesn't show 18%": 18% is our own V0 figure (claim 35), in the bullet after the Xiph link.

## After the code review (2026-12-28)
- **Screening made a written rule.** The review asked for the evidence behind the 11 dropped candidates. Writing the rule down (`screenrule.py`: bandwidth under 10 kHz, a cliff below 20 kHz, or rising noise) showed that one track I had dropped by eye, yarn014 (drum and bass), passes it: its only cliff is above 20 kHz, like three clips I kept. It was benchmarked with the same scripts and added, so the post is now on 12 clips and 10 drops. Every median score moved by 0.02 or less (cutoffs by 0.1 kHz at most); the headline stays 85% (now by both the ratio of medians and the per-clip median), and the post says how it's computed. `screen-candidates.txt` and `profile-candidates.txt` hold the screen for all 22, and a test checks the rule keeps exactly the clips in `clips.json`.
- **The method line on drops** now matches the rule (nine stopped dead below 20 kHz, one had hiss rising toward the top) instead of saying all were cut.
- **"the same as MP3 at 128"** now gives both numbers (4.67 each with 12 clips).
- **Scripts:** `bench.py` reads the published `clips.json` (`local_file`, `start_s`) through `clipsrc.py`, so a reader can rerun it; `relabel.py` refuses files that already carry the published ids (its map chains); `analyze.py` scores the controls only on the clips in the main table and stops if one is missing; `screen.py` writes to a temp folder. 12 tests.
