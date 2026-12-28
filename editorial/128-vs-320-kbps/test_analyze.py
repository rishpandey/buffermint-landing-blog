"""Tests for analyze.py, and that summary.txt still comes out of results.csv (run by tests/editorial-scripts.test.mjs)."""
import csv, io, os, subprocess, sys, tempfile, unittest
from contextlib import redirect_stdout
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze

_TMP = None  # one folder for every CSV the tests write, removed when the module's tests end

def setUpModule():
  global _TMP
  _TMP = tempfile.TemporaryDirectory(prefix="bp50-test-")

def tearDownModule():
  _TMP.cleanup()

def _tmpcsv():
  return tempfile.NamedTemporaryFile("w", suffix=".csv", dir=_TMP.name, delete=False, newline="")

def fake(mos_for):
  rows = []
  for clip in ("a", "b"):
    for k in analyze.ORDER:
      codec, setting = k.split(" ")
      kb = 1411.2 if codec == "wav" else float("".join(ch for ch in setting if ch.isdigit()) or 200)
      rows.append({"clip": clip, "codec": codec, "setting": setting, "bytes": int(kb * 3750), "kbps": kb,
                   "moslqo": mos_for(clip, k), "cutoff_hz": 16000, "secs": 1})
  f = _tmpcsv()
  w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows); f.close()
  return f.name

class T(unittest.TestCase):
  def test_temp_csvs_stay_in_the_module_folder(self):
    self.assertEqual(os.path.dirname(fake(lambda c, k: 4.0)), _TMP.name)

  def test_plateau_is_the_lowest_cbr_within_near_of_320(self):
    steps = {"mp3 cbr96": 3.5, "mp3 cbr128": 4.0, "mp3 cbr160": 4.5, "mp3 cbr192": 4.66, "mp3 cbr256": 4.69, "mp3 cbr320": 4.70}
    clip = {k: {"mos": v} for k, v in steps.items()}
    self.assertEqual(analyze.plateau(clip), "mp3 cbr192")

  def test_partial_clips_are_left_out(self):
    by = analyze.load(fake(lambda c, k: 4.0))
    del by["b"]["opus 160"]
    self.assertEqual(sorted(analyze.complete(by)), ["a"])

  def test_matches_finds_lowest_setting_reaching_target(self):
    score = lambda c, k: {"mp3 cbr320": 4.6, "aac 192": 4.6, "aac 256": 4.7, "opus 128": 4.65, "opus 160": 4.7}.get(k, 4.0)
    goal, res = analyze.matches(analyze.load(fake(score)))
    self.assertEqual(goal, 4.6)
    self.assertEqual(res["aac"], "aac 192")
    self.assertEqual(res["opus"], "opus 128")

  def test_mb_per_minute(self):
    t = {r["setting"]: r for r in analyze.table(analyze.load(fake(lambda c, k: 4.0)))}
    self.assertAlmostEqual(t["mp3 cbr128"]["mb_per_min"], 0.96)
    self.assertAlmostEqual(t["mp3 cbr320"]["mb_per_min"], 2.4)

  def test_hf_report_counts_clips_below_128(self):
    main = analyze.load(fake(lambda c, k: 4.3))
    f = _tmpcsv()
    w = csv.writer(f); w.writerow(["clip", "test", "setting", "moslqo"])
    for clip, lp16 in (("a", 4.1), ("b", 4.5)):
      for fr in ("16k", "20k"): w.writerow([clip, "lowpass-only", fr, lp16 if fr == "16k" else 4.7])
      for k in analyze.ORDER: w.writerow([clip, "listener16k", k, 4.6])
    f.close()
    buf = io.StringIO()
    with redirect_stdout(buf): analyze.hf_report(f.name, main)
    out = buf.getvalue()
    self.assertIn("full 128 kbps MP3: 1 of 2", out)
    self.assertIn("320 minus 128 kbps MP3 at 16 kHz, per clip: median 0.000", out)

  def test_every_clip_in_clips_json_resolves_for_bench(self):
    import json, clipsrc
    here = os.path.dirname(os.path.abspath(__file__))
    clips = json.load(open(os.path.join(here, "clips.json")))
    self.assertEqual(len(clips), 11)
    for c in clips:
      path, start = clipsrc.clip_source(c)
      self.assertTrue(path.endswith(".flac")); self.assertGreaterEqual(start, 0)
    with self.assertRaises(KeyError): clipsrc.clip_source({"id": "x"})

  def test_screen_rule_keeps_exactly_the_benchmarked_clips(self):
    import json, screenrule
    here = os.path.dirname(os.path.abspath(__file__))
    kept = {n for n, v in screenrule.read().items() if v == "keep"}
    self.assertEqual(kept, {c["local_file"] for c in json.load(open(os.path.join(here, "clips.json")))})
    self.assertEqual(len(screenrule.read()), 22)

  def test_cliff_rule(self):
    import screenrule
    gradual = [-82, -85, -87, -79, -83, -89, -90, -91, -91, -92, -94, -96]  # solo piano: dark, no filter
    self.assertIsNone(screenrule.cliff(gradual))
    self.assertEqual(screenrule.cliff([-48, -49, -50, -65, -101] + [-101] * 7), 14)
    self.assertIsNone(screenrule.cliff([-38] * 10 + [-77, -108]))  # a band cut above 20 kHz is judged by fall500
    # a LAME 320-style edge (steep fall just under 20 kHz) is dropped; a resampler edge at 21.2 kHz is kept
    flat = [-40] * 12
    self.assertTrue(screenrule.verdict(20230, 34, 19960, flat).startswith("drop"))
    self.assertEqual(screenrule.verdict(21146, 41, 21200, flat), "keep")
    self.assertTrue(screenrule.verdict(8909, 0, 15000, flat).startswith("drop: bandwidth"))
    self.assertTrue(screenrule.rising_noise([-88, -90, -91, -91, -86, -78, -72, -68, -65, -62, -61, -60]))
    self.assertFalse(screenrule.rising_noise([-82, -85, -87, -79, -83, -89, -90, -91, -91, -92, -94, -96]))

  def test_relabel_refuses_published_ids(self):
    import relabel
    self.assertTrue(relabel.already_published({"pop", "uzbek-song"}))
    self.assertFalse(relabel.already_published({"pop", "electronic-vocal", "rock"}))

  def test_hf_report_needs_every_main_clip(self):
    main = analyze.load(fake(lambda c, k: 4.3))
    f = _tmpcsv()
    w = csv.writer(f); w.writerow(["clip", "test", "setting", "moslqo"])
    for fr in ("16k", "20k"): w.writerow(["a", "lowpass-only", fr, 4.5])
    for k in analyze.ORDER: w.writerow(["a", "listener16k", k, 4.6])
    f.close()
    with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()): analyze.hf_report(f.name, main)

  def test_summary_matches_results(self):
    here = os.path.dirname(os.path.abspath(__file__))
    buf = io.StringIO()
    with redirect_stdout(buf): analyze.main(os.path.join(here, "results.csv"), os.path.join(here, "results-hf.csv"))
    self.assertEqual(buf.getvalue(), open(os.path.join(here, "summary.txt")).read())

if __name__ == "__main__":
  unittest.main()
