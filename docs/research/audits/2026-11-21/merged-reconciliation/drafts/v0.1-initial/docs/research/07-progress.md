# 全20単位の進捗

GitHub観測：2026-11-21T23:58:06+09:00（日本時間）。mainは `6c5535ef6ec68beeba9d921969b2494223cbfc1a`。[取得記録](audits/2026-11-21/merged-reconciliation/github-observed.json)でPR #1〜#19すべてのマージを確認し、[取り込み内容](audits/2026-11-21/merged-reconciliation/merged-pr-content-map.json)をmainの履歴へ照合しました。開始時の未マージPRは0件です。

**回答記録がある範囲は65/150問です。回答あり12、限定的回答50、確認待ち3、未着手85。科学的に完了した調査単位は0です。** [150問の台帳](question-register.json)・[再集計](audits/2026-11-21/merged-reconciliation/recount.json)・[機械処理用進捗](progress.json)。マージ状態、原著の確認範囲、質問の回答状態、章の受入、執筆、原稿照合を分けます。

## mainへ取り込まれた成果

件数は資料番号・主張番号・検索番号・未解決番号の件数で、独立研究数ではありません。B00資料293件には同じデータベースの241種ページを含みます。B01検索102件は公開保管外の元台帳の申告値で、今回個別には数え直せていません。B19の150問は他の19単位と同じ質問であり、総数へ追加しません。

| 調査 | 章／質問数 | mainの回答状態 | 資料／主張／検索／未解決 | マージ済みPR |
|---|---|---|---|---|
| [B00 基礎・分類](../../research/batches/B00/README.md) | CH01・CH02／10 | 確認待ち3／回答あり3／限定的回答4 | 293/522/30/19 | [#2](https://github.com/chameleonjp-lab/chameleon_library/pull/2)・[#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11) |
| [B01 進化・分布・多様性](../../research/batches/B01/README.md) | CH03・CH04・CH05／15 | 限定的回答6／回答あり9 | 76/152/102/47 | [#3](https://github.com/chameleonjp-lab/chameleon_library/pull/3) |
| [B02 体の構造](../../research/batches/B02/README.md) | CH06／5 | 限定的回答5 | 72/135/101/52 | [#4](https://github.com/chameleonjp-lab/chameleon_library/pull/4)・[#5](https://github.com/chameleonjp-lab/chameleon_library/pull/5)・[#18](https://github.com/chameleonjp-lab/chameleon_library/pull/18) |
| [B03 色の仕組みと使い方](../../research/batches/B03/README.md) | CH07・CH08／10 | 限定的回答10 | 29/71/124/19 | [#6](https://github.com/chameleonjp-lab/chameleon_library/pull/6)・[#7](https://github.com/chameleonjp-lab/chameleon_library/pull/7)・[#19](https://github.com/chameleonjp-lab/chameleon_library/pull/19) |
| [B04 眼と感覚](../../research/batches/B04/README.md) | CH09／5 | 限定的回答5 | 28/47/56/14 | [#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)・[#13](https://github.com/chameleonjp-lab/chameleon_library/pull/13) |
| [B05 舌と捕食機構](../../research/batches/B05/README.md) | CH10／5 | 限定的回答5 | 17/41/39/14 | [#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)・[#14](https://github.com/chameleonjp-lab/chameleon_library/pull/14) |
| [B06 環境と生理](../../research/batches/B06/README.md) | CH11・CH12／10 | 限定的回答10 | 17/23/17/11 | [#15](https://github.com/chameleonjp-lab/chameleon_library/pull/15) |
| B07 行動と生存 | CH13・CH14／10 | 未着手10 | 0/0/0/0 | なし |
| [B08 繁殖と生活史](../../research/batches/B08/README.md) | CH15／5 | 限定的回答5 | 15/27/21/15 | [#16](https://github.com/chameleonjp-lab/chameleon_library/pull/16) |
| B09 地域と多様性 | CH16・CH17・CH18・CH19／20 | 未着手20 | 0/0/0/0 | なし |
| B10 種別解説 | CH20／5 | 未着手5 | 0/0/0/0 | なし |
| B11 古代から近世の歴史 | CH21・CH22／10 | 未着手10 | 0/0/0/0 | なし |
| B12 地域文化 | CH23／5 | 未着手5 | 0/0/0/0 | なし |
| B13 日本と現代文化 | CH24／5 | 未着手5 | 0/0/0/0 | なし |
| B14 研究史 | CH25／5 | 未着手5 | 0/0/0/0 | なし |
| B15 観察と飼育 | CH26・CH27／10 | 未着手10 | 0/0/0/0 | なし |
| B16 取引と制度 | CH28／5 | 未着手5 | 0/0/0/0 | なし |
| B17 保全 | CH29／5 | 未着手5 | 0/0/0/0 | なし |
| B18 誤解・未解決事項・応用 | CH30／5 | 未着手5 | 0/0/0/0 | なし |
| [B19 全体照合](../../research/batches/B19/README.md) | 全30章／150 | 第9章のみ限定稿・全体照合未完 | 0/0/11/4 | [#17](https://github.com/chameleonjp-lab/chameleon_library/pull/17) |

## 書籍と自動検査

第9章の限定稿は9段落・本文2,152字で、22主張を使用しています。40主張の判断は執筆可能3、条件付き19、追加調査9、掲載見送り9。**一部を書いた章は1、章全体として受入済みの章は0、全体照合は未完**です。既存稿の範囲の照合と、未着手29章の状態を混同しません。[B19](../../research/batches/B19/README.md)

開始時の既存検査はJSON357ファイル、エラー0、警告25、検査自身の確認37件成功でした。警告は固定履歴の相対リンク23件と旧形式バッチの限定2件です。過去を変更して警告を消しません。最新mainのGitHub Actionsは[成功](https://github.com/chameleonjp-lab/chameleon_library/actions/runs/44907963879)を確認しました。検査成功は科学的完了を意味しません。

## 次の作業と履歴

B07を最優先に、B09とB11・B12・B16など独立分野を進めます。B06・B08は限定的回答を引継ぎ、B00〜B05の未解決を新しい証拠で追補します。B19はPR #13の追加7主張を再照合し、既存9段落を保護して増補します。[具体的な再開手順と次番号](08-next-actions.md)

新規成果はPRに保存してもマージ確認まではmainの件数へ加算しません。今回以降の作業は下の提案欄へ追記します。過去の固定初稿、レビュー、提出時のDraft表記、監査は当時の記録として保持しています。

## 提案中の成果

管理資料の修正版を作成中です。研究の追加成果はまだmainに加算していません。提出時点のPR・検査はこの欄とprogress.jsonへ追記します。
