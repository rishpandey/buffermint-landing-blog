"""The rule that accepted or dropped each candidate clip, applied to the committed screen output (stdlib only).

python3 screenrule.py   prints keep/drop for every candidate in profile-candidates.txt and screen-candidates.txt

Drop a candidate when
  (a) its bandwidth (highest frequency within 70 dB of the loudest band, screen.py) is under 10 kHz, or
  (b) its 1 kHz-band profile (profile.py) has a cliff below 20 kHz: a fall of 20 dB or more within 2 kHz that lands
      at -85 dB or lower (the mark of an earlier lossy encode or a lowpassed master), or
  (c) it is listed in NOISY: noise rising with frequency above 14 kHz (noise-shaped dither), which would score as
      treble the encoders remove.
A gradual fall into the noise floor (a dark recording such as solo piano) is kept.
"""
import os, re

NOISY = {"Zortziko_d'Albeniz.flac"}
HERE = os.path.dirname(os.path.abspath(__file__))

def cliff(levels):
  """levels: dB for the 1 kHz bands starting at 10, 11, ... 21 kHz. A cliff must land in a band below 20 kHz."""
  for i in range(len(levels)):
    lo = 10 + i
    if lo >= 20: break
    for j in (i - 1, i - 2):
      if j >= 0 and levels[j] - levels[i] >= 20 and levels[i] <= -85:
        return lo
  return None

def verdict(name, bandwidth_hz, levels):
  if os.path.basename(name) in NOISY: return "drop: noise rising above 14 kHz"
  if bandwidth_hz < 10000: return f"drop: bandwidth {bandwidth_hz:.0f} Hz"
  c = cliff(levels)
  return f"drop: cliff at {c} kHz" if c else "keep"

def read(here=HERE):
  bw = {}
  for line in open(os.path.join(here, "screen-candidates.txt")):
    m = re.match(r"\s*(\d+)Hz .* (src2?/\S.*)$", line.rstrip("\n"))
    if m: bw[m.group(2)] = float(m.group(1))
  prof = {}
  for line in open(os.path.join(here, "profile-candidates.txt")):
    parts = line.split()
    if parts and parts[0] != "kHz:":
      prof[" ".join(parts[12:])] = [float(x) for x in parts[:12]]
  return {name: verdict(name, bw[name], prof[name]) for name in prof}

if __name__ == "__main__":
  for name, v in sorted(read().items()): print(f"{v:32} {name}")
