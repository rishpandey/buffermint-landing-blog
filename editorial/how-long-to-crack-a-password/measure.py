#!/usr/bin/env python3
"""CPU baseline: how many password guesses per second one core of our VPS checks for each hash.

Run with a venv that has the versions we used: pip install bcrypt==5.1.0 argon2-cffi==25.1.0. Writes results/cpu.json.
MD5 and SHA-256 come from `openssl speed` on 16-byte inputs (a password-sized message, one hash per op);
PBKDF2, bcrypt and Argon2id are timed with their C implementations through Python, where the call
overhead is far below the hash's own cost. Each figure is the median of three runs.
"""
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import statistics
import subprocess
import sys
import time

import argon2
import bcrypt
from argon2.low_level import Type, hash_secret_raw

HERE = os.path.dirname(os.path.abspath(__file__))
PW = b"Tr0ub4dor&3xyz!"  # 15 bytes; the content doesn't change the cost of any of these hashes
SALT = b"0123456789abcdef"


def openssl_rate(alg):
    """Hashes per second of one core on 16-byte messages, from `openssl speed -mr`."""
    out = subprocess.run(
        ["openssl", "speed", "-mr", "-seconds", "3", "-bytes", "16", "-evp", alg],
        capture_output=True, text=True, check=True,
    ).stdout
    # machine-readable line: +F:<n>:<alg>:<bytes per second for the size>
    m = re.search(r"^\+F:\d+:[^:]+:([\d.]+)", out, re.M)
    if not m:
        raise SystemExit(f"could not read openssl speed output for {alg}:\n{out}")
    return float(m.group(1)) / 16


def timed(fn, min_seconds=3.0):
    n, start = 0, time.perf_counter()
    while True:
        fn()
        n += 1
        el = time.perf_counter() - start
        if el >= min_seconds and n >= 3:
            return n / el


def median3(fn):
    return statistics.median(fn() for _ in range(3))


TESTS = {
    "md5": lambda: median3(lambda: openssl_rate("md5")),
    "sha256": lambda: median3(lambda: openssl_rate("sha256")),
    "pbkdf2_sha256_600k": lambda: median3(lambda: timed(lambda: hashlib.pbkdf2_hmac("sha256", PW, SALT, 600_000))),
    "bcrypt_10": lambda: median3(lambda: timed(lambda: bcrypt.hashpw(PW, bcrypt.gensalt(10)))),
    "bcrypt_12": lambda: median3(lambda: timed(lambda: bcrypt.hashpw(PW, bcrypt.gensalt(12)))),
    "argon2id_19m_t2_p1": lambda: median3(lambda: timed(lambda: hash_secret_raw(PW, SALT, time_cost=2, memory_cost=19456, parallelism=1, hash_len=32, type=Type.ID))),
}


def cpu_name(path="/proc/cpuinfo"):
    """The CPU model from /proc/cpuinfo (Linux); platform.processor() where that file doesn't exist (macOS)."""
    if os.path.exists(path):
        with open(path) as f:
            name = next((l.split(":", 1)[1].strip() for l in f if l.startswith("model name")), None)
        if name:
            return name
    return platform.processor()


def main():
    only = sys.argv[1:] or list(TESTS)
    cpu = cpu_name()
    path = os.path.join(HERE, "results", "cpu.json")
    old = {}
    if os.path.exists(path) and sys.argv[1:]:
        with open(path) as f:
            old = json.load(f).get("rates_hps", {})
    rates = dict(old)  # rerunning one hash keeps the others' last figures
    for k in only:
        rates[k] = TESTS[k]()
        print(f"{k:22} {rates[k]:>16,.1f} H/s", flush=True)
    out = {
        "run_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cpu": cpu,
        "cores_used": 1,
        "python": platform.python_version(),
        "openssl": subprocess.run(["openssl", "version"], capture_output=True, text=True).stdout.strip(),
        "bcrypt": bcrypt.__version__,
        "argon2_cffi": importlib.metadata.version("argon2-cffi"),
        "rates_hps": rates,
    }
    if sys.argv[1:]:
        out["rerun"] = only
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
