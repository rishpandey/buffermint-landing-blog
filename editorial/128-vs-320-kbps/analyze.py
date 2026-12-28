#!/usr/bin/env python3
"""Summarise results.csv from bench.py: python3 analyze.py results.csv > summary.txt (stdlib only)."""
import csv, statistics as st, sys

ORDER = ["mp3 cbr96", "mp3 cbr128", "mp3 cbr160", "mp3 cbr192", "mp3 cbr256", "mp3 cbr320", "mp3 V5", "mp3 V2", "mp3 V0",
         "aac 96", "aac 128", "aac 160", "aac 192", "aac 256", "opus 64", "opus 96", "opus 128", "opus 160", "wav lossless"]
CBR = ["mp3 cbr96", "mp3 cbr128", "mp3 cbr160", "mp3 cbr192", "mp3 cbr256", "mp3 cbr320"]
NEAR = 0.05  # "within 0.05 MOS-LQO of the clip's 320 kbps MP3"

def load(path):
  rows = list(csv.DictReader(open(path, newline="")))
  by = {}
  for r in rows:
    key = f"{r['codec']} {r['setting']}"
    by.setdefault(r["clip"], {})[key] = {"kbps": float(r["kbps"]), "mos": float(r["moslqo"]), "cutoff": float(r["cutoff_hz"]), "bytes": int(r["bytes"])}
  return by

def complete(by):
  """Clips that have every setting: a partial run is summarised over finished clips only."""
  return {c: s for c, s in by.items() if all(k in s for k in ORDER)}

def table(by):
  out = []
  for k in ORDER:
    vals = [s[k] for s in by.values()]
    mos = [v["mos"] for v in vals]
    kb = st.median(v["kbps"] for v in vals)
    out.append({"setting": k, "kbps": kb, "mb_per_min": kb * 60 / 8 / 1000, "mos_median": st.median(mos), "mos_min": min(mos),
                "mos_max": max(mos), "cutoff_median": st.median(v["cutoff"] for v in vals)})
  return out

def plateau(clip):
  """Lowest MP3 CBR setting whose score is within NEAR of that clip's 320 kbps score."""
  top = clip["mp3 cbr320"]["mos"]
  return next(k for k in CBR if clip[k]["mos"] >= top - NEAR)

def matches(by, target="mp3 cbr320"):
  """For each codec, the lowest setting whose median score reaches the median of `target`."""
  t = table(by); med = {r["setting"]: r for r in t}; goal = med[target]["mos_median"]; res = {}
  for codec in ("mp3", "aac", "opus"):
    hit = [r for r in t if r["setting"].startswith(codec + " ") and r["mos_median"] >= goal]
    res[codec] = min(hit, key=lambda r: r["kbps"])["setting"] if hit else None
  return goal, res

def load_hf(path):
  """results-hf.csv from bench_hf.py: {test: {setting: {clip: score}}}."""
  out = {}
  for r in csv.DictReader(open(path, newline="")):
    out.setdefault(r["test"], {}).setdefault(r["setting"], {})[r["clip"]] = float(r["moslqo"])
  return out

def hf_report(path, main_by):
  hf = load_hf(path)
  # only the clips the main table uses, so every median below is over the same clips
  hf = {t: {k: {c: v for c, v in s.items() if c in main_by} for k, s in sets.items()} for t, sets in hf.items()}
  missing = [c for c in main_by if any(c not in s for sets in hf.values() for s in sets.values())]
  if missing: sys.exit(f"results-hf.csv lacks clips {missing}")
  lp = hf["lowpass-only"]
  print("\ncontrol (a) lossless audio, nothing removed but everything above F (median, min-max):")
  for f in sorted(lp, key=lambda k: int(k[:-1])):
    v = list(lp[f].values())
    print(f"  cut at {f}: {st.median(v):.3f} ({min(v):.2f}-{max(v):.2f})")
  m128 = st.median(s["mp3 cbr128"]["mos"] for s in main_by.values())
  below = sum(lp["16k"][c] < s["mp3 cbr128"]["mos"] for c, s in main_by.items())
  print(f"  clips where lossless cut at 16k scores below the full 128 kbps MP3: {below} of {len(main_by)} (128 median {m128:.3f})")
  l16 = hf["listener16k"]
  print("\ncontrol (b) both sides cut at 16 kHz, as a listener with no hearing above 16 kHz (median, min-max):")
  for k in ORDER:
    v = list(l16[k].values())
    print(f"  {k:14} {st.median(v):.3f} ({min(v):.2f}-{max(v):.2f})")
  gaps = sorted(l16["mp3 cbr320"][c] - l16["mp3 cbr128"][c] for c in l16["mp3 cbr128"])
  print(f"  320 minus 128 kbps MP3 at 16 kHz, per clip: median {st.median(gaps):.3f}, range {gaps[0]:.3f} to {gaps[-1]:.3f}")
  full = st.median(s["mp3 cbr320"]["mos"] - s["mp3 cbr128"]["mos"] for s in main_by.values())
  if full > 0: print(f"  median gap at 16 kHz over the median full-band gap ({full:.3f}): {st.median(gaps) / full:.0%} left")
  shares = sorted((l16["mp3 cbr320"][c] - l16["mp3 cbr128"][c]) / (s["mp3 cbr320"]["mos"] - s["mp3 cbr128"]["mos"])
                  for c, s in main_by.items() if s["mp3 cbr320"]["mos"] > s["mp3 cbr128"]["mos"])
  if shares: print(f"  per clip, share of its own gap left at 16 kHz: median {st.median(shares):.0%}, range {shares[0]:.0%} to {shares[-1]:.0%} (over {len(shares)} of {len(main_by)} clips; a clip whose 320 doesn't beat its 128 has no share)")

def main(path, hf_path=None):
  by = complete(load(path)); n = len(by)
  print(f"clips with every setting: {n}")
  print(f"{'setting':14} {'kbps':>6} {'MB/min':>6} {'MOS med':>7} {'min':>5} {'max':>5} {'cutoff Hz':>9}")
  for r in table(by):
    print(f"{r['setting']:14} {r['kbps']:6.1f} {r['mb_per_min']:6.2f} {r['mos_median']:7.3f} {r['mos_min']:5.2f} {r['mos_max']:5.2f} {r['cutoff_median']:9.0f}")
  print("\nmedian gain per CBR step (MP3):")
  for a, b in zip(CBR, CBR[1:]):
    print(f"  {a} -> {b}: {st.median(s[b]['mos'] - s[a]['mos'] for s in by.values()):+.3f}")
  gaps = sorted(s["mp3 cbr320"]["mos"] - s["mp3 cbr128"]["mos"] for s in by.values())
  print(f"\n320 minus 128 kbps MP3, per clip: median {st.median(gaps):.3f}, range {gaps[0]:.3f} to {gaps[-1]:.3f}")
  print(f"\nlowest MP3 CBR within {NEAR} of the same clip's 320 kbps score:")
  pl = {c: plateau(s) for c, s in by.items()}
  for k in CBR:
    names = sorted(c for c, p in pl.items() if p == k)
    if names: print(f"  {k}: {len(names)} ({', '.join(names)})")
  goal, res = matches(by)
  print(f"\nlowest setting per codec whose median reaches MP3 320's median ({goal:.3f}): " + ", ".join(f"{c}: {v or 'none'}" for c, v in res.items()))
  goal, res = matches(by, "mp3 cbr128")
  print(f"lowest setting per codec whose median reaches MP3 128's median ({goal:.3f}): " + ", ".join(f"{c}: {v or 'none'}" for c, v in res.items()))
  print("\nper clip (MOS-LQO): " + " | ".join(f"{c}: 128 {s['mp3 cbr128']['mos']:.2f}, 320 {s['mp3 cbr320']['mos']:.2f}, wav {s['wav lossless']['mos']:.2f}" for c, s in sorted(by.items())))
  if hf_path: hf_report(hf_path, by)

if __name__ == "__main__":
  main(sys.argv[1] if len(sys.argv) > 1 else "results.csv", sys.argv[2] if len(sys.argv) > 2 else None)
