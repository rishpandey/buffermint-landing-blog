"""Count time zones in the IANA tz database (tzdb) several ways, and count clock-rule changes per year.

Usage: python3 -I tzcount.py [--zi /usr/share/zoneinfo/tzdata.zi] [--tab /usr/share/zoneinfo] [--src <tzdata source dir>]
The committed results come from `python3 -I tzcount.py --src <tzdata2026f source dir>`; without --src the
default-build counts, the default-build rule-change comparison and the releases per year are left out.
Offsets, behaviours, per-country and DST counts use zoneinfo, so they follow the system's installed tz release:
to count a newer release, install it (or run on a machine that has it) and pass --year.
Writes results.json and summary.txt next to this script. Standard library only (zoneinfo reads the system tz files).

Definitions (see research.md, ## Method):
- offsets in use: distinct UTC offsets of the zonenow.tab timezones, sampled every hour of a year;
- clock practices from now on: zones grouped by their UTC offset at every hour of the next two whole years;
- a zone's clock rules change in year Y when the rules in force in Y (standard offset, and each daylight saving
  rule's month, day, time and amount, or a fixed amount) differ from those in force at the end of Y-1, or when
  they change during Y. Abbreviation-only changes don't count. A country changes when any of its zone.tab zones does.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))

# Countries readers ask about, with the ISO 3166 codes of their overseas territories that have their own zone.tab rows.
SOVEREIGN = {
    'US': ['US', 'PR', 'VI', 'GU', 'MP', 'AS', 'UM'],
    'FR': ['FR', 'GF', 'GP', 'MQ', 'RE', 'YT', 'PM', 'NC', 'PF', 'WF', 'TF', 'BL', 'MF'],
    'GB': ['GB', 'GI', 'IM', 'JE', 'GG', 'BM', 'KY', 'VG', 'TC', 'MS', 'AI', 'FK', 'GS', 'SH', 'PN', 'IO'],
    'AU': ['AU', 'CX', 'CC', 'NF'],
    'RU': ['RU'], 'CA': ['CA'], 'BR': ['BR'], 'CN': ['CN'], 'IN': ['IN'], 'MX': ['MX'], 'ID': ['ID'],
}


def hms(s):
    """'-4:56:2' -> seconds; '0' -> 0; '-' -> 0."""
    if s in ('-', ''):
        return 0
    sign = -1 if s.startswith('-') else 1
    parts = [int(p) for p in s.lstrip('-+').split(':')]
    while len(parts) < 3:
        parts.append(0)
    return sign * (parts[0] * 3600 + parts[1] * 60 + parts[2])


def is_amount(s):
    return bool(re.fullmatch(r'-?\d+(:\d+){0,2}', s))


def parse_zi(text):
    """Parse zic input (tzdata.zi or the source files). Returns (rules, zones, links).
    rules: name -> list of (from, to, month, on, at, save); zones: name -> list of (stdoff, rule, until tokens)."""
    rules, zones, links = defaultdict(list), {}, {}
    current = None
    for raw in text.splitlines():
        line = raw.split('#', 1)[0].rstrip()
        if not line.strip():
            continue
        f = line.split()
        kind = f[0]
        if line[0] not in ' \t' and kind in ('R', 'Rule'):
            current = None
            frm = int(f[2])
            to = f[3]
            to = frm if to in ('o', 'only') else 9999 if to in ('ma', 'max') else int(to)
            rules[f[1]].append((frm, to, month_num(f[5]), f[6], f[7], hms(f[8])))
        elif line[0] not in ' \t' and kind in ('Z', 'Zone'):
            current = f[1]
            zones[current] = [(hms(f[2]), f[3], f[5:])]
        elif line[0] not in ' \t' and kind in ('L', 'Link'):
            current = None
            links[f[2]] = f[1]
        elif current is not None:
            zones[current].append((hms(f[0]), f[1], f[3:]))
    return rules, zones, links


MONTHS = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october',
          'november', 'december']


def month_num(tok):
    hits = [i + 1 for i, m in enumerate(MONTHS) if m.startswith(tok.lower())]
    if len(hits) != 1:
        raise ValueError(f'month {tok!r}')
    return hits[0]


def until_key(until, stdoff=0, next_stdoff=None):
    """Year-level key of an UNTIL: (year, 0) when it is the very start of that year, else (year, 1); None = forever.
    The start of a year is 1 January 00:00 local, on the clock before the change (`stdoff`) or after it
    (`next_stdoff`, the next line's offset). So Malaysia's `7:30 ... 1981 D 31 16u` then `8`, which is 23:30 on
    the old clock and 00:00 on the new one, is the start of 1982; `D 31 24` is the start of the next year too.
    Limits (no 1971-2026 line in 2026f hits them): a DST amount in force at the change isn't added, `s` times are
    read as wall time, and a weekday day (lastSun, Sun>=1) is never taken as 1 January."""
    if not until:
        return None
    year = int(until[0])
    rest = until[1:]
    month = month_num(rest[0]) if rest else 1
    day = rest[1] if len(rest) > 1 else '1'
    if not day.isdigit():
        return (year, 1)  # a weekday day (lastSun, Sun>=8): not resolved, see Limits
    tok = rest[2] if len(rest) > 2 else '0'
    secs = hms(tok.rstrip('wsugz'))
    sec = lambda o: o if isinstance(o, int) else hms(o)
    old = sec(stdoff)
    # Seconds from the written date's midnight to the change, on the old clock.
    on_old = secs + old if tok[-1:] in ('u', 'g', 'z') else secs
    shifts = [0] if next_stdoff is None else [0, sec(next_stdoff) - old]
    for shift in shifts:
        local = dt.datetime(year, month, int(day)) + dt.timedelta(seconds=on_old + shift)
        if local == dt.datetime(local.year, 1, 1):
            return (local.year, 0)
    local = dt.datetime(year, month, int(day)) + dt.timedelta(seconds=on_old)
    return (local.year, 1)


def lines_in_force(zone_lines, year):
    """The zone's continuation lines in force at some moment of `year`, in order."""
    out, start = [], None
    for i, (stdoff, rule, until) in enumerate(zone_lines):
        nxt = zone_lines[i + 1][0] if i + 1 < len(zone_lines) else None
        end = until_key(until, stdoff, nxt)
        begins_before_next = start is None or start < (year + 1, 0)
        ends_after_start = end is None or end > (year, 0)
        if begins_before_next and ends_after_start:
            out.append((stdoff, rule))
        start = end
    return out


def element(stdoff, rule, rules, year):
    if rule == '-' or is_amount(rule):
        return (stdoff, ('fixed', hms(rule)))
    active = frozenset((m, on, at, save) for frm, to, m, on, at, save in rules[rule] if frm <= year <= to)
    return (stdoff, active)


def collapsed(zone_lines, rules, year):
    out = []
    for stdoff, rule in lines_in_force(zone_lines, year):
        e = element(stdoff, rule, rules, year)
        if not out or out[-1] != e:
            out.append(e)
    return out


def change_years(zone_lines, rules, first, last):
    """Years in [first, last] in which the zone's clock rules changed (see the module docstring)."""
    years, prev = [], collapsed(zone_lines, rules, first - 1)
    for y in range(first, last + 1):
        cur = collapsed(zone_lines, rules, y)
        if len(cur) > 1 or cur[0] != prev[-1]:
            years.append(y)
        prev = cur
    return years


def uses_dst(name, year):
    """True when the zone's clock changes during `year` (sampled every 3 days) and is on daylight saving time at
    some sample. A one-off permanent offset change (Volgograd 2020, Libya 1990) isn't DST, and neither is a year
    spent on DST without a change (Argentina 2000)."""
    z = ZoneInfo(name)
    days = [dt.datetime(year, 1, 1, 12, tzinfo=dt.timezone.utc) + dt.timedelta(days=d) for d in range(0, 365, 3)]
    local = [t.astimezone(z) for t in days]
    return len({x.utcoffset() for x in local}) > 1 and any(x.dst() for x in local)


def read_tab(path):
    rows = []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            if line.startswith('#') or not line.strip():
                continue
            f = line.rstrip('\n').split('\t')
            rows.append((f[0], f[2]))
    return rows


def hours(year_from, year_to):
    t = dt.datetime(year_from, 1, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime(year_to + 1, 1, 1, tzinfo=dt.timezone.utc)
    while t < end:
        yield t
        t += dt.timedelta(hours=1)


def fmt(sec):
    sign = '-' if sec < 0 else '+'
    sec = abs(sec)
    return f'{sign}{sec // 3600:02d}:{sec % 3600 // 60:02d}'


def offsets_in(zones, instants):
    used, std = set(), set()
    for name in zones:
        z = ZoneInfo(name)
        for t in instants:
            loc = t.astimezone(z)
            off = int(loc.utcoffset().total_seconds())
            used.add(off)
            std.add(off - int(loc.dst().total_seconds()))
    return used, std


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--zi', default='/usr/share/zoneinfo/tzdata.zi')
    ap.add_argument('--tab', default='/usr/share/zoneinfo')
    ap.add_argument('--src', help='tzdata source directory (for the default build counts and NEWS)')
    ap.add_argument('--year', type=int, default=2026)
    a = ap.parse_args(argv)
    year = a.year
    res = {}
    text = open(a.zi, encoding='utf-8').read()
    res['version'] = re.search(r'^# version (\S+)', text, re.M).group(1)
    rules, zones, links = parse_zi(text)
    res['installed_build'] = {'zones': len(zones), 'links': len(links), 'names': len(zones) + len(links)}
    default = None
    if a.src:
        main_files = ['africa', 'antarctica', 'asia', 'australasia', 'europe', 'northamerica', 'southamerica',
                      'etcetera', 'factory']
        src = '\n'.join(open(os.path.join(a.src, f), encoding='utf-8').read() for f in main_files)
        r0, z0, l0 = default = parse_zi(src + '\n' + open(os.path.join(a.src, 'backward'), encoding='utf-8').read())
        res['default_build'] = {'zones': len(z0), 'links': len(l0), 'names': len(z0) + len(l0)}
        news = open(os.path.join(a.src, 'NEWS'), encoding='utf-8').read()
        rel = Counter(int(m) for m in re.findall(r'^Release \d{4}[a-z]* - (\d{4})-', news, re.M))
        res['releases_per_year'] = dict(sorted(rel.items()))

    zone_tab = read_tab(os.path.join(a.tab, 'zone.tab'))
    z1970 = read_tab(os.path.join(a.tab, 'zone1970.tab'))
    znow = read_tab(os.path.join(a.tab, 'zonenow.tab'))
    res['tab_rows'] = {'zone.tab': len(zone_tab), 'zone1970.tab': len(z1970), 'zonenow.tab': len(znow)}
    res['countries_in_zone_tab'] = len({cc for cc, _ in zone_tab})

    # Offsets in use: every hour of the year, the zonenow timezones (and, as a cross-check, every zone.tab zone).
    year_hours = list(hours(year, year))
    now_names = [n for _, n in znow]
    used, std = offsets_in(now_names, year_hours)
    used_all, _ = offsets_in(sorted({n for _, n in zone_tab}), year_hours)
    day = lambda m, d: [dt.datetime(year, m, d, h, tzinfo=dt.timezone.utc) for h in range(24)]
    jan, _ = offsets_in(now_names, day(1, 15))
    jul, _ = offsets_in(now_names, day(7, 15))
    res['offsets'] = {
        'in_use_during_year': len(used), 'zone_tab_cross_check': len(used_all),
        'standard': len(std), 'jan15': len(jan), 'jul15': len(jul),
        'not_whole_hour_during_year': sorted(fmt(o) for o in used if o % 3600),
        'min': fmt(min(used)), 'max': fmt(max(used)), 'list': [fmt(o) for o in sorted(used)],
    }
    # Distinct offsets in use at one instant, for every hour of the year.
    now_zones = [ZoneInfo(n) for n in now_names]
    at_once = Counter(len({int(t.astimezone(z).utcoffset().total_seconds()) for z in now_zones}) for t in year_hours)
    res['offsets']['at_one_instant_hours'] = dict(sorted(at_once.items()))
    # Hours of each UTC day in which three calendar dates are in use somewhere at once.
    for label, offs, d in (('jan15', jan, day(1, 15)), ('jul15', jul, day(7, 15))):
        res['offsets'][f'utc_hours_with_three_dates_{label}'] = [
            t.hour for t in d if len({(t + dt.timedelta(seconds=o)).date() for o in offs}) == 3]

    # Clock practices from next year on: group zones by their offset at every hour of the next two years.
    fut = list(hours(year + 1, year + 2))
    seqs = {}
    for name in sorted(zones):
        if name.startswith('Etc/') or name == 'Factory':
            continue
        z = ZoneInfo(name)
        seqs[name] = [t.astimezone(z) for t in fut]
    off_seq = lambda n: tuple(int(x.utcoffset().total_seconds()) for x in seqs[n])
    res['practices_from_next_year'] = {
        'all_zones_by_offsets': len({off_seq(n) for n in seqs}),
        'zonenow_by_offsets': len({off_seq(n) for n in now_names}),
        'zonenow_by_offsets_and_abbreviations': len({tuple((int(x.utcoffset().total_seconds()), x.tzname())
                                                           for x in seqs[n]) for n in now_names}),
        'zonenow_with_dst': sum(1 for n in now_names if len(set(off_seq(n)[:8760])) > 1),
    }

    # Per country: distinct offsets during the year, home country and with territories.
    by_cc = defaultdict(list)
    for cc, n in zone_tab:
        by_cc[cc].append(n)
    per = {}
    next_hours = list(hours(year + 1, year + 1))[::6]
    for cc, codes in SOVEREIGN.items():
        home_used, home_std = offsets_in(by_cc[cc], year_hours[::6])
        all_used, all_std = offsets_in([n for c in codes for n in by_cc[c]], year_hours[::6])
        nxt_used, nxt_std = offsets_in(by_cc[cc], next_hours)
        per[cc] = {'zone_tab_rows': len(by_cc[cc]), 'offsets_home': len(home_used), 'standard_home': len(home_std),
                   'offsets_with_territories': len(all_used), 'standard_with_territories': len(all_std),
                   'standard_with_territories_list': [fmt(o) for o in sorted(all_std)],
                   'offsets_home_next_year': len(nxt_used), 'standard_home_next_year': len(nxt_std)}
    res['countries'] = per

    # Clock-rule changes per year, 1971..year, per zone.tab zone, rolled up to countries.
    cc_of = defaultdict(set)
    for cc, n in zone_tab:
        cc_of[links.get(n, n)].add(cc)
    changes = defaultdict(set)
    zone_changes = Counter()
    for name, ccs in cc_of.items():
        for y in change_years(zones[name], rules, 1971, year):
            zone_changes[y] += 1
            changes[y] |= ccs
    per_year = {y: sorted(changes[y]) for y in range(1971, year + 1)}
    if default:
        # The same count on the release's default build (main files + backward, no backzone).
        r0, z0, l0 = default
        changes0 = defaultdict(set)
        for cc, n in zone_tab:
            for y in change_years(z0[l0.get(n, n)], r0, 1971, year):
                changes0[y].add(cc)
        same = all(sorted(changes0[y]) == per_year[y] for y in range(1971, year + 1))
    res['rule_changes'] = {
        'countries_per_year': {y: len(v) for y, v in per_year.items()},
        'zones_per_year': {y: zone_changes[y] for y in range(1971, year + 1)},
        'countries_by_year': per_year,
        'countries_ever': len(set().union(*per_year.values())),
        'mean_countries_per_year_1971_on': round(sum(len(v) for v in per_year.values()) / len(per_year), 1),
        'mean_countries_per_year_2016_on': round(sum(len(per_year[y]) for y in range(2016, year + 1)) / (year - 2015), 1),
    }
    rc = res['rule_changes']
    if default:
        rc['default_build_same_countries_every_year'] = same
    rc['countries_never'] = res['countries_in_zone_tab'] - rc['countries_ever']
    # Codes that changed in every one of the last ten years (rules tied to Ramadan or decided yearly).
    every = set.intersection(*(set(per_year[y]) for y in range(year - 9, year + 1)))
    rc['every_year_last_decade'] = sorted(every)
    rc['mean_countries_per_year_2016_on_without_those'] = round(
        sum(len(set(per_year[y]) - every) for y in range(2016, year + 1)) / (year - 2015), 1)
    # Countries with daylight saving time (a zone that uses_dst), by year.
    dst_years = (1980, 1990, 2000, 2010, 2020, year, year + 1)
    rc['countries_with_dst'] = {}
    for y in dst_years:
        rc['countries_with_dst'][y] = len({cc for cc, n in zone_tab if uses_dst(n, y)})
    for a_, b_ in ((1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020)):
        rc[f'mean_{a_}_{b_}'] = round(sum(len(per_year[y]) for y in range(a_, b_ + 1)) / 10, 1)

    with open(os.path.join(HERE, 'results.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1)
    lines = [f'tzdata {res["version"]}, Python {sys.version.split()[0]}, run {dt.date.today()}']
    for k, v in res.items():
        if k not in ('rule_changes', 'version'):
            lines.append(f'{k}: {json.dumps(v)}')
    rc = res['rule_changes']
    lines.append('rule changes (countries per year): ' + ' '.join(f'{y}:{n}' for y, n in rc['countries_per_year'].items()))
    for y in range(2010, year + 1):
        lines.append(f'  {y}: {" ".join(rc["countries_by_year"][y])}')
    for k, v in rc.items():
        if k not in ('countries_per_year', 'zones_per_year', 'countries_by_year'):
            lines.append(f'{k}: {v}')
    with open(os.path.join(HERE, 'summary.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
