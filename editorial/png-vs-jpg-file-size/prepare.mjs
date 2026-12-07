// Build the 40-image corpus (plus 10 screenshots at 2x) as 8-bit lossless PNG masters.
// Usage: node prepare.mjs <node_modules-with-sharp> <rawdir> <outdir>
//   photos:      10 Tears of Steel frames (CC-BY 3.0, Blender Foundation), 16-bit TIFF from media.xiph.org, centre crop to 3:2 at native resolution
//   screenshots: 10 pages at 1440x900, DPR 1 (and the same 10 at DPR 2 as an extra set), from screenshots.mjs
//   graphics:    5 public-domain flag SVGs from Wikimedia Commons, the BufferMint logo, 4 charts and diagrams drawn here; rendered 1200 px wide on white
//   scans:       10 uncompressed public-domain TIFF scans from Wikimedia Commons (scans.json), longest side capped at 3300 px (300 dpi Letter)
import { createRequire } from 'node:module';
import fs from 'node:fs'; import path from 'node:path';
const [modules, raw, out] = process.argv.slice(2);
const sharp = createRequire(path.join(modules, 'x.js'))('sharp');
sharp.cache(false); sharp.concurrency(2);
fs.mkdirSync(out, { recursive: true });
const save = (img, name, gray = false) => (gray ? img.toColourspace('b-w') : img.toColourspace('srgb').removeAlpha())
  .png({ compressionLevel: 1 }).toFile(path.join(out, name + '.png')).then(() => console.log(name));

// photos
for (const f of fs.readdirSync(path.join(raw, 'photos')).filter((x) => x.endsWith('.tif')).sort().slice(0, 10)) {
  const src = path.join(raw, 'photos', f);
  const { width, height } = await sharp(src).metadata();
  const w = Math.round(height * 1.5);
  await save(sharp(src).extract({ left: Math.round((width - w) / 2), top: 0, width: w, height }), 'photo-' + f.match(/\d+/)[0]);
}
// screenshots
for (const f of fs.readdirSync(path.join(raw, 'shots')).sort()) {
  const [name, dpr] = f.replace('.png', '').split('@');
  await save(sharp(path.join(raw, 'shots', f)), (dpr === '1x' ? 'shot-' : 'shot2x-') + name);
}
// graphics
const font = 'font-family="DejaVu Sans, sans-serif"';
const bar = () => { const v = [42, 30, 36, 26, 18]; const l = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'];
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="750"><rect width="1200" height="750" fill="#fff"/><text x="60" y="60" ${font} font-size="34" fill="#111">Weekly sign-ups</text>${v.map((x, i) => `<rect x="${120 + i * 200}" y="${650 - x * 12}" width="120" height="${x * 12}" fill="#0f766e"/><text x="${180 + i * 200}" y="${635 - x * 12}" ${font} font-size="26" text-anchor="middle">${x}</text><text x="${180 + i * 200}" y="695" ${font} font-size="26" text-anchor="middle" fill="#444">${l[i]}</text>`).join('')}<line x1="90" y1="650" x2="1140" y2="650" stroke="#999" stroke-width="2"/></svg>`; };
const line = () => { const pts = [5, 9, 7, 14, 12, 20, 18, 25, 24, 31]; const p = pts.map((y, i) => `${100 + i * 110},${650 - y * 18}`).join(' ');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="750"><rect width="1200" height="750" fill="#fff"/>${[0, 1, 2, 3, 4].map((i) => `<line x1="80" x2="1140" y1="${650 - i * 140}" y2="${650 - i * 140}" stroke="#e5e7eb" stroke-width="2"/><text x="70" y="${658 - i * 140}" ${font} font-size="22" text-anchor="end" fill="#666">${i * 8}</text>`).join('')}<polyline points="${p}" fill="none" stroke="#2563eb" stroke-width="6"/><polyline points="${pts.map((y, i) => `${100 + i * 110},${650 - y * 11}`).join(' ')}" fill="none" stroke="#f97316" stroke-width="6" stroke-dasharray="14 10"/><text x="100" y="60" ${font} font-size="32">Revenue vs. costs (k)</text></svg>`; };
const pie = () => { const v = [45, 25, 18, 12], c = ['#0f766e', '#f59e0b', '#6366f1', '#ef4444']; let a = -Math.PI / 2; const cx = 420, cy = 390, r = 290;
  const seg = v.map((x, i) => { const b = a + x / 100 * 2 * Math.PI; const d = `M${cx},${cy} L${cx + r * Math.cos(a)},${cy + r * Math.sin(a)} A${r},${r} 0 ${x > 50 ? 1 : 0} 1 ${cx + r * Math.cos(b)},${cy + r * Math.sin(b)} Z`; a = b; return `<path d="${d}" fill="${c[i]}"/><rect x="800" y="${220 + i * 80}" width="40" height="40" fill="${c[i]}"/><text x="860" y="${252 + i * 80}" ${font} font-size="30">${['Direct', 'Search', 'Social', 'Email'][i]} ${x}%</text>`; }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="780"><rect width="1200" height="780" fill="#fff"/>${seg}</svg>`; };
const flow = () => { const box = (x, y, t, f) => `<rect x="${x}" y="${y}" width="260" height="110" rx="16" fill="${f}" stroke="#111" stroke-width="3"/><text x="${x + 130}" y="${y + 65}" ${font} font-size="28" text-anchor="middle">${t}</text>`;
  const arrow = (x1, y1, x2, y2) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#111" stroke-width="4" marker-end="url(#a)"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700"><defs><marker id="a" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z"/></marker></defs><rect width="1200" height="700" fill="#fff"/>${box(60, 120, 'Upload', '#dbeafe')}${box(470, 120, 'Resize', '#fef3c7')}${box(880, 120, 'Encode', '#dcfce7')}${box(470, 450, 'Store', '#fce7f3')}${arrow(320, 175, 465, 175)}${arrow(730, 175, 875, 175)}${arrow(1010, 230, 735, 480)}<text x="600" y="660" ${font} font-size="24" text-anchor="middle" fill="#555">Figure 1. Image pipeline</text></svg>`; };
const svgs = [...fs.readdirSync(path.join(raw, 'graphics')).filter((x) => x.endsWith('.svg')).sort().map((f) => ['graphic-' + f.replace(/^Flag_of_|\.svg$/g, '').toLowerCase(), fs.readFileSync(path.join(raw, 'graphics', f))]),
  ['graphic-logo', fs.readFileSync('/srv/buffermint/buffermint-brand/assets/logos/logo.svg')],
  ['graphic-bar-chart', Buffer.from(bar())], ['graphic-line-chart', Buffer.from(line())], ['graphic-pie-chart', Buffer.from(pie())], ['graphic-diagram', Buffer.from(flow())]];
for (const [name, buf] of svgs) {
  const meta = await sharp(buf).metadata();
  await save(sharp(buf, { density: Math.max(1, 72 * 1200 / meta.width) }).resize({ width: 1200 }).flatten({ background: '#ffffff' }), name);
}
// scans
const scans = JSON.parse(fs.readFileSync(new URL('./scans.json', import.meta.url)));
for (let i = 0; i < scans.length; i++) {
  const src = path.join(raw, 'scans', `scan${i}.tif`);
  const meta = await sharp(src).metadata();
  const img = sharp(src).resize({ width: 3300, height: 3300, fit: 'inside', withoutEnlargement: true });
  await save(img, `scan-${i}`, meta.channels === 1);
}
