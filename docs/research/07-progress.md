# 全20単位の進捗

観測mainは `302260adbc433c4a853d3c30e30006c76fc6095c`。150問は未着手5問、調査中31問、確認待ち3問、限定的回答98問、回答あり13問です。状態記録は145問分ですが、状態記録の存在を回答完了と扱いません。科学的受入は0です。

[初回観測](audits/2026-11-22/reconciliation/github-observed.json)ではPR1〜32がマージ済み、open0でした。その後PR33〜36とPR38がmainへ取り込まれ、本実行PR37は提案中です。[追加観測](audits/2026-11-22/reconciliation/external-integration-observed.json)と[最新main再集計](audits/2026-11-22/reconciliation/recount-latest.json)に確認時点を残しています。

## mainと提案を分けた150問

[PR #37](https://github.com/chameleonjp-lab/chameleon_library/pull/37)には本実行の調査・追補・原稿を保存しています。未マージの提案です。別実行のPR #34・#35・#36の内容は出自を付けて継承し、今回の著作や新規確認数へ加えません。

継承対象のPR34・35・36はmainへマージ済みです。基礎台帳と固定稿をそのまま保ち、こちらのB14/B15は別フォルダと番号へ移しました。固定稿の旧番号は出自付き対応表で解決します。

| 状態 | 観測main | PR37と依存PRを反映した場合 |
|---|---:|---:|
| 未着手 | 5 | 0 |
| 調査中 | 31 | 33 |
| 確認待ち | 3 | 3 |
| 限定的回答 | 98 | 101 |
| 回答あり | 13 | 13 |
| 科学的受入 | 0 | 0 |

本実行で調べた20問は15問が限定的回答、5問が調査中です。B10の新規質問票5件と、並行提出されたB14/B15の基礎回答に対する追補15件を分けています。B18のQ30-03も追加照合しましたが限定的回答を維持しています。

回答あり13問は、元台帳の範囲で根拠確認を継承した回答です。今回の原著全面再読や科学的受入を意味しません。B00の範囲限定と未解決は質問台帳に残しました。

## mainの調査成果

mainの資料番号は725件です。[各資料の確認範囲](audits/2026-11-22/reconciliation/source-reading-inventory-latest.json)を参照してください。B01の検索102件だけは公開保管外の元申告値です。全文読了数と独立研究数の全書集計は未確定です。

| 調査 | mainの質問状態 | 資料／主張／検索／未解決 | マージ済みPR |
|---|---|---|---|
| [B00 基礎・分類](../../research/batches/B00/README.md) | 確認待ち3／回答あり3／限定的回答4 | 293/522/30/19 | [#2](https://github.com/chameleonjp-lab/chameleon_library/pull/2)・[#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12) |
| [B01 進化・分布・多様性](../../research/batches/B01/README.md) | 限定的回答6／回答あり9 | 76/152/102/47 | [#3](https://github.com/chameleonjp-lab/chameleon_library/pull/3)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12) |
| [B02 体の構造](../../research/batches/B02/README.md) | 限定的回答5 | 73/140/107/52 | [#4](https://github.com/chameleonjp-lab/chameleon_library/pull/4)・[#5](https://github.com/chameleonjp-lab/chameleon_library/pull/5)・[#18](https://github.com/chameleonjp-lab/chameleon_library/pull/18)・[#38](https://github.com/chameleonjp-lab/chameleon_library/pull/38) |
| [B03 色の仕組みと使い方](../../research/batches/B03/README.md) | 限定的回答10 | 29/71/124/19 | [#6](https://github.com/chameleonjp-lab/chameleon_library/pull/6)・[#7](https://github.com/chameleonjp-lab/chameleon_library/pull/7)・[#8](https://github.com/chameleonjp-lab/chameleon_library/pull/8)・[#19](https://github.com/chameleonjp-lab/chameleon_library/pull/19) |
| [B04 眼と感覚](../../research/batches/B04/README.md) | 限定的回答5 | 29/50/60/14 | [#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12)・[#13](https://github.com/chameleonjp-lab/chameleon_library/pull/13)・[#21](https://github.com/chameleonjp-lab/chameleon_library/pull/21) |
| [B05 舌と捕食機構](../../research/batches/B05/README.md) | 限定的回答5 | 17/41/39/14 | [#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12)・[#14](https://github.com/chameleonjp-lab/chameleon_library/pull/14) |
| [B06 環境と生理](../../research/batches/B06/README.md) | 限定的回答10 | 17/29/20/12 | [#15](https://github.com/chameleonjp-lab/chameleon_library/pull/15)・[#22](https://github.com/chameleonjp-lab/chameleon_library/pull/22) |
| [B07 行動と生存](../../research/batches/B07/README.md) | 限定的回答9／調査中1 | 19/37/32/18 | [#24](https://github.com/chameleonjp-lab/chameleon_library/pull/24) |
| [B08 繁殖と生活史](../../research/batches/B08/README.md) | 限定的回答5 | 15/32/26/15 | [#16](https://github.com/chameleonjp-lab/chameleon_library/pull/16)・[#26](https://github.com/chameleonjp-lab/chameleon_library/pull/26) |
| [B09 地域と多様性](../../research/batches/B09/README.md) | 調査中16／限定的回答3／回答あり1 | 21/43/27/20 | [#25](https://github.com/chameleonjp-lab/chameleon_library/pull/25)・[#33](https://github.com/chameleonjp-lab/chameleon_library/pull/33) |
| B10 種別解説 | 未着手5 | 0/0/0/0 | なし |
| [B11 古代から近世の歴史](../../research/batches/B11/README.md) | 限定的回答9／調査中1 | 20/33/25/15 | [#29](https://github.com/chameleonjp-lab/chameleon_library/pull/29) |
| [B12 地域文化](../../research/batches/B12/README.md) | 調査中5 | 7/26/15/14 | [#30](https://github.com/chameleonjp-lab/chameleon_library/pull/30) |
| [B13 日本と現代文化](../../research/batches/B13/README.md) | 限定的回答3／調査中2 | 19/30/24/12 | [#28](https://github.com/chameleonjp-lab/chameleon_library/pull/28) |
| [B14 研究史](../../research/batches/B14/README.md) | 限定的回答4／調査中1 | 17/34/23/14 | [#34](https://github.com/chameleonjp-lab/chameleon_library/pull/34) |
| [B15 観察と飼育](../../research/batches/B15/README.md) | 限定的回答8／調査中2 | 20/43/28/16 | [#36](https://github.com/chameleonjp-lab/chameleon_library/pull/36) |
| [B16 取引と制度](../../research/batches/B16/README.md) | 限定的回答5 | 26/34/24/11 | [#27](https://github.com/chameleonjp-lab/chameleon_library/pull/27) |
| [B17 保全](../../research/batches/B17/README.md) | 限定的回答5 | 19/35/22/15 | [#31](https://github.com/chameleonjp-lab/chameleon_library/pull/31) |
| [B18 誤解・未解決事項・応用](../../research/batches/B18/README.md) | 調査中3／限定的回答2 | 8/27/22/12 | [#32](https://github.com/chameleonjp-lab/chameleon_library/pull/32) |
| [B19 全体照合](../../research/batches/B19/README.md) | 全体照合未完 | 0/0/33/8 | [#17](https://github.com/chameleonjp-lab/chameleon_library/pull/17)・[#23](https://github.com/chameleonjp-lab/chameleon_library/pull/23)・[#35](https://github.com/chameleonjp-lab/chameleon_library/pull/35) |

## 本実行で追加した調査と原稿

本実行の追加は資料64、主張135、検索・照合80、未解決49件です。同じ原著の再確認を含み、資料件数を独立研究数へ換算しません。B14の2主張は締切後の表示監査として本文へ採用していません。

本実行で第20・25・26・30章へ19,460字・94段落を追加しました。既存の第9・10章5,350字と、別PR35の第7・8章5,896字を合わせると、現行候補は30,706字・150段落、8章の部分稿です。本文未執筆22章、章全体受入0です。第20章は30候補中6種の本文です。

[統合稿と段落根拠](../../research/batches/B19/followups/2026-11-22-research-to-book/README.md)、[追加分の集計](audits/2026-11-22/reconciliation/proposal-recount.json)、[質問台帳](question-register.json)、[30章の台帳](chapter-register.json)を参照してください。

観測mainの本文は11,246字・56段落、4章の部分稿です。上の合算候補と区別します。旧稿や分野別候補の複製を二重加算しません。

## 検証と残る範囲

各調査で初稿固定、別担当AIによる確認、採否と修正、修正後再確認を保存しました。並行PRによる移設・採番と統合稿の確認は別工程です。原著の全文未取得や数値未再現は未解決のまま残します。人間の学術査読とはしていません。

開始時の既存検査はエラー0・警告79、検査自身の37テストが成功しました。本提出版の結果はsubmission-verificationへ保存します。機械検査は科学的な正しさを証明しません。固定履歴の警告を消すための改変は行いません。
