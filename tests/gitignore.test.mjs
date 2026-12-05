import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const ignored = (p) =>
  spawnSync('git', ['check-ignore', '-q', p], { cwd: root }).status === 0;

test('brand indexnow state file and its temp files are git-ignored', () => {
  assert.ok(ignored('.indexnow-state.json'));
  assert.ok(ignored('.indexnow-state.json.12345.tmp'));
  assert.ok(!ignored('README.md'));
});
