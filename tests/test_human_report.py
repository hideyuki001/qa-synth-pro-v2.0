"""Output routing and approval boundaries, not translation-quality claims."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qa_synth_pro.checker import human_report

def example(name):
    row=json.loads((ROOT/'examples'/f'{name}.json').read_text(encoding='utf8'))
    return row,{k:row[k] for k in ('source','target','context')}

class HumanReport(unittest.TestCase):
    def test_keep_original(self):
        r,o=example('keep');out=human_report(r,o);self.assertIn('candidate for human review\n'+r['target'],out);self.assertIn('Meaning: UNVERIFIED; acceptance: PENDING; auto_approve: false',out)
    def test_optional_never_automatic(self):
        r,o=example('refine');out=human_report(r,o);self.assertIn('candidate for human review\n'+r['target'],out);self.assertIn('Not applied automatically',out);self.assertNotIn('candidate for human review\n'+r['recommendation']['text'],out)
    def test_error_mandatory(self):
        r,o=example('mandatory');r['recommendation']['risk']='LOW';r['recommendation']['adjudication']=False;out=human_report(r,o);self.assertIn('candidate for human review\n'+r['repair'],out)
    def test_hold_no_final(self):
        r,o=example('clarify');out=human_report(r,o);self.assertIn('No final candidate',out);self.assertIn('DELIVERY READINESS\nHOLD',out);self.assertNotIn('candidate for human review\n'+r['target'],out)
    def test_adjudication_no_final(self):
        r,o=example('mandatory');r['recommendation']['risk']='HIGH';r['recommendation']['adjudication']=True;out=human_report(r,o);self.assertIn('PROVISIONAL WORDING',out);self.assertIn('No final candidate',out);self.assertNotIn('candidate for human review\n'+r['repair'],out)
    def test_input_required(self):
        r,o=example('keep');
        for original in (None,dict(o,context='changed')):
            with self.assertRaises(ValueError):human_report(r,original)
    def test_cli_input_bound_and_exit(self):
        row,orig=example('refine');
        with tempfile.TemporaryDirectory() as d:
            r=Path(d)/'record.json';o=Path(d)/'original.json';r.write_text(json.dumps(row));o.write_text(json.dumps(orig));base=[sys.executable,"-B",'-I',str(ROOT/'check.py'),str(r),'--human-report'];good=subprocess.run(base+['--input',str(o)],capture_output=True);bad=subprocess.run(base,capture_output=True);self.assertEqual(good.returncode,3);self.assertIn(b'FINAL TRANSLATION',good.stdout);self.assertEqual(bad.returncode,1);self.assertEqual(json.loads(bad.stdout)['record'],'INVALID')

    def test_raw_terminal_control_refused(self):
        r,o=example('keep');r['reason']='Evidence \x1b[2J text';
        with self.assertRaisesRegex(ValueError,'terminal control'):
            human_report(r,o)

    def test_report_utf8_under_legacy_stdout_encoding(self):
        r,o=example('refine')
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'record.json';b=Path(d)/'original.json';a.write_text(json.dumps(r));b.write_text(json.dumps(o));env=dict(os.environ,PYTHONIOENCODING='cp1252:strict')
            result=subprocess.run([sys.executable,'-B',str(ROOT/'check.py'),str(a),'--input',str(b),'--human-report'],env=env,capture_output=True)
            self.assertEqual(result.returncode,3)
            self.assertIn(r['target'],result.stdout.decode('utf-8'))
            self.assertNotIn(b'Traceback',result.stderr)
