"""Look for the secrets in every redacted PDF, place by place.

Usage: python measure.py <corpus dir> <out dir>    -> <out>/results.json and a table on stdout
Places:
  copy     pdftotext of the file: the 6 visible copies, counted (what select-all and paste, or a search, gets back)
  earlier  pdftotext of each earlier revision (the file cut at each earlier %%EOF), the visible copies counted
  title    the document title and other Info fields, and the XMP metadata
  bookmark the outline (bookmarks)
  comment  the text of annotations (comments, notes)
  link     link targets (URIs)
  anywhere the raw bytes: every string and every decompressed stream, in ASCII, UTF-16 and hex strings
Also: characters of other text kept (the rest of the letter), pages that hold text, file size.
"""
import json
import re
import subprocess
import sys
import zlib
from pathlib import Path

DASHES = "-­‐‑‒–—−"


def norm(s):
    s = s.lower()
    for d in DASHES:
        s = s.replace(d, "")
    return re.sub(r"\s+", "", s)


def tokens(sec):
    # the name's distinctive part (also in the e-mail address) and the account digits
    return {"name": "okonkwo", "account": norm(sec["account"])}


def count_copies(text, tok):
    t = norm(text)
    return {k: t.count(v) for k, v in tok.items()}


def pdftotext(path):
    r = subprocess.run(["pdftotext", "-q", str(path), "-"], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def revisions(path, tmp):
    """Every earlier revision of the file: the bytes up to each %%EOF before the last."""
    b = Path(path).read_bytes()
    ends = [m.end() for m in re.finditer(rb"%%EOF[\r\n]*", b)]
    out = []
    for i, e in enumerate(ends[:-1]):
        p = Path(tmp) / f"rev{i}.pdf"
        p.write_bytes(b[:e])
        out.append(p)
    return out


def raw_hits(path, tok):
    b = Path(path).read_bytes()
    chunks = [b]
    for m in re.finditer(rb"stream\r?\n", b):
        s = m.end()
        e = b.find(b"endstream", s)
        if e < 0:
            continue
        try:
            chunks.append(zlib.decompressobj().decompress(b[s:e]))
        except zlib.error:
            pass
    texts = []
    for c in chunks:
        texts.append(c.decode("latin-1"))
        for h in re.findall(rb"<([0-9A-Fa-f\s]{8,})>", c):  # hex strings
            try:
                hb = bytes.fromhex(re.sub(rb"\s", b"", h).decode())
            except ValueError:
                continue
            texts += [hb.decode("latin-1"), hb.decode("utf-16-be", "ignore")]
        for s in re.findall(rb"\xfe\xff(?:[\x00-\xff][\x00-\xff])+?(?=\)|$)", c):  # UTF-16 literal strings
            texts.append(s[2:].decode("utf-16-be", "ignore"))
    t = norm("\n".join(texts))
    return {k: t.count(v) for k, v in tok.items()}


def any_hit(d):
    return sum(d.values()) > 0


def measure(path, tok, other_words, tmp):
    import pymupdf  # only here: the unit tests of the pure helpers run on a bare python3

    doc = pymupdf.open(path)
    text = pdftotext(path)
    res = {"file": Path(path).name, "bytes": Path(path).stat().st_size}
    res["copy"] = count_copies(text, tok)
    res["earlier"] = [count_copies(pdftotext(p), tok) for p in revisions(path, tmp)]
    meta = " ".join(v or "" for v in doc.metadata.values()) + " " + (doc.get_xml_metadata() or "")
    res["title"] = count_copies(meta, tok)
    res["bookmark"] = count_copies(" ".join(t[1] for t in doc.get_toc()), tok)
    notes, links = [], []
    for page in doc:
        notes += [a.info.get("content", "") + " " + a.info.get("title", "") for a in page.annots()]
        links += [l.get("uri", "") or "" for l in page.get_links()]
    res["comment"] = count_copies(" ".join(notes), tok)
    res["link"] = count_copies(" ".join(links), tok)
    res["anywhere"] = raw_hits(path, tok)
    words = set(re.findall(r"[a-z]{4,}", text.lower()))
    res["other_words_kept"] = round(len(words & other_words) / len(other_words), 3)
    res["pages_with_text"] = sum(1 for p in doc if p.get_text().strip())
    res["pages"] = doc.page_count
    return res


def main(corpus, out):
    corpus, out = Path(corpus), Path(out)
    sec = json.loads((corpus / "secrets.json").read_text())
    tok = tokens(sec)
    secret_words = set(re.findall(r"[a-z]{4,}", " ".join(sec.values()).lower()))
    other = set(re.findall(r"[a-z]{4,}", pdftotext(corpus / "original.pdf").lower())) - secret_words
    tmp = out / "tmp"
    tmp.mkdir(exist_ok=True)
    rows = [measure(p, tok, other, tmp) for p in sorted(out.glob("[0-9][0-9]-*.pdf"))]
    (out / "results.json").write_text(json.dumps(rows, indent=1))
    cols = ["copy", "earlier", "title", "bookmark", "comment", "link", "anywhere"]
    print("| file | " + " | ".join(cols) + " | other words kept | KB |")
    for r in rows:
        cells = []
        for c in cols:
            v = r[c]
            if c == "earlier":
                cells.append("–" if not v else ("yes " + str(max(sum(x.values()) for x in v)) if any(any_hit(x) for x in v) else "no"))
            elif c == "copy":
                cells.append(f"{sum(v.values())}/6")
            else:
                cells.append("yes" if any_hit(v) else "no")
        print(f"| {r['file']} | " + " | ".join(cells) + f" | {r['other_words_kept']:.0%} | {r['bytes'] / 1024:.0f} |")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
