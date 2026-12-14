# Fact-check: how many time zones are there (topic 61)

Review lane t-20261214-blog-post-review, 2026-12-14. `content-factcheck.json` read first: 0 blockers, 1 warning (our GitHub editorial folder, which its fetcher can't read under github.com's robots.txt).

## The experiment, rerun
- Downloaded `tzdata2026f.tar.gz` and `NEWS` from data.iana.org myself into a fresh folder (the tarball is byte-identical to the lane's copy; `version` = 2026f; NEWS heads "Release 2026f - 2026-10-27").
- Ran a fresh copy of `tzcount.py --src <that dir>` (Python 3.14.4, 22.7 s): `results.json` is identical to the lane's apart from the run stamp, and `summary.txt` is byte-identical.
- `python3 -I -B test_tzcount.py`: 7 tests OK.
- Spot checks with `zoneinfo`: Vancouver −8 Jan 2025, −7 Jul 2025 and all 2027; Phoenix −7 always; Denver −7/−6; Wake +12; Kiritimati +14; Pago Pago and Niue −11; Lord Howe +11/+10:30; Urumqi +6; London GMT/BST and Lisbon WET/WEST in 2027. Python's `available_timezones()` gives 486 here, 113 of the 598 tzdata.zi names missing and `localtime` extra (Ubuntu ships a `localtime` link; the Python docs say it's normally left out, but on this server it's in, as measured).

## Claims
| # | Verdict | Evidence |
|---|---|---|
| 1 | verified | tzdata.zi header "# version 2026f"; dpkg tzdata 2026f-0ubuntu0.26.04.1; source `version` 2026f |
| 2 | verified | rerun results.json `at_one_instant_hours` {"36": 1, "37": 8759} |
| 3 | verified | rerun `in_use_during_year` 39, `zone_tab_cross_check` 39 |
| 4 | verified | −02:30 and +13:45 in `list`, not in standard (37); St_Johns and Chatham DST |
| 5 | verified | rerun `all_zones_by_offsets` 62 |
| 6 | verified | zone1970.tab 312 rows (rerun `tab_rows`) |
| 7 | verified | theory.html: "If all clocks in a region have agreed since 1970, give them just one name" |
| 8 | verified | rerun `installed_build` 436+162, `default_build` 345+253, both 598 |
| 9 | verified | 360° / 15° = 24 |
| 11 | verified | rerun `mean_countries_per_year_1971_on` 20.5 |
| 12 | verified | 29.4, 12.4, 8.8, 6.8 in the rerun; rounded to 29, 12, about 9, under 7 |
| 13 | verified | rerun `not_whole_hour_during_year`: the same 13 offsets |
| 14 | verified | zone.tab/zonenow.tab rows named; Lord_Howe +10:30 standard, Adelaide +10:30 summer (zoneinfo) |
| 15 | verified | `min` −11:00, `max` +14:00; Pago_Pago, Niue, Kiritimati checked in zoneinfo |
| 16 | verified | Wikipedia Time zone: "The offsets range from UTC−12:00 to UTC+14:00." (opened 2026-12-14) |
| 17 | verified | no zone.tab zone at −12 in the rerun's list |
| 18 | verified | `utc_hours_with_three_dates_jan15`/`jul15` [10]; at 10:30 UTC, +14 is 00:30 next day and −11 is 23:30 previous day |
| 19 | verified | `standard` 37 |
| 20 | verified | zoneinfo: Phoenix −7 all year, Denver −7/−6 |
| 21 | verified | zonenow.tab 91 rows |
| 22 | verified | zoneinfo tznames GMT/BST and WET/WEST, same offsets |
| 23 | verified | `zonenow_by_offsets_and_abbreviations` 88 |
| 24 | verified | NEWS 2026b: "British Columbia moved to permanent -07 on 2026-03-09." |
| 25 | verified | zoneinfo: Vancouver −8 in Jan 2025, −7 throughout 2027; Phoenix −7 |
| 26 | verified | 598 and 418 in the rerun |
| 27 | fixed | MDN: returns the primary identifier per place, but keeps an alias that is in a different country (Atlantic/Reykjavik). "primary names only, no aliases" became "one primary name per place; aliases of the same place left out". 418 count is the lane's measurement on Node 20/22 |
| 28 | verified | reran: 486, `localtime` in, 113 names missing, 1 extra |
| 29 | verified | zonenow.tab line 25: "intended as an aid for users, to help them select timezones" |
| 30 | verified | rerun `countries` matches the table row by row |
| 31 | verified | asia file lines 565–577: Xinjiang residents "typically use 'Xinjiang time'"; Asia/Urumqi +6 |
| 32 | verified | 15 U.S.C. 263 names nine zones, Atlantic first, Chamorro last (opened 2026-12-14) |
| 33 | verified | zone.tab line 402 UM Pacific/Wake; +12 in zoneinfo; not one of the nine |
| 34 | verified | `countries.US.standard_home` 6 |
| 35 | verified | `countries.CA.standard_home` 6, `standard_home_next_year` 5 |
| 36 | verified | Time in France: "France uses 12 different time zones (13 including its claim in Antarctica)"; Clipperton UTC−08:00 |
| 37 | verified | no CP row in the release's zone.tab |
| 38 | verified | `countries.FR.standard_with_territories_list`, 11 offsets |
| 39 | verified | decade means in the rerun's summary.txt |
| 40 | verified | rerun 1981: 65, 1996: 66 |
| 41 | verified | Summer time in Europe: since 1981 the transition is at 01:00 UTC on the last Sunday in March |
| 42 | verified | europe file line 702: "Rule Russia 1981 1984 - Apr 1 0:00 1:00 S" |
| 43 | verified | Summer time in Europe: 1996 end date "the fourth Sunday in October for all countries" |
| 44 | verified | rerun 154 ever, 93 never, 247 codes |
| 45 | verified | rerun `every_year_last_decade` [EH, MA]; NEWS 2026c Morocco permanent UTC, "also affects Western Sahara"; africa file Ramadan notes |
| 46 | verified | rerun `countries_with_dst` 1990: 93, 2020: 76, 2027: 68 |
| 47 | verified | NEWS has six "Release 2026" headings (a–f) |
| 48 | verified | summary.txt "2026: CA CU EH MA PS" |
| 49 | verified | NEWS: Alberta 2026-06-18 (2026c), NWT 2026-08-21 (2026d), Manitoba 2026-10-31 (2026e) |
| 50 | verified | NEWS 2026c: permanent UTC on 2026-09-20 at 02:00, also Western Sahara |
| 51 | verified | NEWS 2026f: "Cuba will not fall back 2026-11-01; stays on -04 through 2027-11-07." |
| 52 | verified | NEWS "Release 2026f - 2026-10-27" |
| 53 | verified | dpkg version; .tab files from the release equal the installed ones (rerun row counts match) |
| 54 | verified | `python3 --version` 3.14.4 |
| 55 | verified | theory.html: one name per region agreeing "since 1970"; backzone holds pre-1970 data |
| 56 | verified | my run 22.7 s on one core |
| 57 | verified | reran `change_years()` on the release's main files + backward (no backzone) and on tzdata.zi: identical country lists 1971–2026, mean 20.46 both |
| 58 | fixed | added by review: the post said "The release notes list each one", but no 2026 release note mentions Palestine; its 2026 change is the database's own rule (asia file: 2024 Apr 20, 2025 Apr 12, 2026– Mar Sat<=30). Reworded to say so and link the asia file |

## Copying
Searched two distinctive sentences ("three calendar dates are current at once", "Any calendar or booking app that stores"): no copies. Other pages on the three-dates fact give 10:00–11:59 UTC by counting uninhabited −12; the post's one hour is right for inhabited places and says why.

## Editor
Read as a reader who typed the question, then as a developer building a picker.
- The new angle is real: five counts from one data set, each with its use, and a rate of clock-rule changes per year since 1971, which no ranking page has. Rerun and identical.
- Not padded: every section carries a number of ours; the dated 2026 changes sit in one labelled section.
- Public copy: neutral, no competitor named (the 38 was dropped for that reason), only live /tools links (time-zones and timestamp, both 200 on buffermint.com).
- Changed: the Palestine sentence (row 58) and the JavaScript row (row 27). Nothing else.
