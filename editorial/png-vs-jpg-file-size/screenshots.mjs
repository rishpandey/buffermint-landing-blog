// Screenshot 10 text-heavy public pages at 1440x900, device pixel ratio 1 and 2, for the PNG vs JPG corpus.
// Usage: /srv/buffermint/bin/one-chrome node screenshots.mjs <node_modules-with-playwright> <outdir>
import { createRequire } from 'node:module';
import path from 'node:path'; import fs from 'node:fs';
const [modules, out] = process.argv.slice(2);
const { chromium } = createRequire(path.join(modules, 'x.js'))('playwright');
export const PAGES = [
  ['tools-index', 'https://buffermint.com/tools/'],
  ['article', 'https://buffermint.com/articles/compress-pdf-to-100kb'],
  ['wikipedia-png', 'https://en.wikipedia.org/wiki/PNG'],
  ['mdn-image-types', 'https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types'],
  ['rfc-text', 'https://www.rfc-editor.org/rfc/rfc2083.txt'],
  ['github-readme', 'https://github.com/mozilla/mozjpeg'],
  ['hn-front', 'https://news.ycombinator.com/'],
  ['python-docs', 'https://docs.python.org/3/library/zlib.html'],
  ['wikipedia-table', 'https://en.wikipedia.org/wiki/List_of_file_formats'],
  ['github-code', 'https://github.com/libvips/libvips/blob/master/libvips/foreign/vips2jpeg.c'],
];
fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch();
for (const dpr of [1, 2]) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: dpr, colorScheme: 'light' });
  for (const [name, url] of PAGES) {
    const page = await ctx.newPage();
    // a page that didn't load would go into the corpus as a blank or half page, so a failed load stops the run
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(async (e) => { console.error(name, e.message); await browser.close(); process.exit(1); });
    await page.waitForTimeout(1500);
    await page.screenshot({ path: path.join(out, `${name}@${dpr}x.png`) });
    console.log(dpr, name, url);
    await page.close();
  }
  await ctx.close();
}
await browser.close();
