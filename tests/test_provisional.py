"""Regression for a missing first-response translation; synthetic only."""
import json
import unittest
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from qa_synth_pro.checker import human_report, validate

def record(scope="FULL"):
    row = {"source":"If the pump stops, it must be inspected before restarting the controller.",
           "target":"ポンプが停止した場合、コントローラを点検して再起動できます。",
           "context":"The referent of it is not specified.",
           "verdict":"HOLD","source_quote":"it must be inspected",
           "target_quote":"コントローラを点検","reason":"Obligation and timing changed; the referent is unresolved. Does it mean the pump or the controller?",
           "repair":"","recommendation":{"action":"CLARIFY","text":"","rationale":"Confirm the referent.",
           "recheck":"Restored obligation and timing, without resolving the referent.","risk":"HIGH","adjudication":True},
           "provisional":{"scope":scope,"text":"ポンプが停止した場合、コントローラを再起動する前に、その対象を点検しなければならない。",
                          "assumptions":"The referent is deliberately left unresolved; confirm the intended component."}}
    return row, {k:row[k] for k in ("source","target","context")}

class ProvisionalTests(unittest.TestCase):
    def test_hold_full_first(self):
        r,o=record()
        result=validate(r,o,True)
        self.assertEqual(result["provisional"],r["provisional"])
        self.assertEqual((result["verdict"],result["acceptance"],result["auto_approve"]),("HOLD","PENDING",False))
        out=human_report(r,o)
        self.assertTrue(out.startswith("PROVISIONAL IMPROVED TRANSLATION\n"+r["provisional"]["text"]+"\n\nOVERALL ASSESSMENT"))
        self.assertIn("DELIVERY READINESS\nHOLD",out)
        self.assertIn(r["provisional"]["assumptions"],out)
        self.assertIn("Meaning: UNVERIFIED",out)
    def test_partial_separate_and_not_full(self):
        r,o=record("PARTIAL")
        r["provisional"]["text"]="ポンプが停止した場合、コントローラを再起動する前に点検が必要です。"
        out=human_report(r,o)
        self.assertTrue(out.startswith("PROVISIONAL IMPROVED TRANSLATION (PARTIAL — not a complete draft)"))
        self.assertIn("DELIVERY READINESS\nHOLD",out)
    def test_legacy_hold_no_invented_translation(self):
        r,o=record(); del r["provisional"]
        out=human_report(r,o)
        self.assertIn("No provisional translation supplied",out)
        self.assertNotIn("PROVISIONAL IMPROVED TRANSLATION\n"+r["target"],out)
        self.assertNotIn("provisional",validate(r,o,True))
    def test_reject_invalid_provisional(self):
        for update in ({"scope":"FINAL"},{"text":""},{"text":"TODO"},{"assumptions":""},{"assumptions":True},{"unknown":"x"}):
            r,o=record();r["provisional"].update(update)
            with self.subTest(update=update), self.assertRaises(ValueError):
                validate(r,o,True)
    def test_nonhold_extension_rejected(self):
        r=json.loads((ROOT/"examples/keep.json").read_text(encoding="utf8"))
        r["provisional"]=record()[0]["provisional"]
        with self.assertRaises(ValueError):validate(r)
    def test_provisional_does_not_override_input_or_terminal_controls(self):
        r,o=record()
        with self.assertRaisesRegex(ValueError,"input mismatch"):
            validate(r,dict(o,context="changed"))
        r["provisional"]["text"]+="\x1b[2J"
        with self.assertRaisesRegex(ValueError,"terminal control"):
            human_report(r,o)
    def test_legacy_hold_and_full_candidate_keep_exit_contract(self):
        import subprocess,tempfile
        for extended in (True,False):
            r,o=record()
            if not extended: del r["provisional"]
            with tempfile.TemporaryDirectory() as d:
                a,b=Path(d)/"record.json",Path(d)/"input.json"
                a.write_text(json.dumps(r),encoding="utf8");b.write_text(json.dumps(o),encoding="utf8")
                cmd=[sys.executable,"-B",str(ROOT/"check.py"),str(a),"--input",str(b),"--require-recommendation"]
                for args in ([],["--human-report"]):
                    p=subprocess.run(cmd+args,capture_output=True)
                    self.assertEqual(p.returncode,2)
                    self.assertIn(b"HOLD",p.stdout)

    def test_standard_order_and_separate_wording(self):
        headings=["OVERALL ASSESSMENT","MANDATORY CORRECTIONS","OPTIONAL IMPROVEMENTS","CLARIFICATION REQUIRED","REVERIFICATION RESULTS","DELIVERY READINESS"]
        for name in ("keep","mandatory","refine","clarify","provisional-hold"):
            r=json.loads((ROOT/"examples"/(name+".json")).read_text(encoding="utf8"))
            o={k:r[k] for k in ("source","target","context")}
            out=human_report(r,o)
            offsets=[out.index("\n\n"+h+"\n") for h in headings]
            self.assertEqual(offsets,sorted(offsets))
            if r["verdict"]=="OK":
                self.assertEqual(out[:offsets[0]],"IMPROVED TRANSLATION\n"+r["target"])
            if r["verdict"]=="ERROR":
                self.assertEqual(out[:offsets[0]],"IMPROVED TRANSLATION\n"+r["repair"])
