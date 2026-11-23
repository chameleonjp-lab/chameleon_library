# B10：30種の選定理由と原記載の追加確認

## 何を補ったか

CH20 に、30種を選んだ理由を説明する9段落と30種表を加える初稿を作った。初期企画と、最初に保存された B09 の候補表まで遡り、当時の理由と今回の編集判断を分けた。全241種を採点した記録や30という数の科学的な最適化は見つかっておらず、そのような理由を後から作っていない。

Kuhl 1820 の tigris と Gray 1865 の monachus の原記載を新たに読んだ。また、2016年に旧名で報告された Namuli の7標本を2026年の表へ対応させた。番号と性の対応は得られたが、全7標本の頭胴長が二つの報告で異なる。原測定票や公式訂正は取得できていない。既存の46/43、5/6、158.1/158.4、性・番号・月の不一致も未解決のまま残す。

CH02 が形態46標本を確定値のように書いていた1段落は、CH20と同じ限定を置く新段落へ差し替える案にした。旧稿は変更していない。

## 読む順序

本文は `CH20-additions.md` と `CH02-replacement.md` にある。各段落と主張・資料は `paragraph-map.json` → `records.json` → `source-access.json` で戻れる。30種の選定史は `selection-provenance.json`、現在の六軸の説明は `selection-matrix.json`、原記載の到達状況は `original-description-matrix.json` に置いた。原資料の全文ファイルを入手したことと、全頁を読了したことを分けている。

15問の点検は `question-assessment.json`。本文があること、説明として十分なこと、重要原資料の照合、別担当の確認、科学的な受入をそれぞれ別に判定した。Q20-01だけを限定受入の候補とし、初稿段階では受入を0件としている。CH01/02/20の章受入も0件である。

## 固定と独立確認

初稿は `drafts/v0.1-initial/` の manifest で固定する。別担当による初稿検証、指摘の採否と修正理由、改訂版の固定、別担当の再確認が終わるまで、独立確認済み・受入済みとは記さない。作者による再読・原表の再計算は独立確認に数えない。

## 主な根拠URL

- 初期企画：https://github.com/chameleonjp-lab/chameleon_library/blob/e4ae2c43b1e4b68432f7c77390b70dbb8fe8ccee/docs/research/00-research-plan.md
- 最初の30種表：https://github.com/chameleonjp-lab/chameleon_library/blob/97c7e054c8fdc3ae4bb22d7578d34985f1568669/research/batches/B09/data/b10-representative-candidates.json
- Namuliの旧標本記録：https://doi.org/10.3897/zse.92.9948
- tigris原記載：https://www.biodiversitylibrary.org/bibliography/40284
- monachus原記載：https://biostor.org/reference/69316

資料締切は2026-11-20。今回の確認日は日本時間2026-11-23（UTCでは2026-11-22）。締切後の編集史や検索日の博物館ページを、締切後の科学資料の採用と混同しない。対象repo内のこの新規フォルダだけを編集した。
