// Scripts kept with a post's research notes (editorial/<slug>/) back numbers in the post, so their own tests run in
// the check: every editorial/*/test_*.py is run with python3 -I, and every editorial/*/*.test.mjs with node --test. A post that cites a script's output stays backed
// only while the script still produces it.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const editorial = join(root, 'editorial');
const suites = existsSync(editorial)
  ? readdirSync(editorial, { withFileTypes: true }).filter((d) => d.isDirectory()).flatMap((d) =>
    readdirSync(join(editorial, d.name)).filter((f) => /^test_.*\.py$/.test(f) || /\.test\.mjs$/.test(f)).map((f) => join(editorial, d.name, f)))
  : [];

test('the eu-e-invoicing post has its script tests', () => {
  assert.ok(suites.some((s) => s.endsWith('eu-e-invoicing-2026-small-saas/test_check_example.py')));
});

test('node test files in editorial/ are picked up too', () => {
  assert.ok(suites.some((s) => s.endsWith('png-vs-jpg-file-size/analyze.test.mjs')));
});

// Run one editorial suite. A node suite is started without NODE_TEST_CONTEXT: inside `node --test` the child would
// inherit it, report its results to this runner instead and exit 0 even when a test fails.
const runSuite = (suite) => {
  if (!suite.endsWith('.mjs')) {
    // -I ignores PYTHON* variables, so -B (not PYTHONDONTWRITEBYTECODE) keeps __pycache__ out of editorial/.
    return spawnSync('python3', ['-I', '-B', suite], { cwd: dirname(suite), encoding: 'utf8', timeout: 60_000 });
  }
  const env = { ...process.env };
  delete env.NODE_TEST_CONTEXT;
  return spawnSync(process.execPath, ['--test', suite], { cwd: dirname(suite), encoding: 'utf8', timeout: 60_000, env });
};

test('a failing node suite in editorial/ fails the check', () => {
  const dir = mkdtempSync(join(tmpdir(), 'editorial-fail-'));
  try {
    const suite = join(dir, 'fails.test.mjs');
    writeFileSync(suite, "import { test } from 'node:test';\nimport assert from 'node:assert/strict';\ntest('fails', () => assert.equal(1, 2));\n");
    const run = runSuite(suite);
    assert.ifError(run.error);
    assert.notEqual(run.status, 0, `a failing suite exited 0:\n${run.stdout}\n${run.stderr}`);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

for (const suite of suites) {
  test(`editorial script tests pass: ${suite.slice(root.length + 1)}`, () => {
    const run = runSuite(suite);
    assert.ifError(run.error);
    assert.equal(run.status, 0, `${run.stdout}\n${run.stderr}`);
  });
}
