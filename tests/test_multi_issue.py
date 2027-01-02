"""Record compatibility, not translation-accuracy scoring."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qa_synth_pro import validate

class MultiIssue(unittest.TestCase):
    def test_examples(self):
        for name in ("complex","zh-tw"):
            with self.subTest(name=name):
                f=ROOT/"examples"/(name+"-review.json")
                o=ROOT/"examples"/(name+"-original.json")
                proc=subprocess.run([sys.executable,"-B","-I",str(ROOT/"check.py"),str(f),"--input",str(o),"--require-recommendation"],capture_output=True)
                self.assertEqual(proc.returncode,3)
                result=json.loads(proc.stdout)
                self.assertEqual((result["input"],result["meaning"],result["acceptance"]),("MATCH","UNVERIFIED","PENDING"))
                self.assertFalse(result["auto_approve"])

    def test_tampered_anchor(self):
        row=json.loads((ROOT/"examples/complex-review.json").read_text(encoding="utf8"))
        original=json.loads((ROOT/"examples/complex-original.json").read_text(encoding="utf8"))
        with self.assertRaises(ValueError):
            validate(dict(row,source_quote="nonexistent threshold"),original,True)
        # Even a misleading explanatory claim is not semantic proof.
        out=validate(dict(row,reason="A threshold of 100 bar was omitted."),original,True)
        self.assertEqual(out["meaning"],"UNVERIFIED")
        self.assertFalse(out["auto_approve"])
