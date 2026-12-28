"""Where bench.py finds each clip in clips.json (stdlib only, so test_analyze.py can check it). bench_hf.py reads bench.py's ref.wav by clip id instead."""
import os

def clip_source(c, base="."):
  """(path to the lossless file, start in seconds). clips.json uses local_file/start_s; the run's own list used file/start."""
  path = c.get("local_file", c.get("file"))
  start = c.get("start_s", c.get("start"))
  if path is None or start is None:
    raise KeyError(f"clip {c.get('id')!r} needs local_file and start_s")
  return os.path.join(base, path), float(start)
