# 第七〜九章・PR42復旧後の本文追補

レビューの入口は `report.md`。本文は `CH07-additions.md`、`CH08-additions.md`、`CH09-additions.md` の48段落で、約9,900字を加えた。`paragraph-map.json` は本文全文、ハッシュ、空白除外字数、主張・資料・質問IDと出自を持つ。`question-map.json` は正式15問の対応と、今回未取得の資料／実験設計上の限界を分ける。

科学記録は `research/batches/B03/followups/2026-11-22-main-recovery/records.json` と `research/batches/B04/followups/2026-11-22-main-recovery/records.json` に定義する。元の章本文と台帳は保護している。新しい本文を採用する管理設定はroot担当が行う。

`source-access.json` は21資料の今回の閲覧範囲を記録する。`recalculate_ligon.py` は原著図4bに対応する頭部／縞の単回帰を再計算する。実行は `python research/batches/B19/followups/2026-11-22-main-recovery-color-vision/recalculate_ligon.py`。標準Pythonのみを使い、何も上書きしない。入力と結果は `evidence/` にあり、原著の全文や原図は含めない。

初稿は `drafts/v0.1-manifest.json` と `drafts/v0.1-initial/` に保存した。別担当AIの指摘2件を採用した改訂版は `drafts/v0.2-manifest.json` と `drafts/v0.2-revised/` へ固定する。採否理由は `reviews/response-to-color-vision-v0.1-review.json` にある。改訂版の別担当再確認待ちであり、科学的受入や章完了を宣言していない。分類は241種・12属、情報締切は2026年11月20日。
