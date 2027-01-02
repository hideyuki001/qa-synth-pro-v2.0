import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import check


def example(name):
    return json.loads((ROOT / 'examples' / (name + '.json')).read_text(encoding='utf8'))


class Recommendations(unittest.TestCase):
    def test_workflows(self):
        for name in ('refine', 'mandatory', 'clarify', 'keep'):
            with self.subTest(name=name):
                row = example(name)
                result = check.validate(row, require_recommendation=True)
                self.assertEqual(result['recommendation'], row['recommendation'])
                self.assertFalse(result['auto_approve'])
                self.assertEqual(result['acceptance'], 'PENDING')

    def test_error_can_refine_after_repair(self):
        row = example('mandatory')
        row['recommendation'].update(action='REFINE', text='承認後に限り、下書きを保存してください。')
        self.assertEqual(check.check(row), 'ERROR')
        for key in ('repair', 'target'):
            row['recommendation']['text'] = row[key]
            with self.assertRaises(ValueError):
                check.check(row)

    def test_legacy(self):
        self.assertEqual(check.check(example('start')), 'ERROR')
        with self.assertRaises(ValueError):
            check.check(example('start'), True)

    def test_invalid_recommendations(self):
        for name, update in [('refine',dict(text='')), ('refine',dict(text='TODO')),
                             ('refine',dict(rationale=' ')), ('refine',dict(recheck='')),
                             ('refine',dict(adjudication=1)), ('refine',dict(risk='HIGH')),
                             ('keep',dict(text='書き換え')), ('keep',dict(action='CLARIFY')),
                             ('clarify',dict(action='KEEP')), ('clarify',dict(risk='LOW')),
                             ('clarify',dict(adjudication=False)), ('clarify',dict(text='決め打ち'))]:
            row=example(name)
            row['recommendation'].update(update)
            with self.subTest(name=name,update=update), self.assertRaises(ValueError):
                check.check(row)

    def test_missing_evidence(self):
        for key in ('source_quote', 'target_quote'):
            row=example('keep')
            row[key]=''
            with self.assertRaises(ValueError):
                check.check(row)

    def test_cli(self):
        for name, code in [('refine',3),('start',1),('clarify',2)]:
            r=subprocess.run([sys.executable,"-B",'-I','check.py','examples/'+name+'.json',
                              '--require-recommendation'],cwd=ROOT,capture_output=True)
            self.assertEqual(r.returncode,code)
            self.assertFalse(json.loads(r.stdout)['auto_approve'])
