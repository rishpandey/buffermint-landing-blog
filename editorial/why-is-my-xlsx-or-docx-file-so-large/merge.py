"""Merge the per-catalogue manifests into one manifest.json (BufferMint blog, Dec 2026).

    python3 -I merge.py DATA_DIR/ca/manifest.json DATA_DIR/uk/manifest.json DATA_DIR/au/manifest.json > manifest.json
"""
import json, re, sys
from collections import Counter

out = {'files': [], 'rejected': [], 'counts': {}, 'rejected_why': {}}
for p in sys.argv[1:]:
    m = json.load(open(p))
    out['files'] += m['files']
    out['rejected'] += m['rejected']
    out['counts'].update(m['counts'])


def reason(why):
    """A download failure grouped by its exception; our own ValueError reasons keep their words, not their numbers
    ("download: ValueError: over 50 MB"); anything else is kept as it is."""
    if not why.startswith('download: '):
        return why
    parts = why.split(': ', 2)
    if len(parts) == 3 and parts[1] == 'ValueError' and parts[2].startswith(('over ', 'download over', 'empty', 'no line')):
        return 'download: ValueError: ' + re.sub(r'\s*\([^)]*\)', '', parts[2])
    return ': '.join(parts[:2])


why = Counter(reason(r['why']) for r in out['rejected'])
out['rejected_why'] = dict(why.most_common())
json.dump(out, sys.stdout, indent=1)
