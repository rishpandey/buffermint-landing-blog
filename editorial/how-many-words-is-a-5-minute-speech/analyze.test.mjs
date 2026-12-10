// node --test editorial/how-many-words-is-a-5-minute-speech/
import test from 'node:test'; import assert from 'node:assert/strict';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { countWords, cleanTed, parseCsv, percentile, csvRow } from './lib.mjs';
import { wpm, spread, shareIn, tedRates, oyezRates, report } from './analyze.mjs';
import { apTable } from './collect.mjs';

test('countWords counts every whitespace-separated run but leaves out lone dashes, as the Presidency Project does', () => {
  assert.equal(countWords("Don't stop — it's state-of-the-art, 3.5 times."), 6);
  assert.equal(countWords('this -- that'), 2);
  assert.equal(countWords('we tried \u2013 and failed'), 4);
  assert.equal(countWords('well-known -ish x-'), 3, 'a token with letters and a dash is a word');
  assert.equal(countWords('  one\ntwo\tthree  '), 3);
  assert.equal(countWords(''), 0);
});

test('cleanTed drops audience notes and audience paragraphs; the span ends where the cue after the last spoken one starts', () => {
  const paras = [
    { cues: [{ text: 'Good morning. How are you?', time: 2000 }] },
    { cues: [{ text: '(Audience) Good.', time: 4000 }] },
    { cues: [{ text: '(Laughter)', time: 5000 }] },
    { cues: [{ text: 'It has been (Laughter) great.', time: 6000 }, { text: '(Applause)', time: 9000 }] },
  ];
  const r = cleanTed(paras);
  assert.equal(r.text, 'Good morning. How are you? It has been great.');
  assert.equal(countWords(r.text), 9);
  assert.equal(r.first, 2); assert.equal(r.last, 9, 'the last line ends when (Applause) starts');
  assert.equal(cleanTed([{ cues: [{ text: 'Only line.', time: 1000 }] }]).last, 1, 'no cue after: its own start');
  assert.deepEqual(cleanTed([{ cues: [{ text: '(Music)', time: 1000 }] }]), { text: '', first: 0, last: 0 });
});

test('csvRow and parseCsv round-trip quotes, commas and numbers', () => {
  const text = ['date,duration_s,words', csvRow(['January 8, 1964', 2450, 3168]), csvRow(['say "hi"', 1.5, 'x'])].join('\n') + '\n';
  const rows = parseCsv(text);
  assert.deepEqual(rows[0], { date: 'January 8, 1964', duration_s: 2450, words: 3168 });
  assert.equal(rows[1].date, 'say "hi"'); assert.equal(rows[1].duration_s, 1.5);
});

test('percentile interpolates like PERCENTILE.INC', () => {
  assert.equal(percentile([1, 2, 3, 4, 5], 0.5), 3);
  assert.equal(percentile([1, 2, 3, 4], 0.5), 2.5);
  assert.ok(Math.abs(percentile([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], 0.1) - 19) < 1e-9);
});

test('wpm, spread and the 5-minute word range', () => {
  assert.equal(wpm(650, 300), 130);
  assert.ok(Number.isNaN(wpm(10, 0)));
  const s = spread([100, 120, 140, 160, 180]);
  assert.equal(s.median, 140); assert.equal(s.words5.median, 700); assert.equal(s.min, 100); assert.equal(s.n, 5);
  assert.equal(shareIn([100, 130, 131, 200], 0, 130), 0.5);
  assert.equal(shareIn([100, 130, NaN, 200], 0, 130), 2 / 3, 'NaN rates are not counted');
  assert.equal(shareIn([116.99995, 117, 143], 0, 117, { below: true }), 1 / 3, 'below excludes the bound, with no gap under it');
});

test('oyezRates leaves out turns under 60 wpm (alignment over a silence) and counts them', () => {
  const r = oyezRates([{ words: 600, duration_s: 240 }], [{ role: 'justice', words: 51, seconds: 857 }, { role: 'advocate', words: 180, seconds: 60 }]);
  assert.equal(r.turns.length, 1); assert.equal(r.turns[0].rate, 180); assert.equal(r.dropped, 1); assert.deepEqual(r.clock, [150]);
});

test('tedRates: clock uses the whole video, talking uses first-to-last cue', () => {
  const [r] = tedRates([{ words: 1500, duration_s: 600, first_cue_s: 10, last_cue_s: 550 }]);
  assert.equal(r.clock, 150); assert.ok(Math.abs(r.talking - 1500 / 9) < 1e-9); assert.equal(r.lead, 60);
});

test('report reads the four CSVs and counts every speech', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'speech-'));
  fs.writeFileSync(path.join(dir, 'ted.csv'), 'url,type,event,recorded,duration_s,words,first_cue_s,last_cue_s\na,TED Stage Talk,TED2006,2006-01-01,600,1500,10,590\nb,TEDx Talk,TEDxX,2019-01-01,300,700,5,295\n');
  fs.writeFileSync(path.join(dir, 'oyez.csv'), 'media_id,docket,case,duration_s,words\n1,22-1,X v. Y,3600,9000\n');
  fs.writeFileSync(path.join(dir, 'oyez-turns.csv'), 'media_id,speaker,role,seconds,words\n1,a,advocate,60,170\n1,b,justice,40,120\n');
  fs.writeFileSync(path.join(dir, 'sotu.csv'), 'date,duration_s,words\n"January 8, 1964",2450,3168\n');
  const out = report(dir);
  assert.match(out, /2 TED talks \+ 1 Supreme Court arguments \+ 1 State of the Union addresses = 4/);
  assert.match(out, /TED talks, whole video\s+n=\s+2/);
  // 150 and 140 wpm (TED), 150 (court), 78 (SOTU): one of four at or under 130
  assert.match(out, /at or under 130 wpm on the clock: 25%/);
  // TED 150 and 140 wpm: one in 117-143, one above, none below, adding to 100
  assert.match(out, /within 117-143 wpm \(130 \+\/- 10%\): 50%; above 143: 50%; below 117: 0%/);
});

test('apTable keeps spoken State of the Union rows and leaves out the ones marked NOT a State of the Union', () => {
  const row = (...c) => '<tr>' + c.map((x) => `<td>${x}</td>`).join('') + '</tr>';
  const html = '<table>' + row('Bush average', '0:45:32') + row('1989 NOT a "State of the Union"', 'February 9, 1989', 'spoken', '0:48:14')
    + row('', 'January 31, 1990', 'spoken', '0:40:00') + row('', 'January 25, 1983', 'spoken', 'apx. 46 min.') + row('', 'December 1, 1980', 'written', 'NR') + '</table>';
  assert.deepEqual(apTable(html), { 'January 31, 1990': '0:40:00', 'January 25, 1983': 'apx. 46 min.' });
});
