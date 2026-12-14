---
featured_image: assets/img/uploads/how-many-time-zones-are-there-cover-ef8d9f-1200.jpeg
featured_thumbnail: assets/img/uploads/how-many-time-zones-are-there-cover-ef8d9f-600.jpeg
title: "How many time zones are there? We counted them in tzdata"
seo_description: "How many time zones are there? Counted from the tz database: 37 offsets at a time, 39 in a year, 62 clock behaviours, and how often countries change them."
keyword: how many time zones are there
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-14
extends: _layouts.post
---

How many time zones are there? We counted them in the source that phones, servers and browsers use to tell the time: the IANA time zone database, release 2026f. The answer depends on what you count. Here are all five, and what each one is good for.

- **37 UTC offsets are in use at a time.** At every hour of 2026 but one, the world's clocks showed 37 different offsets from UTC. This is the answer to the quiz question.
- **39 offsets over a whole year.** Two offsets exist only in summer: Newfoundland's −2:30 and the Chatham Islands' +13:45.
- **62 different clock behaviours from 2027 on.** Places that share an offset in January can split in July, because only some of them use daylight saving time. Group every zone by what its clock does at every hour of 2027 and 2028, and you get 62 groups. This is the count a calendar or scheduling app has to handle.
- **312 regions whose clocks have agreed since 1970.** This is the database's own unit: it gives each such region one name, so past timestamps convert correctly too.
- **598 time zone names**, counting old names kept as aliases. This is how many values a time zone field in software may have to accept.

The answer "24" is the theory, one zone per 15° of longitude. No count of real clocks comes close to it.

We also counted how often the answer changes. Since 1971, an average of 20.5 countries and territories a year have changed their clock rules. That rate has fallen every decade, from 29 a year in 1971–1980 to 12 a year in 2011–2020, and to about 9 a year since 2016 (under 7 without Morocco and Western Sahara, whose Ramadan rules changed every year).

## Why it isn't 24

Twenty-four zones of one hour each would cover the globe if every place set its clock by its longitude. Real offsets follow borders and governments instead. That breaks the theory in three ways.

**Some offsets aren't whole hours.** Of the 39 offsets in use in 2026, 13 aren't: −9:30 (the Marquesas), −3:30 and −2:30 (Newfoundland), +3:30 (Iran), +4:30 (Afghanistan), +5:30 (India and Sri Lanka), +5:45 (Nepal), +6:30 (Myanmar), +8:45 (a strip of Western Australia around Eucla), +9:30 (central Australia), +10:30 (Adelaide in summer and Lord Howe Island), +12:45 and +13:45 (the Chatham Islands).

**The span is 25 hours, not 24.** The earliest clock is at −11 (American Samoa, Niue, Midway) and the latest at +14 (Kiribati's Line Islands). Some lists, [Wikipedia's](https://en.wikipedia.org/wiki/Time_zone) among them, start the range at −12, but no place where people live uses −12. A 25-hour span has a strange result: for one hour every day, 10:00 to 11:00 UTC, three calendar dates are current at once. At 10:30 UTC on a Tuesday, it is already 00:30 on Wednesday in Kiribati and still 23:30 on Monday in American Samoa.

**Daylight saving time adds offsets.** 37 of the 39 are standard time somewhere. −2:30 and +13:45 exist only as summer time, which is why a single moment shows 37 offsets and a whole year shows 39.

## Same offset, different time zone

An offset isn't a time zone. Phoenix and Denver are both at −7 in winter. In summer Denver moves to −6 and Phoenix doesn't, so for most of the year they show different times. Any calendar or booking app that stores "−7" instead of the zone name gets one of them wrong for about eight months a year.

That is why we grouped zones by behaviour: two places are in the same group only if their clocks agree at every hour of a two-year span. From 2027 there are 62 such groups. The database's own list of present-day zones for users, `zonenow.tab`, has 91 rows. It also separates places whose clocks agree but whose time has a different abbreviation (London's GMT and BST against Lisbon's WET and WEST): grouped by offset and abbreviation together, we get 88. The last 3 are this year's Canadian changes: from 2027, British Columbia, Alberta and Manitoba keep the same time, with the same abbreviations, as Arizona, Saskatchewan and Jamaica, but the list still gives each its own row.

The groups move. British Columbia stopped changing its clocks in March 2026 and stays at −7, so from 2027 Vancouver keeps the same time as Phoenix all year, a pair that differed every winter before.

## The database's own count

The tz database doesn't define a time zone as an offset either. Its rule, in [its theory notes](https://data.iana.org/time-zones/theory.html), is one name for every region where clocks have agreed since 1970. By that rule there are **312** regions (`zone1970.tab`).

Names are a separate count, and it is the one software shows you:

| Where you look | Names | Why |
|---|---|---|
| tz database 2026f, zones + links | 598 | every name, old aliases (like `Asia/Calcutta`) included |
| `zone.tab`, one row per region per country | 418 | the older list, one row per region per ISO country code |
| JavaScript `Intl.supportedValuesOf('timeZone')` in Node 20 and 22 | 418 | one name per place, often the older spelling (`Asia/Calcutta`, not `Asia/Kolkata`) |
| Python `zoneinfo.available_timezones()` on Ubuntu 26.04 | 486 | whatever is installed: 485 of the 598 names (113 old aliases weren't installed on our server), plus `localtime` |

If you are building a time zone picker, none of these is the list to show people: 418 entries is too long and most of them behave identically. The 91 rows of `zonenow.tab`, which label each zone by a city and what makes it different, were made for that job. Our [time zone converter](/tools/math/time-zones/) shows any of them side by side.

## How many time zones are there in each country

Counted the same way, from the database's zones for each country, in 2026. "Standard" leaves out the summer offsets; "with territories" adds the overseas territories that have their own country codes.

| Country | Offsets in 2026 | Standard offsets | Standard, with territories |
|---|---|---|---|
| India | 1 | 1 | 1 |
| China | 2 | 2 | 2 |
| France | 2 | 1 | 11 |
| Indonesia | 3 | 3 | 3 |
| Brazil | 4 | 4 | 4 |
| Mexico | 4 | 4 | 4 |
| Australia | 6 | 5 | 8 |
| United States | 7 | 6 | 10 |
| Canada | 8 | 6 | 6 |
| Russia | 11 | 11 | 11 |

Four of these numbers need a note.

- **China** runs on one official time, Beijing time (+8). The database also lists Xinjiang time (+6) because, as its notes record, many people in Xinjiang use it in daily life.
- **The United States** has nine time zones in law ([15 U.S.C. § 263](https://www.law.cornell.edu/uscode/text/15/263)), from Atlantic to Chamorro. The clocks show ten standard offsets, because Wake Island keeps +12 and none of the nine covers it. The 50 states alone use six.
- **Canada** had six standard offsets in 2026 and has five in 2027 on the database's current rules: with British Columbia on permanent −7, no part of Canada uses −8 any more.
- **France** tops most lists, usually with 12 zones, or 13 with its claim in Antarctica. The 11 here are the standard offsets of the French places the database has zones for; [the usual 12](https://en.wikipedia.org/wiki/Time_in_France) also counts Clipperton, an uninhabited atoll at −8 that has no zone in the database.

## How often the world changes its clocks

The count above is a snapshot. To see how fast it ages, we compared each zone's rules year by year: its standard offset and each daylight saving rule (month, day, time and amount). A change is any year in which those rules differ from the year before. A country counts once, however many of its zones changed.

| Years | Countries and territories changing their rules, per year |
|---|---|
| 1971–1980 | 29.4 |
| 1981–1990 | 27.7 |
| 1991–2000 | 25.8 |
| 2001–2010 | 15.0 |
| 2011–2020 | 12.4 |
| 2016–2026 | 8.8 (6.8 without Morocco and Western Sahara) |

The two biggest years were joint decisions. In 1981, 63 countries and territories changed, as European countries agreed to start summer time on the last Sunday in March and the Soviet Union began using it. In 1996, 66 did, when [Europe set one end date for summer time](https://en.wikipedia.org/wiki/Summer_time_in_Europe) for everyone. 154 of the 247 country codes in the database have changed their rules at least once since 1971; 93 haven't.

Morocco and Western Sahara are a special case: until 2026 they put their clocks back for Ramadan, which falls on different dates each year, so their rules changed every year. Leave them out and the recent rate is under 7 a year. One reason for the fall: fewer places use daylight saving time, and a country without it has fewer rules to change. In our count, 92 country codes used it in 1990, 75 in 2020 and 68 plan to in 2027.

Fewer changes still means some. Each one reaches your phone and laptop only through a new release of the database, and there were six releases in 2026.

### What changed in 2026

*Updated with each tz release; as of release 2026f, 27 October 2026.* Five codes changed their rules in 2026. British Columbia (March), Alberta (June), the Northwest Territories (August) and Manitoba (October) moved to permanent time. Morocco and Western Sahara moved to permanent UTC in September, ending the Ramadan changes. Cuba decided not to fall back on 1 November and plans to stay at −4 until November 2027. Palestine's summer time started in late March again, after mid-April starts in 2024 and 2025; that date is in the database's [`asia` file](https://github.com/eggert/tz/blob/main/asia), and the [release notes](https://data.iana.org/time-zones/tzdb/NEWS) list the rest.

## How we counted

- **Data:** the IANA tz database, release 2026f, as installed on Ubuntu 26.04 (package `tzdata 2026f`), and the release's source files from data.iana.org for the name counts. The `.tab` files in both are identical.
- **Tools:** Python 3.14.4 and its standard `zoneinfo` module, plus a short parser for the database's rule lines. Node 20 and 22 for the JavaScript count.
- **Offsets:** sampled at every hour of 2026 for the 91 present-day zones, and checked against all 418 `zone.tab` zones (the same 39).
- **Behaviours:** every zone's offset at every hour of 2027 and 2028, under the rules known in 2026f; zones with identical sequences form one group.
- **Rule changes:** per zone and year from 1971 to 2026, as described above. Abbreviation-only edits don't count. The installed build and the release's default build give the same counts for every year. The database covers clocks since 1970, so earlier years aren't comparable.
- **Run:** 14 December 2026, under 30 seconds on one core. The script, its tests and the full results are in our [editorial folder for this post](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-many-time-zones-are-there); run on a machine with a newer release installed, with `--year` set to that release's year, it updates the counts.

To check a single place or timestamp, our [Unix timestamp converter](/tools/dev/timestamp/) shows any moment in any zone.

## Sources

- IANA: [Theory and pragmatics of the tz code and data](https://data.iana.org/time-zones/theory.html), and [the tz release notes (NEWS)](https://data.iana.org/time-zones/tzdb/NEWS), release 2026f
- The tz database's data files: [`asia`](https://github.com/eggert/tz/blob/main/asia) (notes on Xinjiang time) and [`europe`](https://github.com/eggert/tz/blob/main/europe) (the Soviet Union's 1981 summer time rules)
- Wikipedia: [Time zone](https://en.wikipedia.org/wiki/Time_zone), [Summer time in Europe](https://en.wikipedia.org/wiki/Summer_time_in_Europe), [Time in France](https://en.wikipedia.org/wiki/Time_in_France)
- Cornell Law School LII: [15 U.S. Code § 263, the US standard time zones](https://www.law.cornell.edu/uscode/text/15/263)
- Python documentation: [zoneinfo](https://docs.python.org/3/library/zoneinfo.html)
- MDN: [Intl.supportedValuesOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/supportedValuesOf)
