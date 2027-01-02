"""Regression: translated section headings without modifying supplied wording."""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qa_synth_pro.checker import human_report

class LocaleReport(unittest.TestCase):
    def test_localized_headings_preserve_translation_and_hold(self):
        labels={
          "ja":("改善訳","暫定改善訳（正式納品保留）", "総合評価","必須修正","任意改善","確認事項","再検証結果","納品準備状態"),
          "zh-Hans":("改善译文","暂定改善译文（暂缓正式交付）","总体评价","必需修正","可选改进","待确认事项","复核结果","交付准备状态"),
          "zh-Hant":("改善譯文","暫定改善譯文（暫緩正式交付）","整體評估","必要修正","選擇性改善","待確認事項","複核結果","交付準備狀態"),
        }
        for name in ("keep","mandatory","provisional-hold"):
            r=json.loads((ROOT/"examples"/(name+".json")).read_text(encoding="utf8"))
            o={k:r[k] for k in ("source","target","context")}
            hold=r["verdict"]=="HOLD"
            candidate=r["provisional"]["text"] if hold else r["repair"] or r["target"]
            for lang,h in labels.items():
                with self.subTest(name=name,lang=lang):
                    report=human_report(r,o,lang)
                    self.assertTrue(report.startswith(h[1 if hold or r["recommendation"]["adjudication"] else 0]+"\n"+candidate+"\n\n"+h[2]))
                    offsets=[report.index("\n\n"+x+"\n") for x in h[2:]]
                    self.assertEqual(offsets,sorted(offsets))
                    self.assertIn("Meaning: UNVERIFIED; acceptance: PENDING; auto_approve: false",report)
                    if hold:self.assertIn(h[-1]+"\nHOLD",report)
        with self.assertRaisesRegex(ValueError,"unsupported report language"):
            human_report(r,o,"unknown")

    def test_cli_locale_is_render_only_and_preserves_exit(self):
        r=json.loads((ROOT/"examples/provisional-hold.json").read_text(encoding="utf8"))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"original.json"
            p.write_text(json.dumps({k:r[k] for k in ("source","target","context")}),encoding="utf8")
            args=[sys.executable,"-B",str(ROOT/"check.py"),str(ROOT/"examples/provisional-hold.json"),"--input",str(p),"--report-language","ja"]
            good=subprocess.run(args+["--human-report"],capture_output=True)
            self.assertEqual(good.returncode,2)
            self.assertIn("暫定改善訳（正式納品保留）".encode(),good.stdout)
            self.assertEqual(subprocess.run(args,capture_output=True).returncode,64)
