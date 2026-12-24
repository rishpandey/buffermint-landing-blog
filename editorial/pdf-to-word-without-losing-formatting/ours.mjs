// Convert every corpus PDF with buffermint.com's PDF to Word tool ("Editable text" mode), the way a user does:
// open the page in Chromium, choose the file, press Convert, download the .docx.
// Usage: node ours.mjs <corpus dir> <out dir>   (needs the playwright package; run it under bin/one-chrome)
// Writes <out>/buffermint/<name>.docx and adds buffermint/<name> seconds to <out>/times.json.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

// playwright is resolved from the folder the script runs in (run.sh cds to the work folder, which has it), then from here
let pw;
try { pw = await import(createRequire(path.join(process.cwd(), 'noop.js')).resolve('playwright')); } catch { pw = await import('playwright'); }
const chromium = pw.chromium || pw.default.chromium;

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
  const outFile = path.join(out, 'buffermint', name + '.docx');
  fs.rmSync(outFile, { force: true }); // a failed rerun must not leave the last run's file to be scored
  try {
    await page.goto(URL, { waitUntil: 'load' });
    const t0 = Date.now();
    await page.setInputFiles('input[type=file]', pdf);
    await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 120000 });
    await page.click('#go');
    await page.waitForSelector('#dl', { state: 'visible', timeout: +(process.env.TOOL_TIMEOUT_MS || 300000) });
    const [d] = await Promise.all([page.waitForEvent('download', { timeout: 300000 }), page.click('#dl')]);
    await d.saveAs(outFile);
    times[`buffermint/${name}`] = +((Date.now() - t0) / 1000).toFixed(2);
    times[`buffermint/${name}:status`] = (await page.textContent('#st')).trim().slice(0, 200);
  } catch (e) {
    times[`buffermint/${name}`] = 'error: ' + String(e.message).split('\n')[0].slice(0, 200);
    // what the page said when it gave no file (a scan: "No text found …"), never a stale message from an earlier run
    times[`buffermint/${name}:status`] = ((await page.textContent('#st').catch(() => '')) || '').trim().slice(0, 200);
  }
  console.log(name, times[`buffermint/${name}`]);
  await page.close();
}
await browser.close();
fs.writeFileSync(tp, JSON.stringify(times, null, 1));
