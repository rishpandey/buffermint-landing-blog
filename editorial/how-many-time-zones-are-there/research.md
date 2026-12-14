# Research: How many time zones are there? We counted them in tzdata (topic 61)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-14, seed "how many time zones are there"): the seed is band high, score 100, suggested on Google, Bing and YouTube (15 lists, best rank 1); 17 of the 65 ideas are band high ("… in the world" 100, "… in india" 100, "… in russia" 99, "… in china" 96, "… and why" 95, "… in australia" 91, "… is usa" 90). Wikipedia "Time zone" (matched on topic): 70,357 views a month, 12 months Dec 2025–Nov 2026 between 62,133 and 113,095.
- **Evergreen:** yes. The question is permanent and the answer is a definition problem that doesn't date. The counts move slowly; they sit in one table named by tzdata version, and the script reruns in 30 seconds on any newer release. The 2026 changes (Canada, Morocco, Cuba) are one short dated section.
- **Our own research:** yes. We counted the IANA tz database 2026f ourselves (`tzcount.py`, tested by `test_tzcount.py`): offsets in use at every hour of 2026, distinct clock behaviours from 2027 on, per-country offsets, and how many countries changed their clock rules in each year 1971–2026, from the rules in the database itself.
- **Something new:** see `## New angle`. Ranking pages give one number (a competitor's page: 38 local times; the folk answer 24). None splits the answer by definition from one data set, and none counts how often countries change their clock rules per year.

## Method
- **Data:** IANA tz database release 2026f (27 Oct 2026), as installed on the BufferMint VPS (Ubuntu package tzdata 2026f-0ubuntu0.26.04.1: `/usr/share/zoneinfo/tzdata.zi`, built with backzone, plus `zone.tab`, `zone1970.tab`, `zonenow.tab`). The release source `tzdata2026f.tar.gz` from data.iana.org was downloaded for the default-build counts and the NEWS file; its `.tab` files are identical to the installed ones.
- **Tools:** Python 3.14.4 standard library (`zoneinfo` for offsets, our own parser for the zic rule lines). Node 20.20.2 (ICU 78.2) and 22.23.4 (ICU 78.3, tz 2026e) for `Intl.supportedValuesOf('timeZone').length` (418 on both).
- **Run:** `python3 -I tzcount.py --src <tzdata2026f dir>` on 2026-12-14, 27 s on one core; output `results.json` and `summary.txt` in this folder.
- **Definitions:**
  - *Offsets in use:* distinct UTC offsets of the 91 `zonenow.tab` timezones, sampled at every hour of 2026 (8,760 instants); cross-checked against all 418 `zone.tab` zones (same 39).
  - *Standard offsets:* offset minus the DST amount, as `zoneinfo` reports it.
  - *Clock behaviours from 2027:* zones grouped by their UTC offset at every hour of 2027–2028 (17,520 instants), using the database's rules as known in 2026f. Grouping also by abbreviation gives 88; `zonenow.tab` lists 91 rows.
  - *A clock-rule change in year Y* for a zone: the rules in force in Y (standard offset; each DST rule's month, day rule, time and amount; or a fixed amount) differ from those in force at the end of Y-1, or change during Y. Abbreviation-only edits don't count. A country (ISO 3166 code in `zone.tab`; Antarctica is one code, AQ) changed in Y if any of its zones did. 247 codes.
  - *Per country:* `zone.tab` rows per code, sampled every 6 hours of 2026 and of 2027. With territories: the ISO codes of overseas territories listed in `SOVEREIGN` in the script (US: PR, VI, GU, MP, AS, UM; France: GF, GP, MQ, RE, YT, PM, NC, PF, WF, TF, BL, MF; Australia: CX, CC, NF).
- **Build check:** the rule-change counts were rerun on the release's default build (main files + backward, without backzone): identical country lists for every year 1971–2026 (mean 20.46 both).
- **Checks:** the yearly change list was compared with the NEWS file: every 2025–2026 entry matches a release note (Chile's Aysén 2025; British Columbia, Alberta, Northwest Territories and Manitoba to permanent time, Cuba not falling back, Morocco to permanent +00 in 2026). Known events show up: EU 1981 and 1996 (65 and 66 countries), US/Canada 2007, Samoa 2011, Turkey 2016, Mexico 2022, Kazakhstan 2024, Paraguay 2024.
- **Limits:** a rule set that the database records year by year (Morocco and Western Sahara's Ramadan rules, until 2026; Palestine's yearly decisions) counts as a change every year, which is what their clocks do, but it isn't a policy change each year; we give the rate with and without them. The database covers clocks since 1970 only (`theory.html`), so we start in 1971.

## Question
- **Reader:** anyone asking "how many time zones are there" (school question, trivia, a developer building a time-zone picker), often for a country (India, Russia, China, Australia, the US).
- **Keyword:** `how many time zones are there` (Content studio band high, score 100; Google, Bing, YouTube). Country forms in the same cluster.
- **Intent:** a number, then why it varies.

## Sources
- https://data.iana.org/time-zones/theory.html (IANA tz project): tzdb "timezones" are regions whose clocks agree since 1970; one name per such region; `zonenow.tab` is a coarser split for current and future times; backzone is pre-1970 data outside the database's scope.
- https://data.iana.org/time-zones/tzdb/NEWS (IANA tz project): release notes; 2026a–2026f list the Canadian, Moroccan and Cuban changes; release dates per year.
- A competitor's ranking page (not linked, owner rule 2026-11-19): 38 local times in use; theory says 24; no list of which places.
- https://en.wikipedia.org/wiki/Time_zone (Wikipedia): offsets range from UTC−12:00 to UTC+14:00; some zones are 30 or 45 minutes off, such as India and Nepal.
- https://en.wikipedia.org/wiki/Summer_time_in_Europe (Wikipedia): 1981 directives harmonised the start (last Sunday in March); 1996 set one end date for all, the fourth then last Sunday of October.
- https://www.law.cornell.edu/uscode/text/15/263 (US Code via Cornell LII): nine US standard time zones by law, Atlantic to Chamorro; no mention of Wake Island.
- https://docs.python.org/3/library/zoneinfo.html (Python docs): `available_timezones()` lists the keys found on the system's time zone path, so the set varies by machine.
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/supportedValuesOf (MDN): returns primary IANA identifiers, not aliases, "over 400".

## Disagreements
- **24 vs 38 vs others.** 24 is the theoretical 15° split (360° / 15°); a competitor's ranking page counts 38 local times; Wikipedia's offset range (−12 to +14) includes −12, which no inhabited place uses (our lowest is −11, American Samoa, Niue, Midway). Our count is 37 offsets at every hour of 2026 but one, 39 across the year (two DST-only offsets: −02:30 Newfoundland summer, +13:45 Chatham summer). That page lists no places, so we can't say where its 38th comes from; the post leaves the 38 out rather than name the page.
- **US: 9 by law, 10 on the clocks.** 15 U.S.C. 263 names nine zones; the database also has Wake Island at +12, which none of the nine covers.
- **Names:** tzdb has 598 names (zones plus links) in both builds; Python on our Ubuntu sees 486 (485 of the 598, as 113 old aliases have no file here, plus `localtime`); Node's `Intl` lists 418 primary names. The "how many" a developer gets depends on the library.

## New angle
Counted from the tz database itself, "how many time zones" has five honest answers (37 offsets in use at any moment, 39 across 2026, 62 distinct clock behaviours from 2027 on, 312 regions whose clocks have agreed since 1970, 598 names), and the world changes them less every decade: countries whose clock rules changed fell from 29 a year in the 1970s to 12 a year in the 2010s and about 7 a year since 2016 (Morocco and Western Sahara's yearly Ramadan rules aside).

## Outline
1. Lead: the five answers in a short list, which one to use when.
2. "Why not 24": the 15° theory vs real offsets; the 13 offsets that aren't whole hours; −11 to +14 means one hour a day with three dates.
3. Offsets vs time zones: 39 offsets but 62 behaviours (DST splits zones with the same offset; examples from our grouping); the 91/88 rows of zonenow and why.
4. The database's own count: 312 since 1970, 418 zone.tab rows, 598 names; what each library shows (Python 486, Intl 418).
5. Country table: India, China, Russia, US, Australia, Canada, Brazil, Mexico, Indonesia, France, with and without territories, and the law-vs-clock gaps (US 9 vs 10; France 11 inhabited standard offsets).
6. How often the world changes its clocks: the per-year count 1971–2026, decade means, peaks (1981, 1996), the fall, what changed in 2026 (dated section).
7. How we counted (version, tools, definitions, script) and rerunning it.
8. Sources.
