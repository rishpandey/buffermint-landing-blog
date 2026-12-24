import test from 'node:test';
import assert from 'node:assert/strict';
import { oursProblem } from './ours-check.mjs';

test('a good run has no problem', () => assert.equal(oursProblem({ boxes: 6 }, true), ''));
test('an error, a wrong box count or a missing file each fail the run', () => {
  assert.match(oursProblem({ error: 'Timeout 120000ms exceeded' }, false), /failed/);
  assert.match(oursProblem({ boxes: 5 }, true), /5 boxes/);
  assert.match(oursProblem({}, true), /undefined boxes/);
  assert.match(oursProblem({ boxes: 6 }, false), /no redacted PDF/);
});
