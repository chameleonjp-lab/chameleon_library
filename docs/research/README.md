# 調査資料の入口

現在の正規リポジトリは [chameleonjp-lab/chameleon_library](https://github.com/chameleonjp-lab/chameleon_library) です。まず[全20単位の進捗](07-progress.md)と[後続対応・引継ぎ](08-next-actions.md)で、mainの成果と作業中の成果を確認してください。

B00〜B06・B08の回答記録と、B02〜B05の追補、B19の第9章限定稿がmainへ取り込まれています。65問の内訳は回答あり12・限定的回答50・確認待ち3で、未着手は85問です。第9章は9段落・2,152字を保存していますが、章全体の受入と全書の照合は未完です。

## 計画と記録

| 文書 | 用途 |
|---|---|
| [00 調査計画書](00-research-plan.md) | 範囲、資料の選び方、品質と完成の条件 |
| [01 詳細目次](01-book-outline.md) | 6部30章・初期150問の正本 |
| [02 調査単位と引継ぎ](02-research-batches.md) | B00〜B19の担当、前提、終了条件 |
| [03 記録書式](03-evidence-templates.md) | 質問、出典、主張、種、未解決事項の記録 |
| [04 調査依頼文](04-deep-research-prompts.md) | 初回、分野別、追加調査、検証、執筆、再開の依頼 |
| [05 出典の案内](05-source-guide.md) | 計画段階の探索起点。調査済み資料とは分ける |
| [06 計画のレビュー記録](06-review-log.md) | 計画初版の指摘と修正の履歴 |
| [07 進捗](07-progress.md)・[機械処理用](progress.json) | 全20単位、資料の所在、PR状態、残件 |
| [質問一覧](question-register.json) | 目次から取り出した150問とmain時点の状態 |
| [08 後続対応](08-next-actions.md) | 現行の再開手順、採番、依存関係 |
| [09 管理整備の過去記録](09-work-log.md) | 変更理由、検証範囲、未実施の作業 |

## 調査成果

| 調査 | mainにある回答の状態 | 成果の入口 |
|---|---|---|
| B00 基礎・分類 | 10問。回答あり3、限定的回答4、確認待ち3 | [B00](../../research/batches/B00/README.md) |
| B01 進化・分布・多様性 | 15問。回答あり9、限定的回答6 | [B01](../../research/batches/B01/README.md) |
| B02 体の構造 | 5問すべて限定的回答。追補後も未解決52票を維持 | [B02](../../research/batches/B02/README.md)・[追補](../../research/batches/B02/followups/2026-11-21/README.md) |
| B03 色 | 10問すべて限定的回答。未解決19票 | [B03](../../research/batches/B03/README.md) |
| B04 眼と感覚 | 5問すべて限定的回答。未解決14票 | [B04](../../research/batches/B04/README.md) |
| B05 舌と捕食機構 | 5問すべて限定的回答。未解決14票 | [B05](../../research/batches/B05/README.md) |
| B06 環境と生理 | 10問すべて限定的回答。未解決11票 | [B06](../../research/batches/B06/README.md) |
| B08 繁殖と生活史 | 5問すべて限定的回答。未解決15票 | [B08](../../research/batches/B08/README.md) |
| B19 書籍化・全体照合 | 第9章の一部のみ執筆・照合。章全体は未受入 | [B19](../../research/batches/B19/README.md) |

2026-11-21T23:53:29+09:00（日本時間）の再取得でPR #1〜#19すべてのマージを確認しました。[最新観測](audits/2026-11-21/merged-reconciliation/github-observed.json)。過去の提出記録にあるDraft・未マージ表記は当時の状態を保持します。原著確認と科学的受入は別に判定します。

元ZIPの復旧資料は、[B00元成果](../../research/archives/B00-original/README.md)と[B01元成果](../../research/archives/B01-original/README.md)にあります。台帳・初稿・検証プログラムなど85ファイルを原物のまま追加し、既存の12ファイルは対応表で参照しています。[保管監査](audits/2026-11-21/archive-audit.md)に、非公開のまま残した10ファイルと再実行上の制約を記録しました。

新しい共通検査は`python3 scripts/validate_research.py`で実行します。既存ファイルを変更せず、記録の構造・参照・件数と履歴の保全を確認します。科学的な正しさや、読めていない原著の内容を保証する検査ではありません。GitHubでも公開リポジトリの標準実行環境だけを使い、追加料金のある実行環境や成果物保存は設定していません。料金範囲の確認先は[GitHub公式説明](https://docs.github.com/en/actions/concepts/billing-and-usage)です。

## iPhoneから再開する場合

[08](08-next-actions.md)の現在の入口を次の担当へ渡します。その担当はGitHubの最新mainと未マージPRを確認し、該当する報告・台帳・引継ぎを実際に読んで再開します。元の会話を覚えていることや、URLを貼っただけで全資料が読めたことは前提にしません。

調査機能が使えない場合も、通常のWeb検索・原資料の閲覧で進められる範囲を調べ、使った方法と読めなかった範囲を残します。依頼者が端末で検査プログラムを実行することは前提にしません。
