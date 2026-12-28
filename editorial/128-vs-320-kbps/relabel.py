"""Clip ids in bench runs were provisional; the published ids follow each source page's own description."""
import csv, json, sys
MAP = {"rock": "guitar-rock", "jazz-electronic": "piano-jazz", "electronic-vocal": "pop", "pop": "uzbek-song",
       "vocal": "russian-vocal", "indie": "australian-satire"}
def already_published(ids):
  """The map chains (electronic-vocal -> pop, pop -> uzbek-song), so a second run would merge two clips."""
  return any(i in MAP.values() and i not in MAP for i in ids) or "uzbek-song" in ids

def main(paths):
  for path in paths:
    if path.endswith(".json"):
      d = json.load(open(path))
      if already_published([c["id"] for c in d]): sys.exit(f"{path} already has the published ids")
      [c.update(id=MAP.get(c["id"], c["id"])) for c in d]
      json.dump(d, open(path, "w"), indent=1, ensure_ascii=False); continue
    rows = list(csv.DictReader(open(path, newline="")))
    if already_published({r["clip"] for r in rows}): sys.exit(f"{path} already has the published ids")
    for r in rows: r["clip"] = MAP.get(r["clip"], r["clip"])
    w = csv.DictWriter(open(path, "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
  main(sys.argv[1:])
