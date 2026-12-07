// Re-optimise each lossless PNG and 256-colour PNG with OxiPNG, the build our free image tools run in the browser
// (jSquash oxipng 2.3.0 WebAssembly, level 2 as in buffermint-tools src/assets/codecs-worker.js). Lossless, so SSIM stays 1
// for png_oxipng; png8_oxipng re-optimises a PNG-8 made with bench.mjs's settings; its png8_requant row (that file's size) must equal bench's png8 size,
// which analyze.mjs checks, so the SSIM it copies from the png8 row belongs to the same pixels.
// Usage: node oxipng.mjs <node_modules-with-sharp> <buffermint-tools/src/assets/vendor/jsquash/oxipng-2.3.0> <masters> <out.csv>
import { createRequire } from 'node:module';
import fs from 'node:fs'; import path from 'node:path';
const [modules, oxi, dir, out] = process.argv.slice(2);
const sharp = createRequire(path.join(modules, 'x.js'))('sharp');
sharp.cache(false);
const m = await import(path.resolve(oxi, 'squoosh_oxipng.js'));
await m.default(fs.readFileSync(path.join(oxi, 'squoosh_oxipng_bg.wasm')));
const rows = ['image,kind,width,height,channels,colours,variant,bytes,ssim,psnr'];
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.png')).sort()) {
  const src = path.join(dir, f), name = f.replace('.png', ''), kind = name.split('-')[0];
  const meta = await sharp(src).metadata();
  const full = m.optimise(new Uint8Array(fs.readFileSync(src)), 2, false, false);
  const pal = await sharp(src).png({ palette: true, colours: 256, quality: 100, effort: 10, dither: 1, compressionLevel: 9 }).toBuffer();
  const palOpt = m.optimise(new Uint8Array(pal), 2, false, false);
  // colours left blank: analyze.mjs keeps the value from results.csv
  rows.push([name, kind, meta.width, meta.height, meta.channels, '', 'png_oxipng', full.length, '1.00000', 'inf'].join(','));
  rows.push([name, kind, meta.width, meta.height, meta.channels, '', 'png8_oxipng', Math.min(palOpt.length, pal.length), '', ''].join(','));
  // the PNG-8 re-made here must be the same file bench.mjs scored (same settings, deterministic); analyze.mjs refuses a mismatch
  rows.push([name, kind, meta.width, meta.height, meta.channels, '', 'png8_requant', pal.length, '', ''].join(','));
  console.log(name, full.length, palOpt.length);
}
fs.writeFileSync(out, `# jSquash oxipng 2.3.0 (wasm, from buffermint-tools), level 2; ${new Date().toISOString()}\n` + rows.join('\n') + '\n');
