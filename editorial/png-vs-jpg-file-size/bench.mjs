// Encode every master in <masters> as PNG, PNG-8, JPEG and WebP; score each against the master with FFmpeg SSIM and PSNR.
// Usage: node bench.mjs <node_modules-with-sharp> <masters> <results.csv>   (ONLY=jpeg90,png runs just those variants)
// Encoders: sharp (libvips, libpng, mozjpeg, libwebp, libimagequant; versions printed into the CSV header line).
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const [modules, dir, out] = process.argv.slice(2);
const sharp = createRequire(path.join(modules, 'x.js'))('sharp');
sharp.cache(false); sharp.concurrency(2);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pngbench-'));

// The variants. "png" is the smaller of two lossless libpng runs (zlib level 9, with and without adaptive row filters),
// the two choices an optimiser such as oxipng searches between first.
export const VARIANTS = {
  png: null,
  png8: (s) => s.png({ palette: true, colours: 256, quality: 100, effort: 10, dither: 1, compressionLevel: 9 }),
  jpeg75: (s) => s.jpeg({ quality: 75, mozjpeg: true }),
  jpeg85: (s) => s.jpeg({ quality: 85, mozjpeg: true }),
  jpeg90: (s) => s.jpeg({ quality: 90, mozjpeg: true }), // the default of our PNG to JPG converter (quality 0.9)
  jpeg95: (s) => s.jpeg({ quality: 95, mozjpeg: true }),
  jpeg85_444: (s) => s.jpeg({ quality: 85, mozjpeg: true, chromaSubsampling: '4:4:4' }),
  webp_lossless: (s) => s.webp({ lossless: true, effort: 6 }),
  webp80: (s) => s.webp({ quality: 80, effort: 6 }),
};

const score = (ref, test) => {
  const r = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-i', ref, '-i', test, '-filter_complex',
    '[0:v]split[a][b];[1:v]split[c][d];[a][c]ssim;[b][d]psnr', '-f', 'null', '-'], { encoding: 'utf8' });
  const s = r.stderr.match(/SSIM .*All:([0-9.]+)/), p = r.stderr.match(/PSNR .*average:([0-9.inf]+)/);
  if (!s || !p) throw new Error(`no score for ${test}: ${r.stderr.slice(-400)}`);
  return { ssim: Number(s[1]), psnr: p[1] === 'inf' ? Infinity : Number(p[1]) };
};
const colours = async (file) => {
  const { data, info } = await sharp(file).raw().toBuffer({ resolveWithObject: true });
  const set = new Set(); const c = info.channels;
  // 1 = grey, 2 = grey + alpha (alpha ignored), 3/4 = RGB(A) (alpha ignored)
  for (let i = 0; i < data.length; i += c) set.add(c <= 2 ? data[i] : (data[i] << 16) | (data[i + 1] << 8) | data[i + 2]);
  return set.size;
};

const v = sharp.versions;
const head = `# sharp ${v.sharp} libvips ${v.vips} libpng ${v.png} zlib-ng ${v['zlib-ng']} mozjpeg ${v.mozjpeg} libwebp ${v.webp} libimagequant ${v.imagequant}; ffmpeg ssim/psnr; ${new Date().toISOString()}\n`;
const rows = ['image,kind,width,height,channels,colours,variant,bytes,ssim,psnr'];
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.png')).sort()) {
  const src = path.join(dir, f), name = f.replace('.png', ''), kind = name.split('-')[0];
  const meta = await sharp(src).metadata();
  const base = [name, kind, meta.width, meta.height, meta.channels, await colours(src)];
  const only = process.env.ONLY ? process.env.ONLY.split(',') : null;
  for (const [variant, enc] of Object.entries(VARIANTS).filter(([k]) => !only || only.includes(k))) {
    let bytes;
    const file = path.join(tmp, `${variant}.out`);
    if (variant === 'png') {
      const a = await sharp(src).png({ compressionLevel: 9, adaptiveFiltering: true }).toBuffer();
      const b = await sharp(src).png({ compressionLevel: 9, adaptiveFiltering: false }).toBuffer();
      fs.writeFileSync(file, a.length <= b.length ? a : b); bytes = Math.min(a.length, b.length);
    } else { await enc(sharp(src)).toFile(file); bytes = fs.statSync(file).size; }
    const dec = path.join(tmp, 'dec.png');
    await sharp(file).png({ compressionLevel: 1 }).toFile(dec);
    const { ssim, psnr } = score(src, dec);
    rows.push([...base, variant, bytes, ssim.toFixed(5), psnr === Infinity ? 'inf' : psnr.toFixed(2)].join(','));
  }
  console.log(name);
}
fs.writeFileSync(out, head + rows.join('\n') + '\n');
fs.rmSync(tmp, { recursive: true, force: true });
