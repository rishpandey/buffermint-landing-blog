"""measure.py keeps the other hashes' figures when one is rerun (code review 2026-12-25). Needs no bcrypt or argon2:
the hash libraries are stubbed. Run with the calc tests: python3 -I -m unittest discover -s <this folder> -p 'test_*.py'"""
import importlib
import json
import os
import shutil
import sys
import tempfile
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_measure(tmp):
    for name in ("bcrypt", "argon2", "argon2.low_level"):
        mod = types.ModuleType(name)
        sys.modules[name] = mod
    sys.modules["bcrypt"].__version__ = "stub"
    sys.modules["argon2.low_level"].Type = types.SimpleNamespace(ID=2)
    sys.modules["argon2.low_level"].hash_secret_raw = lambda *a, **k: b""
    sys.path.insert(0, HERE)
    m = importlib.import_module("measure")
    m.HERE = tmp
    m.importlib.metadata.version = lambda name: "stub"
    return m


class Rerun(unittest.TestCase):
    def test_one_hash_rerun_keeps_the_rest(self):
        tmp = tempfile.mkdtemp()
        try:
            m = load_measure(tmp)
            os.makedirs(os.path.join(tmp, "results"))
            with open(os.path.join(tmp, "results", "cpu.json"), "w") as f:
                json.dump({"rates_hps": {"md5": 4e6, "bcrypt_12": 4.0}}, f)
            m.TESTS["bcrypt_12"] = lambda: 3.5
            sys.argv = ["measure.py", "bcrypt_12"]
            m.main()
            with open(os.path.join(tmp, "results", "cpu.json")) as f:
                out = json.load(f)
            self.assertEqual(out["rates_hps"], {"md5": 4e6, "bcrypt_12": 3.5})
            self.assertEqual(out["rerun"], ["bcrypt_12"])
        finally:
            shutil.rmtree(tmp)


class CpuName(unittest.TestCase):
    def test_no_proc_cpuinfo_falls_back(self):
        tmp = tempfile.mkdtemp()
        try:
            m = load_measure(tmp)
            self.assertEqual(m.cpu_name(os.path.join(tmp, "missing")), m.platform.processor())
            p = os.path.join(tmp, "cpuinfo")
            with open(p, "w") as f:
                f.write("processor\t: 0\nmodel name\t: Test CPU 9000\n")
            self.assertEqual(m.cpu_name(p), "Test CPU 9000")
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
