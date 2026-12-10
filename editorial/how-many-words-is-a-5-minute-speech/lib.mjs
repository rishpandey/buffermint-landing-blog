// Shared helpers for collect.mjs and analyze.mjs (topic 49).

// Words counted the way the American Presidency Project counts its State of the Union texts, so all three sets match:
// every run of non-space characters is one word (Word's rule, and our word counter's), so "don't", "state-of-the-art"
// and "3.5" each count once; a dash standing alone between clauses ("--", "—") is left out, as the Project removes them.
export function countWords(text) {
  return String(text).split(/\s+/).filter((t) => t && !/^[-\u2013\u2014]+$/.test(t)).length;
}

// TED transcripts mark audience sounds in brackets: "(Laughter)", "(Applause)", "(Audience) Good."
// Drop the notes, and drop a paragraph the audience speaks. Returns the speaker's text, the time (seconds) of the
// first spoken cue, and the end of the last one: the start of the cue after it (often "(Applause)"), or its own
// start when it is the very last cue. Laughter and applause in the middle of a talk stay inside first..last.
export function cleanTed(paragraphs) {
  const cues = [];
  for (const p of paragraphs) {
    const list = p.cues || [];
    const audience = list.length && /^\s*\(Audience/i.test(list[0].text);
    for (const c of list) cues.push({ time: c.time / 1000, text: audience ? '' : c.text.replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim() });
  }
  const spoken = cues.map((c, i) => (countWords(c.text) ? i : -1)).filter((i) => i >= 0);
  if (!spoken.length) return { text: '', first: 0, last: 0 };
  const lastI = spoken[spoken.length - 1];
  return { text: spoken.map((i) => cues[i].text).join(' '), first: cues[spoken[0]].time, last: lastI + 1 < cues.length ? cues[lastI + 1].time : cues[lastI].time };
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
