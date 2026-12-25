"""Unit tests for calc.py: the scaling, the worst-case formula, the "extra characters" exchange rate and the time labels.
Run: python3 -I -m unittest discover -s editorial/how-long-to-crack-a-password -p 'test_*.py'"""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calc  # noqa: E402


class Calc(unittest.TestCase):
    def test_scaling_from_the_benchmark(self):
        # bcrypt doubles per cost step from the benchmark's cost 5; PBKDF2 scales from the 999 iterations the benchmark lists to 600,000
        self.assertEqual(calc.RTX4090["bcrypt_10"], 5750)
        self.assertEqual(calc.RTX4090["bcrypt_12"], 1437.5)
        self.assertAlmostEqual(calc.RTX4090["pbkdf2_sha256_600k"], 14761.39, places=1)  # the gist's 999 iterations
        self.assertEqual(calc.RTX4090["md5"], 164.1e9)

    def test_headline_numbers(self):
        # the post's lead: 8 characters of 95 take 11 hours under MD5 and 146,000 years under bcrypt cost 12
        self.assertEqual(calc.human(calc.seconds(95, 8, calc.RTX4090["md5"])), "11 hours")
        self.assertEqual(calc.human(calc.seconds(95, 8, calc.RTX4090["bcrypt_12"])), "146 thousand years")
        self.assertEqual(calc.human(calc.seconds(95, 8, calc.RTX4090["md5"] * calc.RIG)), "56 minutes")

    def test_extra_characters(self):
        self.assertAlmostEqual(calc.extra_chars(calc.RTX4090["md5"], calc.RTX4090["bcrypt_12"], 95), 4.07, places=2)
        self.assertLess(calc.extra_chars(calc.RTX4090["md5"], calc.RTX4090["sha256"], 95), 0.5)
        # a slowdown of exactly the alphabet size is worth exactly one character
        self.assertAlmostEqual(calc.extra_chars(95.0, 1.0, 95), 1.0)

    def test_human_labels(self):
        self.assertEqual(calc.human(0.2), "under a second")
        self.assertEqual(calc.human(1), "1 second")
        self.assertEqual(calc.human(4.5), "4.5 seconds")
        self.assertEqual(calc.human(86400), "1 day")
        self.assertEqual(calc.human(calc.YEAR * 1e18), "over 1,000 trillion years")
        # only the bare units go singular
        self.assertEqual(calc.human(1e3 * calc.YEAR), "1 thousand years")
        self.assertEqual(calc.human(1e6 * calc.YEAR), "1 million years")
        self.assertEqual(calc.human(calc.YEAR), "1 year")

    def test_rounding_moves_up_a_unit(self):
        self.assertEqual(calc.human(999.7e3 * calc.YEAR), "1 million years")
        self.assertEqual(calc.human(59.8 * 60), "1 hour")
        self.assertEqual(calc.human(59.6), "1 minute")
        self.assertEqual(calc.human(999.6e12 * calc.YEAR), "over 1,000 trillion years")
        self.assertEqual(calc.human(998e3 * calc.YEAR), "998 thousand years")

    def test_rows_cover_every_cell(self):
        rows = list(calc.rows())
        self.assertEqual(len(rows), len(calc.RTX4090) * len(calc.CHARSETS) * len(calc.LENGTHS))
        r = next(x for x in rows if x["hash"] == "md5" and x["alphabet"] == 26 and x["length"] == 8)
        self.assertTrue(math.isclose(r["gpu_12_seconds"] * 12, r["gpu_1_seconds"]))

    def test_ratio_keeps_a_decimal_under_10(self):
        self.assertEqual(calc.ratio(4334135 / 3164472), "1.4×")  # SHA-256 vs MD5 on our core, was shown as 1×
        self.assertEqual(calc.ratio(270898.4), "270,898×")


if __name__ == "__main__":
    unittest.main()
