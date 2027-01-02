"""Source entry-point parity over existing public examples."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class EntryPoints(unittest.TestCase):
    def test_example_parity(self):
        for name, code in [("start",3),("refine",3),("mandatory",3),("keep",3),("clarify",2)]:
            with self.subTest(name=name):
                # Some examples use a different original: construct the
                # original from the public example to test exact input binding.
                row = json.loads((ROOT / "examples" / (name + ".json")).read_text(encoding="utf8"))
                with tempfile.TemporaryDirectory() as tmp:
                    original = Path(tmp) / "original.json"
                    original.write_text(json.dumps({k: row[k] for k in ("source","target","context")}), encoding="utf8")
                    args = [str(ROOT / "examples" / (name + ".json")), "--input", str(original)]
                    if name != "start": args.append("--require-recommendation")
                    legacy = subprocess.run([sys.executable,"-B","-I",str(ROOT/"check.py"),*args],cwd=tmp,capture_output=True)
                    module = subprocess.run([sys.executable,"-B","-m","qa_synth_pro",*args],cwd=ROOT,capture_output=True)
                    self.assertEqual((legacy.returncode,module.returncode),(code,code))
                    self.assertEqual(legacy.stdout,module.stdout)
                    out=json.loads(module.stdout)
                    self.assertEqual((out["meaning"],out["acceptance"],out["input"]),("UNVERIFIED","PENDING","MATCH"))
                    self.assertFalse(out["auto_approve"])

    def test_usage_parity(self):
        with tempfile.TemporaryDirectory() as tmp:
            for args in [[], ["--help"], ["--unknown"]]:
                with self.subTest(args=args):
                    a=subprocess.run([sys.executable,"-B","-I",str(ROOT/"check.py"),*args],cwd=tmp,capture_output=True)
                    b=subprocess.run([sys.executable,"-B","-m","qa_synth_pro",*args],cwd=ROOT,capture_output=True)
                    self.assertEqual(a.returncode,b.returncode)
