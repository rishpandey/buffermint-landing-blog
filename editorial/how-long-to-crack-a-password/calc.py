#!/usr/bin/env python3
"""Time to try every password of a length and character set, per hash, for one GPU and a 12-GPU rig.

GPU rates: hashcat v6.2.6 --benchmark on one RTX 4090 at stock clocks (Chick3nman's published run,
https://gist.github.com/Chick3nman/32e662a5bb63bc4f51b847bb422222fd, 14 Oct 2022). hashcat benchmarks
slow hashes at a low work factor, so we scale them to the settings sites use:
  bcrypt: the benchmark is cost 5 (32 rounds); each +1 of cost doubles the work, so cost 10 = /32, cost 12 = /128.
  PBKDF2-HMAC-SHA256: the benchmark lists 999 iterations; OWASP's 600,000 = x 999 / 600,000 (about /600).
Argon2id has no published hashcat 6.2.6 figure, so it appears only in the CPU column (results/cpu.json).
Times are the worst case (every combination tried); on average a random password falls in half that.
Writes results/table.csv and results/table.md. No arguments; standard library only.
"""
import csv
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

RTX4090 = {  # hashes per second, one card, hashcat 6.2.6 benchmark
    "md5": 164.1e9,
    "sha256": 21975.5e6,
    "pbkdf2_sha256_600k": 8865.7e3 * 999 / 600_000,
    "bcrypt_10": 184.0e3 * 32 / 2**10,
    "bcrypt_12": 184.0e3 * 32 / 2**12,
}
RIG = 12  # GPUs, the size of the rig the widely shared password chart assumes
HASH_LABEL = {
    "md5": "MD5 (unsalted)",
    "sha256": "SHA-256 (one round)",
    "pbkdf2_sha256_600k": "PBKDF2-SHA256, 600,000 rounds",
    "bcrypt_10": "bcrypt, cost 10",
    "bcrypt_12": "bcrypt, cost 12",
    "argon2id_19m_t2_p1": "Argon2id, 19 MiB, t=2",
}
CHARSETS = {"digits": 10, "lowercase": 26, "letters+digits": 62, "all 95 keyboard": 95}
LENGTHS = [6, 8, 10, 12, 14, 16]

YEAR = 365.25 * 86400
UNITS = [(1e12 * YEAR, "trillion years"), (1e9 * YEAR, "billion years"), (1e6 * YEAR, "million years"),
         (1e3 * YEAR, "thousand years"), (YEAR, "years"), (86400, "days"), (3600, "hours"), (60, "minutes"), (1, "seconds")]


def seconds(alphabet, length, rate):
    return alphabet**length / rate


SINGULAR = {"years": "year", "days": "day", "hours": "hour", "minutes": "minute", "seconds": "second"}


def human(s):
    """A time in the largest unit it fills, rounded as shown; a value that rounds up to the next unit moves up."""
    if s < 1:
        return "under a second"
    for i, (size, name) in enumerate(UNITS):
        if s < size and size != 1:
            continue
        v = s / size
        if name == "trillion years" and v >= 999.5:
            return "over 1,000 trillion years"
        shown = f"{v:,.0f}" if v >= 10 else f"{v:.1f}".rstrip("0").rstrip(".")
        # 999.7 thousand years shows as 1,000: say 1 million years instead (and 59.8 minutes as 1 hour)
        if i > 0 and float(shown.replace(",", "")) * size >= UNITS[i - 1][0]:
            return human(UNITS[i - 1][0])
        return f"{shown} {SINGULAR.get(name, name) if shown == '1' else name}"
    return "under a second"


def ratio(x):
    """A slowdown as shown in the tables: one decimal under 10 (SHA-256 vs MD5 is 1.4×, not 1×)."""
    return f"{x:.1f}×" if x < 10 else f"{x:,.0f}×"


def extra_chars(fast, slow, alphabet):
    """How many extra random characters buy the same slowdown as moving from the fast hash to the slow one."""
    return math.log(fast / slow) / math.log(alphabet)


def rows():
    for h, rate in RTX4090.items():
        for cs, n in CHARSETS.items():
            for L in LENGTHS:
                yield {"hash": h, "charset": cs, "alphabet": n, "length": L,
                       "gpu_1_seconds": seconds(n, L, rate), "gpu_12_seconds": seconds(n, L, rate * RIG)}


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    data = list(rows())
    with open(os.path.join(HERE, "results", "table.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]))
        w.writeheader()
        for r in data:
            w.writerow({**r, "gpu_1_seconds": f"{r['gpu_1_seconds']:.6g}", "gpu_12_seconds": f"{r['gpu_12_seconds']:.6g}"})

    md = ["# Worst-case time to try every password, one RTX 4090 (hashcat 6.2.6 rates)", ""]
    for cs, n in CHARSETS.items():
        md += [f"## {cs} ({n} symbols)", "", "| Length | " + " | ".join(HASH_LABEL[h] for h in RTX4090) + " |",
               "|---" * (len(RTX4090) + 1) + "|"]
        for L in LENGTHS:
            md.append(f"| {L} | " + " | ".join(human(seconds(n, L, RTX4090[h])) for h in RTX4090) + " |")
        md.append("")
    md += ["## 12-GPU rig, all 95 keyboard characters", "", "| Length | " + " | ".join(HASH_LABEL[h] for h in RTX4090) + " |",
           "|---" * (len(RTX4090) + 1) + "|"]
    for L in LENGTHS:
        md.append(f"| {L} | " + " | ".join(human(seconds(95, L, RTX4090[h] * RIG)) for h in RTX4090) + " |")
    md += ["", "## Rates used (one RTX 4090, hashes per second)", ""]
    md += [f"- {HASH_LABEL[h]}: {r:,.1f}" for h, r in RTX4090.items()]
    md += ["", "## Extra random characters worth the same as the hash change (from MD5)", "",
           "| To | 95 keyboard | 62 letters+digits | 26 lowercase |", "|---|---|---|---|"]
    for h in list(RTX4090)[1:]:
        md.append(f"| {HASH_LABEL[h]} | " + " | ".join(f"{extra_chars(RTX4090['md5'], RTX4090[h], n):.1f}" for n in (95, 62, 26)) + " |")

    cpu_path = os.path.join(HERE, "results", "cpu.json")
    if os.path.exists(cpu_path):
        with open(cpu_path) as f:
            cpu = json.load(f)
        r = cpu["rates_hps"]
        md += ["", f"## Our CPU baseline: one core of {cpu['cpu']}, {cpu['run_at']}", "",
               "| Hash | Guesses per second | Slower than MD5 | One RTX 4090 vs this core |", "|---|---|---|---|"]
        for h, v in r.items():
            gpu = RTX4090.get(h)
            md.append(f"| {HASH_LABEL[h]} | {v:,.1f} | {ratio(r['md5'] / v)} | " + (ratio(gpu / v) if gpu else "no published GPU figure") + " |")
    with open(os.path.join(HERE, "results", "table.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
