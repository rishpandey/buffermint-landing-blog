// Summarise results.csv: per kind of image, sizes, how often PNG beats each JPEG, and quality of the lossy files.
// Usage: node analyze.mjs results.csv [more.csv ...] > summary.txt   (rows of every file are merged per image)
import fs from 'node:fs';

export const parse = (text) => {
  const lines = text.split('\n').filter((l) => l && !l.startsWith('#'));
  const head = lines.shift().split(',');
  return lines.map((l) => Object.fromEntries(l.split(',').map((v, i) => [head[i], /^-?[0-9.]+$/.test(v) ? Number(v) : v === 'inf' ? Infinity : v])));
};
export const median = (xs) => { const s = [...xs].sort((a, b) => a - b); const m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
// rows -> { image: { kind, colours, pixels, v: { variant: {bytes, ssim, psnr} } } }
export const byImage = (rows) => {
  const out = {};
  for (const r of rows) {
    const o = (out[r.image] ??= { image: r.image, kind: r.kind, colours: r.colours, pixels: r.width * r.height, v: {} });
    if (r.colours !== '' && r.colours !== undefined) o.colours = r.colours;
    o.v[r.variant] = { bytes: r.bytes, ssim: r.ssim, psnr: r.psnr };
  }
  // "png" and "png8" are the smaller of the libpng file and its OxiPNG re-optimisation (same pixels, same SSIM);
  // the libpng-only sizes stay as png_libpng and png8_libpng.
  for (const o of Object.values(out)) {
    if (o.v.png8_requant) {
      if (o.v.png8 && o.v.png8_requant.bytes !== o.v.png8.bytes) throw new Error(`${o.image}: the PNG-8 OxiPNG re-optimised (${o.v.png8_requant.bytes} B) is not the file bench.mjs scored (${o.v.png8.bytes} B)`);
      delete o.v.png8_requant;
    }
    for (const [k, ox] of [['png', 'png_oxipng'], ['png8', 'png8_oxipng']]) {
      if (!o.v[ox] || !o.v[k]) continue;
      o.v[k + '_libpng'] = o.v[k];
      o.v[k] = { ...o.v[k], bytes: Math.min(o.v[k].bytes, o.v[ox].bytes) };
      delete o.v[ox];
    }
  }
  return Object.values(out);
};
// smallest variant whose SSIM reaches the floor (lossless always does)
export const smallestAt = (img, floor, variants = Object.keys(img.v)) =>
  variants.filter((k) => img.v[k] && img.v[k].ssim >= floor).sort((a, b) => img.v[a].bytes - img.v[b].bytes)[0];
export const wins = (imgs, a, b) => imgs.filter((i) => i.v[a].bytes < i.v[b].bytes).length;

const main = (files) => {
  const text = files.map((f) => fs.readFileSync(f, 'utf8'));
  const imgs = byImage(text.flatMap(parse));
  const kinds = [...new Set(imgs.map((i) => i.kind))];
  const kb = (b) => (b / 1024).toFixed(0);
  const lines = [...text.map((t) => t.split('\n')[0]), ''];
  // only variants every image has (a lone ONLY= run gives partial rows)
  const variants = Object.keys(imgs[0].v).filter((v) => imgs.every((i) => i.v[v]));
  const has = (...vs) => vs.every((v) => variants.includes(v));
  for (const k of kinds) {
    const set = imgs.filter((i) => i.kind === k);
    lines.push(`## ${k} (${set.length} images, median ${(median(set.map((i) => i.pixels)) / 1e6).toFixed(2)} MP, colours ${Math.min(...set.map((i) => i.colours))}–${Math.max(...set.map((i) => i.colours))})`);
    lines.push('variant         median KB   median bytes/px  median SSIM  min SSIM   median PSNR  vs PNG (median ratio)');
    for (const v of variants) {
      const b = set.map((i) => i.v[v].bytes), s = set.map((i) => i.v[v].ssim), p = set.map((i) => i.v[v].psnr);
      lines.push(`${v.padEnd(15)} ${kb(median(b)).padStart(9)}   ${median(set.map((i) => i.v[v].bytes / i.pixels)).toFixed(3).padStart(15)}  ${median(s).toFixed(4).padStart(11)}  ${Math.min(...s).toFixed(4).padStart(8)}   ${String(median(p) === Infinity ? 'inf' : median(p).toFixed(1)).padStart(11)}  ${has('png') ? median(set.map((i) => i.v[v].bytes / i.v.png.bytes)).toFixed(3) : '-'}`);
    }
    for (const j of ['jpeg75', 'jpeg85', 'jpeg90', 'jpeg95', 'jpeg85_444', 'webp80'].filter((x) => has('png', x))) lines.push(`PNG smaller than ${j}: ${wins(set, 'png', j)} of ${set.length}`);
    if (has('png8', 'jpeg85', 'webp_lossless', 'png')) lines.push(`PNG-8 smaller than jpeg85: ${wins(set, 'png8', 'jpeg85')} of ${set.length}; WebP lossless smaller than PNG: ${wins(set, 'webp_lossless', 'png')} of ${set.length}`);
    for (const floor of [0.98, 0.99, 0.995]) {
      const pick = set.map((i) => smallestAt(i, floor, ['png', 'png8', 'jpeg75', 'jpeg85', 'jpeg90', 'jpeg95', 'jpeg85_444'].filter((x) => has(x))));
      const c = {}; pick.forEach((p) => { c[p] = (c[p] || 0) + 1; });
      lines.push(`smallest PNG/JPEG file with SSIM >= ${floor}: ${JSON.stringify(c)}`);
    }
    if (has('png', 'jpeg85', 'png8')) lines.push('per image: colours, PNG KB, JPEG85 KB, PNG/JPEG85, JPEG85 SSIM, PNG-8 SSIM');
    if (has('png', 'jpeg85', 'png8')) for (const i of set.sort((a, b) => a.colours - b.colours)) lines.push(`  ${i.image.padEnd(26)} ${String(i.colours).padStart(8)} ${kb(i.v.png.bytes).padStart(7)} ${kb(i.v.jpeg85.bytes).padStart(7)} ${(i.v.png.bytes / i.v.jpeg85.bytes).toFixed(2).padStart(6)} ${i.v.jpeg85.ssim.toFixed(4)} ${i.v.png8.ssim.toFixed(4)}`);
    lines.push('');
  }
  // size ratios per image (min / median / max), the numbers the post quotes
  lines.push('## size ratios per image (min / median / max)');
  const pairs = [['png', 'jpeg85'], ['png', 'jpeg90'], ['png', 'jpeg95'], ['png8', 'jpeg75'], ['png8', 'jpeg85'], ['webp_lossless', 'png'], ['webp_lossless', 'png8'], ['webp80', 'jpeg85']];
  for (const k of kinds) {
    const set = imgs.filter((i) => i.kind === k);
    lines.push(`${k}: ` + pairs.filter(([a, b]) => has(a, b)).map(([a, b]) => {
      const r = set.map((i) => i.v[a].bytes / i.v[b].bytes);
      return `${a}/${b} ${Math.min(...r).toFixed(2)}/${median(r).toFixed(2)}/${Math.max(...r).toFixed(2)}, ${a}<${b} ${r.filter((x) => x < 1).length}`;
    }).join('; '));
  }
  lines.push('');
  // the colour-count rule across the 40-image corpus (2x screenshots kept apart)
  const core = imgs.filter((i) => i.kind !== 'shot2x').sort((a, b) => a.colours - b.colours);
  if (has('png', 'jpeg85')) lines.push('## colour count vs PNG beating JPEG q85 (40 images, sorted by distinct colours)');
  if (has('png', 'jpeg85')) lines.push(core.map((i) => `${i.colours}:${i.v.png.bytes < i.v.jpeg85.bytes ? 'P' : 'J'}`).join(' '));
  process.stdout.write(lines.join('\n') + '\n');
};
if (process.argv[1] && import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2));
