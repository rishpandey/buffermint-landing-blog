#!/usr/bin/env python3
"""128 vs 320 kbps: score lossy encodes of lossless music clips with ViSQOL (audio mode).

Usage: bench.py <clips.json> <workdir> <results.csv>
clips.json: [{"id": ..., "local_file": <lossless source, downloaded from "download">, "start_s": <seconds>}, ...]
(local_file is relative to the current folder: download each clip there first.)
Each clip: a 30 s excerpt at 44.1 kHz/16-bit is the reference. Every encoder setting below encodes it with
ffmpeg, the result is decoded back to 44.1 kHz WAV, both sides are resampled to 48 kHz (soxr, as ViSQOL's
audio mode requires) and scored with visqol-jax (a JAX port of ViSQOL v3.3.3). The lowpass cutoff of each
encode is the highest frequency where its long-term spectrum stays within 20 dB of the reference's.
"""
import csv, json, os, subprocess, sys, time
import numpy as np, soundfile as sf
import visqol_jax
from clipsrc import clip_source

SECONDS = 30
SETTINGS = (
  [("mp3", f"cbr{k}", ["-c:a", "libmp3lame", "-b:a", f"{k}k"], ".mp3") for k in (96, 128, 160, 192, 256, 320)]
  + [("mp3", f"V{q}", ["-c:a", "libmp3lame", "-q:a", str(q)], ".mp3") for q in (5, 2, 0)]
  + [("aac", f"{k}", ["-c:a", "aac", "-b:a", f"{k}k"], ".m4a") for k in (96, 128, 160, 192, 256)]
  + [("opus", f"{k}", ["-c:a", "libopus", "-b:a", f"{k}k"], ".opus") for k in (64, 96, 128, 160)]
)

def ff(*args):
  subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)

def psd_db(x, sr, n=8192):
  if x.ndim > 1: x = x.mean(axis=1)
  w = np.hanning(n); hop = n // 2
  frames = [x[i:i + n] * w for i in range(0, len(x) - n, hop)]
  p = np.mean(np.abs(np.fft.rfft(np.array(frames), axis=1)) ** 2, axis=0)
  f = np.fft.rfftfreq(n, 1 / sr)
  k = max(1, int(100 / (sr / n)))  # ~100 Hz smoothing
  p = np.convolve(p, np.ones(k) / k, mode="same")
  return f, 10 * np.log10(p + 1e-20)

def cutoff(f, ref_db, enc_db, floor_db):
  ok = (enc_db > ref_db - 20) & (ref_db > floor_db) & (f > 1000)
  return float(f[np.nonzero(ok)[0].max()]) if ok.any() else 0.0

def bandwidth(f, db):
  """Highest frequency whose level is within 70 dB of the loudest band: screens out lossy-sourced 'lossless' files."""
  return float(f[np.nonzero(db > db.max() - 70)[0].max()])

def load48(path, tmp):
  ff("-i", path, "-af", "aresample=resampler=soxr:precision=28", "-ar", "48000", "-c:a", "pcm_s16le", tmp)
  x, _ = sf.read(tmp, dtype="float32")
  return x.mean(axis=1) if x.ndim > 1 else x

def main(clips_path, work, out):
  clips = json.load(open(clips_path)); os.makedirs(work, exist_ok=True)
  rows = []
  for c in clips:
    d = os.path.join(work, c["id"]); os.makedirs(d, exist_ok=True)
    ref = os.path.join(d, "ref.wav")
    src, start = clip_source(c)
    ff("-ss", str(start), "-t", str(SECONDS), "-i", src, "-ac", "2", "-ar", "44100", "-c:a", "pcm_s16le", ref)
    rx, sr = sf.read(ref, dtype="float32"); f, rdb = psd_db(rx, sr)
    floor = rdb.max() - 70
    r48 = load48(ref, os.path.join(d, "ref48.wav"))
    t = time.time(); self_score = float(visqol_jax.visqol_audio(r48, r48, sample_rate=48000).moslqo)
    rows.append({"clip": c["id"], "codec": "wav", "setting": "lossless", "bytes": os.path.getsize(ref),
                 "kbps": round(os.path.getsize(ref) * 8 / SECONDS / 1000, 1), "moslqo": round(self_score, 4),
                 "cutoff_hz": round(bandwidth(f, rdb)), "secs": round(time.time() - t, 1)})
    print(rows[-1], flush=True)
    for codec, name, args, ext in SETTINGS:
      enc = os.path.join(d, f"{codec}-{name}{ext}"); dec = os.path.join(d, f"{codec}-{name}.wav")
      ff("-i", ref, *args, enc)
      ff("-i", enc, "-ar", "44100", "-ac", "2", "-c:a", "pcm_s16le", dec)
      ex, _ = sf.read(dec, dtype="float32"); _, edb = psd_db(ex, sr)
      d48 = load48(dec, os.path.join(d, "deg48.wav"))
      t = time.time(); score = float(visqol_jax.visqol_audio(r48, d48, sample_rate=48000).moslqo)
      size = os.path.getsize(enc)
      rows.append({"clip": c["id"], "codec": codec, "setting": name, "bytes": size,
                   "kbps": round(size * 8 / SECONDS / 1000, 1), "moslqo": round(score, 4),
                   "cutoff_hz": round(cutoff(f, rdb, edb, floor)), "secs": round(time.time() - t, 1)})
      print(rows[-1], flush=True)
      os.remove(dec)
  with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
  main(*sys.argv[1:4])
