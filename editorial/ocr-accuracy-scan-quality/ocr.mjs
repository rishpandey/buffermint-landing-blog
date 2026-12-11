// OCR accuracy vs scan quality: typeset known text, render it as page images at set resolutions with set damage,
// run Tesseract on every page, and score the text against the original.
//
//   node ocr.mjs prepare [--fresh]  texts/numbers.txt (generated), build/docs/*.pdf (LibreOffice); --fresh first
//                                   deletes results.csv and build/ (refused without it once results.csv exists)
//   node ocr.mjs run [group...]     appends to results.csv, skipping rows already there (so a run resumes)
//   node ocr.mjs summary            prints the post's tables from results.csv alone (summary.txt)
//   node --test score.test.mjs ocr.test.mjs
//
// Needs LibreOffice, poppler-utils (pdftoppm), FFmpeg, Tesseract 5 and the Liberation fonts.
// TESSDATA_BEST: folder with the eng.traineddata our browser OCR ships (tessdata 4.0.0 best_int, from
// buffermint-tools/src/assets/vendor/tessdata-4.0.0_best_int/eng.traineddata.gz, unzipped).
// TESSDATA_FAST: the distribution's own eng.traineddata (Ubuntu tesseract-ocr-eng 4.1.0, the fast model).
import { execFileSync, execFile } from 'node:child_process';
import { promisify } from 'node:util';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { score, normalize } from './score.mjs';

const run = promisify(execFile);
const HERE = path.dirname(fileURLToPath(import.meta.url));
const BUILD = path.join(HERE, 'build');
const RESULTS = path.join(HERE, 'results.csv');
const TESSDATA = {
  best: process.env.TESSDATA_BEST || '/tmp/ocrbench/tessdata',
  fast: process.env.TESSDATA_FAST || '/usr/share/tesseract-ocr/5/tessdata',
};
export const TEXTS = ['novel', 'essay', 'science', 'numbers'];
export const FONTS = { serif: 'Liberation Serif', sans: 'Liberation Sans' };
export const FONT_FILES = {
  serif: '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
  sans: '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
};
export const SIZES = [8, 10, 12];

// ---- the numbers text: 60 ledger lines of dates, invoice numbers, quantities and amounts (seeded, so the same
// every run). Prose has a language model to lean on; digits don't, so this shows the worst case for forms.
export function numbersText(seed = 20261211) {
  let s = seed >>> 0;
  const rnd = (n) => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s % n; };
  const pad = (n, w) => String(n).padStart(w, '0');
  const money = (c) => (c / 100).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const lines = [];
  for (let i = 0; i < 60; i++) {
    const qty = 1 + rnd(48), unit = 50 + rnd(250000);
    lines.push(`${2019 + rnd(8)}-${pad(1 + rnd(12), 2)}-${pad(1 + rnd(28), 2)} INV-${10000 + rnd(90000)} `
      + `Qty ${qty} Unit ${money(unit)} Total ${money(qty * unit)} Ref ${pad(rnd(1e6), 6)}`);
  }
  return lines.join('\n') + '\n';
}

// x-height of a TrueType font as a share of the em (OS/2 sxHeight / head unitsPerEm).
export function xHeightRatio(file) {
  const b = fs.readFileSync(file);
  const n = b.readUInt16BE(4), tables = {};
  for (let i = 0; i < n; i++) {
    const o = 12 + 16 * i;
    tables[b.toString('latin1', o, o + 4)] = b.readUInt32BE(o + 8);
  }
  const upem = b.readUInt16BE(tables.head + 18);
  const os2 = tables['OS/2'];
  if (b.readUInt16BE(os2) < 2) throw new Error(`${file}: OS/2 table older than version 2, no sxHeight`);
  return b.readInt16BE(os2 + 86) / upem;
}

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
function fodt(paras, font, size) {
  return `<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
 xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0" office:version="1.3" office:mimetype="application/vnd.oasis.opendocument.text">
<office:font-face-decls><style:font-face style:name="F" svg:font-family="'${font}'"/></office:font-face-decls>
<office:styles>
 <style:default-style style:family="paragraph"><style:paragraph-properties fo:line-height="100%" fo:margin-top="0in" fo:margin-bottom="${size / 2}pt"/>
 <style:text-properties style:font-name="F" fo:font-size="${size}pt" fo:hyphenate="false" fo:language="en" fo:country="US"/></style:default-style>
</office:styles>
<office:automatic-styles><style:page-layout style:name="PL"><style:page-layout-properties fo:page-width="8.5in" fo:page-height="11in"
 fo:margin-top="1in" fo:margin-bottom="1in" fo:margin-left="1in" fo:margin-right="1in"/></style:page-layout></office:automatic-styles>
<office:master-styles><style:master-page style:name="Standard" style:page-layout-name="PL"/></office:master-styles>
<office:body><office:text>
${paras.map((p) => `<text:p>${esc(p)}</text:p>`).join('\n')}
</office:text></office:body></office:document>
`;
}

export const docs = () => TEXTS.flatMap((t) => Object.keys(FONTS).flatMap((f) => SIZES.map((s) => ({ id: `${t}-${f}-${s}`, text: t, font: f, size: s }))));
const truth = (t) => fs.readFileSync(path.join(HERE, 'texts', `${t}.txt`), 'utf8');

function prepare(fresh) {
  // results.csv and the cached page images belong to the PDFs they came from: a new prepare starts both again
  if (fs.existsSync(RESULTS) && !fresh) throw new Error('results.csv exists: rerun with `prepare --fresh` to start over (it deletes results.csv and build/)');
  if (fresh) { fs.rmSync(RESULTS, { force: true }); fs.rmSync(BUILD, { recursive: true, force: true }); }
  const tdir = path.join(HERE, 'texts');
  fs.mkdirSync(tdir, { recursive: true });
  fs.writeFileSync(path.join(tdir, 'numbers.txt'), numbersText());
  for (const t of ['novel', 'essay', 'science']) {
    const src = path.join(HERE, '..', 'how-many-pages-is-1000-words', 'texts', `${t}.txt`);
    fs.copyFileSync(src, path.join(tdir, `${t}.txt`));
  }
  const dir = path.join(BUILD, 'docs');
  fs.mkdirSync(dir, { recursive: true });
  const files = docs().map((d) => {
    const f = path.join(dir, `${d.id}.fodt`);
    fs.writeFileSync(f, fodt(truth(d.text).split('\n').filter(Boolean), FONTS[d.font], d.size));
    return f;
  });
  execFileSync('soffice', [`-env:UserInstallation=file://${path.join(BUILD, 'lo-profile')}`, '--headless', '--convert-to', 'pdf', '--outdir', dir, ...files], { stdio: 'ignore' });
  for (const d of docs()) {  // the PDF's own text must be the true text, or the test measures LibreOffice
    // pdftotext drops the hyphen of a compound split across lines ("goodhumoured") and sometimes a space at a
    // kerning gap ("sure!Asingle"), so the letters are compared with spaces and hyphens taken out
    const got = execFileSync('pdftotext', ['-raw', path.join(dir, `${d.id}.pdf`), '-'], { encoding: 'utf8' });
    const strip = (x) => normalize(x).replace(/[-\s]/g, '');
    const s = score(strip(truth(d.text)), strip(got));
    if (s.cer > 0) throw new Error(`${d.id}: PDF text differs from the source (CER ${s.cer})`);
  }
  console.log(`${docs().length} PDFs, text verified`);
}

// ---- conditions. Every page image goes through FFmpeg (format=gray plus the damage) and is saved as PNG without
// resolution metadata, so Tesseract estimates the resolution itself, as it must in the browser.
const thr = "lut=c0='if(lt(val,128),0,255)'";  // a scanner's black-and-white mode: one fixed threshold
export function conditions() {
  const all = docs(), ten = all.filter((d) => d.size === 10);
  const c = [];
  const add = (group, id, o, ds) => ds.forEach((d) => c.push({ group, cond: id, doc: d, dpi: o.dpi, scale: o.scale || 1, vf: o.vf || '', jpeg: o.jpeg || 0, data: o.data || 'best', tess: o.tess || [] }));
  for (const dpi of [50, 72, 100, 150, 200, 300, 400]) add('dpi', `gray-${dpi}`, { dpi }, all);
  for (const dpi of [100, 150, 200, 300]) add('mono', `mono-${dpi}`, { dpi, vf: thr }, all);
  // page segmentation mode 6: one uniform block of text, no column detection (tesseract.js's default; PSM 3 is the CLI's)
  for (const dpi of [100, 150, 200, 300]) add('psm6', `psm6-${dpi}`, { dpi, tess: ['--psm', '6'] }, all);
  // our OCR tools tell Tesseract the image is 300 dpi (user_defined_dpi); check that the tag doesn't change low-res results
  for (const dpi of [72, 100, 150]) add('dpitag', `dpitag300-${dpi}`, { dpi, tess: ['--dpi', '300'] }, all);
  for (const dpi of [100, 150, 300]) add('fast', `fast-${dpi}`, { dpi, data: 'fast' }, all);
  for (const dpi of [50, 72, 100]) for (const scale of [2, 3]) add('upscale', `up${scale}-${dpi}`, { dpi, scale, vf: `scale=iw*${scale}:ih*${scale}:flags=lanczos` }, all);
  for (const dpi of [150, 300]) {
    const k = dpi / 300;  // damage scaled to the page, not to pixels: the same blur in mm at both resolutions
    for (const a of [0.5, 1, 2, 3, 5, 10]) add('skew', `skew${a}-${dpi}`, { dpi, vf: `rotate=a=${a}*PI/180:ow=rotw(${a}*PI/180):oh=roth(${a}*PI/180):fillcolor=white` }, ten);
    for (const s of [1, 2, 3, 4]) add('blur', `blur${s}-${dpi}`, { dpi, vf: `gblur=sigma=${s * k}` }, ten);
    for (const q of [5, 10, 20, 40, 75]) add('jpeg', `jpeg${q}-${dpi}`, { dpi, jpeg: q }, ten);
    for (const n of [20, 40, 60]) add('noise', `noise${n}-${dpi}`, { dpi, vf: `noise=alls=${n}:all_seed=7` }, ten);
    // a shadow across the page: brightness falls from 100% on the right to (1-s) on the left edge
    for (const s of [0.5, 0.7]) for (const m of [0, 1, 2]) add('shadow', `shadow${s}-t${m}-${dpi}`, { dpi, vf: `geq=lum='p(X,Y)*(1-${s}*(1-X/W))'`, tess: ['-c', `thresholding_method=${m}`] }, ten);
    for (const m of [1, 2]) add('shadow', `shadow0-t${m}-${dpi}`, { dpi, tess: ['-c', `thresholding_method=${m}`] }, ten);
  }
  return c;
}

// one call per key at a time: workers that need the same page images await the same render, so none deletes a
// folder another is still rendering or reading
export function onceAtATime(fn) {
  const inflight = new Map();
  return (key, ...args) => {
    if (!inflight.has(key)) inflight.set(key, Promise.resolve().then(() => fn(key, ...args)).finally(() => inflight.delete(key)));
    return inflight.get(key);
  };
}

const renderOnce = onceAtATime((dir, pdf, dpi, jpeg) => renderInto(dir, pdf, dpi, jpeg));
async function renderPages(doc, dpi, jpeg) {
  const dir = path.join(BUILD, 'raster', `${doc.id}-${dpi}${jpeg ? `-q${jpeg}` : ''}`);
  return renderOnce(dir, path.join(BUILD, 'docs', `${doc.id}.pdf`), dpi, jpeg);
}

async function renderInto(dir, pdf, dpi, jpeg) {
  const stamp = String(fs.statSync(pdf).mtimeMs);
  const done = path.join(dir, 'done');  // holds the PDF's mtime: pages rendered from an older PDF are rendered again
  if (!fs.existsSync(done) || fs.readFileSync(done, 'utf8') !== stamp) {
    fs.rmSync(dir, { recursive: true, force: true });
    fs.mkdirSync(dir, { recursive: true });
    const fmt = jpeg ? ['-jpeg', '-jpegopt', `quality=${jpeg}`] : ['-png'];
    await run('pdftoppm', ['-r', String(dpi), '-gray', ...fmt, pdf, path.join(dir, 'p')]);
    fs.writeFileSync(done, stamp);
  }
  return fs.readdirSync(dir).filter((f) => /^p-\d+\.(png|jpg)$/.test(f)).sort().map((f) => path.join(dir, f));
}

async function ocrOne(c, tmp) {
  const pages = await renderPages(c.doc, c.dpi, c.jpeg);
  const texts = [];
  let px = 0;
  for (const [i, p] of pages.entries()) {
    const img = path.join(tmp, `${i}.png`);
    const vf = ['format=gray', c.vf].filter(Boolean).join(',');
    await run('ffmpeg', ['-v', 'error', '-y', '-i', p, '-vf', vf, '-frames:v', '1', img]);
    const t0 = process.hrtime.bigint();
    const { stdout } = await run('tesseract', [img, 'stdout', '--tessdata-dir', TESSDATA[c.data], '-l', 'eng', ...c.tess],
      { env: { ...process.env, OMP_THREAD_LIMIT: '1' }, maxBuffer: 1 << 26 });
    px += Number(process.hrtime.bigint() - t0) / 1e9;
    texts.push(stdout);
  }
  const s = score(truth(c.doc.text), texts.join('\n'));
  const keep = path.join(BUILD, 'ocr', c.cond);  // the OCR text of every run, for rescoring and spot checks
  fs.mkdirSync(keep, { recursive: true });
  fs.writeFileSync(path.join(keep, `${c.doc.id}.txt`), texts.join('\n'));
  const xh = xHeightRatio(FONT_FILES[c.doc.font]) * c.doc.size * (c.dpi / 72) * c.scale;
  return { group: c.group, cond: c.cond, doc: c.doc.id, text: c.doc.text, font: c.doc.font, size: c.doc.size, dpi: c.dpi,
    scale: c.scale, data: c.data, xheight_px: xh.toFixed(2), pages: pages.length, chars: s.chars, words: s.words,
    cer: s.cer.toFixed(5), wer: s.wer.toFixed(5), bag: s.bag.toFixed(5), ocr_seconds: px.toFixed(1) };
}

export const COLS = ['group', 'cond', 'doc', 'text', 'font', 'size', 'dpi', 'scale', 'data', 'xheight_px', 'pages', 'chars', 'words', 'cer', 'wer', 'bag', 'ocr_seconds'];
export function readCsv(file = RESULTS) {
  if (!fs.existsSync(file)) return [];
  const [head, ...lines] = fs.readFileSync(file, 'utf8').trim().split('\n');
  const cols = head.split(',');
  // a row cut short (a run killed mid-write) is skipped, so a resume runs it again
  return lines.map((l) => l.split(',')).filter((v) => v.length === cols.length)
    .map((vals) => Object.fromEntries(vals.map((v, i) => [cols[i], isNaN(+v) || v === '' ? v : +v])));
}

async function runAll(groups) {
  const done = new Set(readCsv().map((r) => `${r.cond}|${r.doc}`));
  if (!fs.existsSync(RESULTS)) fs.writeFileSync(RESULTS, COLS.join(',') + '\n');
  const todo = conditions().filter((c) => (!groups.length || groups.includes(c.group)) && !done.has(`${c.cond}|${c.doc.id}`));
  const workers = Number(process.env.OCR_WORKERS || 3);
  let next = 0, n = 0, failed = null;
  console.log(`${todo.length} runs, ${workers} workers`);
  await Promise.all(Array.from({ length: workers }, async (_, w) => {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), `ocr-w${w}-`));
    try {
      while (next < todo.length && !failed) {  // one failure stops every worker taking new runs
        const c = todo[next++];
        const r = await ocrOne(c, tmp).catch((e) => { failed = failed || e; throw e; });
        fs.appendFileSync(RESULTS, COLS.map((k) => r[k]).join(',') + '\n');
        if (++n % 25 === 0) console.log(`${n}/${todo.length}`);
      }
    } finally {
      fs.rmSync(tmp, { recursive: true, force: true });
    }
  }));
}

// ---- summary: the post's figures from results.csv alone
const median = (a) => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
// pooled rate: total errors over total characters (or words) of the rows, so long documents weigh more
export const pooled = (rows, k) => rows.reduce((a, r) => a + (r[k] || 0) * (k === 'cer' ? r.chars : r.words), 0) / rows.reduce((a, r) => a + (k === 'cer' ? r.chars : r.words), 0);
const pct = (x) => (100 * x).toFixed(x < 0.001 ? 3 : x < 0.1 ? 2 : 1) + '%';

export function summary(rows = readCsv()) {
  const out = [];
  const line = (...a) => out.push(a.join('\t'));
  const by = (pred) => rows.filter(pred);
  const cell = (rs) => rs.length ? `${pct(pooled(rs, 'cer'))} / ${pct(pooled(rs, 'wer'))}` : '-';
  // prose CER / WER | numbers order-free word error: the ledger's layout scrambles (see the PSM table) would swamp the rest
  const mix = (rs) => {
    const pr = rs.filter((r) => r.text !== 'numbers'), nu = rs.filter((r) => r.text === 'numbers');
    return rs.length ? `${cell(pr)} | ${nu.length ? pct(pooled(nu, 'bag')) : '-'}` : '-';
  };
  out.push('# CER / WER pooled (errors over all characters or words), Tesseract 5.5.0, tessdata 4.0.0 best_int unless noted');
  out.push('\n## Resolution, grayscale, by font size (prose = novel+essay+science; numbers separate)');
  line('dpi', ...SIZES.flatMap((s) => [`prose ${s}pt`, `numbers ${s}pt`]));
  for (const dpi of [50, 72, 100, 150, 200, 300, 400]) {
    line(dpi, ...SIZES.flatMap((s) => [cell(by((r) => r.group === 'dpi' && r.dpi === dpi && r.size === s && r.text !== 'numbers')), cell(by((r) => r.group === 'dpi' && r.dpi === dpi && r.size === s && r.text === 'numbers'))]));
  }
  out.push('\n## By x-height in pixels (all grayscale dpi rows, both fonts, all texts), bins');
  const bins = [[0, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 10], [10, 12], [12, 16], [16, 20], [20, 30], [30, 99]];
  line('x-height px', 'rows', 'prose CER/WER', 'numbers order-free word error', 'worst prose WER');
  for (const [a, b] of bins) {
    const rs = by((r) => r.group === 'dpi' && r.xheight_px >= a && r.xheight_px < b);
    const pr = rs.filter((r) => r.text !== 'numbers');
    line(`${a}-${b}`, rs.length, cell(pr), (() => { const nu = rs.filter((r) => r.text === 'numbers'); return nu.length ? pct(pooled(nu, 'bag')) : '-'; })(), pr.length ? pct(Math.max(...pr.map((r) => r.wer))) : '-');
  }
  out.push('\n## Cells below: prose CER / WER | numbers order-free word error');
  out.push('\n## Black-and-white (fixed threshold) vs grayscale, all docs');
  line('dpi', 'gray', 'mono');
  for (const dpi of [100, 150, 200, 300]) line(dpi, mix(by((r) => r.group === 'dpi' && r.dpi === dpi)), mix(by((r) => r.group === 'mono' && r.dpi === dpi)));
  out.push('\n## Page layout: PSM 3 (automatic, CLI default, our tool) vs PSM 6 (one block), CER / WER / bag (order-free word error)');
  const cell3 = (rs) => rs.length ? `${pct(pooled(rs, 'cer'))} / ${pct(pooled(rs, 'wer'))} / ${pct(pooled(rs, 'bag'))}` : '-';
  line('dpi', 'prose PSM 3', 'prose PSM 6', 'numbers PSM 3', 'numbers PSM 6', 'numbers docs PSM 3 with WER > 5%');
  for (const dpi of [100, 150, 200, 300]) {
    const p3 = by((r) => r.group === 'dpi' && r.dpi === dpi), p6 = by((r) => r.group === 'psm6' && r.dpi === dpi);
    const pr = (rs) => rs.filter((r) => r.text !== 'numbers'), nu = (rs) => rs.filter((r) => r.text === 'numbers');
    line(dpi, cell3(pr(p3)), cell3(pr(p6)), cell3(nu(p3)), cell3(nu(p6)), `${nu(p3).filter((r) => r.wer > 0.05).length} of ${nu(p3).length}`);
  }
  out.push('\n## Resolution tag: none (Tesseract estimates) vs --dpi 300 (what our tools set)');
  line('dpi', 'no tag', '--dpi 300');
  for (const dpi of [72, 100, 150]) line(dpi, mix(by((r) => r.group === 'dpi' && r.dpi === dpi)), mix(by((r) => r.group === 'dpitag' && r.dpi === dpi)));
  out.push('\n## Language data: best_int (our browser tool) vs Ubuntu fast, grayscale, all docs');
  line('dpi', 'best_int', 'fast');
  for (const dpi of [100, 150, 300]) line(dpi, mix(by((r) => r.group === 'dpi' && r.dpi === dpi)), mix(by((r) => r.group === 'fast' && r.dpi === dpi)));
  out.push('\n## Upscaling a low-resolution image before OCR (Lanczos), all docs');
  line('dpi', 'as is', '2x', '3x');
  for (const dpi of [50, 72, 100]) line(dpi, mix(by((r) => r.group === 'dpi' && r.dpi === dpi)), mix(by((r) => r.cond === `up2-${dpi}`)), mix(by((r) => r.cond === `up3-${dpi}`)));
  for (const dpi of [300, 150]) {
    out.push(`\n## Damage at ${dpi} dpi, 10 pt docs (8: 4 texts x 2 fonts); baseline = clean grayscale`);
    const base = by((r) => r.group === 'dpi' && r.dpi === dpi && r.size === 10);
    line('condition', 'prose CER / WER | numbers order-free');
    line('clean', mix(base));
    const conds = [...new Set(by((r) => ['skew', 'blur', 'jpeg', 'noise', 'shadow'].includes(r.group) && r.dpi === dpi).map((r) => r.cond))];
    for (const c of conds) {
      const rs = by((r) => r.cond === c);
      line(c, mix(rs));
    }
  }
  const secs = rows.reduce((a, r) => a + r.ocr_seconds, 0);
  out.push(`\n${rows.length} rows, ${rows.reduce((a, r) => a + r.pages, 0)} pages OCRed, ${Math.round(secs / 60)} CPU-minutes of Tesseract`);
  return out.join('\n');
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [cmd, ...rest] = process.argv.slice(2);
  if (cmd === 'prepare') prepare(rest.includes('--fresh'));
  else if (cmd === 'run') await runAll(rest);
  else if (cmd === 'summary') console.log(summary());
  else console.log('usage: node ocr.mjs prepare | run [group...] | summary');
}
