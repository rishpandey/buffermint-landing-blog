"""The rule that accepted or dropped each candidate clip, applied to the committed screen output (stdlib only).

python3 screenrule.py   prints keep/drop for every candidate in screen-candidates.txt and profile-candidates.txt

Drop a candidate when
  (a) too little treble to test: bandwidth (highest frequency within 70 dB of the loudest band, screen.py) under 10 kHz;
  (b) a filter below 20.5 kHz, where LAME's settings up to 320 kbps cut (a LAME 320 encode of our own clip falls
      54 dB within 500 Hz at 19.90 kHz, lame320-edge.txt), seen either as
        - a fall of 25 dB or more within 500 Hz starting below 20.5 kHz (screen.py's fall500), or
        - in the 1 kHz-band profile (profile.py), a fall of 20 dB or more within 2 kHz that lands at -85 dB or lower
          in a band below 20 kHz;
  (c) noise rising toward the top (noise-shaped dither, which would score as treble the encoders remove): the mean of
      the 19-21 kHz bands 10 dB or more above the mean of the 10-12 kHz bands.
A gradual fall into the noise floor (a dark recording such as solo piano) is kept, and so is a filter at 20.5 kHz or
above, past every MP3 setting tested.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
LAME_320_EDGE_HZ = 20500

def cliff(levels):
  """levels: dB for the 1 kHz bands starting at 10, 11, ... 21 kHz. Returns the band (kHz) a cliff lands in, or None."""
  for i in range(len(levels)):
    if 10 + i >= 20: break
    for j in (i - 1, i - 2):
      if j >= 0 and levels[j] - levels[i] >= 20 and levels[i] <= -85:
        return 10 + i
  return None

def rising_noise(levels):
  return sum(levels[9:12]) / 3 - sum(levels[0:3]) / 3 >= 10

def verdict(bandwidth_hz, fall_db, fall_hz, levels):
  if bandwidth_hz < 10000: return f"drop: bandwidth {bandwidth_hz:.0f} Hz"
  if fall_db >= 25 and fall_hz < LAME_320_EDGE_HZ: return f"drop: {fall_db:.0f} dB fall at {fall_hz / 1000:.2f} kHz"
  c = cliff(levels)
  if c: return f"drop: cliff landing at {c} kHz"
  if rising_noise(levels): return "drop: noise rising toward the top"
  return "keep"

SCREEN = re.compile(r"\s*(\d+)Hz .* fall500:\s*([\d.]+)dB@\s*([\d.]+)kHz (\S.*)$")
PROFILE = re.compile(r"\s*((?:-?\d+\s+){12})(\S.*)$")

def read(here=HERE):
  screen, prof = {}, {}
  for line in open(os.path.join(here, "screen-candidates.txt"), encoding="utf-8"):
    m = SCREEN.match(line.rstrip("\n"))
    if m: screen[m.group(4)] = (float(m.group(1)), float(m.group(2)), float(m.group(3)) * 1000)
  for line in open(os.path.join(here, "profile-candidates.txt"), encoding="utf-8"):
    m = PROFILE.match(line.rstrip("\n"))
    if m: prof[m.group(2)] = [float(x) for x in m.group(1).split()]
  if set(screen) != set(prof):
    raise ValueError(f"screen and profile files list different candidates: {sorted(set(screen) ^ set(prof))}")
  return {name: verdict(*screen[name], prof[name]) for name in prof}

if __name__ == "__main__":
  for name, v in sorted(read().items()): print(f"{v:36} {name}")
