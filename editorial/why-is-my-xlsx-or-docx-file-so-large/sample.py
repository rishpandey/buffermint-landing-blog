"""Sample open-licensed .xlsx and .docx files from three government CKAN catalogues (BufferMint blog, Dec 2026).

python3 -I sample.py --out DATA_DIR --only ca|uk|au [--xlsx 67] [--docx 34] [--seed 63]

For each catalogue and format it draws random datasets (random offsets into package_search with
fq=res_format:<FORMAT>, sorted by name), keeps only datasets under an open licence, picks one resource of
that format at random, downloads it whole if it is at most 50 MB (a cut ZIP can't be read, so a larger
file is rejected and recorded, not cut), checks it is a real Office Open XML package (a ZIP holding
[Content_Types].xml and xl/workbook.xml or word/document.xml), and writes DATA_DIR/manifest.json:
catalogue, format, dataset, licence, url, sha256, bytes. A file already in the sample (same SHA-256) is
rejected as a duplicate. Same seed, same offsets; the files themselves may change.
"""
import argparse, hashlib, io, json, os, random, re, sys, time, urllib.request, urllib.parse, zipfile

CATALOGUES = {
    'ca': 'https://open.canada.ca/data/api/3/action/package_search',
    'uk': 'https://ckan.publishing.service.gov.uk/api/action/package_search',
    'au': 'https://data.gov.au/data/api/3/action/package_search',
}
CAP = 50 * 1024 * 1024
DEADLINE = 180  # seconds per download
OPEN = re.compile(r'ogl|cc-by|cc-zero|cc0|odc-|other-pd|other-open|pdm|suudl|mb-omb|odla', re.I)
CLOSED = re.compile(r'nc|nd(-|$)|closed', re.I)
MAIN = {'XLSX': 'xl/workbook.xml', 'DOCX': 'word/document.xml'}
UA = {'User-Agent': 'BufferMint research (office file size study)'}


def is_open(lic):
    lic = lic or ''
    return bool(OPEN.search(lic)) and not CLOSED.search(lic.replace('cc-by', ''))


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def search(api, fmt, start):
    q = urllib.parse.urlencode({'fq': f'res_format:{fmt}', 'rows': 1, 'start': start, 'sort': 'name asc'})
    return get_json(f'{api}?{q}')['result']


def check_package(data, fmt):
    """Why the bytes aren't a usable package of this format, or None."""
    if data[:2] != b'PK':
        return 'not a ZIP'
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
        names = set(z.namelist())
    except zipfile.BadZipFile as e:
        return f'bad ZIP: {e}'
    if '[Content_Types].xml' not in names:
        return 'ZIP without [Content_Types].xml'
    if MAIN[fmt] not in names:
        return f'no {MAIN[fmt]} (another format)'
    return None


def download(url):
    req = urllib.request.Request(url, headers=UA)
    start, chunks, n = time.time(), [], 0
    with urllib.request.urlopen(req, timeout=60) as r:
        size = r.headers.get('Content-Length')
        if size and size.isdigit() and int(size) > CAP:
            raise ValueError(f'over 50 MB ({int(size)} bytes)')
        while True:
            b = r.read(1 << 16)
            if not b:
                break
            chunks.append(b); n += len(b)
            if n > CAP:
                raise ValueError('over 50 MB')
            if time.time() - start > DEADLINE:
                raise ValueError('download over 180 s')
    return b''.join(chunks)


def run(cat, api, fmt, want, seed, out, man, seen_sha):
    rng = random.Random(f'{seed}-{cat}-{fmt}')
    total = search(api, fmt, 0)['count']
    man['counts'][f'{cat}-{fmt}'] = total
    have = sum(1 for f in man['files'] if f['catalogue'] == cat and f['format'] == fmt)
    drawn = {(f['catalogue'], f['format'], f['offset']) for f in man['files'] + man['rejected']}
    while have < want:
        if len([d for d in drawn if d[:2] == (cat, fmt)]) >= total:
            print(cat, fmt, f'only {have} usable files', file=sys.stderr); break
        off = rng.randrange(total)
        if (cat, fmt, off) in drawn:
            continue
        drawn.add((cat, fmt, off))
        try:
            p = search(api, fmt, off)['results'][0]
        except Exception as e:  # noqa: BLE001
            print(cat, off, 'search failed', e, file=sys.stderr); time.sleep(3); drawn.discard((cat, fmt, off)); continue
        res = [r for r in p.get('resources', []) if (r.get('format') or '').strip().upper().lstrip('.') == fmt and r.get('url')]
        pick = rng.choice(res) if res else None
        rec = {'catalogue': cat, 'format': fmt, 'offset': off, 'dataset': p['name'], 'licence': p.get('license_id'),
               'url': pick['url'] if pick else None}
        if not is_open(p.get('license_id')):
            rec['why'] = 'licence not open'
        elif not pick:
            rec['why'] = f'no {fmt} resource with a URL'
        else:
            try:
                data = download(pick['url'])
                why = check_package(data, fmt)
                sha = hashlib.sha256(data).hexdigest()
                if why:
                    rec['why'] = why
                elif sha in seen_sha:
                    rec['why'] = 'duplicate of a file already sampled'
                else:
                    fn = f'{cat}-{fmt.lower()}-{have:03d}.{fmt.lower()}'
                    with open(os.path.join(out, fn), 'wb') as f:
                        f.write(data)
                    seen_sha.add(sha)
                    rec.update(file=fn, sha256=sha, bytes=len(data), fetched=time.strftime('%Y-%m-%d'))
                    have += 1
            except Exception as e:  # noqa: BLE001
                rec['why'] = f'download: {type(e).__name__}: {str(e)[:120]}'
        (man['rejected'] if 'why' in rec else man['files']).append(rec)
        json.dump(man, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
        print(cat, fmt, have, p['name'][:50], rec.get('why', 'ok'), flush=True)
        time.sleep(0.5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--only', choices=sorted(CATALOGUES), required=True)
    ap.add_argument('--xlsx', type=int, default=67)
    ap.add_argument('--docx', type=int, default=34)
    ap.add_argument('--seed', type=int, default=63)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    mpath = os.path.join(a.out, 'manifest.json')
    man = json.load(open(mpath)) if os.path.exists(mpath) else {'files': [], 'rejected': [], 'counts': {}}
    seen_sha = {f['sha256'] for f in man['files']}
    for fmt, want in (('XLSX', a.xlsx), ('DOCX', a.docx)):
        run(a.only, CATALOGUES[a.only], fmt, want, a.seed, a.out, man, seen_sha)
    json.dump(man, open(mpath, 'w'), indent=1)


if __name__ == '__main__':
    main()
