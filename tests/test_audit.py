import json,sys,subprocess,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1]
class Contract(unittest.TestCase):
    def invoke(self,code,**updates):
        row=json.loads((root/'examples/start.json').read_text(encoding='utf8'))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'record.json'
            p.write_text(json.dumps(dict(row,**updates)))
            r=subprocess.run([sys.executable,"-B",'-I',str(root/'check.py'),str(p),'--input',str(root/'examples/input.json')],capture_output=True)
        self.assertEqual(r.returncode,code)
        result=json.loads(r.stdout)
        self.assertIs(result['auto_approve'],False)
        if code!=1:
            self.assertEqual((result['meaning'],result['acceptance'],result['input']),('UNVERIFIED','PENDING','MATCH'))
    def test_usage(self):
        self.assertEqual(subprocess.run([sys.executable,"-B",str(root/'check.py')],capture_output=True).returncode,64)
    def test_ok_conflict_pending(self):self.invoke(3,verdict='OK',repair='')
    def test_wrong_repair_pending(self):self.invoke(3,repair='Wrong meaning')
    def test_placeholder(self):self.invoke(1,repair='[ＴＯＤＯ]')
    def test_invisible(self):self.invoke(1,reason='\u200b\ufeff\u3164')
    def test_fake_change(self):self.invoke(1,repair='承認前に下書きを保存してください。\u200b')
    def test_hold(self):self.invoke(2,verdict='HOLD',repair='',reason='何の承認ですか？')
    def test_empty_hold(self):self.invoke(1,verdict='HOLD',repair='',reason='x')
    def test_tamper(self):self.invoke(1,context='changed')
    def test_valid(self):self.invoke(3)
