"""Spectrum screen for candidate clips: python screen.py <file>... (30 s from 40% into each track minus 15 s, the
same start bench.py's clips.json uses). Prints the bandwidth (within 70 dB of the loudest band) and the mean level of
16-19 kHz and 19-21 kHz relative to the loudest band; a level near -90 dB or lower above a fixed frequency means the file
was cut there (an earlier lossy encode or a lowpassed master)."""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from bench import psd_db, bandwidth

def main(files):
  with tempfile.TemporaryDirectory() as tmp:
    wav = os.path.join(tmp, "excerpt.wav")
    for fn in files:
      dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn], capture_output=True, text=True).stdout)
      st = max(0, dur * 0.4 - 15)
      subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-t", "30", "-i", fn, "-ac", "2", "-ar", "44100", wav], check=True)
      x, sr = sf.read(wav, dtype="float32"); f, db = psd_db(x, sr)
      e = lambda a, b: db[(f > a) & (f < b)].mean()
      print(f"{bandwidth(f, db):6.0f}Hz  16-19k:{e(16000, 19000) - db.max():6.1f}dB  19-21k:{e(19000, 21000) - db.max():6.1f}dB peak{20 * np.log10(np.abs(x).max()):5.1f} st={st:.0f} dur={dur:.0f} {fn}")

if __name__ == "__main__":
  main(sys.argv[1:])
