"""Clip ids in bench runs were provisional; the published ids follow each source page's own description."""
import csv, json, sys
MAP = {"rock": "guitar-rock", "jazz-electronic": "piano-jazz", "electronic-vocal": "pop", "pop": "uzbek-song",
       "vocal": "russian-vocal", "indie": "australian-satire"}
for path in sys.argv[1:]:
  if path.endswith(".json"):
    d = json.load(open(path)); [c.update(id=MAP.get(c["id"], c["id"])) for c in d]
    json.dump(d, open(path, "w"), indent=1, ensure_ascii=False); continue
  rows = list(csv.DictReader(open(path, newline="")))
  for r in rows: r["clip"] = MAP.get(r["clip"], r["clip"])
  w = csv.DictWriter(open(path, "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
