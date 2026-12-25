# Worst-case time to try every password, one RTX 4090 (hashcat 6.2.6 rates)

## digits (10 symbols)

| Length | MD5 (unsalted) | SHA-256 (one round) | PBKDF2-SHA256, 600,000 rounds | bcrypt, cost 10 | bcrypt, cost 12 |
|---|---|---|---|---|---|
| 6 | under a second | under a second | 1.1 minutes | 2.9 minutes | 12 minutes |
| 8 | under a second | under a second | 1.9 hours | 4.8 hours | 19 hours |
| 10 | under a second | under a second | 7.8 days | 20 days | 81 days |
| 12 | 6.1 seconds | 46 seconds | 2.1 years | 5.5 years | 22 years |
| 14 | 10 minutes | 1.3 hours | 215 years | 551 years | 2.2 thousand years |
| 16 | 17 hours | 5.3 days | 21 thousand years | 55 thousand years | 220 thousand years |

## lowercase (26 symbols)

| Length | MD5 (unsalted) | SHA-256 (one round) | PBKDF2-SHA256, 600,000 rounds | bcrypt, cost 10 | bcrypt, cost 12 |
|---|---|---|---|---|---|
| 6 | under a second | under a second | 5.8 hours | 15 hours | 2.5 days |
| 8 | 1.3 seconds | 9.5 seconds | 164 days | 1.2 years | 4.6 years |
| 10 | 14 minutes | 1.8 hours | 303 years | 778 years | 3.1 thousand years |
| 12 | 6.7 days | 50 days | 205 thousand years | 526 thousand years | 2.1 million years |
| 14 | 12 years | 93 years | 138 million years | 356 million years | 1.4 billion years |
| 16 | 8.4 thousand years | 63 thousand years | 94 billion years | 240 billion years | 961 billion years |

## letters+digits (62 symbols)

| Length | MD5 (unsalted) | SHA-256 (one round) | PBKDF2-SHA256, 600,000 rounds | bcrypt, cost 10 | bcrypt, cost 12 |
|---|---|---|---|---|---|
| 6 | under a second | 2.6 seconds | 45 days | 114 days | 1.3 years |
| 8 | 22 minutes | 2.8 hours | 469 years | 1.2 thousand years | 4.8 thousand years |
| 10 | 59 days | 1.2 years | 1.8 million years | 4.6 million years | 19 million years |
| 12 | 623 years | 4.7 thousand years | 6.9 billion years | 18 billion years | 71 billion years |
| 14 | 2.4 million years | 18 million years | 27 trillion years | 68 trillion years | 273 trillion years |
| 16 | 9.2 billion years | 69 billion years | over 1,000 trillion years | over 1,000 trillion years | over 1,000 trillion years |

## all 95 keyboard (95 symbols)

| Length | MD5 (unsalted) | SHA-256 (one round) | PBKDF2-SHA256, 600,000 rounds | bcrypt, cost 10 | bcrypt, cost 12 |
|---|---|---|---|---|---|
| 6 | 4.5 seconds | 33 seconds | 1.6 years | 4.1 years | 16 years |
| 8 | 11 hours | 3.5 days | 14 thousand years | 37 thousand years | 146 thousand years |
| 10 | 12 years | 86 years | 129 million years | 330 million years | 1.3 billion years |
| 12 | 104 thousand years | 779 thousand years | 1.2 trillion years | 3 trillion years | 12 trillion years |
| 14 | 942 million years | 7 billion years | over 1,000 trillion years | over 1,000 trillion years | over 1,000 trillion years |
| 16 | 8.5 trillion years | 63 trillion years | over 1,000 trillion years | over 1,000 trillion years | over 1,000 trillion years |

## 12-GPU rig, all 95 keyboard characters

| Length | MD5 (unsalted) | SHA-256 (one round) | PBKDF2-SHA256, 600,000 rounds | bcrypt, cost 10 | bcrypt, cost 12 |
|---|---|---|---|---|---|
| 6 | under a second | 2.8 seconds | 48 days | 123 days | 1.4 years |
| 8 | 56 minutes | 7 hours | 1.2 thousand years | 3 thousand years | 12 thousand years |
| 10 | 352 days | 7.2 years | 11 million years | 27 million years | 110 million years |
| 12 | 8.7 thousand years | 65 thousand years | 97 billion years | 248 billion years | 993 billion years |
| 14 | 78 million years | 586 million years | 872 trillion years | over 1,000 trillion years | over 1,000 trillion years |
| 16 | 708 billion years | 5.3 trillion years | over 1,000 trillion years | over 1,000 trillion years | over 1,000 trillion years |

## Rates used (one RTX 4090, hashes per second)

- MD5 (unsalted): 164,100,000,000.0
- SHA-256 (one round): 21,975,500,000.0
- PBKDF2-SHA256, 600,000 rounds: 14,761.4
- bcrypt, cost 10: 5,750.0
- bcrypt, cost 12: 1,437.5

## Extra random characters worth the same as the hash change (from MD5)

| To | 95 keyboard | 62 letters+digits | 26 lowercase |
|---|---|---|---|
| SHA-256 (one round) | 0.4 | 0.5 | 0.6 |
| PBKDF2-SHA256, 600,000 rounds | 3.6 | 3.9 | 5.0 |
| bcrypt, cost 10 | 3.8 | 4.2 | 5.3 |
| bcrypt, cost 12 | 4.1 | 4.5 | 5.7 |

## Our CPU baseline: one core of Intel Core Processor (Haswell, no TSX), 2026-12-25T05:19:22Z

| Hash | Guesses per second | Slower than MD5 | One RTX 4090 vs this core |
|---|---|---|---|
| MD5 (unsalted) | 4,334,135.2 | 1.0× | 37,862× |
| SHA-256 (one round) | 3,164,471.6 | 1.4× | 6,944× |
| PBKDF2-SHA256, 600,000 rounds | 3.6 | 1,218,019× | 4,148× |
| bcrypt, cost 10 | 16.0 | 270,898× | 359× |
| bcrypt, cost 12 | 4.0 | 1,079,055× | 358× |
| Argon2id, 19 MiB, t=2 | 26.9 | 161,027× | no published GPU figure |
