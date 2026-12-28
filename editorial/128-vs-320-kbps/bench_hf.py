#!/usr/bin/env python3
"""Control run for bench.py: how much of each ViSQOL score is just the encoder's lowpass?

Usage: bench_hf.py <clips.json> <workdir from bench.py> <results-hf.csv>
(a) "lowpass only": the lossless reference against itself with everything above F removed (F = 16, 17, 18, 19, 20 kHz),
    no codec involved.
(b) "16 kHz listener": every encode bench.py left in <workdir>, rescored with both sides cut at 16 kHz, as a listener
    who hears nothing above 16 kHz would get them.
Cuts are brick-wall (FFT bins above F set to zero) on the 48 kHz mono signals ViSQOL scores.
"""
import csv, glob, json, os, sys, time
import numpy as np
import visqol_jax
from bench import SETTINGS, ff, load48

def brickwall(x, sr, f):
  X = np.fft.rfft(x); X[np.fft.rfftfreq(len(x), 1 / sr) > f] = 0
  return np.fft.irfft(X, n=len(x)).astype(np.float32)

def score(r, d):
  return float(visqol_jax.visqol_audio(r, d, sample_rate=48000).moslqo)

def main(clips_path, work, out):
  rows = []
  for c in json.load(open(clips_path)):
    d = os.path.join(work, c["id"]); r48 = load48(os.path.join(d, "ref.wav"), os.path.join(d, "ref48.wav"))
    for f in (16000, 17000, 18000, 19000, 20000):
      rows.append({"clip": c["id"], "test": "lowpass-only", "setting": f"{f // 1000}k", "moslqo": round(score(r48, brickwall(r48, 48000, f)), 4)})
      print(rows[-1], flush=True)
    r16 = brickwall(r48, 48000, 16000)
    rows.append({"clip": c["id"], "test": "listener16k", "setting": "wav lossless", "moslqo": round(score(r16, r16), 4)})
    for codec, name, _args, ext in SETTINGS:
      enc = os.path.join(d, f"{codec}-{name}{ext}"); dec = os.path.join(d, "hf-deg.wav")
      ff("-i", enc, "-ar", "44100", "-ac", "2", "-c:a", "pcm_s16le", dec)
      d48 = load48(dec, os.path.join(d, "hf-deg48.wav"))
      rows.append({"clip": c["id"], "test": "listener16k", "setting": f"{codec} {name}", "moslqo": round(score(r16, brickwall(d48, 48000, 16000)), 4)})
      print(rows[-1], flush=True)
  with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
  main(*sys.argv[1:4])
