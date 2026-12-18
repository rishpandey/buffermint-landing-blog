"""Merge the per-catalogue manifests into one manifest.json (BufferMint blog, Dec 2026).

    python3 -I merge.py DATA_DIR/ca/manifest.json DATA_DIR/uk/manifest.json DATA_DIR/au/manifest.json > manifest.json
"""
import json, sys
from collections import Counter

out = {'files': [], 'rejected': [], 'counts': {}, 'rejected_why': {}}
for p in sys.argv[1:]:
    m = json.load(open(p))
    out['files'] += m['files']
    out['rejected'] += m['rejected']
    out['counts'].update(m['counts'])
# a download failure keeps its exception and the start of its message ("download: ValueError: over 50 MB")
why = Counter(': '.join(r['why'].split(': ')[:3])[:60] if r['why'].startswith('download') else r['why'] for r in out['rejected'])
out['rejected_why'] = dict(why.most_common())
json.dump(out, sys.stdout, indent=1)
