"""Regression cases for short UI labels and literal technical corrections."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check


def review(target, repair):
    original = dict(source=repair or 'label', target=target, context='UI')
    record = dict(original, verdict='ERROR', source_quote=original['source'],
                  target_quote=target, reason='記号が違います', repair=repair)
    return check.validate(record, original)


class Symbols(unittest.TestCase):
    def test_operators_and_ui(self):
        for target, repair in [('>', '≥'), ('<', '<='), ('=', '!='), ('/', '%'),
                               ('+', '−'), ('&', '&&'), ('<-', '→'), ('×', '÷'),
                               ('?', '!'), ('off', '⚙'), ('!=', '=')]:
            with self.subTest(repair=repair):
                result = review(target, repair)
                self.assertIs(result['auto_approve'], False)
                self.assertEqual(result['acceptance'], 'PENDING')

    def test_combining_changes(self):
        for target, repair in [('は', 'は\u3099'), ('e', 'e\u0301'), ('=', '=\u0338')]:
            with self.subTest(repair=repair):
                self.assertEqual(review(target, repair)['verdict'], 'ERROR')

    def test_empty_or_dummy(self):
        for repair in ['\u200b', '\u0301', '\ufe0f', '⠀', '[ＴＯＤＯ]', '修正案を入力', '...']:
            with self.subTest(repair=repair), self.assertRaises(ValueError):
                review('x', repair)

    def test_equivalent_changes(self):
        for target, repair in [('≥', '≥\u200b'), ('é', 'e\u0301'), ('≠', '=\u0338')]:
            with self.subTest(repair=repair), self.assertRaises(ValueError):
                review(target, repair)

    def test_literal_input(self):
        row = dict(source='≠', target='=', context='', source_quote='=\u0338',
                   target_quote='=', verdict='ERROR', reason='Wrong sign', repair='≠')
        with self.assertRaises(ValueError):
            check.check(row)
        with self.assertRaises(ValueError):
            check.check(dict(row, source_quote='≠', reason='!'))
