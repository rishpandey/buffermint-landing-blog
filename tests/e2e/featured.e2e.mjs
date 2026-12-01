// Featured posts on /articles at desktop and phone size: the featured section lists featured.json's posts in order,
// each card shows its cover, title, a description (2026 posts carry seo_description, not excerpt) and its date, and nothing runs off the screen. Run through bin/one-chrome (tests/featured.test.mjs does that).
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync, existsSync, statSync } from 'node:fs';
import { join, extname } from 'node:path';
import { chromium } from 'playwright-core';
import { build } from '../helpers.mjs';

const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const server = createServer((req, res) => {
  let path = join(build, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (existsSync(path) && statSync(path).isDirectory()) path = join(path, 'index.html');
  if (!existsSync(path)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[extname(path)] || 'application/octet-stream' });
  res.end(readFileSync(path));
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const origin = `http://127.0.0.1:${server.address().port}`;

const feed = JSON.parse(readFileSync(join(build, 'featured.json'), 'utf8'));
const expected = feed.map((p) => p.title);
assert.ok(expected.length > 0, 'featured.json lists posts');

const sizes = {
  desktop: { viewport: { width: 1280, height: 800 } },
  phone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
};
const browser = await chromium.launch();
try {
  for (const [size, options] of Object.entries(sizes)) {
    const context = await browser.newContext(options);
    await context.route('**/*', (r) => (r.request().url().startsWith(origin) ? r.continue() : r.abort()));
    const page = await context.newPage();
    await page.goto(origin + '/articles');
    await page.getByRole('heading', { name: 'Featured Articles' }).waitFor();
    const cards = page.locator('.card-row');
    assert.equal(await cards.count(), expected.length, `${size}: one card per featured post`);
    for (let i = 0; i < expected.length; i++) {
      const card = cards.nth(i);
      await card.scrollIntoViewIfNeeded();
      assert.equal((await card.locator('h3').innerText()).trim(), expected[i], `${size}: card ${i + 1} in order`);
      const text = (await card.locator('.card-body p').innerText()).trim();
      assert.ok(text.length > 40, `${size} ${expected[i]}: has a description`);
      const date = await card.locator('time').getAttribute('datetime');
      assert.equal(date, feed[i].iso_date, `${size} ${expected[i]}: shows its date`);
      const img = card.locator('.feature-cover img');
      await img.evaluate((el) => el.decode());
      const box = await card.evaluate((el) => { const b = el.getBoundingClientRect(); return { left: b.left, right: b.right, vw: innerWidth }; });
      assert.ok(box.left >= -1 && box.right <= box.vw + 1, `${size} ${expected[i]}: card stays on screen`);
    }
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    assert.ok(overflow <= 1, `${size}: no sideways scroll (${overflow}px)`);
    if (process.env.FEATURED_SHOTS) await page.screenshot({ path: `${process.env.FEATURED_SHOTS}/articles-${size}.png`, fullPage: false });
    await context.close();
  }
} finally {
  await browser.close();
  server.close();
}
console.log('featured e2e ok');
