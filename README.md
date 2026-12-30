# 🔁 QA Synth Pro v2.0 — Structural Translation Self-Review Template  

## [Try QA Synth Pro 2.0.1-rc2 / 公開試験版を試す](https://github.com/hideyuki001/qa-synth-pro-v2.0/tree/v2.0.1-rc2)

**[Download RC2 ZIP / 試験版ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip)** · [日本語の使い方](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/README.ja.md) · [English guide](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/README.md)

**[AI review prompt / AIに渡す評価手順](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/review.md)** · [Example / 正訳への改善案](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/refine.json) · [JSON format / 記録形式](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/FORMAT.md)

Give the AI review prompt, source, translation and context to your AI. Every review includes a recommendation with a reason. Mandatory corrections and optional rewrites are separate.

AIに評価手順と原文・訳文・文脈を渡すと、毎回、改善案と理由を提示します。正訳でも読みやすくできる場合は別案を示し、原訳が最適なら維持する理由を、判断に必要な情報が足りなければ確認方法を示します。

RC2 adds a local Python checker for review records, quoted passages and original input. A human still decides whether a translation is correct.

RC2では、記録の形式・引用箇所・原本との一致を手元で確認できます。訳文の意味や修正案の採否は人が判断します。

## v2.0 · Manual template / 手動テンプレート

**[⬇ Download v2.0 ZIP / 旧版ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/hideyuki001.zip)** · **[Fork / 自分のGitHubに複製](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)** · [EN → JA example / 英日レビュー例](examples/en-ja_review.md)

Download the current repository as a ZIP to try the template. No fork or installation is required. To customize your own copy on GitHub, sign in and select **Fork**.

ZIPにはダウンロード時点の本家のファイルが入っています。利用だけならForkやインストールは不要です。自分のGitHubで編集する場合は、ログインして **Fork** を選んでください。

### Quick start / はじめに

1. Unzip and open [the sample review](examples/en-ja_review.md).  
   ZIPを展開し、`examples/en-ja_review.md` をテキストエディタで開きます。
2. Compare your source and draft using [the five review axes](docs/self_review_axes.md).  
   `docs/self_review_axes.md` の5つの観点で原文と訳文を照合します。
3. Record the passage, issue, evidence and suggested edit. Flag uncertain cases for human review.  
   該当箇所、問題点、根拠、修正案を記録します。判断が難しい場合は保留にして人が確認します。

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)  
[![GitHub stars](https://img.shields.io/github/stars/hideyuki001/qa-synth-pro-v2.0?style=social)](https://github.com/hideyuki001/qa-synth-pro-v2.0/stargazers)  
[![Release](https://img.shields.io/github/v/release/hideyuki001/qa-synth-pro-v2.0)](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases)  

🎯 **Intended Audience**  
Translators, translation trainees, educators, RLHF data curators

This repository provides a **structured and retrainable self-review template** for translation quality assurance, focusing on **sentence-level structural fidelity** and **AI-alignment suitability**.

---

## 📐 Evaluation Axes (5D + Optional)

1. **Semantic Layout** – Semantic core retention, syntax node mapping  
2. **Structural Flow** – Syntactic trunk stability, punctuation, conjunction usage  
3. **Spacetime Dynamics** – Temporal, causal, and emotional sequencing  
4. **FPE Standards** – Post-editing corrections, style appropriateness, register consistency  
5. **Neural Alignment** – Syntactic reproducibility, parallel corpus suitability  

💭 **Optional**: Translation Resonance – Rhythm, imagery, poetic cadence

---

## 📘 Documentation

- `docs/system_instructions.md` → Full specification (8000 chars, transparency & reproducibility)  
- `docs/scoring_logic.md` → Pseudo BLEU/ROUGE structural scoring logic  
- `docs/self_review_axes.md` → Five-axis evaluation guide  
- `docs/examples.md` → Sample reviews with revision proposals  

---

## 🧪 Examples

- `examples/en-ja_review.md` → English→Japanese review case  
- `examples/cn-ja_review.md` → Chinese→Japanese review case  
- `examples/en-fr_review.md` → English→French review case  

---

## 📂 Repository Structure

- `docs/` → Full specifications & guides  
- `examples/` → Case studies (EN→JA, CN→JA, EN→FR, …)  
- `templates/` → Self-review forms for Notion, Google Docs, Word (planned)  

---

## ⚙️ Deployment

✅ Usable as a self-review sheet in **Notion / Google Docs / Word**  
✅ Compatible with BLEU/ROUGE auto-scores (comparative comments)  
✅ Exportable to JSON/CSV for **RLHF training and translation QA education**

---

## 🚀 Usage

Try this example / 練習用の例

| Item / 項目 | Review / レビュー |
| --- | --- |
| Source / 原文 | Save the draft only after approval. |
| Draft / 訳文 | 承認前に下書きを保存してください。 |
| Issue / 問題 | “Before” reverses the timing. 「承認前」は原文の条件と逆です。 |
| Revision / 修正案 | 承認後にのみ下書きを保存してください。 |

This is a manual review template. The illustrative scores in the guide are not measured BLEU or ROUGE results.

手動レビュー用のテンプレートです。ガイドの疑似スコアはBLEU・ROUGEの実測値ではありません。
