#!/usr/bin/env python3
"""Encode each lossless master with H.264, HEVC, VP9 and AV1 and score it against the master.

  WORK=~/vbench python3 bench.py            # resumable: rows already in results.csv are skipped

Masters come from prepare.sh (Tears of Steel, CC-BY 3.0, 3 scenes x 5 s x 720p/1080p/1440p, 24 fps).
Each encode is scored with FFmpeg's XPSNR (perceptually weighted PSNR, dB) and SSIM against the master.
Outputs are Matroska; sizes are the video stream only (the sum of packet sizes from ffprobe, no container overhead).
Frames are aligned by index (setpts=N), so container timestamps (MP4 edit lists) cannot shift the comparison.
"""
import csv, os, re, subprocess, sys, time

WORK = os.path.expanduser(os.environ.get('WORK', '~/vbench'))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'results.csv')
SCENES = ['dialogue', 'street', 'action']
HEIGHTS = [720, 1080, 1440]
FPS, SECONDS = 24, 5

# (codec label, ffmpeg args before -crf value, list of quality values, container)
LADDERS = {
    'h264': (['-c:v', 'libx264', '-preset', 'medium', '-crf'], [20, 23, 26, 29, 32], 'mkv'),
    'hevc': (['-c:v', 'libx265', '-preset', 'medium', '-x265-params', 'log-level=error', '-crf'], [22, 25, 28, 31, 34], 'mkv'),
    'vp9': (['-c:v', 'libvpx-vp9', '-b:v', '0', '-deadline', 'good', '-cpu-used', '3', '-row-mt', '1', '-crf'], [24, 30, 36, 42, 48], 'mkv'),
    'av1': (['-c:v', 'libsvtav1', '-preset', '6', '-svtav1-params', 'verbosity=0', '-crf'], [24, 30, 36, 42, 48], 'mkv'),
}
# Our video compressor (buffermint.com/tools/files/video-compressor) asks the browser for
# width x height x (fps || 30) x bpp bits per second, bpp 0.035 / 0.07 / 0.12 (src/files/video-converter.html).
# We encode H.264 at those bitrates with x264 (two-pass ABR) as a stand-in for the browser's encoder.
OURS = {'low': 0.035, 'medium': 0.07, 'high': 0.12}
# Each encoder with nothing but its name: what `ffmpeg -i in -c:v <encoder> out` gives
# (x264 CRF 23, x265 CRF 28, libvpx-vp9 CRF 32, SVT-AV1 CRF 35 at preset 10, read from the encoders' own logs).
DEFAULTS = {
    'h264': (['-c:v', 'libx264'], 'mkv'),
    'hevc': (['-c:v', 'libx265', '-x265-params', 'log-level=error'], 'mkv'),
    'vp9': (['-c:v', 'libvpx-vp9'], 'mkv'),
    'av1': (['-c:v', 'libsvtav1', '-svtav1-params', 'verbosity=0'], 'mkv'),
}

FIELDS = ['scene', 'height', 'codec', 'mode', 'value', 'bytes', 'mb_per_min', 'kbps', 'xpsnr', 'ssim', 'encode_s']


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stderr[-2000:])
        raise SystemExit(f'failed: {" ".join(cmd)}')
    return r


def stream_bytes(path):
    # packet sizes of the video stream: what the codec produced, without container overhead
    r = run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=size', '-of', 'csv=p=0', path])
    return sum(int(x) for x in r.stdout.split() if x.strip())


def score(dist, ref):
    r = run(['nice', 'ffmpeg', '-hide_banner', '-nostats', '-i', dist, '-i', ref, '-lavfi',
             '[0:v]setpts=N/FRAME_RATE/TB,split[a][b];[1:v]setpts=N/FRAME_RATE/TB,split[c][d];[a][c]xpsnr;[b][d]ssim', '-f', 'null', '-'])
    x = re.search(r'XPSNR\s+y:\s*([\d.]+)\s+u:\s*([\d.]+)\s+v:\s*([\d.]+)', r.stderr)
    s = re.search(r'SSIM Y:([\d.]+).*All:([\d.]+)', r.stderr)
    if not x or not s:
        raise SystemExit('no metric in output:\n' + r.stderr[-1500:])
    # XPSNR luma, the component the metric's authors weight most; u/v kept out of the headline
    return float(x.group(1)), float(s.group(2))


def done_keys():
    if not os.path.exists(OUT):
        return set()
    with open(OUT) as f:
        return {(r['scene'], r['height'], r['codec'], r['mode'], r['value']) for r in csv.DictReader(f)}


def write(row):
    new = not os.path.exists(OUT) or os.path.getsize(OUT) == 0
    with open(OUT, 'a', newline='') as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def jobs():
    for scene in SCENES:
        for h in HEIGHTS:
            for codec, (args, values, ext) in LADDERS.items():
                for v in values:
                    yield scene, h, codec, 'crf', v, args + [str(v)], ext
            w = h * 16 // 9
            for name, bpp in OURS.items():
                kbps = round(w * h * 30 * bpp / 1000)
                yield scene, h, 'h264', 'ours-' + name, kbps, None, 'mkv'
            for codec, (args, ext) in DEFAULTS.items():
                yield scene, h, codec, 'default', 0, args, ext


def main():
    seen = done_keys()
    tmp = os.path.join(WORK, 'enc')
    os.makedirs(tmp, exist_ok=True)
    for scene, h, codec, mode, v, args, ext in jobs():
        if (scene, str(h), codec, mode, str(v)) in seen:
            continue
        ref = os.path.join(WORK, 'masters', f'{scene}-{h}.mkv')
        out = os.path.join(tmp, f'{scene}-{h}-{codec}-{mode}-{v}.{ext}')
        t = time.time()
        if args:
            run(['nice', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', ref, '-an', '-pix_fmt', 'yuv420p'] + args + [out])
        else:
            base = ['nice', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', ref, '-an', '-pix_fmt', 'yuv420p',
                    '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{v}k', '-passlogfile', out + '.log']
            run(base + ['-pass', '1', '-f', 'null', '-'])
            run(base + ['-pass', '2', out])
        enc = time.time() - t
        b = stream_bytes(out)
        xp, ss = score(out, ref)
        row = dict(scene=scene, height=h, codec=codec, mode=mode, value=v, bytes=b,
                   mb_per_min=round(b * 60 / SECONDS / 1e6, 2), kbps=round(b * 8 / SECONDS / 1000),
                   xpsnr=round(xp, 3), ssim=round(ss, 5), encode_s=round(enc, 1))
        write(row)
        print(row, flush=True)
        for f in os.listdir(tmp):
            if f.startswith(os.path.basename(out)):
                os.remove(os.path.join(tmp, f))


if __name__ == '__main__':
    main()
