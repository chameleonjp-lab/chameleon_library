# 第10章・第30章の追加照合と本文追補

レビューは [report.md](report.md) で範囲を確認し、[CH10-additions.md](CH10-additions.md) と [CH30-additions.md](CH30-additions.md) を読んでください。本文の各段落から [paragraph-map.json](paragraph-map.json) のC/S番号と原資料箇所へ戻れます。[source-access.json](source-access.json) は書誌・取得範囲・個体と試行・条件・未取得を分けて記録しています。[question-coverage.json](question-coverage.json) は正式10問との対応です。

新規根拠は B05の台帳 `research/batches/B05/followups/2026-11-22-main-recovery/records.json` と B18の台帳 `research/batches/B18/followups/2026-11-22-main-recovery/records.json` に定義しました。このB19フォルダの空台帳は、本文作成とその根拠の出自を接続するためのものです。分類241種・12属、情報締切2026-11-20、既存の質問状態を維持します。科学的受入と章全体受入は未認定です。

## 数値の検算

[calculations.json](calculations.json) に、必要な入力、元資料の箇所、計算結果、限界を保存しました。[recalculate.py](recalculate.py) は、読者が一次配信元から取得したファイルを読み込み、同じ算術を実行します。Python、PyMuPDF、openpyxlを使います。

```bash
python recalculate.py --source-dir /path/to/primary-downloads --output /path/to/new-check.json
```

原資料の作業名はsource-access.jsonとcalculations.jsonに記載しました。Figshareのメタデータは `figshare14853753.json`、対象データは `fig2.xlsx`、`figs5.xlsx`、`figs22.xlsx`、`figs23.xlsx`、個体表の公式補足は `anderson2016-supp.pdf` という名前で入力します。各xlsxのMD5を配信元と比較してから読み込みます。原PDF・原図・原xlsx・全文抽出はリポジトリへ再配布していません。取得元URLとハッシュを用いて出自を確認してください。

特性時間の定義、元の計測から公開列までの処理、原動画の追跡までは再現していません。計算の実行が成功しても、実験の独立再現、科学的受入、章全体の完成を意味しません。

## 版の固定

初稿は `drafts/v0.1-initial/` に保ち、`initial-manifest.json` で本文・対応表・3か所の新台帳・計算・取得記録のSHA256を固定します。固定後に初稿生成スクリプトを再実行すると停止します。レビュー後の採否・修正・再確認は初稿と別のファイルへ保存します。共通の章台帳・正本選択・集計・PRは統合担当が扱います。

## 改訂稿v0.2

別担当 `/root/color_vision` の初稿レビューを受け、Herrel2001の筋刺激が麻酔下の生きた個体で行われた手順を明記しました。採否は `review-response-v0.2.json`、改訂対象の固定は `revised-manifest.json` で追えます。再確認はこの固定後に別担当が行い、その結果を別の記録へ保存します。

初稿の凍結READMEには、複製先の深さによってB05/B18への相対リンクが切れた2件の警告が残ります。初稿を保つため変更せず、現行READMEではリポジトリ内パスを示しました。新旧の警告は全体検査で分けて報告します。
