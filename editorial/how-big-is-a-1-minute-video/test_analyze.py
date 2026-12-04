#!/usr/bin/env python3
"""python3 -m unittest test_analyze (run in this folder)"""
import math, unittest
import analyze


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


if __name__ == '__main__':
    unittest.main()
