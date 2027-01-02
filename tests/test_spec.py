"""Keep the machine-readable integration contract aligned with public examples."""
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qa_synth_pro.checker import validate

class IntegrationSpec(unittest.TestCase):
    def test_nine_field_shape_and_output_contract(self):
        schema=json.loads((ROOT/'spec/review-record.schema.json').read_text(encoding='utf8'))
        contract=json.loads((ROOT/'spec/cli-contract.json').read_text(encoding='utf8'))
        self.assertEqual(set(schema['required']) | {'provisional'},set(schema['properties']))
        self.assertEqual(set(contract['original']['fields']),{'source','target','context'})
        self.assertEqual(contract['exit_codes']['2'],'valid HOLD pending clarification')
        self.assertEqual(contract['exit_codes']['3'],'valid OK or ERROR pending review')
        for name in ('refine','mandatory','keep','clarify','complex-review','zh-tw-review'):
            with self.subTest(name=name):
                row=json.loads((ROOT/'examples'/f'{name}.json').read_text(encoding='utf8'))
                self.assertEqual(set(row),set(schema['required']))
                self.assertEqual(set(row['recommendation']),set(schema['properties']['recommendation']['required']))
                self.assertIn(row['verdict'],schema['properties']['verdict']['enum'])
                result=validate(row,{k:row[k] for k in contract['original']['fields']},True)
                for k,v in contract['valid_output_guarantees'].items():
                    self.assertEqual(result[k],v)
