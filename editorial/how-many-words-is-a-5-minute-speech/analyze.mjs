// Summarises the timed-speech data set (topic 49). node editorial/how-many-words-is-a-5-minute-speech/analyze.mjs > summary.txt
import fs from 'node:fs'; import path from 'node:path';
import { parseCsv, percentile } from './lib.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);

// Words per minute of a row: words over seconds.
export const wpm = (words, seconds) => (seconds > 0 ? (words * 60) / seconds : NaN);

// The spread of a list of rates, plus what it means for a 5-minute slot.
export function spread(rates) {
  const r = rates.filter(Number.isFinite);
  const p = (q) => percentile(r, q);
  return { n: r.length, min: Math.min(...r), p10: p(0.1), median: p(0.5), p90: p(0.9), max: Math.max(...r), words5: { p10: 5 * p(0.1), median: 5 * p(0.5), p90: 5 * p(0.9) } };
}

// Share of rates inside [lo, hi].
export const shareIn = (rates, lo, hi, { below = false } = {}) => { const r = rates.filter(Number.isFinite); return r.filter((x) => x >= lo && (below ? x < hi : x <= hi)).length / r.length; };

// TED: rate on the clock (whole video) and over the captioned span (first spoken cue to the end of the last one;
// laughter and applause mid-talk stay inside it). lead = video time outside that span.
export function tedRates(rows) {
  return rows.map((r) => ({ ...r, clock: wpm(r.words, r.duration_s), talking: wpm(r.words, r.last_cue_s - r.first_cue_s), lead: r.duration_s - (r.last_cue_s - r.first_cue_s) }));
}

// Oyez: one rate per argument on the clock, and one per long turn (each speaker's own time).
export function oyezRates(args, turns) {
  const all = turns.map((t) => ({ role: t.role, rate: wpm(t.words, t.seconds) }));
  // A turn under 60 wpm is an alignment that spans a silence or recess (one 857 s turn holds 51 words): left out.
  return { clock: args.map((a) => wpm(a.words, a.duration_s)), turns: all.filter((t) => t.rate >= 60), dropped: all.length - all.filter((t) => t.rate >= 60).length };
}

const f0 = (x) => Math.round(x).toLocaleString('en-US');
const line = (label, s) => `${label.padEnd(34)} n=${String(s.n).padStart(4)}  min ${f0(s.min).padStart(4)}  p10 ${f0(s.p10).padStart(4)}  median ${f0(s.median).padStart(4)}  p90 ${f0(s.p90).padStart(4)}  max ${f0(s.max).padStart(4)}  | 5 min: ${f0(s.words5.p10)}-${f0(s.words5.p90)} words (median ${f0(s.words5.median)})`;

export function report(dir = here) {
  const read = (f) => parseCsv(fs.readFileSync(path.join(dir, f), 'utf8'));
  const out = ['Words per minute by setting (words counted like Microsoft Word; see collect.mjs and lib.mjs)', ''];
  const ted = tedRates(read('ted.csv'));
  const tc = spread(ted.map((t) => t.clock)), tt = spread(ted.map((t) => t.talking));
  out.push(line('TED talks, whole video', tc), line('TED talks, captioned span only', tt));
  const types = [...new Set(ted.map((t) => t.type))].sort();
  for (const ty of types) out.push(line(`  ${ty}, whole video`, spread(ted.filter((t) => t.type === ty).map((t) => t.clock))));
  const leads = ted.map((t) => t.lead);
  out.push(`  video time outside the captioned span (intro, closing applause): median ${f0(percentile(leads, 0.5))} s, p90 ${f0(percentile(leads, 0.9))} s`);
  out.push(`  TED whole-video rate within 117-143 wpm (130 +/- 10%): ${(100 * shareIn(ted.map((t) => t.clock), 117, 143)).toFixed(0)}%; above 143: ${(100 * (1 - shareIn(ted.map((t) => t.clock), 0, 143))).toFixed(0)}%; below 117: ${(100 * shareIn(ted.map((t) => t.clock), 0, 117, { below: true })).toFixed(0)}%`);
  out.push(`  TED talks at or under 130 wpm, whole video: ${ted.filter((t) => t.clock <= 130).length} of ${ted.length}`);
  out.push(`  TED talks 3-8 min long (n=${ted.filter((t) => t.duration_s <= 480).length}), whole video: median ${f0(spread(ted.filter((t) => t.duration_s <= 480).map((t) => t.clock)).median)} wpm; over 8 min (n=${ted.filter((t) => t.duration_s > 480).length}): median ${f0(spread(ted.filter((t) => t.duration_s > 480).map((t) => t.clock)).median)} wpm`);
  out.push('');
  const oy = oyezRates(read('oyez.csv'), read('oyez-turns.csv'));
  out.push(line('Supreme Court arguments, clock', spread(oy.clock)));
  out.push(line('  turns of 30 s+, advocates', spread(oy.turns.filter((t) => t.role === 'advocate').map((t) => t.rate))));
  out.push(line('  turns of 30 s+, justices', spread(oy.turns.filter((t) => t.role === 'justice').map((t) => t.rate))));
  out.push(`  turns under 60 wpm left out (alignment spans a silence): ${oy.dropped}`);
  out.push('');
  const so = read('sotu.csv').map((r) => ({ ...r, year: Number(String(r.date).slice(-4)), clock: wpm(r.words, r.duration_s) }));
  out.push(line('State of the Union, on the clock', spread(so.map((s) => s.clock))));
  for (const [a, b] of [[1964, 1979], [1980, 1999], [2000, 2026]]) out.push(line(`  ${a}-${b}`, spread(so.filter((s) => s.year >= a && s.year <= b).map((s) => s.clock))));
  out.push('');
  const med = { 'State of the Union': spread(so.map((s) => s.clock)).median, 'TED talk': tc.median, 'Court argument': spread(oy.clock).median };
  out.push('Words at the median rate, on the clock (rounded to 10)', `${'minutes'.padEnd(20)}${[1, 2, 3, 5, 7, 10].map((m) => String(m).padStart(7)).join('')}`);
  for (const [k, r] of Object.entries(med)) out.push(`${k.padEnd(20)}${[1, 2, 3, 5, 7, 10].map((m) => String(Math.round((m * r) / 10) * 10).padStart(7)).join('')}`);
  out.push('');
  const all = [...ted.map((t) => t.clock), ...oy.clock, ...so.map((s) => s.clock)];
  out.push(`Speeches in the data set: ${ted.length} TED talks + ${oy.clock.length} Supreme Court arguments + ${so.length} State of the Union addresses = ${all.length}`);
  out.push(`Rule of thumb check: 130 wpm x 5 = 650 words. Share of all ${all.length} speeches at or under 130 wpm on the clock: ${(100 * shareIn(all, 0, 130)).toFixed(0)}%`);
  return out.join('\n') + '\n';
}

if (process.argv[1] && path.resolve(process.argv[1]) === new URL(import.meta.url).pathname) process.stdout.write(report());
