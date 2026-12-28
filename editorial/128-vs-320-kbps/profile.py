"""Spectrum profile in 1 kHz bands, 10-22 kHz, relative to the loudest band: python profile.py <file>...
A cliff (a drop to -90 dB or lower between two neighbouring bands) marks a filter; a gradual fall into the noise
floor is how a quiet or dark recording looks. Used with screen.py to accept or drop candidate clips."""
import os, subprocess, sys, tempfile
import soundfile as sf
from bench import psd_db

def main(files):
  print("kHz:", " ".join(f"{k:4d}" for k in range(10, 22)))
  with tempfile.TemporaryDirectory() as tmp:
    wav = os.path.join(tmp, "excerpt.wav")
    for fn in files:
      dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn], capture_output=True, text=True).stdout)
      subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(0, dur * 0.4 - 15)), "-t", "30", "-i", fn, "-ac", "2", "-ar", "44100", wav], check=True)
      x, sr = sf.read(wav, dtype="float32"); f, db = psd_db(x, sr)
      print("    ", " ".join(f"{db[(f > k * 1000) & (f < k * 1000 + 1000)].mean() - db.max():4.0f}" for k in range(10, 22)), fn)

if __name__ == "__main__":
  main(sys.argv[1:])
