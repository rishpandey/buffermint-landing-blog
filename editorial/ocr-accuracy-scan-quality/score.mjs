// Scoring for the OCR test: character error rate (CER) and word error rate (WER) against the known text.
// CER = Levenshtein distance between the OCR text and the true text, in characters, divided by the true text's
// length; WER = the same over words. This is the measure the ISRI/ocreval tools report as 1 - accuracy.

// Folding applied to both sides before scoring, so typography Tesseract can't be blamed for doesn't count:
// Unicode NFKC (ligatures such as "fi" become two letters), curly quotes to straight, dashes to "-",
// every run of white space (line breaks included) to one space, and a hyphen at a line end joined to the next
// word ("good-\nhumoured" is "good-humoured": the line breaks where LibreOffice put it, not where the text has one).
export function normalize(s) {
  return s
    .normalize('NFKC')
    .replace(/[‘’‚′`]/g, "'")
    .replace(/[“”„″]/g, '"')
    .replace(/[‐-―−]/g, '-')
    .replace(/(\p{L})-\s+(?=\p{L})/gu, '$1-')
    .replace(/\s+/g, ' ')
    .trim();
}

// Levenshtein distance over two arrays (or strings), two rows of memory.
export function distance(a, b) {
  if (a.length < b.length) [a, b] = [b, a];
  let prev = new Uint32Array(b.length + 1), cur = new Uint32Array(b.length + 1);
  for (let j = 0; j <= b.length; j++) prev[j] = j;
  for (let i = 1; i <= a.length; i++) {
    cur[0] = i;
    const ai = a[i - 1];
    for (let j = 1; j <= b.length; j++) {
      const sub = prev[j - 1] + (ai === b[j - 1] ? 0 : 1);
      const del = prev[j] + 1, ins = cur[j - 1] + 1;
      cur[j] = sub < del ? (sub < ins ? sub : ins) : (del < ins ? del : ins);
    }
    [prev, cur] = [cur, prev];
  }
  return prev[b.length];
}

// Words are compared as whole tokens: a word with any wrong character counts as one error.
// bag = the share of true words missing from the OCR words, counted as a multiset, so it ignores order: text read
// right but in the wrong order (a line split into two columns by the page layout step) costs CER and WER, not bag.
export function score(truth, ocr) {
  const t = normalize(truth), o = normalize(ocr);
  const tw = t.split(' ').filter(Boolean), ow = o.split(' ').filter(Boolean);
  return {
    chars: t.length,
    words: tw.length,
    cer: t.length ? distance([...t], [...o]) / t.length : 0,
    wer: tw.length ? distance(tw, ow) / tw.length : 0,
    bag: tw.length ? 1 - bagMatches(tw, ow) / tw.length : 0,
  };
}

export function bagMatches(truthWords, ocrWords) {
  const left = new Map();
  for (const w of ocrWords) left.set(w, (left.get(w) || 0) + 1);
  let n = 0;
  for (const w of truthWords) { const c = left.get(w); if (c) { n++; left.set(w, c - 1); } }
  return n;
}
