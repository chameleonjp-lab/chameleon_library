# B04 番号と保存内容の確認

確認日：2026-11-21。機械確認 17項目成功、0項目失敗。

ID・参照・件数・初期読解時点の入力・算術・公開物の機械確認。現行ファイルの保護は共通validator/policyが担う。科学的な独立検証とは別。

| 確認 | 結果 |
|---|---|
| sources unique IDs | 成功 |
| claims unique IDs | 成功 |
| questions unique IDs | 成功 |
| search-log unique IDs | 成功 |
| unresolved unique IDs | 成功 |
| figure-designs unique IDs | 成功 |
| cross-record references | 成功 |
| state counts | 成功 |
| five questions remain limited | 成功 |
| access and limitations explicit | 成功 |
| important claims carry scope and review state | 成功 |
| fixed taxonomy | 成功 |
| read input snapshot matches base commit | 成功 |
| Collins audit arithmetic | 成功 |
| no original article files in deliverable | 成功 |
| frozen draft intact | 成功 |
| local markdown links | 成功 |

独立した原著照合の状態：**実施済み（読めた範囲と制限付き）**。番号検証の成功は、科学的な結論の確定や調査完了を意味しない。

初期入力は記録した基点 `78bf621eb552798218d3da98fbc38748a27f6f5a` のGit内の内容と照合する。現在との差 3件は`verification.json`へ履歴として記録し、初期ハッシュを上書きしない。基点のGit履歴が取得できない場合は、この検査を成功としない。

再実行：`python research/batches/B04/validate_records.py --write`。詳細は`verification.json`。
