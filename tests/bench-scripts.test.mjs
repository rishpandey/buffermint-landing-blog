// The core-web-vitals bench scripts (editorial/core-web-vitals-small-site/bench) are reused by blog experiments:
// a bad run must never look like a good one (BM-957).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { chmodSync, existsSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const bench = join(dirname(fileURLToPath(import.meta.url)), '..', 'editorial', 'core-web-vitals-small-site', 'bench');
const { rowFrom, readReport } = await import(pathToFileURL(join(bench, 'lh-run.mjs')).href);
const meta = { v: 'b1', page: '/', i: 0 };

const longSelector = 'body > ' + 'div.wrap > '.repeat(120) + 'img.cover';
const report = (over = {}) => ({
  lighthouseVersion: '13.5.0',
  environment: { hostUserAgent: 'Mozilla/5.0 Chrome/156.0.0.0 Mobile', benchmarkIndex: 1600 },
  categories: { performance: { score: 0.93 } },
  audits: {
    'largest-contentful-paint': { numericValue: 2100.4 },
    'first-contentful-paint': { numericValue: 1300 },
    'total-blocking-time': { numericValue: 10 },
    'cumulative-layout-shift': { numericValue: 0 },
    'speed-index': { numericValue: 1400 },
    'total-byte-weight': { numericValue: 160000 },
    'network-requests': { details: { items: [
      { resourceType: 'Document', transferSize: 9000, url: 'http://127.0.0.1:8001/' },
      { resourceType: 'Image', transferSize: 30000, url: 'http://127.0.0.1:8001/a.webp' },
    ] } },
    'largest-contentful-paint-element': { details: { items: [{ type: 'node', selector: longSelector, snippet: '<img>'.repeat(300) }] } },
  },
  ...over,
});

test('lh-run: a valid report gives the right score, LCP and the whole LCP selector', () => {
  assert.ok(longSelector.length > 900);
  const row = rowFrom(report(), meta);
  assert.equal(row.skip, undefined);
  assert.equal(row.score, 93);
  assert.equal(row.lcp, 2100.4);
  assert.equal(row.imgBytes, 30000);
  assert.equal(row.documentBytes, 9000);
  assert.deepEqual(row.imgs, [['/a.webp', 30000]]);
  assert.equal(row.lcpSelector, longSelector, 'selector is not clipped');
  assert.ok(row.lcpEl.length <= 900);
  assert.equal(row.chrome, 'Chrome/156.0.0.0');
});

test('lh-run: a report with runtimeError is skipped', () => {
  const r = rowFrom(report({ runtimeError: { code: 'NO_FCP', message: 'The page did not paint' } }), meta);
  assert.match(r.skip, /runtimeError NO_FCP/);
});

test('lh-run: a report with a null performance score is skipped', () => {
  assert.match(rowFrom(report({ categories: { performance: { score: null } } }), meta).skip, /no performance score/);
  assert.match(rowFrom(report({ categories: {} }), meta).skip, /no performance score/);
});

test('lh-run: a missing or non-JSON report file is skipped, not thrown', () => {
  const dir = mkdtempSync(join(tmpdir(), 'bench-'));
  try {
    assert.match(readReport(join(dir, 'none.json')).skip, /unreadable \(ENOENT\)/);
    writeFileSync(join(dir, 'bad.json'), '{"cut');
    assert.match(readReport(join(dir, 'bad.json')).skip, /not JSON/);
    writeFileSync(join(dir, 'ok.json'), JSON.stringify(report()));
    assert.equal(rowFrom(readReport(join(dir, 'ok.json')).report, meta).score, 93);
  } finally { rmSync(dir, { recursive: true, force: true }); }
});

test('lh-run: the CLI skips a bad run with a stderr line naming variant, page and run', () => {
  const dir = mkdtempSync(join(tmpdir(), 'bench-'));
  try {
    // A stub "Lighthouse CLI" that writes a report with runtimeError to --output-path and exits 0.
    const cli = join(dir, 'fake-lh.mjs');
    writeFileSync(cli, `import fs from 'node:fs'; const p = process.argv.find((a) => a.startsWith('--output-path=')).slice(14);
fs.writeFileSync(p, JSON.stringify({ runtimeError: { code: 'NO_FCP', message: 'x' }, categories: { performance: { score: null } }, audits: {} }));`);
    const out = join(dir, 'out.jsonl');
    const r = spawnSync(process.execPath, [join(bench, 'lh-run.mjs'), cli, '/bin/true', '1', out, 'b1=1', '--', '/x/'], { encoding: 'utf8', env: { ...process.env, LH_TMP: dir } });
    assert.equal(r.status, 0, r.stderr);
    assert.match(r.stderr, /skip b1 \/x\/ run 0: runtimeError NO_FCP/);
    assert.equal(existsSync(out), false, 'no row was written');
  } finally { rmSync(dir, { recursive: true, force: true }); }
});

test('analyse: importing it runs nothing and med still works', async () => {
  const r = spawnSync(process.execPath, ['--input-type=module', '-e',
    `const m = await import(${JSON.stringify(pathToFileURL(join(bench, 'analyse.mjs')).href)}); console.log(JSON.stringify([m.med([3, 1, 2]), m.med([4, 1, 2, 3])]));`,
    '/nonexistent/file.jsonl'], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(r.stdout.trim(), '[2,2.5]', 'only the test line is printed');
});

test('build.sh: a failing jigsaw build fails even when an old build_production/brand exists', (t) => {
  if (spawnSync('bash', ['-c', 'true']).status !== 0) { t.skip('bash is missing'); return; }
  const dir = mkdtempSync(join(tmpdir(), 'bench-'));
  try {
    mkdirSync(join(dir, 'vendor', 'bin'), { recursive: true });
    mkdirSync(join(dir, 'build_production', 'brand'), { recursive: true });
    const stub = join(dir, 'vendor', 'bin', 'jigsaw');
    const run = (code) => {
      writeFileSync(stub, `#!/bin/sh\necho "jigsaw stub exit ${code}"\nexit ${code}\n`); chmodSync(stub, 0o755);
      return spawnSync('bash', ['-c', `source ${JSON.stringify(join(bench, 'build.sh'))} && jigsaw_build b-test`], { cwd: dir, encoding: 'utf8' });
    };
    const bad = run(1);
    assert.equal(bad.status, 1, bad.stdout + bad.stderr);
    assert.match(bad.stdout, /BUILD FAILED b-test \(jigsaw exit 1\)/);
    assert.match(bad.stdout, /jigsaw stub exit 1/, 'tail of build.log is shown');
    const good = run(0);
    assert.equal(good.status, 0, good.stdout + good.stderr);
    rmSync(join(dir, 'build_production'), { recursive: true });
    assert.equal(run(0).status, 1, 'a zero exit without build_production/brand still fails');
  } finally { rmSync(dir, { recursive: true, force: true }); }
});
