"""Merge per-catalogue sample dirs into one: python3 -I merge.py OUT_DIR IN_DIR...  (moves the CSV files)."""
import json, os, shutil, sys

out, ins = sys.argv[1], sys.argv[2:]
os.makedirs(out, exist_ok=True)
man = {'files': [], 'rejected': [], 'counts': {}}
for d in ins:
    m = json.load(open(os.path.join(d, 'manifest.json')))
    for f in m['files']:
        shutil.move(os.path.join(d, f['file']), os.path.join(out, f['file']))
    man['files'] += m['files']
    man['rejected'] += m['rejected']
    man['counts'].update(m['counts'])
json.dump(man, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
print(len(man['files']), 'files,', len(man['rejected']), 'rejected')
