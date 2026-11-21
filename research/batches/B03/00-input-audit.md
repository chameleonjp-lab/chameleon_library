# B03 追加調査の入力監査

確認日：2026-11-21（日本時間）。PR #6は統合済みだったため、mainのコミット `8f7e4a53765c09b79594d40dcb9a2b52c7014942` を取得した。追加調査は `research/B03-color-followup-20261121` で行う。

## 最初に読んだB03の資料

必須16ファイルはすべて取得して確認した。読めなかった必須B03ファイルはない。初稿v0.1を現行版と取り違えず、現行v0.2は `drafts/v0.2/` に複製・ハッシュ固定した。

| ファイル | 利用できた範囲 |
|---|---|
| `01-report.md` | 全文。既存ID・記述・未確認欄を確認 |
| `02-sources.md` | 全文。既存ID・記述・未確認欄を確認 |
| `03-claims.md` | 全文。既存ID・記述・未確認欄を確認 |
| `04-search-log.md` | 全文。既存ID・記述・未確認欄を確認 |
| `05-unresolved.md` | 全文。既存ID・記述・未確認欄を確認 |
| `06-figure-designs.md` | 全文。既存ID・記述・未確認欄を確認 |
| `07-review-log.md` | 全文。既存ID・記述・未確認欄を確認 |
| `08-handoff.md` | 全文。既存ID・記述・未確認欄を確認 |
| `README.md` | 全文。既存ID・記述・未確認欄を確認 |
| `claims.json` | 全文。既存ID・記述・未確認欄を確認 |
| `drafts/v0.1/01-report.md` | 初稿の履歴。現行の根拠にはしない |
| `figure-designs.json` | 全文。既存ID・記述・未確認欄を確認 |
| `project-state.json` | 全文。既存ID・記述・未確認欄を確認 |
| `questions.json` | 全文。既存ID・記述・未確認欄を確認 |
| `sources.json` | 全文。既存ID・記述・未確認欄を確認 |
| `unresolved.json` | 全文。既存ID・記述・未確認欄を確認 |

## 計画と先行バッチ

| 資料 | 今回確認した範囲 |
|---|---|
| `docs/research/00-research-plan.md` | 全体の対象、日付、原資料・検証・受入条件 |
| `docs/research/01-book-outline.md` | CH07/08の全10問と関連章の担当範囲 |
| `docs/research/02-research-batches.md` | B03とB04/B06/B07/B08/B09/B15/B19の担当・引継ぎ |
| `docs/research/03-evidence-templates.md` | 資料・主張・質問・未解決・図表の書式全体 |
| `research/batches/B00/README.md` | 固定分類の版・元一覧保管の制約 |
| `research/batches/B00/07-handoff.md` | B03関連U-B00-011、Calummaの旧名と未解決、番号規則 |
| `research/batches/B00/species-index.json` | 全241行のID/採用名を機械読取。生物集団の再同定ではない |
| `research/batches/B00/04-sources.md` | S014/015/020/024/025/026などB03関連の資料カード |
| `research/batches/B01/README.md` | GitHubにない元ZIP側の記録を確認 |
| `research/batches/B01/07-handoff.md` | Q05と色・旧Calumma・種概念の引継ぎ |
| `research/batches/B01/02-sources.md` | S045/046/061など関連原典の既存ID・閲覧範囲 |
| `research/batches/B02/README.md` | 現行v1.1と追補の位置 |
| `research/batches/B02/07-handoff.md` | B03向けS/U番号と後続担当 |
| `research/batches/B02/project-state.json` | v1.1基準版。追補の最大IDは別records.jsonにある |
| `research/batches/B02/sources.json` | 皮膚・脱皮・蛍光・ホルモンに関係する資料を抽出 |
| `research/batches/B02/unresolved.json` | B03関連の未取得原著・皮膚細胞・脱皮・神経・発達段階 |
| `research/batches/B02/data/b01-taxon-concept-links.json` | 13件の旧概念の対応・未確定条件 |
| `research/batches/B02/followups/2026-11-21/records.json` | S070/071、C124–131、L089–095の追補。原記録は保持 |
| `research/batches/B02/followups/2026-11-21/05-issue-status.md` | 未解決の部分前進と残課題 |

B00〜B02の全原著・全添付ZIPを今回再読したわけではない。取得してハッシュを保存したことと、科学的内容を読んで検証したことは分ける。全106件の保護対象ファイルをハッシュで固定し、作業後に不変を検査する。

## 追加調査で必要な確認

出発点はS11・C28・L12・U13・F9、全10問「限定的回答」。追加番号はS012/C029/L013/U014/F010から続ける。既存資料の追加閲覧は同じS番号へ履歴を足す。

| 優先群 | 原著で確認する不足 |
|---|---|
| 皮膚・光学 | 結晶/細胞/動物の測定単位、補足表、近赤外45%の分母と波長、反射の実測とモデル |
| 神経・ホルモン | Okelo1986本文のn/用量/対照、後続介入研究。光学実験を神経経路の解明へ広げない |
| 背景・社会行動 | 2008年21系統の意味、対戦45/17の解析別分母、2020/2025本文と補足、色操作の因果研究 |
| 温度・状態 | 1993年の体温/気温、測定波長と加重、体調の独立指標。反射率を生存効果へ置換しない |
| 視覚・蛍光・分類 | 分析ごとの標本集合、波長と種、自然光下の行動証拠、旧名と現行種の標本対応 |

過去版の検索・レビュー記録は当時の記録として保存する。今回実施していない確認を過去版から転記して「今回検証済み」としない。
