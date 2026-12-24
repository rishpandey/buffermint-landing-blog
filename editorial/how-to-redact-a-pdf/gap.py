"""Does a real redaction keep the position of the text after the box? (the glyph-position leak, Bland et al. 2023)

Usage: python gap.py <corpus dir> <out dir>   -> prints the x position of the word after the first account number in
the original and in the redacted file, the gap the redaction left, and the width of the account number in the font.
"""
import json
import sys
from pathlib import Path

import pymupdf


def after_account(path, account):
    page = pymupdf.open(path)[0]
    words = page.get_text("words")
    line = next(w for w in words if w[4] == "about")  # "... your letter about account <number> and the disputed ..."
    same = sorted((w for w in words if abs(w[1] - line[1]) < 2), key=lambda w: w[0])
    acct_end = next(w for w in same if w[4] == "account")[2]
    nxt = next(w for w in same if w[4] == "and" and w[0] > acct_end)
    return round(acct_end, 2), round(nxt[0], 2)


def main(corpus, out):
    sec = json.loads((Path(corpus) / "secrets.json").read_text())
    font = pymupdf.Font(fontfile="/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf")
    res = {}
    for name, p in [("original", Path(corpus) / "original.pdf"), ("redacted", Path(out) / "08-redact-tool.pdf")]:
        a, n = after_account(p, sec["account"])
        res[name] = {"end_of_account_word": a, "next_word_x": n, "gap_pt": round(n - a, 2)}
    res["account_width_pt"] = round(font.text_length(sec["account"], 12), 2)
    res["space_width_pt"] = round(font.text_length(" ", 12), 2)
    res["digit_widths_pt"] = sorted({round(font.text_length(d, 12), 2) for d in "0123456789"})
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
