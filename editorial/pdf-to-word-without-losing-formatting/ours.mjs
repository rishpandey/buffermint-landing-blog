// Convert every corpus PDF with buffermint.com's PDF to Word tool ("Editable text" mode), the way a user does:
// open the page in Chromium, choose the file, press Convert, download the .docx.
// Usage: node ours.mjs <corpus dir> <out dir>   (needs the playwright package; run it under bin/one-chrome)
// Writes <out>/buffermint/<name>.docx and adds buffermint/<name> seconds to <out>/times.json.
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const [corpus, out] = process.argv.slice(2);
const URL = process.env.TOOL_URL || 'https://buffermint.com/tools/pdf/pdf-to-word/';
const man = JSON.parse(fs.readFileSync(path.join(corpus, 'manifest.json'), 'utf8'));
const jobs = [];
for (const m of man) {
  jobs.push([m.name, path.join(corpus, m.name + '.pdf')]);
  if (m.kind === 'scan') jobs.push([m.name + '-ocr', path.join(out, 'ocr', m.name + '-ocr.pdf')]);
}
fs.mkdirSync(path.join(out, 'buffermint'), { recursive: true });
const tp = path.join(out, 'times.json');
const times = fs.existsSync(tp) ? JSON.parse(fs.readFileSync(tp, 'utf8')) : {};
const browser = await chromium.launch();
const ctx = await browser.newContext({ acceptDownloads: true });
for (const [name, pdf] of jobs) {
  const page = await ctx.newPage();
  try {
    await page.goto(URL, { waitUntil: 'load' });
    const t0 = Date.now();
    await page.setInputFiles('input[type=file]', pdf);
    await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 120000 });
    await page.click('#go');
    await page.waitForSelector('#dl', { state: 'visible', timeout: 300000 });
    const [d] = await Promise.all([page.waitForEvent('download', { timeout: 300000 }), page.click('#dl')]);
    await d.saveAs(path.join(out, 'buffermint', name + '.docx'));
    times[`buffermint/${name}`] = +((Date.now() - t0) / 1000).toFixed(2);
    times[`buffermint/${name}:status`] = (await page.textContent('#st')).trim().slice(0, 200);
  } catch (e) {
    times[`buffermint/${name}`] = 'error: ' + String(e.message).split('\n')[0].slice(0, 200);
  }
  console.log(name, times[`buffermint/${name}`]);
  await page.close();
}
await browser.close();
fs.writeFileSync(tp, JSON.stringify(times, null, 1));
