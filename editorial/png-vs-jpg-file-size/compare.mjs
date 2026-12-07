// Draw the post's crop comparison: one patch of a screenshot as lossless PNG, 256-colour PNG and JPEG q85, enlarged 3x.
// Usage: node compare.mjs <node_modules-with-sharp> <master.png> <left> <top> <out.png>
import { createRequire } from 'node:module';
import path from 'node:path';
const [modules, src, left, top, out] = process.argv.slice(2);
const sharp = createRequire(path.join(modules, 'x.js'))('sharp');
const W = 240, H = 90, Z = 3, PAD = 12, LABEL = 34;
const crop = (buf) => sharp(buf).extract({ left: +left, top: +top, width: W, height: H }).resize(W * Z, H * Z, { kernel: 'nearest' }).png().toBuffer();
const master = await sharp(src).png().toBuffer();
const png8 = await sharp(src).png({ palette: true, colours: 256, quality: 100, effort: 10, dither: 1 }).toBuffer();
const jpeg = await sharp(src).jpeg({ quality: 85, mozjpeg: true }).toBuffer();
const panels = [['PNG (lossless)', await crop(master)], ['PNG, 256 colours', await crop(await sharp(png8).png().toBuffer())], ['JPEG, quality 85', await crop(await sharp(jpeg).png().toBuffer())]];
const pw = W * Z, ph = H * Z + LABEL;
const label = (t) => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${pw}" height="${LABEL}"><text x="4" y="24" font-family="DejaVu Sans, sans-serif" font-size="20" fill="#111">${t}</text></svg>`);
await sharp({ create: { width: pw, height: ph * 3 + PAD * 2, channels: 3, background: '#ffffff' } })
  .composite(panels.flatMap(([t, img], i) => [{ input: label(t), left: 0, top: i * (ph + PAD) }, { input: img, left: 0, top: i * (ph + PAD) + LABEL }]))
  .png({ compressionLevel: 9 }).toFile(out); // lossless, so the figure shows each panel's pixels as they are
console.log(out);
