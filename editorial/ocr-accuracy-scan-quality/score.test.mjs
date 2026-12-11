import { test } from 'node:test';
import assert from 'node:assert/strict';
import { normalize, distance, score } from './score.mjs';

test('distance counts substitutions, insertions and deletions', () => {
  assert.equal(distance('kitten', 'sitting'), 3);
  assert.equal(distance('', 'abc'), 3);
  assert.equal(distance('abc', 'abc'), 0);
  assert.equal(distance(['a', 'b'], ['a', 'c', 'b']), 1);
});

test('normalize folds quotes, dashes, ligatures and white space', () => {
  assert.equal(normalize('“Hi” — it’s\n\n  ﬁne'), '"Hi" - it\'s fine');
});

test('score gives CER per character and WER per word', () => {
  const s = score('the quick brown fox', 'the quick brawn fox');
  assert.equal(s.words, 4);
  assert.equal(s.wer, 0.25);
  assert.equal(s.cer, 1 / 19);
  assert.deepEqual(score('a b', 'a b'), { chars: 3, words: 2, cer: 0, wer: 0, bag: 0 });
});

test('a line break in the OCR text is not an error', () => {
  assert.equal(score('one two three', 'one two\nthree').cer, 0);
});

test('a compound split at its hyphen across lines is joined', () => {
  assert.equal(normalize('good-\nhumoured'), 'good-humoured');
  assert.equal(score('so good-humoured as', 'so good-\nhumoured as').wer, 0);
});

test('bag ignores order but counts each word once', () => {
  const s = score('one two three four', 'three four one two');
  assert.ok(s.wer > 0);
  assert.equal(s.bag, 0);
  assert.ok(Math.abs(score('a a b', 'a b b').bag - 1 / 3) < 1e-12);
  assert.equal(score('Unit 132.39', 'U nit 132.39').bag, 0.5);
});
