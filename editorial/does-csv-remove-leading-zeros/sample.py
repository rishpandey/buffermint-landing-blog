"""Sample open-licensed CSV files from three government CKAN catalogues (BufferMint blog, Dec 2026).

python3 -I sample.py --out DATA_DIR [--per 167] [--seed 62] [--only ca|uk|au]

(We ran the three catalogues as three processes, each with --only and its own DATA_DIR, then
merged the manifests with merge.py; each catalogue has its own random stream, seed-<catalogue>.)

For each catalogue it draws random datasets (random offsets into package_search, sorted by name),
keeps only datasets under an open licence (OPEN below), picks one CSV resource at random, downloads at most 20 MB
(a larger file is cut at the last line break before 20 MB, and marked truncated), rejects HTML, zip
and binary replies, and writes DATA_DIR/manifest.json: catalogue, dataset, licence, url, sha256,
bytes, truncated. Rerunning with the same seed draws the same offsets; the files may have changed.
"""
import argparse, hashlib, json, os, random, re, sys, time, urllib.request, urllib.parse

CATALOGUES = {
    'ca': 'https://open.canada.ca/data/api/3/action/package_search',
    'uk': 'https://ckan.publishing.service.gov.uk/api/action/package_search',
    'au': 'https://data.gov.au/data/api/3/action/package_search',
}
CAP = 20 * 1024 * 1024
DEADLINE = 120  # seconds per download
# Open licences (Open Definition: no non-commercial or no-derivatives terms). CKAN's own isopen flag
# is false for Canada's government licences, so the licence id decides.
OPEN = re.compile(r'ogl|cc-by|cc-zero|cc0|odc-|other-pd|other-open|pdm|suudl|mb-omb|odla', re.I)
CLOSED = re.compile(r'nc|nd(-|$)|closed', re.I)


def is_open(lic):
    lic = lic or ''
    return bool(OPEN.search(lic)) and not CLOSED.search(lic.replace('cc-by', ''))
UA = {'User-Agent': 'BufferMint research (CSV type study)'}


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def search(api, start, rows=1):
    q = urllib.parse.urlencode({'fq': 'res_format:CSV', 'rows': rows, 'start': start, 'sort': 'name asc'})
    return get_json(f'{api}?{q}')['result']


def looks_like_text(head):
    h = head.lstrip()[:200].lower()
    if h.startswith((b'<!doctype', b'<html', b'<?xml', b'{', b'[')):
        return False
    if head[:2] == b'PK' or b'\x00' in head[:4096]:
        return False
    return True


def download(url, path):
    req = urllib.request.Request(url, headers=UA)
    start, chunks, n = time.time(), [], 0
    with urllib.request.urlopen(req, timeout=60) as r:
        ctype = (r.headers.get('Content-Type') or '').lower()
        if any(k in ctype for k in ('zip', 'html', 'spreadsheet', 'excel', 'pdf', 'json')):
            raise ValueError(f'content type {ctype[:40]}')
        while n <= CAP:
            b = r.read(1 << 16)
            if not b:
                break
            chunks.append(b); n += len(b)
            if time.time() - start > DEADLINE:
                raise ValueError('download over 120 s')
    data = b''.join(chunks)
    truncated = len(data) > CAP
    if truncated:
        data = data[:CAP]
        cut = data.rfind(b'\n')
        if cut <= 0:
            raise ValueError('no line break in first 20 MB')
        data = data[:cut + 1]
    if not data.strip():
        raise ValueError('empty')
    if not looks_like_text(data[:8192]):
        raise ValueError('not a text CSV (html, json, zip or binary)')
    with open(path, 'wb') as f:
        f.write(data)
    return hashlib.sha256(data).hexdigest(), len(data), truncated


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--per', type=int, default=167)
    ap.add_argument('--seed', type=int, default=62)
    ap.add_argument('--only', choices=sorted(CATALOGUES))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    mpath = os.path.join(a.out, 'manifest.json')
    man = json.load(open(mpath)) if os.path.exists(mpath) else {'files': [], 'rejected': [], 'counts': {}}
    done_ds = {(f['catalogue'], f['dataset']) for f in man['files']} | {(f['catalogue'], f['dataset']) for f in man['rejected']}
    for cat, api in CATALOGUES.items():
        if a.only and cat != a.only:
            continue
        rng = random.Random(f'{a.seed}-{cat}')
        total = search(api, 0)['count']
        man['counts'][cat] = total
        have = sum(1 for f in man['files'] if f['catalogue'] == cat)
        seen = set()
        while have < a.per:
            if len(seen) >= total:  # every dataset drawn: the catalogue can't give --per usable files
                print(cat, f'only {have} usable files in {total} datasets', file=sys.stderr)
                break
            off = rng.randrange(total)
            if off in seen:
                continue
            seen.add(off)
            try:
                p = search(api, off)['results'][0]
            except Exception as e:  # noqa: BLE001
                print(cat, off, 'search failed', e, file=sys.stderr); time.sleep(2); continue
            ds = p['name']
            res = [r for r in p.get('resources', []) if (r.get('format') or '').strip().upper() == 'CSV' and r.get('url')]
            pick = rng.choice(res) if res else None
            if (cat, ds) in done_ds:
                have = sum(1 for f in man['files'] if f['catalogue'] == cat)
                continue
            rec = {'catalogue': cat, 'offset': off, 'dataset': ds, 'licence': p.get('license_id'),
                   'url': pick['url'] if pick else None}
            if not is_open(p.get('license_id')):
                rec['why'] = 'licence not open'; man['rejected'].append(rec)
            elif not pick:
                rec['why'] = 'no CSV resource with a URL'; man['rejected'].append(rec)
            else:
                fn = f'{cat}-{len(man["files"]):04d}.csv'
                try:
                    sha, n, trunc = download(pick['url'], os.path.join(a.out, fn))
                    rec.update(file=fn, sha256=sha, bytes=n, truncated=trunc, fetched=time.strftime('%Y-%m-%d'))
                    man['files'].append(rec); have += 1
                except Exception as e:  # noqa: BLE001
                    rec['why'] = f'download: {type(e).__name__}: {str(e)[:120]}'; man['rejected'].append(rec)
            done_ds.add((cat, ds))
            json.dump(man, open(mpath, 'w'), indent=1)
            print(cat, have, ds[:50], rec.get('why', 'ok'), flush=True)
            time.sleep(0.5)
    json.dump(man, open(mpath, 'w'), indent=1)


if __name__ == '__main__':
    main()
