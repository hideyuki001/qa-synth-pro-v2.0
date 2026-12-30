# 2.0.1-rc2 · public preview / 公開試験版
AI review update / AI評価の更新 · Every new review includes an optional improvement, a justified keep decision or a clarification step, plus residual risk. Added --require-recommendation. Existing eight-field records remain supported. No automatic approval.
必須修正と任意改善を分離。新しい評価では提案と理由を毎回記録します。

Preview fix / 試験版修正 · Accept symbol-only repairs such as ≥ and →, preserve combining marks and reject canonically equivalent edits. Literal input and quote checks are unchanged.
演算子・記号だけの修正と結合文字の変化に対応。引用と原本は引き続き完全一致で確認します。

Breaking CLI change: valid OK/ERROR now returns 3 (was 0), argument errors 64 (was 2). JSON replaces prose. HOLD still returns 2, now requires a question. Old records may need clarification or a real repair. --input is optional but required for provenance checks. No migration of originals.
旧版の終了値0を期待する自動処理は変更が必要です。保留質問や仮記入の制約が追加されました。原本は上書きしないでください。

# 2.0.1-rc1 · private evaluation build · 2026-12-30
Based on public v2.0 at cbed8ff93a888e88e3c10720c6b021106f6a250f.
Preserve reference materials under legacy/. Replace suggested numeric ratings in active forms with evidence and clarification fields. Add bilingual onboarding, decision prompt, optional local record checker and tests. No translation engine, certification, network or service integration.
旧版資料は legacy/ に保存。現行記入票の疑似採点欄を根拠・保留質問欄に変更。日英手順と任意の記録検査を追加。
