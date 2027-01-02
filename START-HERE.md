# QA Synth Pro — Start here / はじめに

**Check an English or Chinese → Japanese translation with an AI you already use. No programming, JSON, Python or separate paid API needed.** **[v2.0.1 is the official recommended release](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/tag/v2.0.1).** Published January 2, 2027. The AI host performs the language review; this package cannot guarantee translation accuracy.

## 使い方（日本語）

**[正式版QA-Synth-Pro-START.txtをダウンロード](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt)** し、ファイルを開き、原文・訳文の2箇所を置き換えて全文をAIに1回送信するだけです。文脈は任意。文書・サンプル付きの[正式版ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip)も利用できます。以下は単独プロンプトを直接コピーする場合の手順です。

1. [quick-review.md (v2.0.1)](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1/quick-review.md) をテキストとして開き、全文を利用許可のあるAIの新規チャットの入力欄に貼り付けます（まだ送信しません）。[ブラウザで直接開く（Raw）](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md)。
2. その下に、原文と訳文を次の形式で追記し、まとめて1回送信します。文脈・指定用語はある場合のみ、入力してください。

```text
原文：
（ここに英語または中国語の原文）

訳文：
（ここに日本語の訳文）

説明は日本語でお願いします。
```

3. 回答の先頭の「改善訳」見出しの直後に出る改善訳全文（HOLDでは「暫定改善訳（確認待ち・納品保留）」）をコピーし、必須修正、確認事項、再検証結果を確認します。評価（原訳の問題）と納品準備状態（提示された改善訳の状態）は別です。「要修正」と「人による確認待ち」が同時に表示されても矛盾しません。正式納品可否は人が判断します。同じチャットなら次回は原文・訳文だけを送ってください。

**すぐ試す例**（架空の文、正解を先にAIへ渡さないでください）：

```text
原文：Save the file only after approval.
訳文：承認前にファイルを保存してください。
説明は日本語でお願いします。
```

期待結果：改善訳には「承認後に限り」が含まれ、承認前への逆転が必須修正として説明されます。これは簡易動作確認で、専門翻訳の精度保証ではありません。

## Quick start (English)

**[Download the official QA-Synth-Pro-START.txt](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt)**, open it, replace the source and draft placeholders and send its entire contents once. Context is optional. [Full release ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip) includes documentation and examples. Alternatively use the following steps.

1. Copy the complete [quick-review.md (v2.0.1)](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1/quick-review.md) ([raw text](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md)) into the composer of a new chat in an authorized AI host (do not send yet).
2. Append the English/Chinese source and Japanese draft below the prompt, and send the combined message once. Context and terminology are optional. Explanations default to English; Japanese is produced for the candidate.
3. Copy the entire fenced text below the visible localized Improved translation (or Provisional improved translation) heading. Review required corrections, uncertainty and recheck results. Assessment describes the original draft; readiness describes the proposed candidate. REVISE and READY FOR HUMAN REVIEW can coexist. HOLD is provisional, not delivery approval. Send only the next source/draft pair in the same chat.

[Another practice example / 別の練習例](examples/first-review.md). First smoke test: use the example above; expect the candidate to preserve “only after approval,” not “before approval.”

> The released tag and files are preserved exactly. If the bundled guide still labels v2.0.1 as a candidate, that reflects preparation before release. Use this online guide for release status. / 正式タグと配布ファイルを固定しているため、ZIP内の旧表記は公開前の履歴です。正式公開の状態はこのガイドを参照してください。

## If something does not work / 困ったとき

- No full translation? Check that both texts and all of quick-review.md were supplied, then start a fresh chat if prior instructions conflict. The AI host can still fail; do not treat an unverified draft as final. / 全文がない場合は原文・訳文とプロンプト全文を確認。過去の指示が競合している場合は新規チャットへ。
- Missing information? HOLD with safe provisional or explicitly partial text is intentional. Ask the client/author to resolve the ambiguity. / HOLDは納品不可の保留。未確定事項を確認。
- Confidential work? Only use an AI approved for that content. / 機密原稿は許可されたAI環境のみ。
- No AI access? The optional offline CLI checks existing review records; it does **not** generate translations. See [INSTALL.md](INSTALL.md) and [FORMAT.md](FORMAT.md) only if needed.

[日本語ガイド](README.ja.md) · [English documentation](README.md) · [中文指南](README.zh.md) · [AI agent guide](AGENT-QUICKSTART.md) · [Known limits](LIMITS.md)
