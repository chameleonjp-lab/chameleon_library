# B11 引継ぎ

## 現在の状態

CH21・22の正式10問を調べ、9問を限定的回答、Q22-01を調査中とした。S20・C33・L25・U15・M8・H11・F4を登録した。重要主張は33件すべてである。根拠と範囲は[report.md](report.md)、[evidence.md](evidence.md)、[data/edition-and-image-audit.json](data/edition-and-image-audit.json)にまとまっている。

## 次に原資料へ戻るところ

ThomasのValenciennes Ms.320 f.134vはまだ画像も本文も未読である。まずU-B11-008を進める。プリニウスはHollandの訳とMayhoffの異読をU-B11-004で照合する。Alciato1531の刷と丁・図はU-B11-011、Perraultの図の彫師と素描の関係はU-B11-013で扱う。

日本語名はB13の原史料とつなぐ。地域の物語はB12の話者・採録者・翻訳の記録とつなぐ。研究史B14ではPerraultの1個体、生体と死後の順番、当時の色の仮説と現在の機構を混同しない。複数の所蔵コピーや翻訳を新しい観察に数えない。

## 続きの番号と修正の方法

次の番号はhandoff.jsonのnext_idsを正本とする。Sは021、Cは034、Lは026、Uは016、Mは009、Hは012から続ける。図はCH21・CH22とも03から続ける。全20資料のうち、ThomasとLouvreの版画1件は目録の範囲を越えて読んだことにしない。

初稿は固定フォルダとSHA256で保存する。root担当AIが全33重要主張を独立して照合した。これは人間の学術査読ではない。4指摘は現行稿で修正し、作成者の応答をreviews/author-response.jsonに保存した。検証担当は4件の修正を再確認し、reviews/independent-root-recheck.jsonへ保存した。現時点では未マージの調査提案である。既存の凍結稿、他バッチ、共通docsは変更しない。

## 再現できる検査

`python scripts/validate_research.py` と `python research/batches/B11/data/verify_b11.py` を使う。前者は既存のリポジトリ検査、後者は正式Q、参照、原画像の確認区分、歴史的個体のT未付与、個体数の足し算、入力と初稿のハッシュを確認する。いずれも科学的結論の正しさや調査完了を証明するものではない。
