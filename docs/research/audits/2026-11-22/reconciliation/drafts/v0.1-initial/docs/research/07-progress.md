# 全20単位の進捗

2026年11月22日（日本時間）にGitHubを再取得しました。観測mainは `9f92f2a04164e15e2e5f9cf560a61f847c736db0`。PR #1〜#32は全件マージ済み、開始時の未マージPRは0件です。[取得記録](audits/2026-11-22/reconciliation/github-observed.json)と[変更内容・祖先照合](audits/2026-11-22/reconciliation/merged-pr-content-map.json)を保存しました。

**150問の状態は、未着手21、調査中28、確認待ち3、限定的回答85、回答あり13です。科学的な受入を終えた質問・章は0です。** 回答あり13も、元台帳が明記した範囲内の回答を引き継いだ数で、今回すべての原著を読み直した数ではありません。[質問台帳](question-register.json)、[30章の台帳](chapter-register.json)、[再集計](audits/2026-11-22/reconciliation/recount.json)。

## 回答、原資料の確認、執筆を分ける

質問の状態記録は130問分あります。その中に未着手の記録が1問あるため、130を回答済み件数とはしません。未着手はB10の5問、B14の5問、B15の10問とB09の1問です。根拠の確認記録を継承した回答13、限定的回答85、確認待ち3、未着手・調査中49という5段階でも表示しています。

資料台帳は684件です。これは読了した原著684本や、独立した研究684件を意味しません。[資料ごとの確認範囲](audits/2026-11-22/reconciliation/source-reading-inventory.json)には、既存の「該当箇所・要旨・書誌・未取得」を原表記で残しました。B00の293件には同一データベースの241種ページを含みます。本文・補足・同じデータの再解析を横断する照合が未完のため、独立研究の総数は未確定です。

## mainの調査成果

表の数は有効な台帳番号を数え、固定初稿・旧稿・レビューの複製を除いたものです。B01の検索102件だけは公開保管外の元台帳の申告値で、今回個別には再計数できていません。

| 調査 | 章 | mainの質問状態 | 資料／主張／検索／未解決 | 主なマージ済みPR |
|---|---|---|---|---|
| [B00 基礎・分類](../../research/batches/B00/README.md) | CH01・CH02 | 確認待ち3／回答あり3／限定的回答4 | 293/522/30/19 | [#2](https://github.com/chameleonjp-lab/chameleon_library/pull/2)・[#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12) |
| [B01 進化・分布・多様性](../../research/batches/B01/README.md) | CH03・CH04・CH05 | 限定的回答6／回答あり9 | 76/152/102/47 | [#3](https://github.com/chameleonjp-lab/chameleon_library/pull/3)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12) |
| [B02 体の構造](../../research/batches/B02/README.md) | CH06 | 限定的回答5 | 72/135/101/52 | [#4](https://github.com/chameleonjp-lab/chameleon_library/pull/4)・[#5](https://github.com/chameleonjp-lab/chameleon_library/pull/5)・[#18](https://github.com/chameleonjp-lab/chameleon_library/pull/18) |
| [B03 色の仕組みと使い方](../../research/batches/B03/README.md) | CH07・CH08 | 限定的回答10 | 29/71/124/19 | [#6](https://github.com/chameleonjp-lab/chameleon_library/pull/6)・[#7](https://github.com/chameleonjp-lab/chameleon_library/pull/7)・[#8](https://github.com/chameleonjp-lab/chameleon_library/pull/8)・[#19](https://github.com/chameleonjp-lab/chameleon_library/pull/19) |
| [B04 眼と感覚](../../research/batches/B04/README.md) | CH09 | 限定的回答5 | 29/50/60/14 | [#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12)・[#13](https://github.com/chameleonjp-lab/chameleon_library/pull/13)・[#21](https://github.com/chameleonjp-lab/chameleon_library/pull/21) |
| [B05 舌と捕食機構](../../research/batches/B05/README.md) | CH10 | 限定的回答5 | 17/41/39/14 | [#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#12](https://github.com/chameleonjp-lab/chameleon_library/pull/12)・[#14](https://github.com/chameleonjp-lab/chameleon_library/pull/14) |
| [B06 環境と生理](../../research/batches/B06/README.md) | CH11・CH12 | 限定的回答10 | 17/29/20/12 | [#15](https://github.com/chameleonjp-lab/chameleon_library/pull/15)・[#22](https://github.com/chameleonjp-lab/chameleon_library/pull/22) |
| [B07 行動と生存](../../research/batches/B07/README.md) | CH13・CH14 | 限定的回答9／調査中1 | 19/37/32/18 | [#24](https://github.com/chameleonjp-lab/chameleon_library/pull/24) |
| [B08 繁殖と生活史](../../research/batches/B08/README.md) | CH15 | 限定的回答5 | 15/32/26/15 | [#16](https://github.com/chameleonjp-lab/chameleon_library/pull/16)・[#26](https://github.com/chameleonjp-lab/chameleon_library/pull/26) |
| [B09 地域と多様性](../../research/batches/B09/README.md) | CH16・CH17・CH18・CH19 | 調査中16／未着手1／限定的回答2／回答あり1 | 18/32/19/18 | [#25](https://github.com/chameleonjp-lab/chameleon_library/pull/25) |
| B10 種別解説 | CH20 | 未着手5 | 0/0/0/0 | なし |
| [B11 古代から近世の歴史](../../research/batches/B11/README.md) | CH21・CH22 | 限定的回答9／調査中1 | 20/33/25/15 | [#29](https://github.com/chameleonjp-lab/chameleon_library/pull/29) |
| [B12 地域文化](../../research/batches/B12/README.md) | CH23 | 調査中5 | 7/26/15/14 | [#30](https://github.com/chameleonjp-lab/chameleon_library/pull/30) |
| [B13 日本と現代文化](../../research/batches/B13/README.md) | CH24 | 限定的回答3／調査中2 | 19/30/24/12 | [#28](https://github.com/chameleonjp-lab/chameleon_library/pull/28) |
| B14 研究史 | CH25 | 未着手5 | 0/0/0/0 | なし |
| B15 観察と飼育 | CH26・CH27 | 未着手10 | 0/0/0/0 | なし |
| [B16 取引と制度](../../research/batches/B16/README.md) | CH28 | 限定的回答5 | 26/34/24/11 | [#27](https://github.com/chameleonjp-lab/chameleon_library/pull/27) |
| [B17 保全](../../research/batches/B17/README.md) | CH29 | 限定的回答5 | 19/35/22/15 | [#31](https://github.com/chameleonjp-lab/chameleon_library/pull/31) |
| [B18 誤解・未解決事項・応用](../../research/batches/B18/README.md) | CH30 | 調査中3／限定的回答2 | 8/27/22/12 | [#32](https://github.com/chameleonjp-lab/chameleon_library/pull/32) |
| [B19 全体照合](../../research/batches/B19/README.md) | 全30章 | 全体照合未完 | 0/0/21/6 | [#17](https://github.com/chameleonjp-lab/chameleon_library/pull/17)・[#23](https://github.com/chameleonjp-lab/chameleon_library/pull/23) |

## 書籍の現行稿

PR #23を含め、現行稿は第9章2,958字・13段落、第10章2,392字・13段落の計5,350字・26段落です。旧版の第9章2,152字を重複して加えません。[原稿と検証](../../research/batches/B19/followups/2026-11-22-manuscript-expansion/README.md)に使用した主張と確認範囲があります。

執筆した章は部分稿を含め2章、未執筆28章、章全体を受入済みの章は0です。本文は見出しと空白を除いた文字数で数えました。全文読了、質問の受入、部分稿の照合、章全体の受入、全書の照合を別に管理します。

## 自動検査と履歴

開始時はJSON719ファイル、エラー0、警告79、検査自身の確認37件が成功しました。PR #8〜#32のheadはrecords検査が成功し、#1〜#7はcheck-runsと従来statusとも0件でした。0件を検査成功とは扱いません。mainのrecordsも成功を確認しました。自動検査は形式・参照・保存済み履歴を検査し、科学的正しさや原著読了を証明しません。

旧管理資料との違いは[照合報告](audits/2026-11-22/reconciliation/report.md)に記録します。固定初稿、過去の提出時のDraft表記、過去の検証は当時の状態として保持します。最新の案内はこのページです。

## この作業ブランチの提案

B10・B14・B15の調査とB18の追補、B19の追加原稿を別枠で進めています。新しいPRがマージされるまでは上のmain集計へ加えません。提出済みの内容と検査は後続欄へ追記します。
