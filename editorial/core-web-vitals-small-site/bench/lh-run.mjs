// Lighthouse mobile (default simulated throttling) round-robin over variants and pages; one JSON line per run, plus LCP element and image bytes.
// Usage: node lh-run.mjs <lighthouse-cli.js> <chrome> <runs> <out.jsonl> variant=port ... -- /page ...
// A run whose report is missing, unreadable, has a runtimeError or no performance score is skipped with a stderr line, never written as a row.
import { spawnSync } from 'node:child_process'; import fs from 'node:fs'; import { fileURLToPath } from 'node:url';

// One row from a parsed Lighthouse report, or { skip: reason } when the run can't be trusted.
export function rowFrom(j, { v, page, i }) {
  if (!j || typeof j !== 'object') return { skip: 'report is not a JSON object' };
  if (j.runtimeError) return { skip: `runtimeError ${j.runtimeError.code ?? ''} ${j.runtimeError.message ?? ''}`.trim() };
  const score = j.categories?.performance?.score;
  if (typeof score !== 'number' || !Number.isFinite(score)) return { skip: 'no performance score' };
  const a = j.audits ?? {};
  for (const [id, name] of [['largest-contentful-paint', 'lcp'], ['first-contentful-paint', 'fcp'], ['total-blocking-time', 'tbt'], ['cumulative-layout-shift', 'cls'], ['speed-index', 'si'], ['total-byte-weight', 'total']]) {
    if (!Number.isFinite(a[id]?.numericValue)) return { skip: `no ${name}` };
  }
  const net = a['network-requests']?.details?.items ?? [];
  const img = net.filter((x) => x.resourceType === 'Image');
  const lcpEl = (a['largest-contentful-paint-element'] ?? a['lcp-breakdown-insight'])?.details;
  return { v, page, i, score: Math.round(score * 100), lcp: a['largest-contentful-paint']?.numericValue, fcp: a['first-contentful-paint']?.numericValue, tbt: a['total-blocking-time']?.numericValue, cls: a['cumulative-layout-shift']?.numericValue, si: a['speed-index']?.numericValue, total: a['total-byte-weight']?.numericValue, imgBytes: img.reduce((s, x) => s + (x.transferSize || 0), 0), ...Object.fromEntries(['Script', 'Stylesheet', 'Font', 'Document'].map((t) => [t.toLowerCase() + 'Bytes', net.filter((x) => x.resourceType === t).reduce((s, x) => s + (x.transferSize || 0), 0)])), requests: net.length, mainThread: a['mainthread-work-breakdown']?.numericValue, bootup: a['bootup-time']?.numericValue, imgs: img.map((x) => [x.url.replace(/^https?:\/\/[^/]+/, ''), x.transferSize]), lh: j.lighthouseVersion, chrome: j.environment?.hostUserAgent?.match(/Chrome\/[\d.]+/)?.[0],
    // lcpEl is a clipped debugging copy; lcpSelector is kept whole.
    lcpEl: JSON.stringify(lcpEl ?? null).slice(0, 900), lcpSelector: (lcpEl?.items ?? []).find((x) => x.type === 'node')?.selector ?? lcpEl?.items?.[0]?.node?.selector ?? null, benchIndex: j.environment?.benchmarkIndex };
}

// Read and parse one report file: { report } or { skip: reason }.
export function readReport(file) {
  let text; try { text = fs.readFileSync(file, 'utf8'); } catch (e) { return { skip: `report unreadable (${e.code ?? e.message})` }; }
  try { return { report: JSON.parse(text) }; } catch { return { skip: 'report is not JSON' }; }
}

function main(argv) {
  const [cli, chrome, runs, out, ...rest] = argv;
  const cut = rest.indexOf('--'); if (cut < 1 || cut === rest.length - 1) { console.error('usage: … variant=port ... -- /page ...'); process.exit(2); } const vars = rest.slice(0, cut).map((x) => x.split('=')); const pages = rest.slice(cut + 1);
  let written = 0, skipped = 0;
  for (let i = 0; i < Number(runs); i++) for (const page of pages) for (const [v, port] of vars) {
    const tmp = `${process.env.LH_TMP || '/tmp'}/cwv-lh-${process.pid}.json`; fs.rmSync(tmp, { force: true });
    const r = spawnSync('node', [cli, `http://127.0.0.1:${port}${page}`, '--quiet', '--output=json', `--output-path=${tmp}`, '--only-categories=performance', ...(process.env.LH_EXTRA ? process.env.LH_EXTRA.split(' ') : []), '--chrome-flags=--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage'], { encoding: 'utf8', timeout: 180000, env: { ...process.env, CHROME_PATH: chrome } });
    if (r.status !== 0) { skipped++; console.error(v, page, i, (r.stderr ?? '').slice(0, 500)); continue; }
    const got = readReport(tmp);
    const row = got.skip ? got : rowFrom(got.report, { v, page, i });
    if (row.skip) { skipped++; console.error(`skip ${v} ${page} run ${i}: ${row.skip}`); continue; }
    written++; fs.appendFileSync(out, JSON.stringify(row) + '\n'); console.log(v, page, i, row.score, Math.round(row.lcp), row.total);
  }
  if (skipped) console.error(`${skipped} run(s) skipped, ${written} written`);
  if (!written) process.exit(1);
}

const isMain = () => { try { return fs.realpathSync(process.argv[1]) === fs.realpathSync(fileURLToPath(import.meta.url)); } catch { return false; } };
if (isMain()) main(process.argv.slice(2));
