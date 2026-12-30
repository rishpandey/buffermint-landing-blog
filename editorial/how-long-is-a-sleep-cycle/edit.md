# Edit: how-long-is-a-sleep-cycle

Read the whole draft as an editor on 2026-12-30, after drafting, checking each number against `results.json` (key `main_gap15_minrem5` unless said otherwise) and `summary.txt`.

## Changes
- **Rounding that hid the measured value.** "The median cycle lasted 100 minutes" → 100.5 (what the script gives); "64 minutes longer" → "about an hour" in the lead, with the measured 64.5 kept in the section; the night-to-night 13 → "about 13" in the lead and 12.8 in the section.
- **The baseline was described wrongly.** The lead said the calculator's times matched "a random moment in the second half of the night"; the baseline is every epoch from 3 to 9 hours after falling asleep. Reworded to say that.
- **An unsourced physiology claim became our own measurement.** "Deep sleep comes mostly in the first half of the night" had no source in the draft; the script now counts it (`deep_sleep_share_in_first_half_of_night`: 77%) and the post says "in these nights, 77%…".
- **Overclaim on the method's standing.** "which most sleep researchers still use" → "which many sleep researchers have adopted since": the MethodsX paper says "adopted and applied by many researchers", not most.
- **Limits:** "78 people in one country" → "78 people": PhysioNet's page doesn't name the country, so the claim came out. "Today's rules merge them" now says since 2007 and links the source.
- **Cut a restating sentence.** The end of "Why pages disagree" repeated the opening ("our averages agree… what the data adds is the spread"); removed.
- **Awkward phrasing:** "That is the convention of the criteria" → "That follows the criteria".
- Checked and kept: the calculator section says plainly that our tool's assumption doesn't hold (task rule); health copy describes data only, with one no-advice line in Limits; no grogginess or sleep-inertia claim is made, only what calculators assume.

## Content studio check
- First run (2026-12-30): score 94, 0 failed; warnings: keyword not in a `##` heading, 2 paragraphs over 120 words. Fact-check: 3 blockers (the lead bullets, the age table and the stage table as "unsupported claims"), 3 warnings.
- Fixed: rows 34–36 in `claims.md` hold every number of those three passages with their `ours:` source (the matcher needs every figure of a passage in one row); the Wikipedia range wording was corrected in the post (it gives 70–110 and 80–120, not 70–120); the section heading is now "How long is a sleep cycle in recorded nights".
- Last run (after the code-review fixes): score 97, 0 failed, 0 blockers, 2 warnings, 8 findings sourced in claims.md. What stays:
  - "Paragraphs over 120 words": the lead bullets and the How we measured list, which the checker reads as one block; each item is under 60 words.
  - Warning: the GitHub link to this folder can't be fetched (github.com robots.txt); it resolves once the branch merges to main.
  - Warning: doi.org for Feinberg and Floyd 1979 answers 403 to the checker (Wiley blocks bots); the DOI and record were confirmed through Europe PMC (PMID 220659).
  - (Before the code-review fixes a third warning said the Wikipedia page doesn't show 59%: that share was ours, `share_70_120`, claims row 13. After the fixes it reads 60% and the checker no longer flags it.)

## Code review fixes (2026-12-30)
- **Baseline not like-for-like:** it covered 3–9 h after onset, but the calculator's times start at 4.5 h, and the 3–4.5 h stretch holds more deep sleep. Replaced with the same four times shifted by every 30 s up to 45 min either way (same time of night, random phase). The table and the lead changed: the columns now match within two points (were three).
- **"Woken for good" was false for some nights:** 9 nights have sleep again after the hour-long awakening, and some nights end in unscored time. After a second review pass (taking the stage of later sleep biased the columns against wake), both stage columns count only times inside the main sleep, and the post says the 6- and 5-cycle times came "after the night's main sleep had ended" (first hour or more without sleep, or scoring stopped) in 134 and 63 nights, 5 of each asleep again by then.
- **Feinberg–Floyd NREM minimum was missing:** two nights had REM 0 and 4 min after sleep onset, which ended a first "cycle". Now every REM period needs 15 min of NREM before it; stated in the post. 572 → 570 cycles; the first-cycle median 93 → 94, the table and the 70–120 share (59 → 60%) updated.
- 42% in the lead now says it is of the 69 people with two comparable nights; the length table says "80 to under 100" because its bins are [k, k+10) while the headline 80–100 includes 100.
- Script hardening: `age_band` has a 35–49 band and refuses ages outside 25–101; a night with no sleep, an empty share, a misaligned or combined annotation now raise instead of failing silently. 6 tests added (16 in all), incl. one that `results.json` still matches the script.
- Second pass: the baseline now covers only the (night, cycle count) pairs whose calculator time is inside the night, so the columns compare the same samples (largest gap 1.7 points); "15 minutes without REM (brief waking included)" says what the code counts; the age-scatter sentence now says "from 65 on" with the spans (50–64 was tighter than 25–34); "to the last sleep" → "to the end of their main sleep"; a test that the 15-minute NREM minimum drops a 14-minute case at a 30-minute merge gap.
