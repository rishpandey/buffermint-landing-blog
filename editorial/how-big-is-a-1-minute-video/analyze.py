#!/usr/bin/env python3
"""Turn results.csv into the tables in the post (summary.txt).

  python3 analyze.py

"Same quality" = the quality x264 reaches at CRF 23 (FFmpeg's default for H.264) on the same scene and resolution.
For every other codec we find the size that reaches that score by interpolating between the two ladder points
around it (log of size against the score, which is close to a straight line over a few CRF steps).
We do it twice, once on XPSNR and once on SSIM, and report both; their per-resolution means agree on the order of codecs
(per scene they don't always: see the per-scene lines).
A minute of video = the three 5-second scenes weighted equally (20 s of each), so a minute's size is their mean.
"""
import csv, math, os, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CODECS = ['h264', 'hevc', 'vp9', 'av1']
NAMES = {'h264': 'H.264 (x264)', 'hevc': 'HEVC (x265)', 'vp9': 'VP9 (libvpx)', 'av1': 'AV1 (SVT-AV1)'}


def load(path=os.path.join(HERE, 'results.csv')):
    with open(path) as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ('height', 'value', 'bytes'):
            r[k] = int(r[k])
        for k in ('mb_per_min', 'xpsnr', 'ssim'):
            r[k] = float(r[k])
    return rows


def size_at(points, target):
    """points: [(score, mb)], score rising with size. Returns MB at target score, or None if outside the ladder."""
    pts = sorted(points)
    for (s0, m0), (s1, m1) in zip(pts, pts[1:]):
        if s0 <= target <= s1:
            if s1 == s0:
                return m0
            t = (target - s0) / (s1 - s0)
            return math.exp(math.log(m0) + t * (math.log(m1) - math.log(m0)))
    return None


def matched(rows, metric):
    """{(scene, height): {codec: mb_per_min}} at the x264 CRF 23 score."""
    by = defaultdict(lambda: defaultdict(list))
    ref = {}
    for r in rows:
        if r['mode'] != 'crf':
            continue
        key = (r['scene'], r['height'])
        by[key][r['codec']].append((r[metric], r['mb_per_min']))
        if r['codec'] == 'h264' and r['value'] == 23:
            ref[key] = r[metric]
    out = {}
    for key, codecs in by.items():
        if key not in ref:
            continue
        out[key] = {c: size_at(p, ref[key]) for c, p in codecs.items()}
    return out


def report(rows):
    lines = []
    scenes = sorted({r['scene'] for r in rows})
    heights = sorted({r['height'] for r in rows})
    for metric in ('xpsnr', 'ssim'):
        m = matched(rows, metric)
        lines.append(f'## MB per minute at the quality of x264 CRF 23, matched on {metric}')
        lines.append('height | ' + ' | '.join(NAMES[c] for c in CODECS) + ' | saving vs H.264')
        for h in heights:
            cells, means = [], {}
            for c in CODECS:
                vals = [m.get((s, h), {}).get(c) for s in scenes]
                if all(v is not None for v in vals):
                    means[c] = st.mean(vals)
                    cells.append(f'{means[c]:.1f} ({min(vals):.1f}-{max(vals):.1f})')
                else:
                    cells.append('n/a')
            sav = ', '.join(f'{c} {100 * (1 - means[c] / means["h264"]):.0f}%' for c in CODECS[1:] if c in means and 'h264' in means)
            lines.append(f'{h}p | ' + ' | '.join(cells) + ' | ' + sav)
        # per-scene savings, to show the spread
        lines.append('per scene saving vs H.264 (' + metric + '):')
        for h in heights:
            for s in scenes:
                d = m.get((s, h), {})
                if d.get('h264'):
                    lines.append(f'  {h}p {s}: ' + ', '.join(f'{c} {100 * (1 - d[c] / d["h264"]):.0f}%' for c in CODECS[1:] if d.get(c)))
        lines.append('')
    lines.append('## Each encoder at its own defaults (MB per minute, mean of scenes; XPSNR dB; SSIM)')
    for h in heights:
        for c in CODECS:
            rs = [r for r in rows if r['mode'] == 'default' and r['codec'] == c and r['height'] == h]
            if len(rs) == len(scenes):
                lines.append(f'{h}p {NAMES[c]}: {st.mean(r["mb_per_min"] for r in rs):.1f} MB/min, '
                             f'XPSNR {st.mean(r["xpsnr"] for r in rs):.2f}, SSIM {st.mean(r["ssim"] for r in rs):.4f}')
    lines.append('')
    lines.append('## Our compressor\'s bitrates (x264 two-pass at that bitrate) vs x264 CRF 23')
    for h in heights:
        ref = [r for r in rows if r['mode'] == 'crf' and r['codec'] == 'h264' and r['value'] == 23 and r['height'] == h]
        if len(ref) == len(scenes):
            lines.append(f'{h}p x264 CRF 23: {st.mean(r["mb_per_min"] for r in ref):.1f} MB/min, XPSNR {st.mean(r["xpsnr"] for r in ref):.2f}, SSIM {st.mean(r["ssim"] for r in ref):.4f}')
        for q in ('low', 'medium', 'high'):
            rs = [r for r in rows if r['mode'] == 'ours-' + q and r['height'] == h]
            if len(rs) == len(scenes):
                lines.append(f'{h}p ours {q} ({rs[0]["value"]} kbps asked): {st.mean(r["mb_per_min"] for r in rs):.1f} MB/min, '
                             f'XPSNR {st.mean(r["xpsnr"] for r in rs):.2f}, SSIM {st.mean(r["ssim"] for r in rs):.4f}')
    lines.append('')
    lines.append('## H.264 CRF ladder, MB per minute (mean of scenes)')
    for h in heights:
        cells = []
        for v in sorted({r['value'] for r in rows if r['codec'] == 'h264' and r['mode'] == 'crf'}):
            rs = [r for r in rows if r['mode'] == 'crf' and r['codec'] == 'h264' and r['value'] == v and r['height'] == h]
            if len(rs) == len(scenes):
                cells.append(f'CRF {v}: {st.mean(r["mb_per_min"] for r in rs):.1f}')
        lines.append(f'{h}p ' + ', '.join(cells))
    lines.append('')
    lines.append('## Encode time per 5 s clip at each codec\'s CRF ladder midpoint (different quality levels; s, mean of scenes; shared busy server, order only)')
    for h in heights:
        cells = []
        for c in CODECS:
            vals = sorted({r['value'] for r in rows if r['codec'] == c and r['mode'] == 'crf'})
            if not vals:
                continue
            mid = vals[len(vals) // 2]
            rs = [r for r in rows if r['mode'] == 'crf' and r['codec'] == c and r['value'] == mid and r['height'] == h]
            if len(rs) == len(scenes):
                cells.append(f'{NAMES[c]} CRF {mid}: {st.mean(float(r["encode_s"]) for r in rs):.0f} s')
        lines.append(f'{h}p ' + ', '.join(cells))
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    text = report(load())
    open(os.path.join(HERE, 'summary.txt'), 'w').write(text)
    print(text)
