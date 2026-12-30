"""Tests for sleepcycles.py: python3 -I test_sleepcycles.py."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sleepcycles as sc  # noqa: E402


def ep(spec):
    """'W:10 2:20 R:4' -> list of stage letters, n epochs each."""
    out = []
    for part in spec.split():
        s, n = part.split(':')
        out.extend(s * int(n))
    return out


class Cycles(unittest.TestCase):
    def test_onset_and_end(self):
        e = ep('W:10 1:2 2:100 W:20 2:10 W:130 2:50')
        onset, end = sc.night_bounds(e, 0)
        self.assertEqual(onset, 10)
        # a 20-epoch (10 min) wake stays inside; the 130-epoch (65 min) run ends the night
        self.assertEqual(end, 10 + 2 + 100 + 20 + 10 - 1)

    def test_lights_off_skips_earlier_sleep(self):
        e = ep('2:20 W:40 2:10')
        self.assertEqual(sc.night_bounds(e, 30)[0], 60)

    def test_rem_merge_gap(self):
        # REM runs 29 epochs (14.5 min) apart merge at 15 min; 30 epochs apart don't
        e = ep('2:100 R:10 2:29 R:10 2:100 R:10 2:30 R:10 2:10')
        periods = sc.rem_periods(e, 0, len(e) - 1, 15)
        self.assertEqual(len(periods), 3)
        self.assertEqual(len(sc.rem_periods(e, 0, len(e) - 1, 30)), 2)

    def test_cycle_lengths(self):
        e = ep('W:4 2:160 R:20 2:150 R:10 2:60')
        onset, end = sc.night_bounds(e, 0)
        # cycle 1: onset to end of REM 1 = 180 epochs = 90 min; cycle 2: 160 epochs = 80 min;
        # the trailing NREM after the last REM is not a cycle
        self.assertEqual(sc.cycles(e, onset, end, 15), [90.0, 80.0])

    def test_movement_and_unscored_are_not_sleep(self):
        e = ep('M:5 ?:5 1:3')
        self.assertEqual(sc.night_bounds(e, 0)[0], 10)

    def test_short_later_rem_is_dropped(self):
        # second REM run is 8 epochs (4 min): dropped at min 5, so cycle 2 ends at the third run
        e = ep('2:160 R:20 2:100 R:8 2:100 R:12 2:20')
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 15, 0), [90.0, 54.0, 56.0])
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 15, 5), [90.0, 110.0])

    def test_first_rem_has_no_minimum(self):
        e = ep('2:160 R:2 2:150 R:12 2:20')
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 15, 5), [81.0, 81.0])

    def test_sleep_onset_rem_is_not_a_cycle_end(self):
        # REM 4 min after onset: under 15 min of NREM before it, so cycle 1 runs to the next REM period
        e = ep('2:8 R:6 2:150 R:12 2:20')
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 15, 5), [88.0])
        # the 15 min NREM minimum stays 15 with a 30 min merge gap: 16 min passes, 14 min doesn't
        e = ep('2:32 R:12 2:200 R:12 2:20')
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 30, 5), [22.0, 106.0])
        e = ep('2:28 R:12 2:200 R:12 2:20')
        self.assertEqual(sc.cycles(e, 0, len(e) - 1, 30, 5), [126.0])

    def test_age_bands(self):
        self.assertEqual([sc.age_band(a) for a in (25, 34, 40, 64, 65, 80, 101)],
                         ['25-34', '25-34', '35-49', '50-64', '65-79', '80-101', '80-101'])
        with self.assertRaises(ValueError):
            sc.age_band(102)

    def test_share_of_nothing_fails_loudly(self):
        with self.assertRaises(ValueError):
            sc.share([])

    def _edf(self, tal):
        import tempfile
        head = bytearray(b' ' * 256)
        head[176:184] = b'23.00.00'
        head[184:192] = b'256     '
        f = tempfile.NamedTemporaryFile(suffix='.edf', delete=False)
        f.write(bytes(head) + tal)
        f.close()
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_read_hypnogram_synthetic(self):
        start, e = sc.read_hypnogram(self._edf(b'+0\x14\x14\x00+0\x1560\x14Sleep stage W\x14\x00+60\x1530\x14Sleep stage R\x14\x00'))
        self.assertEqual((start, e), (23 * 3600, ['W', 'W', 'R']))

    def test_read_hypnogram_refuses_misaligned_or_combined(self):
        with self.assertRaises(ValueError):
            sc.read_hypnogram(self._edf(b'+15\x1530\x14Sleep stage W\x14\x00'))
        with self.assertRaises(ValueError):
            sc.read_hypnogram(self._edf(b'+0\x1530\x14Sleep stage W\x14Sleep stage 1\x14\x00'))

    def test_share_inclusive(self):
        self.assertEqual(sc.share([79.5, 80, 100, 100.5]), 0.5)


class Data(unittest.TestCase):
    """Runs on the real data when it is present (it is, in this folder)."""
    data = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

    @unittest.skipUnless(os.path.isdir(os.path.join(data, 'cassette')), 'no data')
    def test_counts(self):
        s = sc.summarise(sc.analyse(self.data, 15, 5), 15, 5)
        self.assertEqual((s['nights'], s['people'], s['cycles']), (153, 78, 570))
        self.assertEqual(s['q1_median_q3'], [82.0, 100.5, 125.0])
        self.assertEqual(s['share_80_100_pooled'], 0.263)
        a = sc.summarise(sc.analyse(self.data, 15, 0), 15, 0)
        self.assertEqual((a['cycles'], a['q1_median_q3']), (600, [79.5, 98.5, 121.0]))

    @unittest.skipUnless(os.path.isdir(os.path.join(data, 'cassette')), 'no data')
    def test_saved_results_match_the_script(self):
        import json
        with open(os.path.join(os.path.dirname(self.data), 'results.json')) as f:
            saved = json.load(f)
        for name, g, m in (('main_gap15_minrem5', 15, 5), ('gap15_any_rem', 15, 0), ('gap30_minrem5', 30, 5)):
            fresh = json.loads(json.dumps(sc.summarise(sc.analyse(self.data, g, m), g, m)))
            self.assertEqual(saved[name], fresh, name)

    @unittest.skipUnless(os.path.isdir(os.path.join(data, 'cassette')), 'no data')
    def test_first_file(self):
        start, e = sc.read_hypnogram(os.path.join(self.data, 'cassette', 'SC4001EC-Hypnogram.edf'))
        self.assertEqual(start, 16 * 3600 + 13 * 60)
        self.assertEqual(e[1021], '1')  # +30630 s is stage 1
        self.assertEqual(e[1020], 'W')


if __name__ == '__main__':
    unittest.main()
