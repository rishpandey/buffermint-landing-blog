// PLAN 12B (BM-41): the site builds on Jigsaw 1.8. Jigsaw 1.3 and its Illuminate 7 packages printed PHP 8.4+
// deprecation notices into the built pages, so bootstrap.php used to turn them off; with 1.8 that switch is gone,
// and these tests catch a downgrade or any PHP notice that reaches a page.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { spawnSync } from 'node:child_process';
import { join, relative } from 'node:path';
import { build, htmlFiles, root } from './helpers.mjs';

test('composer.lock pins Jigsaw 1.8 or newer', () => {
  const lock = JSON.parse(readFileSync(join(root, 'composer.lock'), 'utf8'));
  const jigsaw = lock.packages.find((p) => p.name === 'tightenco/jigsaw');
  assert.ok(jigsaw, 'tightenco/jigsaw is in composer.lock');
  const [major, minor] = jigsaw.version.replace(/^v/, '').split('.').map(Number);
  assert.ok(major > 1 || (major === 1 && minor >= 8), `tightenco/jigsaw ${jigsaw.version} is older than 1.8`);
});

test('no PHP notice, warning or deprecation is printed into a built page', () => {
  const notice = /<b>(Deprecated|Warning|Notice|Fatal error)<\/b>:|^(PHP )?(Deprecated|Warning|Notice|Fatal error): /m;
  const leaks = htmlFiles().filter((file) => notice.test(readFileSync(file, 'utf8')));
  assert.deepEqual(leaks.map((f) => relative(build, f)), []);
});

test('bootstrap.php no longer hides deprecations', () => {
  assert.doesNotMatch(readFileSync(join(root, 'bootstrap.php'), 'utf8'), /error_reporting\(/);
});

// Jigsaw 1.8 prints a build error on stdout, so deploy.sh must not pipe the build straight into `tail -1`: the
// error would be cut down to its last line. Run deploy.sh's own build lines with a fake php that fails or works.
function runBuildStep(phpBody) {
  const lines = readFileSync(join(root, 'deploy.sh'), 'utf8').split('\n');
  const from = lines.findIndex((l) => /^build_out=.*jigsaw build production/.test(l));
  assert.ok(from >= 0, 'deploy.sh runs the build as build_out=$(… jigsaw build production …)');
  const dir = mkdtempSync(join(tmpdir(), 'bm-landing-jigsaw-'));
  try {
    writeFileSync(join(dir, 'php'), `#!/usr/bin/env bash\n${phpBody}\n`, { mode: 0o755 });
    const script = `set -euo pipefail\n${lines.slice(from, from + 2).join('\n')}\necho AFTER`;
    return spawnSync('bash', ['-c', script], { encoding: 'utf8', env: { ...process.env, PATH: `${dir}:${process.env.PATH}` } });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}

test('deploy.sh shows the whole build output and stops when the Jigsaw build fails', () => {
  const r = runBuildStep('echo "zz-bad: updated: is not a date"; echo "  at source/_layouts/post.blade.php:57"; exit 1');
  assert.notEqual(r.status, 0);
  assert.match(r.stdout, /zz-bad: updated: is not a date/);
  assert.match(r.stdout, /Jigsaw build failed/);
  assert.doesNotMatch(r.stdout, /AFTER/);
});

test('deploy.sh prints only the last build line when the build works', () => {
  const r = runBuildStep('echo "Building production site"; echo "Site built successfully!"');
  assert.equal(r.status, 0, r.stderr);
  assert.equal(r.stdout, 'Site built successfully!\nAFTER\n');
});
