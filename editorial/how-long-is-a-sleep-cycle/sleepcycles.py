#!/usr/bin/env python3
"""Sleep-cycle lengths in the Sleep-EDF Expanded sleep-cassette hypnograms.

Python 3 standard library only. Usage:
    python3 -I sleepcycles.py [--data DIR] [--out results.json]

DIR holds cassette/*-Hypnogram.edf and SC-subjects.csv (converted once from
PhysioNet's SC-subjects.xls; columns subject, night, age, sex (F=1), LightsOff
as a fraction of a day).

Rules (pinned so a rerun gives the same numbers):
- Epochs are 30 s. Stages: W, 1, 2, 3, 4, R; M (movement time) and ? (not
  scored) count as not asleep.
- The night starts at lights off (from SC-subjects). Sleep onset is the first
  epoch of stage 1, 2, 3, 4 or R at or after lights off, unless the person was
  already asleep when lights-off was logged (7 nights): then onset is the start
  of that sleep, the first sleep epoch after the last 10 min or more of W/M/?
  before lights off, and the sleep latency is 0.
- The night ends at the last sleep epoch before the first run of 60 min or more
  of W/M/? after sleep onset (or the end of the scored data).
- A REM period is a run of R epochs; two runs less than MERGE_GAP minutes apart
  (15, after Feinberg and Floyd 1979) are one period. REM periods after the
  first must span 5 min or more, also after Feinberg and Floyd; a shorter one
  stays inside the NREM period. A REM period needs 15 min of NREM before it,
  so REM within 15 min of sleep onset doesn't end a cycle (no night here,
  once onset is counted from sleep that began before lights off). Two
  checks rerun with any R epoch counting (no 5 min minimum), and
  with a 30 min merge gap.
- Cycle 1 runs from sleep onset to the end of the first REM period; cycle k
  from the end of REM period k-1 to the end of REM period k. Whatever follows
  the last REM period is not a complete cycle and isn't counted. Wake inside a
  cycle stays in it (clock time, which is what a wake-up calculator counts).
- A person's two nights are grouped: per-person medians, and shares averaged
  over people, sit beside the pooled numbers.
- Calculator test: our sleep calculator (buffermint.com/tools/health/
  sleep-calculator/, defaults 90 min cycles, 15 min to fall asleep) suggests
  waking 3, 4, 5 or 6 cycles after falling asleep. For each night we look up
  the stage scored at those times, (a) counted from the real sleep onset, and
  (b) from lights off + 15 min, as the calculator assumes. Times after the
  night's end (the first hour or more without scored sleep) are reported apart,
  with how many of those found the person asleep again (within 12 h of lights
  off). The baseline is the same four times from the real onset shifted by every
  30 s step from 45 min early to 44.5 min late (an alarm at the same time of
  night with a random phase), for the cycle counts whose unshifted time is inside
  the night; shifted times past the night's end are left out of both columns. The
  baseline takes stage shares within each night and cycle count, then averages
  those groups equally (each calculator time counts once in its column too).
"""
import argparse
import csv
import glob
import json
import os
import re
import statistics

EPOCH = 30
NREM_MIN = 15  # minutes of NREM a cycle needs before its REM period (Feinberg and Floyd)
STAGE = {'Sleep stage W': 'W', 'Sleep stage 1': '1', 'Sleep stage 2': '2',
         'Sleep stage 3': '3', 'Sleep stage 4': '4', 'Sleep stage R': 'R',
         'Movement time': 'M', 'Sleep stage ?': '?'}
ASLEEP = set('1234R')
STAGES = ('wake', 'N1', 'N2', 'deep', 'REM')  # stage classes counted at an alarm time
TAL = re.compile(rb'([+-]\d+(?:\.\d+)?)(?:\x15(\d+(?:\.\d+)?))?\x14(.*?)\x14\x00', re.S)


def read_hypnogram(path):
    """Return (start seconds after midnight, list of stage letters per epoch)."""
    with open(path, 'rb') as f:
        b = f.read()
    hh, mm, ss = (int(x) for x in b[176:184].decode().split('.'))
    header_bytes = int(b[184:192])
    epochs = []
    for onset, dur, text in TAL.findall(b[header_bytes:]):
        if not text or not dur:
            continue
        labels = [STAGE[t.decode()] for t in text.split(b'\x14') if t]
        if len(labels) != 1:
            raise ValueError(f'{path}: expected one stage per annotation, got {labels}')
        label = labels[0]
        if float(onset) % EPOCH or float(dur) % EPOCH:
            raise ValueError(f'{path}: annotation at {onset!r} s is not on a {EPOCH} s epoch')
        start, n = int(float(onset)) // EPOCH, int(float(dur)) // EPOCH
        if start > len(epochs):
            epochs.extend('?' * (start - len(epochs)))
        epochs[start:start + n] = list(label * n)
    return hh * 3600 + mm * 60 + ss, epochs


ONSET_WAKE_MIN = 10  # a wake run this long before lights off separates earlier sleep (naps) from the night


def night_bounds(epochs, lights_off_epoch, end_gap_min=60):
    lo = max(0, lights_off_epoch)
    onset = next((i for i in range(lo, len(epochs)) if epochs[i] in ASLEEP), None)
    if onset is None:
        return None, None
    if lo > 0 and lo <= len(epochs) and epochs[lo - 1] in ASLEEP:
        # already asleep when lights-off was logged: walk back to the start of that sleep
        onset, run, wake = lo - 1, 0, ONSET_WAKE_MIN * 60 // EPOCH
        for i in range(lo - 1, -1, -1):
            if epochs[i] in ASLEEP:
                onset, run = i, 0
            else:
                run += 1
                if run >= wake:
                    break
    gap = end_gap_min * 60 // EPOCH
    last, run = onset, 0
    for i in range(onset, len(epochs)):
        if epochs[i] in ASLEEP:
            last, run = i, 0
        else:
            run += 1
            if run >= gap:
                break
    return onset, last


def rem_periods(epochs, onset, end, merge_gap_min, min_rem_min=0):
    """List of (first, last) epoch index of each REM period, gaps < merge_gap merged.

    REM periods after the first that span less than min_rem_min are dropped
    (their epochs then sit inside a NREM period), as in Feinberg and Floyd. Every
    kept REM period follows at least NREM_MIN minutes of NREM (wake included); for
    the first one this drops REM within 15 min of sleep onset. The first kept
    period has no length minimum, also when a sleep-onset REM before it was
    dropped."""
    gap = merge_gap_min * 60 // EPOCH
    periods = []
    soremp = False  # inside a run of REM that started in the first 15 min of sleep
    for i in range(onset, end + 1):
        if epochs[i] != 'R':
            soremp = False
            continue
        if i == onset or epochs[i - 1] != 'R':
            soremp = i - onset < NREM_MIN * 60 // EPOCH
        if soremp:
            continue  # a sleep-onset REM run: never merged into the first REM period
        if periods and i - periods[-1][1] - 1 < gap:
            periods[-1][1] = i
        else:
            periods.append([i, i])
    keep = min_rem_min * 60 // EPOCH
    out, prev_end = [], onset - 1
    for p in periods:
        if p[0] - prev_end - 1 < NREM_MIN * 60 // EPOCH:
            continue  # under 15 min of NREM before it (sleep-onset REM): not a cycle end
        if out and p[1] + 1 - p[0] < keep:
            continue  # a later REM period shorter than min_rem_min
        out.append(tuple(p))
        prev_end = p[1]
    return out


def cycles(epochs, onset, end, merge_gap_min, min_rem_min=0):
    """Cycle lengths in minutes (complete cycles only)."""
    out, start = [], onset
    for _, last in rem_periods(epochs, onset, end, merge_gap_min, min_rem_min):
        out.append((last + 1 - start) * EPOCH / 60)
        start = last + 1
    return out


def stage_class(s):
    return {'W': 'wake', 'M': 'wake', '?': 'wake', '1': 'N1', '2': 'N2',
            '3': 'deep', '4': 'deep', 'R': 'REM'}[s]


def quartiles(xs):
    q = statistics.quantiles(xs, n=4, method='inclusive')
    return [round(q[0], 1), round(statistics.median(xs), 1), round(q[2], 1)]


def share(xs, lo=80, hi=100):
    if not xs:
        raise ValueError('share of an empty list')
    return sum(lo <= x <= hi for x in xs) / len(xs)


def load_subjects(path):
    rows = {}
    with open(path, newline='') as f:
        for r in csv.DictReader(f):
            rows[(int(float(r['subject'])), int(float(r['night'])))] = {
                'age': int(float(r['age'])), 'female': float(r['sex (F=1)']) == 1.0,
                'lights_off': round(float(r['LightsOff']) * 86400)}
    return rows


def age_band(a):
    # the cassette study has ages 25-34 and 50-101 only (none 35-49)
    for lo, hi in ((25, 34), (35, 49), (50, 64), (65, 79), (80, 101)):
        if lo <= a <= hi:
            return f'{lo}-{hi}'
    raise ValueError(f'age {a} outside 25-101')


def analyse(data, merge_gap, min_rem=0):
    subjects = load_subjects(os.path.join(data, 'SC-subjects.csv'))
    nights = []
    for path in sorted(glob.glob(os.path.join(data, 'cassette', 'SC4*-Hypnogram.edf'))):
        name = os.path.basename(path)
        subj, night = int(name[3:5]), int(name[5])
        info = subjects[(subj, night)]
        start, ep = read_hypnogram(path)
        lo = info['lights_off'] - start
        if lo < 0:
            lo += 86400
        lo_epoch = lo // EPOCH
        onset, end = night_bounds(ep, lo_epoch)
        if onset is None:
            raise ValueError(f'{name}: no sleep after lights off')
        cyc = cycles(ep, onset, end, merge_gap, min_rem)
        later_sleep = any(s in ASLEEP for s in ep[end + 1:lo_epoch + 12 * 120])
        # calculator test
        def at(i):
            # the stage at epoch i inside the night's main sleep; after it, one bucket
            return stage_class(ep[i]) if i <= end else 'after_night_end'
        hits = {'from_onset': [], 'from_lights_off_plus_15': []}
        for key, t0 in (('from_onset', onset), ('from_lights_off_plus_15', lo_epoch + 30)):
            for n in (3, 4, 5, 6):
                i = t0 + n * 90 * 60 // EPOCH
                hits[key].append({'cycles': n, 'stage': at(i),
                                  'asleep_again': i > end and i < min(len(ep), lo_epoch + 12 * 120) and ep[i] in ASLEEP})
        mid = (onset + end) // 2
        deep_halves = (sum(x in '34' for x in ep[onset:mid]), sum(x in '34' for x in ep[mid:end + 1]))
        # baseline: the same four times from the real onset, each shifted by every 30 s step
        # from 45 min early to 44.5 min late (an alarm with a random phase, same time of night),
        # for the cycle counts whose unshifted time is inside the night, as in the calculator column
        # one group per cycle count; shifted times past the night's end are left out of the group
        base = {}
        for n in (3, 4, 5, 6):
            if onset + n * 180 <= end:
                g = [at(onset + n * 180 + d) for d in range(-90, 90)]
                base[n] = {c: g.count(c) for c in STAGES}
        nights.append({
            'file': name, 'subject': subj, 'night': night, 'age': info['age'],
            'female': info['female'], 'sleep_latency_min': max(0, onset - lo_epoch) * EPOCH / 60,
            'asleep_at_lights_off': onset < lo_epoch,
            'sleep_period_min': (end + 1 - onset) * EPOCH / 60, 'cycles_min': cyc,
            'sleep_after_night_end_within_12h': later_sleep, 'deep_epochs_by_half': deep_halves, 'calculator': hits,
            'baseline_counts': base})
    return nights


def baseline_share(nights):
    """Stage shares of the shifted-alarm baseline.

    Each night's cycle-count group (3, 4, 5 or 6 cycles, unshifted time inside the
    night) gets its own shares over its shifted times inside the night; the groups
    are then averaged with equal weight, as each calculator time counts once in the
    calculator column. Pooling the samples instead would give groups near the end
    of a night (fewer shifted times inside it) less weight."""
    groups = [g for n in nights for g in n['baseline_counts'].values()]
    if not groups:
        raise ValueError('no baseline groups')
    shares = {c: 0.0 for c in STAGES}
    for g in groups:
        tot = sum(g[c] for c in STAGES)
        if not tot:
            raise ValueError('baseline group with no time inside the night')
        for c in STAGES:
            shares[c] += g[c] / tot / len(groups)
    return {'groups': len(groups), 'epochs': sum(sum(g[c] for c in STAGES) for g in groups),
            'share': {c: round(shares[c], 3) for c in STAGES}}


def summarise(nights, merge_gap, min_rem=0):
    allc = [c for n in nights for c in n['cycles_min']]
    first = [n['cycles_min'][0] for n in nights if n['cycles_min']]
    later = [c for n in nights for c in n['cycles_min'][1:]]
    people = {}
    for n in nights:
        people.setdefault(n['subject'], []).append(n)
    per_person_median = {s: statistics.median([c for n in ns for c in n['cycles_min']])
                         for s, ns in people.items() if any(n['cycles_min'] for n in ns)}
    per_person_share = [share([c for n in ns for c in n['cycles_min']]) for ns in people.values()
                        if any(n['cycles_min'] for n in ns)]
    pair_diff = []
    for ns in people.values():
        meds = [statistics.median(n['cycles_min']) for n in ns if len(n['cycles_min']) >= 2]
        if len(meds) == 2:
            pair_diff.append(abs(meds[0] - meds[1]))
    within_night_range = [max(n['cycles_min']) - min(n['cycles_min']) for n in nights if len(n['cycles_min']) >= 3]
    bands = {}
    for n in nights:
        bands.setdefault(age_band(n['age']), []).append(n)
    by_age = {}
    for b in sorted(bands):
        cs = [c for n in bands[b] for c in n['cycles_min']]
        by_age[b] = {'people': len({n['subject'] for n in bands[b]}), 'nights': len(bands[b]),
                     'cycles': len(cs), 'q1_median_q3': quartiles(cs), 'share_80_100': round(share(cs), 3),
                     'complete_cycles_per_night': round(statistics.mean(len(n['cycles_min']) for n in bands[b]), 2)}
    calc = {}
    for key in ('from_onset', 'from_lights_off_plus_15'):
        counts = {}
        for n in nights:
            for h in n['calculator'][key]:
                counts[h['stage']] = counts.get(h['stage'], 0) + 1
        inside = sum(v for k, v in counts.items() if k != 'after_night_end')
        by_n = {}
        for n in nights:
            for h in n['calculator'][key]:
                d = by_n.setdefault(str(h['cycles']), {})
                d[h['stage']] = d.get(h['stage'], 0) + 1
        calc[key] = {'counts': counts, 'inside_night': inside, 'by_cycles': by_n,
                     'after_night_end_but_asleep_again_by_cycles': {
                         str(c): sum(h['asleep_again'] for n in nights for h in n['calculator'][key] if h['cycles'] == c)
                         for c in (3, 4, 5, 6)},
                     'share_inside': {k: round(v / inside, 3) for k, v in counts.items() if k != 'after_night_end'}}
    calc['baseline_same_times_shifted_45min'] = baseline_share(nights)
    bins = {}
    for c in allc:
        b = min(int(c // 10) * 10, 200)
        bins[b] = bins.get(b, 0) + 1
    return {
        'merge_gap_min': merge_gap, 'min_rem_after_first_min': min_rem,
        'nights': len(nights), 'people': len(people),
        'age_min': min(n['age'] for n in nights), 'age_max': max(n['age'] for n in nights),
        'nights_with_no_complete_cycle': sum(not n['cycles_min'] for n in nights),
        'nights_asleep_at_lights_off': sum(n['asleep_at_lights_off'] for n in nights),
        'nights_with_sleep_after_end_rule': sum(n['sleep_after_night_end_within_12h'] for n in nights),
        'cycles': len(allc),
        'complete_cycles_per_night_mean': round(len(allc) / len(nights), 2),
        'q1_median_q3': quartiles(allc), 'min': min(allc), 'max': max(allc),
        'p10_p90': [round(x, 1) for x in statistics.quantiles(allc, n=10, method='inclusive')[::8]],
        'share_80_100_pooled': round(share(allc), 3),
        'share_80_100_mean_of_people': round(statistics.mean(per_person_share), 3),
        'share_under_80': round(sum(c < 80 for c in allc) / len(allc), 3),
        'share_over_100': round(sum(c > 100 for c in allc) / len(allc), 3),
        'share_70_120': round(share(allc, 70, 120), 3),
        'first_cycle': {'n': len(first), 'q1_median_q3': quartiles(first), 'share_80_100': round(share(first), 3)},
        'later_cycles': {'n': len(later), 'q1_median_q3': quartiles(later), 'share_80_100': round(share(later), 3)},
        'per_person_median': {'people': len(per_person_median), 'q1_median_q3': quartiles(list(per_person_median.values())),
                              'min': min(per_person_median.values()), 'max': max(per_person_median.values()),
                              'share_people_median_80_100': round(share(list(per_person_median.values())), 3)},
        'night_to_night_median_diff_min': {'people_with_two_nights_2plus_cycles': len(pair_diff),
                                           'q1_median_q3': quartiles(pair_diff),
                                           'share_over_15': round(sum(d > 15 for d in pair_diff) / len(pair_diff), 3)},
        'within_night_range_min': {'nights_with_3plus_cycles': len(within_night_range),
                                   'q1_median_q3': quartiles(within_night_range)},
        'deep_sleep_share_in_first_half_of_night': round(
            sum(n['deep_epochs_by_half'][0] for n in nights) / sum(sum(n['deep_epochs_by_half']) for n in nights), 3),
        'sleep_latency_min': quartiles([n['sleep_latency_min'] for n in nights]),
        'sleep_period_min': quartiles([n['sleep_period_min'] for n in nights]),
        'by_age': by_age,
        'histogram_10min': {f'{k}-{k + 9}' if k < 200 else '200+': v for k, v in sorted(bins.items())},
        'calculator': calc,
    }


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=os.path.join(here, 'data'))
    ap.add_argument('--out', default=os.path.join(here, 'results.json'))
    a = ap.parse_args()
    # main rule first: 15 min merge gap, later REM periods at least 5 min (Feinberg and Floyd)
    variants = [('main_gap15_minrem5', 15, 5), ('gap15_any_rem', 15, 0), ('gap30_minrem5', 30, 5)]
    result = {'dataset': 'Sleep-EDF Expanded 1.0.0, sleep-cassette hypnograms (PhysioNet, ODC-By 1.0)'}
    for name, g, m in variants:
        nights = analyse(a.data, g, m)
        result[name] = summarise(nights, g, m)
        if name == variants[0][0]:
            result['per_night'] = [{k: n[k] for k in ('file', 'subject', 'night', 'age', 'cycles_min')} for n in nights]
    with open(a.out, 'w') as f:
        json.dump(result, f, indent=1)
    s = result[variants[0][0]]
    print(json.dumps({k: v for k, v in s.items() if k not in ('histogram_10min',)}, indent=1))


if __name__ == '__main__':
    main()
