// Run 10,000 passwords and 10,000 passphrases through the generator on buffermint.com/tools/privacy/password-generator/
// (its own code, read from the tools repo, unchanged) and check what they reach: the entropy the page reports, repeats,
// and whether every character and word turns up as often as a uniform draw would. Node 20+ (webcrypto is global).
//   node gen-check.mjs [path to password-generator.html] [path to words-en.txt]  → results/generator.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TOOLS = path.resolve(HERE, '../../../buffermint-tools');
const htmlPath = process.argv[2] || path.join(TOOLS, 'src/privacy/password-generator.html');
const wordsPath = process.argv[3] || path.join(TOOLS, 'src/static/data/words-en.txt');
const N = 10000;

// The page's script, with its page wiring replaced by stubs: only password(), passphrase() and the word filter run.
const html = fs.readFileSync(htmlPath, 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const el = () => ({ value: '16', checked: true, textContent: '', innerHTML: '', style: {}, hidden: false, setAttribute() {}, addEventListener() {} });
const words = fs.readFileSync(wordsPath, 'utf8');
globalThis.window = {};
globalThis.document = { addEventListener() {} };
globalThis.fetch = () => Promise.resolve({ text: () => Promise.resolve(words) });
globalThis.BM = { $: el, $$: () => [], copy() {}, store: { get: (k, d) => d, set() {} }, toast() {} };
new Function(script)();
await new Promise((r) => setTimeout(r, 50)); // the word list loads through the stubbed fetch
const gen = window.BM_pwgen;
if (!gen?.words) throw new Error('generator did not load its word list');

// chi-square of observed counts against a uniform expectation; df = categories - 1
const chi = (counts, expected) => counts.reduce((a, c) => a + (c - expected) ** 2 / expected, 0);
// p-value for large df by the Wilson-Hilferty normal approximation
const pval = (x, df) => { const z = (Math.cbrt(x / df) - (1 - 2 / (9 * df))) / Math.sqrt(2 / (9 * df)); return 0.5 * erfc(z / Math.SQRT2); };
function erfc(x) { const t = 1 / (1 + 0.5 * Math.abs(x)); const y = t * Math.exp(-x * x - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 + t * (0.27886187 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277))))))))); return x >= 0 ? y : 2 - y; }

// The page draws uniformly over passwords that hold at least one character of each type, so characters are not equally
// likely overall (the rule lifts digits and symbols a little). Expected share of each type, exactly, by inclusion-exclusion:
// valid(L, R) = number of length-L strings over all classes that use every class in R.
function valid(L, sizes, req) {
  const total = sizes.reduce((a, b) => a + b, 0);
  let n = 0n;
  for (let mask = 0; mask < 1 << req.length; mask++) {
    const left = req.reduce((a, c, i) => (mask >> i & 1 ? a - sizes[c] : a), total);
    const sign = req.reduce((a, _, i) => (mask >> i & 1 ? -a : a), 1n);
    n += sign * BigInt(left) ** BigInt(L);
  }
  return n;
}
function expectedShare(L, sizes) {
  const all = sizes.map((_, i) => i), v = valid(L, sizes, all);
  // P(a given position holds class c) = size(c) × strings for the other L-1 positions that still cover the other classes / v
  return sizes.map((s, c) => Number((BigInt(s) * valid(L - 1, sizes, all.filter((x) => x !== c)) * 10n ** 12n) / v) / 1e12);
}

// the page's own character sets (its SETS line), so a change on the page changes the expectation too
const setsLine = script.match(/const SETS = (\{[^\n]*\});/);
if (!setsLine) throw new Error('could not find SETS in the generator script');
const CLASSES = Object.values(new Function(`return ${setsLine[1]}`)());
function checkPasswords(list, L) {
  const alphabet = CLASSES.join('');
  const counts = new Map([...alphabet].map((c) => [c, 0]));
  let outside = 0;
  for (const pw of list) for (const c of pw) counts.has(c) ? counts.set(c, counts.get(c) + 1) : outside++;
  const total = list.length * L, share = expectedShare(L, CLASSES.map((c) => c.length));
  // each character's expected count = its class's share split evenly across the class
  const exp = [...alphabet].map((c) => { const k = CLASSES.findIndex((s) => s.includes(c)); return (total * share[k]) / CLASSES[k].length; });
  const x = [...counts.values()].reduce((a, n, i) => a + (n - exp[i]) ** 2 / exp[i], 0);
  const naive = chi([...counts.values()], total / alphabet.length);
  return {
    repeats: list.length - new Set(list).size, outside_alphabet: outside,
    class_share_expected: share.map((s) => +s.toFixed(4)),
    class_share_seen: CLASSES.map((s) => +([...s].reduce((a, c) => a + counts.get(c), 0) / total).toFixed(4)),
    chi2: x, df: alphabet.length - 1, p: pval(x, alphabet.length - 1),
    chi2_if_all_equal: naive, p_if_all_equal: pval(naive, alphabet.length - 1),
  };
}

const opts = { lo: true, up: true, dg: true, sy: true, amb: false, minDg: 1, minSy: 1 }; // the page's defaults
// expectedShare() assumes at least one of each type and no more: the check is only valid at these minimums
if (opts.minDg !== 1 || opts.minSy !== 1 || opts.amb) throw new Error('gen-check models minDg = minSy = 1 without look-alike removal only');
const pws = Array.from({ length: N }, () => gen.password(16, opts));
const alphabet = CLASSES.join('');
const pwStats = checkPasswords(pws.map((r) => r.pw), 16);

const pps = Array.from({ length: N }, () => gen.passphrase(5, { sep: '-', cap: false, num: false }));
const wc = new Map(gen.words.map((w) => [w, 0]));
for (const { pw } of pps) for (const w of pw.split('-')) wc.set(w, wc.get(w) + 1);
const ppX = chi([...wc.values()], (N * 5) / wc.size);

const out = {
  run_at: new Date().toISOString(),
  node: process.version,
  generator: path.relative(path.resolve(HERE, '../../..'), htmlPath),
  password: { samples: N, length: 16, alphabet_size: alphabet.length, bits_reported: pws[0].bits, bits_if_no_rules: 16 * Math.log2(alphabet.length), ...pwStats, example: pws[0].pw.replace(/./g, '•') },
  passphrase: { samples: N, words: 5, list_size: gen.words.length, bits_reported: pps[0].bits, bits_per_word: Math.log2(gen.words.length), repeats: N - new Set(pps.map((p) => p.pw)).size, chi2: ppX, df: wc.size - 1, p: pval(ppX, wc.size - 1) },
};
fs.mkdirSync(path.join(HERE, 'results'), { recursive: true });
fs.writeFileSync(path.join(HERE, 'results', 'generator.json'), JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify(out, null, 2));
