// node --test editorial/png-vs-jpg-file-size/
import test from 'node:test'; import assert from 'node:assert/strict';
import { parse, median, byImage, smallestAt, wins } from './analyze.mjs';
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
