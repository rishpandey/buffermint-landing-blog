#!/usr/bin/env python3
"""Tests for analyze.py: the interpolation, and the post's headline figures from the committed results.csv.

Run: python3 -I test_analyze.py (the landing check runs it through tests/editorial-scripts.test.mjs).
"""
import math, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze  # noqa: E402


class SizeAt(unittest.TestCase):
    def test_endpoints_and_middle(self):
        pts = [(30.0, 4.0), (32.0, 16.0)]
        self.assertAlmostEqual(analyze.size_at(pts, 30.0), 4.0)
        self.assertAlmostEqual(analyze.size_at(pts, 32.0), 16.0)
        # log-linear: halfway in score is the geometric mean in size
        self.assertAlmostEqual(analyze.size_at(pts, 31.0), 8.0)

    def test_unsorted_and_outside(self):
        pts = [(32.0, 16.0), (28.0, 2.0), (30.0, 4.0)]
        self.assertAlmostEqual(analyze.size_at(pts, 29.0), math.sqrt(8))
        self.assertIsNone(analyze.size_at(pts, 33.0))
        self.assertIsNone(analyze.size_at(pts, 27.0))


class Matched(unittest.TestCase):
    def rows(self):
        def r(codec, value, xp, mb):
            return dict(scene='s', height=720, codec=codec, mode='crf', value=value, bytes=1, mb_per_min=mb, xpsnr=xp, ssim=xp / 100)
        return [r('h264', 20, 32.0, 20.0), r('h264', 23, 31.0, 12.0), r('h264', 26, 30.0, 8.0),
                r('av1', 30, 31.5, 9.0), r('av1', 36, 30.5, 4.0)]

    def test_h264_matches_itself_and_av1_interpolates(self):
        m = analyze.matched(self.rows(), 'xpsnr')[('s', 720)]
        self.assertAlmostEqual(m['h264'], 12.0)
        self.assertAlmostEqual(m['av1'], 6.0)


class PostFigures(unittest.TestCase):
    """The numbers the post quotes, recomputed from results.csv."""

    @classmethod
    def setUpClass(cls):
        cls.rows = analyze.load()

    def mean_matched(self, metric, height, codec):
        m = analyze.matched(self.rows, metric)
        return sum(m[(s, height)][codec] for s in ('dialogue', 'street', 'action')) / 3

    def test_243_encodes(self):
        self.assertEqual(len(self.rows), 243)

    def test_1080p_same_quality_table(self):
        got = {c: round(self.mean_matched('xpsnr', 1080, c), 1) for c in analyze.CODECS}
        self.assertEqual(got, {'h264': 42.1, 'hevc': 30.0, 'vp9': 36.3, 'av1': 25.8})

    def test_ssim_gives_av1_51_percent_at_1080p(self):
        h, a = self.mean_matched('ssim', 1080, 'h264'), self.mean_matched('ssim', 1080, 'av1')
        self.assertEqual(round(100 * (1 - a / h)), 51)

    def test_hevc_default_60_percent_smaller_at_lower_quality(self):
        mean = lambda c, k: sum(r[k] for r in self.rows if r['mode'] == 'default' and r['height'] == 1080 and r['codec'] == c) / 3
        self.assertEqual(round(100 * (1 - mean('hevc', 'mb_per_min') / mean('h264', 'mb_per_min'))), 60)
        self.assertAlmostEqual(mean('h264', 'xpsnr') - mean('hevc', 'xpsnr'), 1.65, delta=0.05)

    def test_scene_range_1080p_h264(self):
        v = sorted(r['mb_per_min'] for r in self.rows if r['codec'] == 'h264' and r['mode'] == 'crf' and r['value'] == 23 and r['height'] == 1080)
        self.assertEqual((round(v[0]), round(v[-1])), (24, 59))

    def saving(self, metric, height, scene, codec):
        m = analyze.matched(self.rows, metric)[(scene, height)]
        return round(100 * (1 - m[codec] / m['h264']))

    def test_scene_and_format_each_a_factor_of_two(self):
        # the post: format saved at most 52% on XPSNR, 72% on SSIM (AV1, 1080p conversation); scene spread 2.46x
        self.assertEqual(self.saving('xpsnr', 1080, 'dialogue', 'av1'), 52)
        self.assertEqual(self.saving('ssim', 1080, 'dialogue', 'av1'), 72)
        ssim_av1 = [self.saving('ssim', h, s, 'av1') for h in (720, 1080, 1440) for s in ('dialogue', 'street', 'action')]
        self.assertEqual((min(ssim_av1), max(ssim_av1)), (39, 77))

    def test_hevc_saving_25_to_29_percent(self):
        got = [round(100 * (1 - self.mean_matched('xpsnr', h, 'hevc') / self.mean_matched('xpsnr', h, 'h264'))) for h in (720, 1080, 1440)]
        self.assertEqual(got, [25, 29, 25])

    def test_av1_slower_than_h264_but_faster_than_x265_and_vp9(self):
        mid = {'h264': 26, 'hevc': 28, 'vp9': 36, 'av1': 36}
        t = {c: round(sum(float(r['encode_s']) for r in self.rows if r['codec'] == c and r['mode'] == 'crf' and r['value'] == v and r['height'] == 1080) / 3)
             for c, v in mid.items()}
        self.assertEqual(t, {'h264': 11, 'av1': 18, 'hevc': 25, 'vp9': 30})


if __name__ == '__main__':
    unittest.main()
