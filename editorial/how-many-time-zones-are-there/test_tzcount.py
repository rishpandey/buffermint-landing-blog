"""Tests for tzcount.py's parser and its rule-change rule. Run: python3 -I -B test_tzcount.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tzcount as t  # noqa: E402

ZI = """# version test
R E 1981 ma - Mar lastSu 1u 1 S
R E 1996 ma - O lastSu 1u 0 -
R E 1981 1995 - S lastSu 1u 0 -
R R 2020 o - Ap 19 2 -1 -
R R 2020 o - May 24 3 0 -
R R 2021 o - Ap 11 2 -1 -
R R 2021 o - May 16 3 0 -
Z Europe/Test 1 E CE%sT
Z Africa/Fixed 0 - GMT 1980 Jul
1 - +01 2000
1 - +01 2010 Ja 1
2 - +02
Z Africa/Ram 1 R +01/+00 2021 Jun
0 - +00
Z Asia/Same 5 - +05 2005 Mar 3
5 - X05
Z Asia/Mal 7:30 - +0730 1981 D 31 16u
8 - +08
L Europe/Test Europe/Alias
"""


class TzcountTest(unittest.TestCase):
    def setUp(self):
        self.rules, self.zones, self.links = t.parse_zi(ZI)

    def test_parse(self):
        self.assertEqual(sorted(self.zones), ['Africa/Fixed', 'Africa/Ram', 'Asia/Mal', 'Asia/Same', 'Europe/Test'])
        self.assertEqual(self.links, {'Europe/Alias': 'Europe/Test'})
        self.assertEqual(len(self.zones['Africa/Fixed']), 4)
        self.assertEqual(t.hms('-4:56:2'), -(4 * 3600 + 56 * 60 + 2))
        self.assertEqual(t.month_num('O'), 10)
        self.assertEqual(t.month_num('Ja'), 1)

    def test_until_key(self):
        self.assertEqual(t.until_key(['2000']), (2000, 0))
        self.assertEqual(t.until_key(['2010', 'Ja', '1']), (2010, 0))
        self.assertEqual(t.until_key(['1980', 'Jul']), (1980, 1))
        self.assertIsNone(t.until_key([]))
        # 16:00 UTC on 31 Dec is 23:30 at +7:30 and 00:00 at +8: the start of 1982 when the next line is +8.
        self.assertEqual(t.until_key(['1981', 'D', '31', '16u'], '7:30', '8'), (1982, 0))
        self.assertEqual(t.until_key(['1981', 'D', '31', '16u'], '7:30'), (1981, 1))
        self.assertEqual(t.until_key(['1981', 'D', '31', '16u'], '8', '8'), (1982, 0))
        self.assertEqual(t.until_key(['1981', 'D', '31', '16u']), (1981, 1))
        self.assertEqual(t.until_key(['1981', 'D', '31', '24']), (1982, 0))
        self.assertEqual(t.until_key(['2011', 'Mar', 'lastSu', '2s']), (2011, 1))

    def test_utc_until_at_local_new_year_counts_next_year(self):
        # Malaysia and Singapore moved from +7:30 to +8 at local midnight on 1 January 1982, not in 1981.
        self.assertEqual(t.change_years(self.zones['Asia/Mal'], self.rules, 1975, 1990), [1982])

    def test_eu_end_date_change_counts_once(self):
        # The rule set changes when 1981-1995's September end gives way to October in 1996, and not before or after.
        self.assertEqual(t.change_years(self.zones['Europe/Test'], self.rules, 1982, 2000), [1996])

    def test_offset_changes(self):
        # 1980 mid-year move to +01 counts; the 2000 line break with the same offset doesn't; 2010-01-01 counts in 2010.
        self.assertEqual(t.change_years(self.zones['Africa/Fixed'], self.rules, 1971, 2015), [1980, 2010])

    def test_yearly_dates_count_every_year(self):
        # Per-year rules (e.g. tied to Ramadan) change every year; the end of DST in 2021 is a change too.
        self.assertEqual(t.change_years(self.zones['Africa/Ram'], self.rules, 2020, 2023), [2020, 2021])

    def test_abbreviation_only_change_is_not_counted(self):
        self.assertEqual(t.change_years(self.zones['Asia/Same'], self.rules, 2000, 2010), [])

    def test_uses_dst(self):
        # Reads the system's zoneinfo; these past years don't change between releases.
        self.assertTrue(t.uses_dst('America/Denver', 2020))
        self.assertFalse(t.uses_dst('America/Phoenix', 2020))
        self.assertFalse(t.uses_dst('Europe/Volgograd', 2020))  # one permanent move, +4 to +3
        self.assertFalse(t.uses_dst('America/Argentina/Buenos_Aires', 2000))  # on DST all year, no change

    def test_fmt(self):
        self.assertEqual(t.fmt(-9 * 3600 - 1800), '-09:30')
        self.assertEqual(t.fmt(5 * 3600 + 2700), '+05:45')


if __name__ == '__main__':
    unittest.main()
