import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const ignored = (p) => {
  const r = spawnSync('git', ['check-ignore', '-q', '--no-index', p], { cwd: root });
  assert.ifError(r.error);
  return r.status === 0;
};

test('brand indexnow state file and its temp files are git-ignored', () => {
  assert.ok(ignored('.indexnow-state.json'));
  assert.ok(ignored('.indexnow-state.json.12345.tmp'));
  // --no-index: a tracked file is checked against the rules too, so a broad rule (`*`, `*.md`) fails here
  assert.ok(!ignored('README.md'));
  assert.ok(!ignored('notes.txt'));
  assert.ok(!ignored('.indexnow-state.json.bak'));
});
