// PLAN 12B (BM-41): the site builds on Jigsaw 1.8. Jigsaw 1.3 and its Illuminate 7 packages printed PHP 8.4+
// deprecation notices into the built pages, so bootstrap.php used to turn them off; with 1.8 that switch is gone,
// and these tests catch a downgrade or any PHP notice that reaches a page.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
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
