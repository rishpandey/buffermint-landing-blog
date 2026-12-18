"""Re-save each .xlsx/.docx with LibreOffice headless and record the new size (BufferMint blog, Dec 2026).

    python3 -I resave.py DONE.jsonl DATA_DIR...      (appends one JSON line per file; files already in it are skipped)
    python3 -I -c "import json,sys; print(json.dumps([json.loads(l) for l in open(sys.argv[1])], indent=1))" DONE.jsonl > resave.json

One file at a time, LibreOffice 26.2 (`soffice --headless --convert-to xlsx|docx`), each file in a fresh
profile (the last one is deleted first), 180 s per file. (The published resave.json comes from two runs
of the earlier version, which shared one profile for the run and, in its first run, didn't kill soffice.bin
on a timeout: the first 118 results stand, the other 185 are from the second run; see research.md.) LibreOffice runs in its own process group, killed whole on a timeout: soffice hands work
to a soffice.bin child, and a child left running holds the profile so every later file would time out. A re-save rewrites every part (it drops unused styles and empty formatted cells, and may
change other things), so its size is a "what a re-save in another program gives" number, not a safe fix.
"""
import json, os, shutil, signal, subprocess, sys, tempfile, time


def resave(path, work):
    ext = os.path.splitext(path)[1].lstrip('.').lower()
    out = os.path.join(work, 'out')
    os.makedirs(out, exist_ok=True)
    shutil.rmtree(os.path.join(work, 'profile'), ignore_errors=True)  # every file starts with a fresh profile
    profile = 'file://' + os.path.join(work, 'profile')
    t = time.time()
    p = subprocess.Popen(['soffice', f'-env:UserInstallation={profile}', '--headless', '--norestore',
                          '--convert-to', ext, '--outdir', out, path],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try:
        stdout, stderr = p.communicate(timeout=180)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return {'error': 'over 180 s'}
    finally:
        try:
            os.killpg(p.pid, signal.SIGKILL)  # nothing of this run may outlive it
        except ProcessLookupError:
            pass
    res = os.path.join(out, os.path.basename(path))
    if p.returncode != 0 or not os.path.exists(res):
        return {'error': (stderr or stdout).decode(errors='replace')[-200:] or f'exit {p.returncode}'}
    n = os.path.getsize(res)
    os.remove(res)
    return {'resaved': n, 'seconds': round(time.time() - t, 1)}


def main():
    done_path, dirs = sys.argv[1], sys.argv[2:]
    done = set()
    if os.path.exists(done_path):
        done = {json.loads(l)['file'] for l in open(done_path) if l.strip()}
    work = tempfile.mkdtemp(prefix='resave-')
    try:
        with open(done_path, 'a') as log:
            for d in dirs:
                for fn in sorted(os.listdir(d)):
                    if fn.endswith(('.xlsx', '.docx')) and fn not in done:
                        r = {'file': fn, 'bytes': os.path.getsize(os.path.join(d, fn))}
                        r.update(resave(os.path.join(d, fn), work))
                        log.write(json.dumps(r) + '\n'); log.flush()
                        print(fn, r.get('resaved', r.get('error')), file=sys.stderr, flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
