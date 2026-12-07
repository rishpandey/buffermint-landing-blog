// node --test editorial/png-vs-jpg-file-size/
import test from 'node:test'; import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { parse, median, byImage, smallestAt, wins } from './analyze.mjs';
const here = path.dirname(new URL(import.meta.url).pathname);
const csv = `# header
image,kind,width,height,channels,colours,variant,bytes,ssim,psnr
a,shot,10,10,3,50,png,100,1.00000,inf
a,shot,10,10,3,50,jpeg85,150,0.97000,30.1
b,shot,10,10,3,9000,png,300,1.00000,inf
b,shot,10,10,3,9000,jpeg85,120,0.99500,40.0
`;
test('parse skips comments and reads inf and numbers', () => {
  const r = parse(csv); assert.equal(r.length, 4); assert.equal(r[0].psnr, Infinity); assert.equal(r[1].bytes, 150); assert.equal(r[0].image, 'a');
});
test('median of odd and even lists', () => { assert.equal(median([3, 1, 2]), 2); assert.equal(median([4, 1, 2, 3]), 2.5); });
test('byImage groups variants and wins counts smaller files', () => {
  const imgs = byImage(parse(csv)); assert.equal(imgs.length, 2); assert.equal(imgs[0].pixels, 100);
  assert.equal(wins(imgs, 'png', 'jpeg85'), 1);
});
test('smallestAt respects the SSIM floor', () => {
  const [a, b] = byImage(parse(csv));
  assert.equal(smallestAt(a, 0.99), 'png'); // JPEG is under the floor, so the lossless PNG wins
  assert.equal(smallestAt(b, 0.99), 'jpeg85');
  assert.equal(smallestAt(a, 0.96), 'png'); // PNG is smaller anyway
});

test('OxiPNG rows replace png/png8 bytes only when smaller, keeping SSIM', () => {
  const extra = `image,kind,width,height,channels,colours,variant,bytes,ssim,psnr
a,shot,10,10,3,,png_oxipng,80,1.00000,inf
b,shot,10,10,3,,png_oxipng,400,1.00000,inf
`;
  const [a, b] = byImage([...parse(csv), ...parse(extra)]);
  assert.equal(a.v.png.bytes, 80); assert.equal(a.v.png_libpng.bytes, 100); assert.equal(a.v.png.ssim, 1);
  assert.equal(b.v.png.bytes, 300); assert.equal(a.colours, 50); assert.equal(a.v.png_oxipng, undefined);
});

test('a PNG-8 re-made for OxiPNG that differs from the scored one is refused', () => {
  const extra = `image,kind,width,height,channels,colours,variant,bytes,ssim,psnr
a,shot,10,10,3,50,png8,60,0.99900,50
a,shot,10,10,3,,png8_requant,61,,
`;
  assert.throws(() => byImage([...parse(csv), ...parse(extra)]), /not the file bench.mjs scored/);
  const ok = extra.replace('png8_requant,61', 'png8_requant,60');
  const [a] = byImage([...parse(csv), ...parse(ok)]); assert.equal(a.v.png8_requant, undefined); assert.equal(a.v.png8.bytes, 60);
});
test('a partial CSV (one ONLY= variant) prints without crashing', () => {
  const f = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'an-')), 'q.csv');
  fs.writeFileSync(f, '# h\nimage,kind,width,height,channels,colours,variant,bytes,ssim,psnr\na,shot,10,10,3,50,jpeg90,150,0.97,30\n');
  const r = spawnSync(process.execPath, [path.join(here, 'analyze.mjs'), f], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr); assert.match(r.stdout, /jpeg90/);
});
test('summary.txt is what analyze.mjs makes from the committed results (the post quotes it)', () => {
  const r = spawnSync(process.execPath, ['analyze.mjs', 'results.csv', 'results-q90.csv', 'results-oxipng.csv'], { cwd: here, encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(r.stdout, fs.readFileSync(path.join(here, 'summary.txt'), 'utf8'));
});
