// Builds the timed-speech data set for "How many words is a 5-minute speech?" (topic 49).
// node editorial/how-many-words-is-a-5-minute-speech/collect.mjs [ted|oyez|sotu|all]
// Writes ted.csv, oyez.csv, oyez-turns.csv and sotu.csv next to this file. Network only, one request a second.
import fs from 'node:fs'; import path from 'node:path';
import { countWords, cleanTed, csvRow } from './lib.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const UA = 'Mozilla/5.0 (research; buffermint.com blog data set)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function get(url, { json = false } = {}) {
  for (let i = 0; i < 3; i++) {
    try {
      const r = await fetch(url, { headers: { 'user-agent': UA }, redirect: 'follow' });
      if (r.status === 404) { await sleep(1000); return null; }
      if (!r.ok) throw new Error(`${r.status} ${url}`);
      await sleep(1000);
      return json ? await r.json() : await r.text();
    } catch (e) { if (i === 2) throw e; await sleep(3000); }
  }
}
const write = (file, header, rows) => fs.writeFileSync(path.join(here, file), [header.join(','), ...rows.map(csvRow)].join('\n') + '\n');

// Seeded shuffle (mulberry32), so the TED sample can be drawn again exactly.
function shuffle(list, seed) {
  let a = seed >>> 0; const rnd = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const out = [...list]; for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [out[i], out[j]] = [out[j], out[i]]; } return out;
}

// TED: 100 talks drawn at random (seed 49) from every English video in ted.com's GraphQL catalogue
// (the list its own talks page reads), live talks only: TED stage, TEDx, TED Institute and TED Salon talks.
// Kept when the talk is spoken in English, 3-30 minutes long, has an English transcript of 200+ words and isn't a performance.
const LIVE = ['TED Stage Talk', 'TEDx Talk', 'TED Institute Talk', 'TED Salon Talk (partner)'];
async function catalogue() {
  const nodes = []; let after = null;
  for (;;) {
    const q = `{ videos(first: 500, language: "en"${after ? `, after: "${after}"` : ''}) { pageInfo { hasNextPage endCursor } nodes { slug type { name } } } }`;
    const r = await fetch('https://www.ted.com/graphql', { method: 'POST', headers: { 'user-agent': UA, 'content-type': 'application/json' }, body: JSON.stringify({ query: q }) });
    const body = r.ok ? await r.json() : null;
    if (!body?.data?.videos) throw new Error(`TED catalogue: ${r.status} ${JSON.stringify(body?.errors || '').slice(0, 200)}`);
    const d = body.data.videos; nodes.push(...d.nodes); await sleep(1000);
    if (!d.pageInfo.hasNextPage) return nodes;
    after = d.pageInfo.endCursor;
  }
}
async function ted() {
  const all = await catalogue();
  const urls = [...new Set(all.filter((n) => LIVE.includes(n.type?.name)).map((n) => `https://www.ted.com/talks/${n.slug}`))].sort();
  const rows = []; let tried = 0; const skipped = {};
  for (const url of shuffle(urls, 49)) {
    if (rows.length >= 100) break;
    tried++;
    let html; try { html = await get(url + '/transcript'); } catch { skipped.fetch = (skipped.fetch || 0) + 1; continue; }
    const m = html && html.match(/<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/);
    if (!m) { skipped.page = (skipped.page || 0) + 1; continue; }
    const pp = JSON.parse(m[1]).props.pageProps, v = pp.videoData || {};
    const topics = (v.topics?.nodes || []).map((t) => t.slug);
    const why = v.language !== 'en' || v.audioInternalLanguageCode !== 'en' ? 'language'
      : !(v.duration >= 180 && v.duration <= 1800) ? 'duration'
      : topics.some((t) => ['music', 'performance', 'dance', 'poetry', 'spoken word', 'spoken-word', 'live music', 'live-music'].includes(t)) ? 'performance'
      : pp.transcriptData?.translation?.language?.internalLanguageCode !== 'en' ? 'transcript' : '';
    if (why) { skipped[why] = (skipped[why] || 0) + 1; continue; }
    const { text, first, last } = cleanTed(pp.transcriptData.translation.paragraphs);
    const words = countWords(text);
    if (words < 200) { skipped.short = (skipped.short || 0) + 1; continue; }
    rows.push([url, v.type?.name || '', v.videoContext || '', v.recordedOn || '', v.duration, words, first.toFixed(1), last.toFixed(1)]);
    process.stderr.write(`ted ${rows.length}/100 (${tried} tried)\r`);
  }
  write('ted.csv', ['url', 'type', 'event', 'recorded', 'duration_s', 'words', 'first_cue_s', 'last_cue_s'], rows);
  fs.writeFileSync(path.join(here, 'ted-sampling.json'), JSON.stringify({ catalogue: all.length, live: urls.length, tried, kept: rows.length, skipped, seed: 49, date: new Date().toISOString().slice(0, 10) }, null, 1) + '\n');
}

// Supreme Court: every argued case of the October 2023 term with an Oyez transcript (Oyez aligns each turn to the audio).
// Per argument: words of everyone over the recording's length (end of the last turn). Per turn of 30 s or more: words over the turn's own time.
async function oyez() {
  const cases = await get('https://api.oyez.org/cases?per_page=0&filter=term:2023', { json: true });
  const args = [], turns = [];
  for (const c of cases.sort((a, b) => (a.docket_number || '').trim().localeCompare((b.docket_number || '').trim()))) {
    const detail = await get(c.href, { json: true });
    for (const media of detail?.oral_argument_audio || []) {
      const a = await get(media.href, { json: true });
      const tr = a?.transcript; if (!tr?.sections) continue;
      let words = 0, end = 0;
      for (const s of tr.sections) for (const t of s.turns) {
        const w = countWords((t.text_blocks || []).map((b) => b.text).join(' ')); words += w;
        const secs = t.stop - t.start; end = Math.max(end, t.stop);
        if (secs >= 30) turns.push([media.id, t.speaker?.identifier || '', (t.speaker?.roles || []).some((r) => /justice/i.test(r.type || r.role_title || '')) ? 'justice' : 'advocate', secs.toFixed(2), w]);
      }
      args.push([media.id, (c.docket_number || '').trim(), c.name, (tr.duration || end).toFixed(1), words]); // Oyez leaves duration empty; the last turn's end is the recording's length
      process.stderr.write(`oyez ${args.length} arguments\r`);
    }
  }
  write('oyez.csv', ['media_id', 'docket', 'case', 'duration_s', 'words'], args);
  write('oyez-turns.csv', ['media_id', 'speaker', 'role', 'seconds', 'words'], turns);
}

// State of the Union: the American Presidency Project's two tables, spoken addresses only (minutes start 1964).
// A new president's first address to Congress is marked 'NOT a "State of the Union"' in the cell before its date: left out.
export function apTable(html) {
  const cells = html.replace(/<script[\s\S]*?<\/script>/g, '').split(/<\/t[dh]>/).map((c) => c.replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim());
  const out = {};
  for (let i = 0; i + 2 < cells.length; i++) {
    if (/^[A-Z][a-z]+ \d{1,2}, \d{4}$/.test(cells[i]) && cells[i + 1] === 'spoken' && !/NOT a/i.test(cells[i - 1] || '')) out[cells[i]] = cells[i + 2];
  }
  return out;
}
async function sotu() {
  const base = 'https://www.presidency.ucsb.edu/documents/presidential-documents-archive-guidebook/';
  const mins = apTable(await get(base + 'annual-messages-congress-the-state-the-union-0'));
  const words = apTable(await get(base + 'annual-messages-congress-the-state-the-union-3'));
  const rows = [];
  for (const [date, hms] of Object.entries(mins)) {
    const w = words[date]; if (!w || !/^\d+:\d\d:\d\d$/.test(hms)) { process.stderr.write(`sotu: left out ${date} (length "${hms}", words "${w || ''}")\n`); continue; }
    const [h, m, s] = hms.split(':').map(Number);
    rows.push([date, h * 3600 + m * 60 + s, Number(w.replace(/,/g, ''))]);
  }
  rows.sort((a, b) => new Date(a[0]) - new Date(b[0]));
  write('sotu.csv', ['date', 'duration_s', 'words'], rows);
}

const main = process.argv[1] && path.resolve(process.argv[1]) === new URL(import.meta.url).pathname;
const what = main ? process.argv[2] || 'all' : '';
if (what === 'ted' || what === 'all') await ted();
if (what === 'oyez' || what === 'all') await oyez();
if (what === 'sotu' || what === 'all') await sotu();
