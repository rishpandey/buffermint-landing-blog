# Claims: how-many-time-zones-are-there

`ours:` rows come from `python3 -I tzcount.py --src <tzdata2026f source dir>` (run 2026-12-14) unless said otherwise; keys refer to `results.json`.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | the IANA time zone database, release 2026f | ours: results.json `version`; /usr/share/zoneinfo/tzdata.zi header "# version 2026f" | release 2026f, dated 2026-10-27 in NEWS |
| 2 | 37 UTC offsets are in use at any moment; at every hour of 2026 but one | ours: results.json `offsets.at_one_instant_hours` | {"36": 1, "37": 8759} over 8,760 hours |
| 3 | 39 offsets over a whole year | ours: results.json `offsets.in_use_during_year` | 39; cross-check over all zone.tab zones also 39 |
| 4 | Two offsets exist only in summer: Newfoundland's −2:30 and the Chatham Islands' +13:45 | ours: results.json `offsets.standard` (37) vs `list`; zones America/St_Johns and Pacific/Chatham | −02:30 and +13:45 are in the year's list and not standard offsets |
| 5 | 62 different clock behaviours from 2027 on; every hour of 2027 and 2028 | ours: results.json `practices_from_next_year.all_zones_by_offsets` | 62 (zonenow-only grouping also 62) |
| 6 | 312 regions whose clocks have agreed since 1970 | ours: results.json `tab_rows.zone1970.tab` | 312 rows |
| 7 | the database gives each region where clocks agreed since 1970 one name | https://data.iana.org/time-zones/theory.html | "If all clocks in a region have agreed since 1970, give them just one name" |
| 8 | 598 time zone names, counting old names kept as aliases | ours: results.json `installed_build.names` and `default_build.names` | 436+162 and 345+253, both 598 |
| 9 | "24" is the theory, one zone per 15° of longitude | ours: calculation 360° / 15° per hour = 24 | 24 one-hour zones |
| 11 | Since 1971, an average of 20.5 countries and territories a year have changed their clock rules | ours: results.json `rule_changes.mean_countries_per_year_1971_on` | 20.5 |
| 12 | from 29 a year in 1971–1980 to 12 a year in 2011–2020, and to about 9 a year since 2016 (under 7 without Morocco and Western Sahara) | ours: results.json `rule_changes.mean_1971_1980`, `mean_2011_2020`, `mean_countries_per_year_2016_on`, `mean_countries_per_year_2016_on_without_those` | 29.4, 12.4, 8.8, 6.8 |
| 13 | Of the 39 offsets in use in 2026, 13 aren't whole hours (list) | ours: results.json `offsets.not_whole_hour_during_year` | 13 offsets: −09:30, −03:30, −02:30, +03:30, +04:30, +05:30, +05:45, +06:30, +08:45, +09:30, +10:30, +12:45, +13:45 |
| 14 | the places named for each non-whole offset (Marquesas, Newfoundland, Iran, Afghanistan, India and Sri Lanka, Nepal, Myanmar, Eucla, central Australia, Adelaide in summer and Lord Howe, Chatham) | ours: zonenow.tab comments and zone.tab rows (Pacific/Marquesas, America/St_Johns, Asia/Tehran, Asia/Kabul, Asia/Kolkata, Asia/Colombo, Asia/Kathmandu, Asia/Yangon, Australia/Eucla, Australia/Darwin, Australia/Adelaide, Australia/Lord_Howe, Pacific/Chatham) | offsets from zoneinfo in 2026 |
| 15 | earliest clock −11 (American Samoa, Niue, Midway), latest +14 (Kiribati's Line Islands) | ours: results.json `offsets.min`/`max`; zonenow.tab rows Pacific/Pago_Pago "Midway; Samoa (SST)", Pacific/Niue, Pacific/Kiritimati | −11:00 and +14:00 |
| 16 | Wikipedia starts the range at −12 | https://en.wikipedia.org/wiki/Time_zone | "The offsets range from UTC−12:00 to UTC+14:00" |
| 17 | no place where people live uses −12 | ours: results.json `offsets.list` (lowest −11:00 across all zone.tab zones) | no zone.tab zone at −12 in 2026 |
| 18 | for one hour every day, 10:00 to 11:00 UTC, three calendar dates are current at once | ours: results.json `offsets.utc_hours_with_three_dates_jan15`/`_jul15` | [10] on both days; −11 and +14 have no DST |
| 19 | 37 of the 39 are standard time somewhere | ours: results.json `offsets.standard` | 37 |
| 20 | Phoenix and Denver both −7 in winter; Denver −6 in summer, Phoenix doesn't change | ours: zoneinfo America/Phoenix, America/Denver in 2026 | MST all year vs MST/MDT |
| 21 | zonenow.tab has 91 rows | ours: results.json `tab_rows.zonenow.tab` | 91 |
| 22 | London and Lisbon: same clocks, different abbreviations (GMT and BST against WET and WEST) | ours: grouping run (London, Lisbon, Dublin in one offset group); zoneinfo tzname() for Europe/London and Europe/Lisbon | same offsets every hour 2027–2028; GMT/BST vs WET/WEST |
| 23 | Grouped by offset and abbreviation together, we get 88 | ours: results.json `practices_from_next_year.zonenow_by_offsets_and_abbreviations` | 88 |
| 24 | British Columbia stopped changing its clocks in March 2026 and stays at −7 | https://data.iana.org/time-zones/tzdb/NEWS | 2026b: "British Columbia moved to permanent -07 on 2026-03-09" |
| 25 | from 2027 Vancouver keeps the same time as Phoenix all year, a pair that differed every winter before | ours: grouping run (America/Vancouver and America/Phoenix in one group 2027–2028); zoneinfo 2025: Vancouver −8 in January, −7 in July; Phoenix −7 both | identical offsets 2027–2028; differed in winter before |
| 26 | zones + links 598; zone.tab 418 | ours: results.json `installed_build`, `tab_rows.zone.tab` | 598, 418 |
| 27 | Intl.supportedValuesOf('timeZone') in Node 20 and 22: 418, one name per place, often the older spelling (Asia/Calcutta, not Asia/Kolkata) | ours: `node -e` on Node 20.20.2 and 22.23.4, 2026-12-14: length 418; includes Asia/Calcutta and Europe/Kiev, not Asia/Kolkata or Europe/Kyiv; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/supportedValuesOf | 418 on both; MDN: one identifier per location |
| 28 | Python zoneinfo.available_timezones() on Ubuntu 26.04: 486 = 485 of the 598 names (113 old aliases not installed) plus `localtime` | ours: `python3 -I -c "import zoneinfo; print(len(zoneinfo.available_timezones()))"` = 486; set difference with tzdata.zi names: 113 names missing (e.g. Asia/Calcutta), 1 extra (`localtime`); https://docs.python.org/3/library/zoneinfo.html | the set reflects what is on the time zone path |
| 29 | zonenow.tab was made for picking a zone | https://data.iana.org/time-zones/theory.html | zonenow.tab is for applications that need only current and future timestamps; its header: "intended as an aid for users, to help them select timezones" |
| 30 | India 1, China 2, Indonesia 3, Brazil 4, Mexico 4, Australia 6/5/8, US 7/6/10, Canada 8/6/6, Russia 11/11/11, France 2/1/11 | ours: results.json `countries` | offsets_home, standard_home, standard_with_territories |
| 31 | China runs on one official time, Beijing time (+8); many in Xinjiang use Xinjiang time (+6) | https://github.com/eggert/tz/blob/main/asia | Luther Ma's notes: Han use Beijing time; Uyghurs, about half the population, "typically use 'Xinjiang time'", UT +06 |
| 32 | US: nine time zones in law, from Atlantic to Chamorro | https://www.law.cornell.edu/uscode/text/15/263 | first zone Atlantic standard time … ninth Chamorro standard time |
| 33 | Wake Island keeps +12 and none of the nine covers it | ours: zone.tab UM row Pacific/Wake (+12 in 2026); https://www.law.cornell.edu/uscode/text/15/263 | the nine run from Samoa (−11) to Chamorro (+10); +12 isn't one |
| 34 | The 50 states alone use six (standard offsets) | ours: results.json `countries.US.standard_home` | 6 |
| 35 | Canada: six standard offsets in 2026, five in 2027; no part of Canada uses −8 | ours: results.json `countries.CA.standard_home`, `standard_home_next_year` | 6, 5 |
| 36 | France usually 12 zones, 13 with its Antarctic claim; the 12 includes Clipperton at −8 | https://en.wikipedia.org/wiki/Time_in_France | "12 different time zones (13 including its claim in Antarctica)"; Clipperton Island at UTC−08:00 |
| 37 | Clipperton has no zone in the database | ours: zone.tab has no CP row (`grep -c "^CP" zone.tab` = 0) | no zone |
| 38 | the 11 French standard offsets | ours: results.json `countries.FR.standard_with_territories_list` | −10, −9:30, −9, −4, −3, +1, +3, +4, +5, +11, +12 |
| 39 | decade means 29.4, 27.7, 25.8, 15.0, 12.4; 2016–2026 8.8 (6.8 without Morocco and Western Sahara) | ours: results.json `rule_changes` | same values |
| 40 | 1981: 63 countries and territories; 1996: 66 | ours: results.json `rule_changes.countries_per_year` (after the review's UNTIL fix) | 1981: 63, 1996: 66 |
| 41 | 1981: European countries agreed to start summer time on the last Sunday in March | https://en.wikipedia.org/wiki/Summer_time_in_Europe | 1981 directives: start at 01:00 UTC on the last Sunday in March |
| 42 | 1981: the Soviet Union began using summer time | https://github.com/eggert/tz/blob/main/europe | "Rule Russia 1981 1984 - Apr 1 0:00 1:00 S"; no Russia rule between 1920s and 1981 |
| 43 | 1996: Europe set one end date for summer time for everyone | https://en.wikipedia.org/wiki/Summer_time_in_Europe | 1996: fourth Sunday in October for all countries |
| 44 | 154 of the 247 country codes changed at least once since 1971; 93 haven't | ours: results.json `rule_changes.countries_ever`, `countries_never`, `countries_in_zone_tab` | 154, 93, 247 |
| 45 | Morocco and Western Sahara: rules changed every year, tied to Ramadan, until 2026 | ours: results.json `rule_changes.every_year_last_decade` = [EH, MA]; https://data.iana.org/time-zones/tzdb/NEWS | NEWS 2026c: Morocco moves to permanent UTC on 2026-09-20, also affects Western Sahara; earlier notes on Morocco's Ramadan transitions |
| 46 | 92 country codes used DST in 1990, 75 in 2020 and 68 plan to in 2027 | ours: results.json `rule_changes.countries_with_dst` (`uses_dst`: the clock changes in the year and a DST amount is in force at some sample; review fix) | 1990: 92, 2020: 75, 2027: 68 |
| 47 | there were six releases in 2026 | ours: results.json `releases_per_year` from NEWS; https://data.iana.org/time-zones/tzdb/NEWS | 2026a–2026f |
| 48 | Five codes changed their rules in 2026 | ours: summary.txt "2026: CA CU EH MA PS" | 5 |
| 49 | Alberta (June), Northwest Territories (August), Manitoba (October) to permanent time | https://data.iana.org/time-zones/tzdb/NEWS | 2026c Alberta permanent −06 on 2026-06-18; 2026d NWT permanent −06 on 2026-08-21; 2026e Manitoba permanent −05 on 2026-10-31 |
| 50 | Morocco and Western Sahara moved to permanent UTC in September | https://data.iana.org/time-zones/tzdb/NEWS | 2026c: permanent UTC on 2026-09-20 at 02:00, also Western Sahara |
| 51 | Cuba decided not to fall back on 1 November and plans to stay at −4 until November 2027 | https://data.iana.org/time-zones/tzdb/NEWS | 2026f: "Cuba will not fall back 2026-11-01; stays on -04 through 2027-11-07" |
| 52 | release 2026f, 27 October 2026 | https://data.iana.org/time-zones/tzdb/NEWS | "Release 2026f - 2026-10-27" |
| 53 | tzdata as installed on Ubuntu 26.04 (package tzdata 2026f); .tab files identical to the release's | ours: `dpkg -l tzdata` = 2026f-0ubuntu0.26.04.1; `diff` of zone1970.tab and zonenow.tab rows: no difference | identical |
| 54 | Python 3.14.4; Node 20 and 22 | ours: `python3 --version`; `node -v` 20.20.2 and 22.23.4 | versions on the VPS 2026-12-14 |
| 55 | the database covers clocks since 1970 | https://data.iana.org/time-zones/theory.html | timezones whose clocks agree about timestamps after the POSIX Epoch (1970); backzone pre-1970 data is out of scope |
| 56 | under 30 seconds on one core | ours: `time python3 -I -B tzcount.py` real 0m27.182s and 0m24.809s on two runs | under 30 s |
| 57 | The installed build and the release's default build give the same rule-change counts for every year | ours: results.json `rule_changes.default_build_same_countries_every_year` | true |
| 58 | Palestine's summer time started in late March again in 2026, after mid-April starts in 2024 and 2025 | https://github.com/eggert/tz/blob/main/asia | "Rule Palestine 2024 only - Apr 20", "2025 only - Apr 12", "2026 2054 - Mar Sat<=30" (added by the review lane) |
| 59 | zonenow.tab's last 3 rows: from 2027 British Columbia, Alberta and Manitoba keep the same time and abbreviations as Arizona, Saskatchewan and Jamaica | ours: zonenow.tab rows America/Vancouver, Edmonton, Winnipeg vs Phoenix, Mexico_City, Jamaica; zoneinfo offsets and tznames every hour of 2027–2028 identical per pair (review lane) | 3 pairs: MST, CST, EST |
