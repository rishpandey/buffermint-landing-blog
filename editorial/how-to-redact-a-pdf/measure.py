"""Look for the secrets in every redacted PDF, place by place.

Usage: python measure.py <corpus dir> <out dir>    -> <out>/results.json and a table on stdout
Places:
  copy     pdftotext of the file: the 6 visible copies, counted (what select-all and paste, or a search, gets back)
  earlier  pdftotext of each earlier revision (the file cut at each earlier %%EOF), the visible copies counted
  title    the document title and other Info fields, and the XMP metadata
  bookmark the outline (bookmarks)
  comment  the text of annotations (comments, notes)
  link     link targets (/URI actions in any object of the file; link_on_page: those a page still lists)
  anywhere the raw bytes: every literal and hex string (unescaped, UTF-16 decoded) in the file and in every Flate stream;
           it can't read page text drawn in subset fonts (pdftotext covers that) or ASCII85/LZW streams; its counts are
           hits, used as found / not found (one string can be read more than one way)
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
    # the surname (also inside the e-mail address) and the account digits, both from secrets.json
    return {"name": norm(sec["name"].split()[-1]), "account": norm(sec["account"])}


def count_copies(text, tok):
    t = norm(text)
    return {k: t.count(v) for k, v in tok.items()}


def pdftotext(path):
    r = subprocess.run(["pdftotext", "-q", str(path), "-"], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def revisions(path, tmp):
    """Every earlier revision of the file: the bytes up to each %%EOF before the last that closes a revision (a startxref
    just before it). A linearized file's first %%EOF closes its first-page section, not a revision, so it is skipped."""
    b = Path(path).read_bytes()
    ends = [m for m in re.finditer(rb"%%EOF[\r\n]*", b)]
    linearized = b"/Linearized" in b[:2048]
    out, real = [], 0
    for i, m in enumerate(ends[:-1]):
        if not re.search(rb"startxref\s+\d+\s*$", b[max(0, m.start() - 64):m.start()]):
            continue  # "%%EOF" inside a stream or a string
        real += 1
        if linearized and real == 1:
            continue
        p = Path(tmp) / f"rev{i}.pdf"
        p.write_bytes(b[:m.end()])
        out.append(p)
    return out


MAX_STRING = 4096  # longer than any title, bookmark, comment or URI
ESC = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f", b"(": b"(", b")": b")", b"\\": b"\\"}


def literal_strings(c):
    """The PDF literal strings in a chunk, unescaped: (...) with nested brackets, \\ddd octal and \\n-style escapes."""
    out, i, n = [], 0, len(c)
    while True:
        i = c.find(b"(", i)
        if i < 0:
            return out
        depth, j, buf = 1, i + 1, bytearray()
        while j < n and depth:
            if j - i > MAX_STRING:  # a "(" in binary data (an image, a font) opens no real string: give it up
                break
            ch = c[j:j + 1]
            if ch == b"\\" and j + 1 < n:
                nx = c[j + 1:j + 2]
                oct_ = re.match(rb"[0-7]{1,3}", c[j + 1:j + 4])
                if oct_:
                    buf.append(int(oct_.group(), 8) & 0xFF)
                    j += 1 + len(oct_.group())
                    continue
                if nx in b"\r\n":  # a line continuation
                    j += 2 + (c[j + 1:j + 3] == b"\r\n")
                    continue
                buf += ESC.get(nx, nx)
                j += 2
                continue
            if ch == b"(":
                depth += 1
            elif ch == b")":
                depth -= 1
                if not depth:
                    break
            buf += ch
            j += 1
        if depth:
            i += 1
            continue
        out.append(bytes(buf))
        i = j + 1


def decoded(sb):
    """A PDF string's bytes as text: UTF-16 with a byte-order mark, otherwise byte by byte."""
    if sb[:2] == b"\xfe\xff":
        return sb[2:].decode("utf-16-be", "ignore")
    return sb.decode("latin-1")


def raw_hits(path, tok):
    b = Path(path).read_bytes()
    chunks, syntax, last = [b], [], 0
    for m in re.finditer(rb"(?<!end)stream\r?\n", b):  # not the "stream" in "endstream"
        s = m.end()
        e = b.find(b"endstream", s)
        if e < 0:
            continue
        syntax.append(b[last:s])  # the file's own syntax, stream bodies left out
        last = e
        try:
            chunks.append(zlib.decompressobj().decompress(b[s:e]))
        except zlib.error:
            chunks.append(b[s:e])  # not Flate: an uncompressed stream (XMP metadata often is) is read as it is
    syntax.append(b[last:])
    chunks[0] = b"\n".join(syntax)
    texts = []
    for c in chunks:
        texts.append(c.decode("latin-1"))
        for h in re.findall(rb"<([0-9A-Fa-f\s]{8,})>", c):  # hex strings
            try:
                hb = bytes.fromhex(re.sub(rb"\s", b"", h).decode())
            except ValueError:
                continue
            # UTF-16 with a byte-order mark, or else both readings (bytes, and UTF-16 without the mark)
            texts += [decoded(hb)] if hb[:2] == b"\xfe\xff" else [hb.decode("latin-1"), hb.decode("utf-16-be", "ignore")]
        # a literal string adds a hit only when unescaping changed it (the chunk's own text already holds the plain ones)
        texts += [d for x in literal_strings(c) if (d := decoded(x)) != x.decode("latin-1")]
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
    # link targets: every object in the file that holds a /URI action, whether or not a page still lists it (a link a
    # redaction took off the page can stay in the file, kept alive by the tagged PDF's structure tree)
    uris = []
    for x in range(1, doc.xref_length()):
        for key in ("A/URI", "URI"):  # a link annotation's action, or a URI action object on its own
            kind, val = doc.xref_get_key(x, key)
            if kind == "string":
                uris.append(val)
    res["link"] = count_copies(" ".join(uris), tok)
    res["link_on_page"] = count_copies(" ".join(links), tok)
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
    visible = next(sum(r["copy"].values()) for r in rows if r["file"].startswith("00-"))
    if not visible:
        sys.exit("measure.py: no secret found in the original: check secrets.json and the tokens")
    (out / "results.json").write_text(json.dumps(rows, indent=1))
    cols = ["copy", "earlier", "title", "bookmark", "comment", "link", "anywhere"]
    print("| file | " + " | ".join(cols) + " | other words kept | KB |")
    for r in rows:
        cells = []
        for c in cols:
            v = r[c]
            if c == "earlier":
                cells.append("–" if not v else (f"yes {max(sum(x.values()) for x in v)}/{visible}" if any(any_hit(x) for x in v) else "no"))
            elif c == "copy":
                cells.append(f"{sum(v.values())}/{visible}")
            else:
                cells.append("yes" if any_hit(v) else "no")
        print(f"| {r['file']} | " + " | ".join(cells) + f" | {r['other_words_kept']:.0%} | {r['bytes'] / 1024:.0f} |")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
