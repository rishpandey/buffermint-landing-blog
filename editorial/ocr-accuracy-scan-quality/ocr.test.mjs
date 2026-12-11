import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { numbersText, xHeightRatio, FONT_FILES, conditions, docs, pooled, summary, readCsv, COLS, onceAtATime } from './ocr.mjs';

test('the numbers text is the same every run: 60 ledger lines', () => {
  const t = numbersText();
  assert.equal(t, numbersText());
  assert.equal(t.trim().split('\n').length, 60);
  assert.match(t.split('\n')[0], /^\d{4}-\d\d-\d\d INV-\d{5} Qty \d+ Unit [\d,]+\.\d\d Total [\d,]+\.\d\d Ref \d{6}$/);
});

test('x-height ratios of the Liberation fonts (Times and Arial metrics)', () => {
  assert.ok(Math.abs(xHeightRatio(FONT_FILES.serif) - 0.459) < 0.002);
  assert.ok(Math.abs(xHeightRatio(FONT_FILES.sans) - 0.528) < 0.002);
});

test('the matrix: 24 documents, 1064 document runs', () => {
  assert.equal(docs().length, 24);
  assert.equal(conditions().length, 1064);
  const ids = conditions().map((c) => `${c.cond}|${c.doc.id}`);
  assert.equal(new Set(ids).size, ids.length);
});

test('pooled rates weigh rows by their length', () => {
  const rows = [{ cer: 0.1, chars: 100, wer: 0.5, words: 10 }, { cer: 0, chars: 900, wer: 0, words: 90 }];
  assert.equal(pooled(rows, 'cer'), 0.01);
  assert.equal(pooled(rows, 'wer'), 0.05);
});

test('summary reads a tiny results set without failing', () => {
  const r = { group: 'dpi', cond: 'gray-300', doc: 'novel-serif-10', text: 'novel', font: 'serif', size: 10, dpi: 300, scale: 1,
    data: 'best', xheight_px: 19.1, pages: 2, chars: 5000, words: 1000, cer: 0.001, wer: 0.004, ocr_seconds: 6 };
  const s = summary([r]);
  assert.match(s, /300\t.*0\.10% \/ 0\.40%/);
  assert.match(s, /1 rows, 2 pages OCRed/);
});

test('readCsv skips a row cut short, so a resume runs it again', () => {
  const f = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ocrcsv-')), 'r.csv');
  const full = COLS.map((c) => (c === 'cer' ? '0.001' : c === 'doc' ? 'novel-serif-10' : '1')).join(',');
  fs.writeFileSync(f, `${COLS.join(',')}\n${full}\nskew,skew2-300,novel-serif-10,nov\n`);
  const rows = readCsv(f);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].doc, 'novel-serif-10');
  assert.equal(rows[0].cer, 0.001);
});

test('page renders: callers of one folder share one render, so no worker deletes pages another is using', async () => {
  let calls = 0, release;
  const gate = new Promise((r) => { release = r; });
  const render = onceAtATime(async (key) => { calls++; await gate; return `${key}:${calls}`; });
  const a = render('doc-150'), b = render('doc-150'), c = render('doc-300');
  release();
  assert.deepEqual(await Promise.all([a, b, c]), ['doc-150:2', 'doc-150:2', 'doc-300:2']);
  assert.equal(calls, 2);
  assert.equal(await render('doc-150'), 'doc-150:3');  // a later call (after the first finished) checks again
});
