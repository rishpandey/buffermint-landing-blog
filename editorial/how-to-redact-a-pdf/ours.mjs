// Redact the test letter with buffermint.com's Redact PDF tool the way a user does: open the page in Chromium, choose
// the file, type the name, tick Emails and Long numbers, press Redact matches, then Apply redactions, and download.
// Usage: node ours.mjs <corpus dir> <out dir>   (needs the playwright package; run it under bin/one-chrome)
// Writes <out>/11-buffermint-redact-pdf.pdf and <out>/ours.json (the status lines the page showed).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { oursProblem } from './ours-check.mjs';

let pw;
try { pw = await import(createRequire(path.join(process.cwd(), 'noop.js')).resolve('playwright')); } catch { pw = await import('playwright'); }
const chromium = pw.chromium || pw.default.chromium;

const [corpus, out] = process.argv.slice(2);
const URL = process.env.TOOL_URL || 'https://buffermint.com/tools/pdf/redact-pdf/';
const sec = JSON.parse(fs.readFileSync(path.join(corpus, 'secrets.json'), 'utf8'));
const outFile = path.join(out, '11-buffermint-redact-pdf.pdf');
fs.rmSync(outFile, { force: true });
const browser = await chromium.launch();
const log = { url: URL, date: new Date().toISOString() };
try {
  const page = await (await browser.newContext({ acceptDownloads: true })).newPage();
  await page.goto(URL, { waitUntil: 'load' });
  await page.setInputFiles('input[type=file]', path.join(corpus, 'original.pdf'));
  await page.waitForFunction(() => /find text to redact/i.test(document.querySelector('#st')?.textContent || ''), null, { timeout: 120000 });
  await page.fill('#q', sec.name);
  await page.check('#fEmail');
  await page.check('#fNum');
  await page.click('#find');
  log.find = (await page.textContent('#st')).trim();
  log.boxes = await page.evaluate(() => window.BM_redact.boxes().length);
  await page.click('#go');
  await page.waitForSelector('#dl', { state: 'visible', timeout: 300000 });
  const [d] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
  await d.saveAs(outFile);
  log.done = (await page.textContent('#st')).trim();
} catch (e) {
  log.error = String(e.message).split('\n')[0];
}
await browser.close();
fs.writeFileSync(path.join(out, 'ours.json'), JSON.stringify(log, null, 1));
console.log(log);
const problem = oursProblem(log, fs.existsSync(outFile));
if (problem) { console.error(`ours.mjs: ${problem}`); process.exitCode = 1; }
