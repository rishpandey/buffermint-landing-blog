// Shared helpers for collect.mjs and analyze.mjs (topic 49).

// Words counted the way our word counter (buffermint.com/tools/text/word-counter/) and Microsoft Word count English:
// anything between whitespace is one word, so "don't", "state-of-the-art" and "3.5" are one word each.
// A lone dash or punctuation mark between spaces is not a word.
export function countWords(text) {
  return String(text).split(/\s+/).filter((t) => /[\p{L}\p{N}]/u.test(t)).length;
}

// TED transcripts mark audience sounds in brackets: "(Laughter)", "(Applause)", "(Audience) Good."
// Drop the notes, and drop a paragraph the audience speaks. Returns the speaker's text and the
// times (seconds) of the first and last cue that has any of it.
export function cleanTed(paragraphs) {
  const parts = []; let first = null, last = null;
  for (const p of paragraphs) {
    const cues = p.cues || [];
    if (cues.length && /^\s*\(Audience/i.test(cues[0].text)) continue;
    for (const c of cues) {
      const t = c.text.replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();
      if (!countWords(t)) continue;
      parts.push(t);
      const s = c.time / 1000; if (first === null) first = s; last = s;
    }
  }
  return { text: parts.join(' '), first: first ?? 0, last: last ?? 0 };
}

export function csvRow(cells) {
  return cells.map((c) => { const s = String(c ?? ''); return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; }).join(',');
}

export function parseCsv(text) {
  const rows = []; let row = [], cell = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) { if (ch === '"' && text[i + 1] === '"') { cell += '"'; i++; } else if (ch === '"') q = false; else cell += ch; }
    else if (ch === '"') q = true;
    else if (ch === ',') { row.push(cell); cell = ''; }
    else if (ch === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else cell += ch;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const [head, ...body] = rows.filter((r) => r.length > 1 || r[0]);
  return body.map((r) => Object.fromEntries(head.map((h, i) => [h, /^-?\d+(\.\d+)?$/.test(r[i]) ? Number(r[i]) : r[i]])));
}

// Percentile with linear interpolation between closest ranks (the spreadsheet PERCENTILE.INC rule).
export function percentile(values, p) {
  const v = [...values].sort((a, b) => a - b); if (!v.length) return NaN;
  const i = (v.length - 1) * p, lo = Math.floor(i), hi = Math.ceil(i);
  return v[lo] + (v[hi] - v[lo]) * (i - lo);
}
