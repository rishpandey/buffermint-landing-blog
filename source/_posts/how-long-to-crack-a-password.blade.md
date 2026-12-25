---
featured_image: assets/img/uploads/how-long-to-crack-a-password-cover-df3140-1200.jpeg
featured_thumbnail: assets/img/uploads/how-long-to-crack-a-password-cover-df3140-600.jpeg
title: "How long to crack a password? It depends on the hash"
seo_description: "How long to crack a password by length and by hash: a worked table from hashcat benchmarks. The site's hash is worth about four extra characters."
keyword: how long to crack a password
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-12
extends: _layouts.post
---

How long it takes to crack a password depends as much on how the website stored it as on the password itself. We worked out the time to try every combination of every length for five common ways of storing passwords, from published benchmarks of one graphics card, and measured the same hashes on our own server.

- **For the same random 8-character password from all 95 keyboard characters, one RTX 4090 needs 11 hours if the site stored it as MD5, and 146,000 years if it used bcrypt at cost 12.**
- **The hash is worth about four characters.** Moving from MD5 to a slow password hash (PBKDF2 at 600,000 rounds, or bcrypt at cost 10 or 12) slows the attacker as much as making the password 3.6 to 4.1 characters longer. Moving from MD5 to plain SHA-256 is worth less than half a character.
- **So a single crack-time chart describes a single hash.** You can't see how a site stores your password, so size it for a badly run site. That means 12 or more random characters from all keyboard characters, 16 random lowercase letters, or 5 random words.

These times are for **random** passwords. A password a person made up is on attackers' word lists and falls much sooner, whatever its length (more on that below).

## How long to crack a password, by length and hash

The worst case is the time to try every combination; a random password falls, on average, in half that. The card is one RTX 4090 at stock clocks, and the passwords use all 95 printable keyboard characters (lowercase, uppercase, digits and symbols):

| Length | MD5 | SHA-256 | PBKDF2, 600k rounds | bcrypt cost 10 | bcrypt cost 12 |
|---|---|---|---|---|---|
| 6 | 4.5 seconds | 33 seconds | 1.6 years | 4.1 years | 16 years |
| 8 | 11 hours | 3.5 days | 14,000 years | 37,000 years | 146,000 years |
| 10 | 12 years | 86 years | 129 million years | 330 million years | 1.3 billion years |
| 12 | 104,000 years | 779,000 years | 1.2 trillion years | 3 trillion years | 12 trillion years |

Fewer kinds of character make the gap starker. An 8-character password of lowercase letters falls in **1.3 seconds** under MD5 and in 1.2 years under bcrypt cost 10. With letters and digits but no symbols, 10 characters take 59 days under MD5. With digits only, 8 characters fall in under a second under MD5 and take 4.8 hours under bcrypt cost 10.

A determined attacker rents more than one card. On a rig of 12 of them, every time above divides by 12: a random 8-character password of all keyboard characters falls in **56 minutes** under MD5, and a 10-character one in 352 days. The full table for four character sets and six lengths is in our [results file](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/how-long-to-crack-a-password/results/table.md), and the 12-card times for every set are in [table.csv](https://github.com/rishpandey/buffermint-landing-blog/blob/main/editorial/how-long-to-crack-a-password/results/table.csv).

## What the hash is worth, in characters

Every extra random character multiplies the work by the size of the alphabet: 95 times for all keyboard characters, 26 times for lowercase. A slower hash multiplies it too, so one can be swapped for the other:

| From MD5 to | Extra characters (95 keyboard) | Extra characters (lowercase) |
|---|---|---|
| SHA-256, one round | 0.4 | 0.6 |
| PBKDF2-SHA256, 600,000 rounds | 3.6 | 5.0 |
| bcrypt, cost 10 | 3.8 | 5.3 |
| bcrypt, cost 12 | 4.1 | 5.7 |

That is the number most charts leave out. SHA-256 is a fast, general-purpose hash, so using it for passwords buys almost nothing over MD5. PBKDF2, bcrypt and Argon2 are slow on purpose: they repeat their work many times for every guess, and Argon2 also needs a block of memory for each one. This is why the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) recommends Argon2id, a work factor of 10 or more for systems on bcrypt, and 600,000 rounds for PBKDF2-HMAC-SHA256, and why NIST's [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) requires passwords to be salted and hashed, and says the cost factor should be "as high as practical".

## Why the charts and calculators disagree

The widely shared coloured chart from [Hive Systems](https://www.hivesystems.com/blog/are-your-passwords-in-the-green-2025) states the hash it assumes, but it can only show one hash at a time. Its 2020 to 2023 editions assumed MD5. The 2024 edition switched to bcrypt at hashcat's default setting (cost 5), and the 2025 edition to bcrypt at cost 10 on 12 RTX 5090 cards. That is why the same password looks much safer in later years: on the same RTX 4090, bcrypt at cost 5 alone is about 890,000 times slower to check than MD5.

A crack-time calculator usually works from one guessing rate too, and doesn't say which hash it stands for. Our own [password generator](/tools/privacy/password-generator/) does it too. Its estimate assumes 10 billion guesses a second, about half of what one RTX 4090 manages against SHA-256. That is 16 times too slow for MD5 on that card and over a million times too fast for bcrypt at cost 10, so treat any single number like it as one row of the table above. (It also shows the average time, half the table's worst case.)

## The same gap on an ordinary server

To check the ratios without a graphics card, we timed each hash on one core of our own server, a virtual machine on an Intel Haswell processor:

| Hash | Guesses per second, one CPU core | One RTX 4090, compared |
|---|---|---|
| MD5 | 4.3 million | 37,862 times faster |
| SHA-256 | 3.2 million | 6,944 times faster |
| PBKDF2-SHA256, 600,000 rounds | 3.6 | 4,148 times faster |
| bcrypt, cost 10 | 16 | 359 times faster |
| bcrypt, cost 12 | 4 | 358 times faster |
| Argon2id, 19 MiB, 2 passes | 27 | no published figure |

The card's advantage shrinks from about 38,000 times on MD5 to about 360 times on bcrypt. Part of the MD5 lead is our method: `openssl speed` times one hash per call, while a cracking tool batches thousands, so a tuned CPU cracker would narrow the fast-hash gap. The bcrypt and PBKDF2 figures, where each guess is slow anyway, are much less affected. So the gap between the hashes is narrower on a server core than on a card: bcrypt at cost 10 is about 270,000 times slower to check than MD5 on our core, and about 28.5 million times slower on the RTX 4090. The attacker's hardware widens the gap, which is one more reason a chart made for one hash and one machine doesn't carry over.

Argon2id at OWASP's minimum setting checked 27 guesses a second on our core. Each guess fills 19 MiB of memory: Argon2 is built to be memory-hard, and its standard, [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106), says its first recommended setting "maximizes adversarial costs on dedicated brute-force hardware". We found no published benchmark for one card at OWASP's setting, so the table leaves Argon2id out rather than guess.

## How long your password should be

You can't see which hash a site uses, and nothing stops a site using a fast one. So size the password for MD5 on a rented rig, and anything better is a bonus. These are worst-case times; on average the password falls in half of each:

- **12 random characters from all keyboard characters**: 8,700 years for 12 cards under MD5.
- **16 random lowercase letters**: 700 years under the same attack. 14 random letters and digits: about 200,000 years.
- **5 random words** from a list of about 24,000: 72.8 bits, up to 133 years against 12 cards on MD5. 4 words would take at most about 48 hours.

Those passphrase figures come from our [password generator](/tools/privacy/password-generator/), whose 16-character default reports 102.8 bits. We ran 10,000 of its passwords and 10,000 of its 5-word passphrases through its own code to check them. None repeated. Character counts matched an exactly uniform draw over every password the "at least one of each type" rule allows, and word counts matched a uniform draw from its 24,191 words (chi-square tests, p = 0.44 and 0.36). The entropy it reports is what it delivers.

For comparison, NIST's guidelines now set 15 characters as the minimum for a password that is the only login factor, and 8 for one used with a second factor ([SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), section 3.1.1.2).

Randomness matters more than any row here. Attackers try leaked and common passwords before they try every combination, and Hive's own post says passwords that weren't randomly generated "would be cracked significantly faster".

Against one MD5 hash, a word list of a billion leaked and common passwords is done in about the time it takes to read the list from disk. Under bcrypt cost 12, the hashing alone takes one card about 8 days. A slow hash still helps a human-chosen password, but only random generation puts it in the table. Use a password manager, let it [generate the password](/tools/privacy/password-generator/), and check an existing one with a [strength checker](/tools/privacy/password-strength-checker/) that estimates from patterns, not just length.

## How we worked it out

The rates for the graphics card come from a published hashcat v6.2.6 benchmark of one RTX 4090 at stock clocks ([Chick3nman's run](https://gist.github.com/Chick3nman/32e662a5bb63bc4f51b847bb422222fd), October 2022): MD5 164.1 billion guesses a second, SHA2-256 22.0 billion, PBKDF2-HMAC-SHA256 8.87 million at the 999 iterations it lists, and bcrypt 184,000 at cost 5. hashcat benchmarks slow hashes at low settings, so we scaled them.

bcrypt doubles its work with each step of cost, so cost 10 is 32 times slower than cost 5 (5,750 a second) and cost 12 is 128 times slower (1,437.5). PBKDF2 at 600,000 rounds is about 600 times slower than at 999 (14,761 a second). A newer card, or one run faster, shortens every time by the same factor, and the ratios between hashes stay the same. This is the column to replace when cards change.

The CPU figures were measured in December 2026 on one core of our 6-core virtual server while other jobs ran, so they are a floor. MD5 and SHA-256 came from `openssl speed` (OpenSSL 3.5.5) on 16-byte messages. PBKDF2 used Python 3.14's hashlib, bcrypt used the bcrypt 5.1.0 package, and Argon2id used argon2-cffi 25.1.0 at 19,456 KiB, 2 passes and 1 lane. Each figure is the median of three runs. The generator check ran the password generator's own script, unchanged, in Node 20.

Limits: the times are for random passwords and a brute-force attack, the worst case for the attacker. Salting makes no difference to one password's time; what it does, [OWASP says](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), is make "cracking large numbers of hashes significantly harder" and stop precomputed lookup tables. The scripts (`calc.py`, `measure.py`, `gen-check.mjs`) and their results are in our [blog repository](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-long-to-crack-a-password). To see the hashes themselves, try our [hash generator](/tools/dev/hash/) and [bcrypt generator](/tools/privacy/bcrypt-generator/).

## Sources

- [hashcat v6.2.6 benchmark, NVIDIA RTX 4090](https://gist.github.com/Chick3nman/32e662a5bb63bc4f51b847bb422222fd), Chick3nman, 14 October 2022
- [Are Your Passwords in the Green?](https://www.hivesystems.com/blog/are-your-passwords-in-the-green-2025), Hive Systems, 2025
- [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), OWASP Cheat Sheet Series
- [Digital Identity Guidelines: Authentication and Authenticator Management (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b.html), NIST, July 2025
- [RFC 9106: Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications](https://www.rfc-editor.org/rfc/rfc9106), IETF, September 2021
