# Edit: how long to crack a password

A separate pass after the draft, read as the reader who saw the coloured chart and wants a length to use.

## Checks
- **Opening answers the question:** yes. The first paragraph says the time depends on the hash; the three bullets give the 11 hours vs 146,000 years, the "four characters" exchange rate and the lengths to use.
- **Each section earns its place:** the table (the answer), characters per hash (the new finding), why charts disagree (the reader's confusion), the CPU baseline (our own measurement, and that hardware widens the gap), what length (the action), how we worked it out (method and limits). No section restates another; the CPU section was rewritten so it adds the "hardware widens the gap" point instead of repeating the ratios.
- **Filler and hedging:** cut. No intro about passwords being important, no list of generic tips.
- **Headings say what the section finds:** yes.
- **Links:** five external sources, each linked where its fact is used; four tools that help (generator, strength checker, hash, bcrypt); our scripts.

## Changes
1. **Removed an unsourced reason** in the CPU section ("because bcrypt was designed to suit ordinary processors better than graphics chips"). The measured shrinkage stays; the why isn't in our sources.
2. **Fixed a wrong comparison.** The draft said the MD5-to-bcrypt gap on a CPU core (270,898×) was "close to the gap on the graphics card". It isn't: on the card it is 28.5 million× (164.1 G ÷ 5,750). Rewritten as the opposite, true point: the card widens the gap.
3. **Argon2id memory claim now cites RFC 9106** (its "maximizes adversarial costs on dedicated brute-force hardware") instead of our own assertion about GPUs.
4. **Hive paragraph:** dropped "most of it was the switch of hash, not faster cards" as an unmeasured split; replaced with our own number (bcrypt cost 5 is about 890,000× slower than MD5 on the same card).
5. **Calculator claim softened** from "each assumes one guessing rate" (a claim about every calculator) to "usually works from one guessing rate"; our generator's 10 billion/s is now quantified (16× too slow for MD5 on one card, over a million× too fast for bcrypt cost 10).
6. **OWASP wording matched to the page:** Argon2id first; "work factor of 10 or more" is for systems on bcrypt, not "where Argon2id isn't available" (that's scrypt).
7. **NIST wording:** salting and hashing is a SHALL, the cost factor a SHOULD; the sentence now says "requires … salted and hashed, with a cost factor 'as high as practical'". The 15/8 sentence no longer claims our lengths "sit near" it.
8. **Salting sentence** now quotes OWASP ("cracking large numbers of hashes significantly harder") instead of our paraphrase "in one pass".
9. **Passphrase bullet** no longer mixes the 16-character password's bits into it; the generator check moved into its own paragraph with the p-values.
10. "SHA-256 … built to check files quickly" cut (unsourced, and not needed).
11. "old or careless sites still use fast ones" → "nothing stops a site using a fast one" (no source counts how many do).

## Content studio check
Run three times (2026-12-25). First run: 10 blockers, all "Unsupported claim" on our own computed numbers (tables, CPU rates, the 10,000 samples) plus a dead link; added claims.md rows 39–47 worded as the post does, each with its `ours:` file or URL. The last run (`content-factcheck.json`): 1 blocker, 2 warnings, 16 findings sourced in claims.md. SEO check: score 94, 0 failed.
- Also from the check: the keyword is now in a heading ("How long to crack a password, by length and hash"), and two paragraphs over 120 words were split. One "paragraph" it still counts is the three-bullet answer at the top, which is a list, kept together on purpose. Average sentence length 22 words (aim 20) stays: the long ones are the table summaries, where the numbers are the content.
- **Blocker that stays:** dead link to `.../blob/main/editorial/how-long-to-crack-a-password/results/table.md`. The file is on this lane's branch and reaches `main` when the review merges, before the post can publish; earlier posts link their editorial folders the same way.
- **Warnings that stay:** (1) the editorial folder on GitHub isn't fetched by the checker (robots.txt), same reason. (2) "The cited page doesn't show 164.1 billion, 22.0 billion, 8.87 million …": the gist prints the rates in hashcat's units ("164.1 GH/s", "21975.5 MH/s", "8865.7 kH/s", "184.0 kH/s"), which the post writes out in words; 5,750, 1,437.5, 32× and 128× are our scaling, stated as such (claims rows 34–35).

## Code review (2026-12-25, medium, 7 findings, all fixed)
- The post said the CPU run was "on 25 December 2026" under a 12 December byline: now "in December 2026".
- PBKDF2 now scales from the 999 iterations the gist lists (14,761/s, was 14,776); one table cell moved (10 characters, PBKDF2: 129 million years) and the CPU ratio (4,148×).
- `measure.py <hash>` now keeps the other hashes' figures (test_measure.py); `calc.py`'s time labels keep "thousand years" plural and move up a unit when rounding reaches it (test_calc.py); `gen-check.mjs` reads the page's own SETS and refuses settings its model doesn't cover. Rerunning gen-check drew a new 10,000 of each: p = 0.44 and 0.36 (first run 0.78 and 0.52), still uniform; the post quotes the committed run.
