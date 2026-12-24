// What our PDF to Word page says for a scan with no text layer (corpus scan-1.pdf): run under bin/one-chrome.
import { chromium } from 'playwright';
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('https://buffermint.com/tools/pdf/pdf-to-word/');
await p.setInputFiles('input[type=file]', 'corpus/scan-1.pdf');
await p.waitForTimeout(3000);
const dis = await p.evaluate(() => document.querySelector('#go').disabled);
if (!dis) await p.click('#go');
await p.waitForTimeout(15000);
console.log('go disabled:', dis, '| status:', (await p.textContent('#st')).trim());
await b.close();
