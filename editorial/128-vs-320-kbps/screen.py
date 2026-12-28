"""Spectrum screen for candidate clips: python screen.py <file>... (30 s from 40% into each track minus 15 s, the
same start bench.py's clips.json uses). Prints the bandwidth (within 70 dB of the loudest band), the mean level of
16-19 kHz and 19-21 kHz relative to the loudest band, and the steepest fall over 500 Hz between 15 and 21.5 kHz with
where it starts (a LAME 320 kbps encode of our own clip falls 54 dB at 19.90 kHz, lame320-edge.txt). screenrule.py makes the decision."""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from bench import psd_db, bandwidth

def steepest_fall(f, db, width=500, lo=15000, hi=21500):
  step = max(1, int(round(width / (f[1] - f[0])))); best = (0.0, 0.0)
  for i in np.nonzero((f > lo) & (f < hi))[0]:
    if i + step < len(db) and db[i] - db[i + step] > best[0]: best = (float(db[i] - db[i + step]), float(f[i]))
  return best

def main(files):
  with tempfile.TemporaryDirectory() as tmp:
    wav = os.path.join(tmp, "excerpt.wav")
    for fn in files:
      dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn], capture_output=True, text=True).stdout)
      st = max(0, dur * 0.4 - 15)
      subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-t", "30", "-i", fn, "-ac", "2", "-ar", "44100", wav], check=True)
      x, sr = sf.read(wav, dtype="float32"); f, db = psd_db(x, sr)
      e = lambda a, b: db[(f > a) & (f < b)].mean()
      fall, at = steepest_fall(f, db)
      print(f"{bandwidth(f, db):6.0f}Hz  16-19k:{e(16000, 19000) - db.max():6.1f}dB  19-21k:{e(19000, 21000) - db.max():6.1f}dB peak{20 * np.log10(np.abs(x).max()):5.1f} st={st:.0f} dur={dur:.0f} fall500:{fall:5.1f}dB@{at / 1000:5.2f}kHz {fn}")

if __name__ == "__main__":
  main(sys.argv[1:])
