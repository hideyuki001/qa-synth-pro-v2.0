# QA Synth Pro · v2.0.1 正式公開版

**[すぐ使えるSTART.txt](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt)** · **[正式版ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip)** · [正式リリース](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/tag/v2.0.1)

[まずここから（日本語 / English）](START-HERE.md) · [英語ガイド](README.md) · [中文指南](README.zh.md) · [v2.0.1プロンプト（Raw）](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md)

**2027年1月2日公開のv2.0.1が推奨版です。** START.txtを開き、原文と訳文の2箇所を置き換えて、利用許可のあるAIに全文を1回送信します。Python・JSON・個別の有料APIは不要です。ZIPにはガイド、サンプル、任意のローカル検査ツールを収録しています。再現できるよう開発ブランチではなくバージョン固定の配布物を使用してください。

旧公開[RC2 ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip)は歴史的資料・互換性参照用です。正式タグ・公開ファイルを保全するため、元のZIP内にはリリース前の表記が残ることがあります。正式公開状態と最新の利用案内はこのオンラインガイドを参照してください。

[English](README.md) · [変更点](CHANGELOG.md) · [限界](LIMITS.md)

英日・中日の短文をレビューし、根拠を残すためのキットです。人または使用を許可したAIが翻訳を評価します。付属のPythonは引用と形式、元入力との一致を確認します。意味の正しさや納品可否は人が判断します。

## 4つの利用方法

1. **[Quick Start TXT](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt)**：一般利用者・翻訳者向け。原文と訳文を置換してAIに1回送信。
2. **[正式版ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip)**：ガイド・例・任意検査器付き。AI用プロンプトはインストール不要。
3. **[Git Clone](README.md#git-clone-developers-researchers-and-ai-agents)**：開発者・研究者・AIエージェント向け。正式タグを取得し、テストとサンプルで確認。Windowsの場合はpython3をpy -3に置換。
4. **[Fork](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)**：独自改善・統合希望者向け。自分のForkで作業し、原本を変更しない。[手順](README.md#fork-and-customize)。

[AIエージェント向け取得・検証ガイド](AGENT-QUICKSTART.md)。

## AIで評価する
[START.txt](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt) を使うか、[正式版quick-review.md（Raw）](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md) の全文と原文・訳文を利用許可のあるAIへ渡すだけです。評価の説明は標準で英語、日本語など希望言語を指定できます。文脈は任意です。Python・JSONは不要です。通常の回答では、**初回回答の先頭に「改善訳」または「暫定改善訳（確認待ち・納品保留）」の見出しとコピー可能な改善訳全文**を独立して表示します。原訳が最適ならその全文をそのまま表示し、HOLDでも安全に可能な暫定改善訳全文を提示します。完全な暫定訳が不可能ならPARTIALとして確定可能な部分のみ示し、仮定・曖昧性・確認事項は訳文の外へ分離します。納品判定は保留のままです。正訳でも具体的な利点があれば全文の別案を提示します。原訳が最適なら推奨表現と維持する理由を、不明点があれば暫定訳と確認方法を示します。必須の訂正と任意の変更は別です。

例（正訳への任意改善）  
原訳「詳細を表示するためには、ボタンをクリックしてください。」  
改善案「詳細を表示するには、ボタンをクリックしてください。」  
理由　「ため」を省いても、操作と目的は伝わります。

[任意改善](examples/refine.json) · [原訳維持](examples/keep.json) · [必須修正](examples/mandatory.json) · [確認待ち](examples/clarify.json)

JSONで保存する場合は [FORMAT.md](FORMAT.md) も渡し、下記の検査を使います。Pythonは提案の構造を検査します。文章の生成と意味の評価は人またはAIが担当します。

    python3 check.py examples/refine.json --input examples/original.json --require-recommendation

終了値3は人の確認待ちです。旧8項目の記録はオプションなしで読み込めます。新形式では引用を両方記入し、9番目の recommendation に改善方針・別案・理由・再確認・残存リスク・裁定の要否を記録します。HOLD時のみ任意の provisional（scope, text, assumptions）を追加できます。旧記録も従来どおり読み込めます。CLIが訳文を生成することはなく、存在しない暫定訳を捏造しません。

## 任意の記録検査（通常のAI利用には不要）
ZIPを展開して **check.py が入ったフォルダ** を開きます。手動ならUTF-8対応のエディタだけで試せます。初回5分は目標で、実地測定はありません。

1. [原文と訳文](examples/input.json) の only after approval が「承認前」に逆転しています。[記入例](examples/start.json) で修正箇所を確認します。
2. 自分の原本は source（原文）、target（訳文）、context（文脈・指定用語、なければ空文字）の3項目で別に保存。人が確認するか、利用許可のあるAIに [評価手順](review.md) と [出力指定](FORMAT.md) と原本を渡します。機密資料は無断送信しないでください。
3. 元の3文字列を変えずに verdict、source_quote、target_quote、reason、repair を加えた基本8項目（文字列）と recommendation（オブジェクト）を別のJSONファイルに保存。原訳の主体・受け手・否定・条件・数値・確実性を照合し、意訳を許容します。ERRORなら両方の原文通りの引用と修正後の訳文全体を記入。訳抜けは近くの語句を引用します。OKとHOLDの修正欄は空文字。HOLDの理由は具体的な質問で終えます（? または ？）。
4. 任意の検査は 同じフォルダで実行。Python 3.10以上、実測は3.12.16。追加依存なし。Windowsは python3 を py -3 に置換。

    python3 check.py examples/start.json --input examples/input.json

例の出力は VALID（形式適合）、ERROR（記入者の訳文判定）、MATCH（元入力一致）、UNVERIFIED（意味未検証）、PENDING（未承認）、auto_approve=false。終了値は3です。--input を省くと原本は未照合です。

|終了値|意味|
|---|---|
|1|記録不正・入力不一致・読取失敗|
|2|形式適合、要確認 HOLD|
|3|形式適合、OK または ERROR、人の確認待ち|
|64|引数誤り|
|0|ヘルプ表示。承認を表さない|

5. 理由と判定の矛盾、引用の対応、修正後の訳抜けと追加を人が確認。保留は暫定訳を確認し、質問を解決して再評価します。[採否票](decision.md)を別に残してください。自動承認機能はありません。

テストは `python3 -B -m unittest discover -s tests`。旧資料 legacy/ の疑似値は実測値ではありません。[MIT](LICENSE) の表示を保持してください。

人間用レポートではWindows由来のCRLF改行を通常の改行として表示します。原文・訳文・文脈の厳密照合やJSON原本は変更しません。単独のCRなど、表示を上書きする制御文字は引き続き拒否します。
