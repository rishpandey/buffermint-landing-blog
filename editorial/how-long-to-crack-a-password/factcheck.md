# Fact-check: how long to crack a password (t-20261225-blog-post-review, 2026-12-25)

Read content-factcheck.json first (1 blocker: the results link 404s until this merge; 2 warnings: robots-blocked GitHub folder, rates written out in words). Every row of claims.md checked, none sampled. The review reran `calc.py` (results/table.md identical), `test_calc.py` and `test_measure.py` (OK), `gen-check.mjs` (a fresh 10,000 of each, still uniform, file restored to the committed run), and spot-checked two CPU rates with openssl and hashlib on the same box. Web sources opened 2026-12-25: the raw gist (curl), the OWASP cheat sheet (raw GitHub source), RFC 9106 (text), NIST SP 800-63B-4 and Hive Systems (fetched). Copying: the quoted passages are under 25 words, attributed and linked; the prose around them shares no sentence with the sources (checked against the fetched texts).

| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 2 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 3 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 4 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25); 95^12/(12×164.1e9)=8,695 y; 26^16/1.969e12=702 y; 2^72.81/1.969e12=133 y (python, by hand) |
| 5 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 6 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 7 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 8 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 9 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 10 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 11 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 12 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 13 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 14 | verified | OWASP cheat sheet (raw source, opened 2026-12-25) lines 11, 13, 14, 169: Argon2id 19 MiB/2/1 first; "For legacy systems using bcrypt, use a work factor of 10 or more"; PBKDF2-HMAC-SHA256 "600,000 iterations (recommended)" |
| 15 | fixed | "with a cost factor" read as a requirement; now "says the cost factor should be".  SP 800-63B-4 §3.1.1.2: "Passwords SHALL be salted and hashed using a suitable password hashing scheme"; cost factor "SHOULD be as high as practical" (opened 2026-12-25) |
| 16 | verified | Hive 2025 page: 2020 1×RTX 2080 MD5; 2022 8×A100 MD5; 2023 12×RTX 4090 MD5; 2024 "bcrypt set to the default of 5 i.e. 32 iterations"; 2025 12×RTX 5090 "bcrypt set to 10 i.e. 1024 iterations" (opened 2026-12-25) |
| 17 | verified | 164.1e9 ÷ 184.0e3 = 891,848 (gist rates re-read in raw gist text) |
| 18 | verified | password-generator.html:80 `Math.pow(2, bits - 1) / 1e10`, :100 "to guess at 10 billion/s" (buffermint-tools main, opened 2026-12-25) |
| 19 | verified | raw gist line 311: mode 1400 SHA2-256 21975.5 MH/s; 1e10/2.198e10 = 0.46 |
| 20 | verified | 164.1e9/1e10 = 16.4; 1e10/5,750 = 1.74 million |
| 21 | verified | results/cpu.json; review spot check on the same box under load 7–9: openssl speed -evp md5 -bytes 16 = 67,938 kB/s = 4.25 M/s; hashlib PBKDF2-SHA256 600k = 3.44/s (both within 3% of the post) |
| 22 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 23 | verified | 4,334,135/16.0 = 270,898; 164.1e9/5,750 = 28.5 M |
| 24 | verified | rfc9106.txt: abstract "memory-hard function"; lines 874–877: the t=1, 2 GiB Argon2id setting "is the FIRST RECOMMENDED option … maximizes adversarial costs on dedicated brute-force hardware" |
| 25 | verified | hashcat 6.2.6 has no Argon2 mode (gist lists none); the review found no 4090 figure at m=19 MiB t=2 either; worded as "we found no", which holds |
| 26 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 27 | verified | 26^16/1.969e12 = 702 y; 62^14/1.969e12 = 199,568 y |
| 28 | fixed | "holds for" was a worst case read as a guarantee; now "up to" / "at most", and the list intro says the average is half.  results/generator.json list_size 24,191, bits 72.81 (14.56/word); 2^58.25/1.969e12 = 48 h; review rerun of gen-check.mjs gave the same list size and bits |
| 29 | verified | generator.json bits_reported 102.85; review rerun 102.85 |
| 30 | verified | generator.json committed run: 0/0 repeats, p 0.44 (86 df), 0.36 (24,190 df). Review rerun (fresh draw, 2026-12-25 06:20Z): 0/0 repeats, p 0.19 and 0.18, still uniform; class shares 29.2/29.3/13.3/28.3% vs 29.3/29.3/13.3/28.2% expected |
| 31 | verified | SP 800-63B-4 §3.1.1.2 item 1: "a minimum of 15 characters" single-factor, "a minimum of eight characters" with MFA |
| 32 | verified | Hive page: "Passwords that have not been randomly generated would be cracked significantly faster." (exact) |
| 33 | fixed | was "about 6 milliseconds" for MD5: that is hashcat's brute-force rate, but a dictionary attack feeds words from the host, so the list's I/O dominates; now "about the time it takes to read the list from disk". bcrypt 12: 1e9/1,437.5 s = 8.05 days |
| 34 | verified | raw gist: hashcat v6.2.6, RTX 4090, "stock clocks on an Asus Strix 4090"; mode 0 164.1 GH/s; 1400 21975.5 MH/s; 10900 [Iterations: 999] 8865.7 kH/s; 3200 [Iterations: 32] 184.0 kH/s; gist dated 14 Oct 2022 |
| 35 | verified | 184,000/32 = 5,750; /128 = 1,437.5; 8,865,700×999/600,000 = 14,761 (calc.py RTX4090 dict) |
| 36 | verified | results/cpu.json run_at 2026-12-25T05:19:22Z, OpenSSL 3.5.5, Python 3.14.4, bcrypt 5.1.0, argon2-cffi 25.1.0; measure.py: Argon2id m=19456 t=2 p=1, median of 3 |
| 37 | verified | OWASP lines 53, 55: "This makes cracking large numbers of hashes significantly harder"; "pre-computing hashes using rainbow tables or database-based lookups" |
| 38 | verified | OWASP line 113: "m=19456 (19 MiB), t=2, p=1" |
| 39 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25); OWASP 600,000 as row 14 |
| 40 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 41 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 42 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 43 | verified | password-generator.html:80 `Math.pow(2, bits - 1) / 1e10`, :100 "to guess at 10 billion/s" (buffermint-tools main, opened 2026-12-25); gist 21975.5 MH/s |
| 44 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 45 | verified | rerun: calc.py reproduced results/table.md byte for byte (git diff empty, 2026-12-25) |
| 46 | verified | 26^16/1.969e12 = 702 y; 62^14/1.969e12 = 199,568 y; 8,695 y; list 24,191 |
| 47 | verified | generator.json samples 10000/10000, words 5; review rerun the same |
| 48 | verified | added by the review; measure.py line for openssl speed -evp -bytes 16; gist MD5 kernel launch "Accel:128 Loops:1024 Thr:128 Vec:8" |

Missing claims: one added (row 48, the review's own caveat). The date and the 2-day spacing: dated 2026-12-12 under the house date rule (no future dates, posts 2+ days apart; 12-12 was the free slot), the run written as "December 2026".

## Editor

Read as someone who saw the coloured cracking chart and wants a length to use. The opening answers it (11 hours vs 146,000 years for the same password), the main table carries it, and the "characters per hash" table is the new angle, which no ranking page has: they each show one hash or one guess rate. Each section adds one point (table, exchange rate, why charts disagree, the server check, what to pick, method); no padding, no tips list. Public copy is neutral (our generator, strength checker, hash and bcrypt tools linked where they help; it even says where our own generator's estimate falls short). Dated facts (the card, the year) sit in "How we worked it out".
Changes: (1) "they repeat their work thousands of times for every guess": Argon2 at t=2 doesn't, and bcrypt 10 is 1,024 rounds; now "many times for every guess, and Argon2 also needs a block of memory for each one". (2) The CPU section's 38,000× MD5 lead is partly our method (`openssl speed` times one hash per call, a cracker batches): added a sentence saying so and that the slow-hash figures are much less affected (claims row 48). (3) After the code review: NIST cost factor as a SHOULD; "holds for" → worst-case wording plus the half-on-average line; the billion-word MD5 figure; the generator's estimate is an average; the results link names table.csv for the 12-card times of every set. Title unchanged, so the cover stands.
