# 入力資料を読めた範囲

調査日：2026年11月21日（日本時間）。計画の参照はmainの `8033bb5f8c3056a0732b123055b3453fa7eda9d9`、B01は未統合PR #3の `a8d85c0520c0e473349550dba51d2e6378d395a3` と提供ZIP。

「取得済み」と「全文を読んだ」を分ける。以下の一覧はファイル単位の記録であり、論文の読了範囲は資料台帳を参照する。

## 先に読むべき資料の状態

| 資料群 | 実際の参照 | 限界 |
|---|---|---|
| 調査計画・詳細目次 | 計画本文、CH06、担当表と共通運用を閲覧 | 目次全章を科学的に再検証したわけではない |
| B00 | main文書、既存ローカル成果、全241行の固定索引と必要種の記録 | 全種を今回再同定していない。元ZIP自体は再取得していない |
| B01 PR #3 | 報告・台帳文書・引継ぎ・レビュー・状態を取得し担当箇所を閲覧 | main未統合で、PRの収録は一部ファイルに限られる |
| B01提供ZIP | 83ファイルを取得しhash照合。形態比較、資料・主張台帳、旧名対応、Q05未解決を担当別に閲覧 | 分布・化石等の全レコードをB02で再読したわけではない |

## 全取得ファイルの一覧

| ファイル | 閲覧範囲 | 取得状態 |
|---|---|---|
| `docs/research/00-research-plan.md` | root: 全文（分割して閲覧） | 取得・hash照合済み |
| `docs/research/01-book-outline.md` | root: CH06、前後の章とB02に関係する箇所 | 取得・hash照合済み |
| `docs/research/02-research-batches.md` | root: 担当表、B00〜B09、B19、共通運用 | 取得・hash照合済み |
| `docs/research/03-evidence-templates.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `docs/research/04-deep-research-prompts.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `docs/research/05-source-guide.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `docs/research/06-review-log.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `docs/research/README.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/01-report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/02-taxa.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/04-sources.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/05-claims.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/06-search-log.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/07-handoff.md` | root: 全文 | 取得・hash照合済み |
| `research/batches/B00/README.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `research/batches/B00/species-index.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/00-README.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/01-report.md` | ornament_growth: CH05と頭飾り・成長・計測に関わる節を読了。全章の再調査ではない。／anatomy: 骨格/形態に関連する約393–450行相当／grasp_tail: 手足・尾・把握・形態比較の関連節を検索して読取。全章通読ではない。 | 取得・hash照合済み |
| `B01/02-sources.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/03-claims.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/04-figure-designs.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/05-search-log.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/06-unresolved.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/07-handoff.md` | root: 全文／ornament_growth: 全文を開始時に読了。B02への引継ぎと旧名・一般化制限を確認。／anatomy: 全文／grasp_tail: 全文 | 取得・hash照合済み |
| `B01/08-review-log.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/09-verification.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/build-counts.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/bundle-manifest.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/claims.json` | root: CH05関連項目の構造と対象項目。各詳細は担当別記録／ornament_growth: 対象文献に対応する主張と条件・留保を確認。B01の主張を無検証で採用しない。／anatomy: 担当構造に関係する主張を選択読解／grasp_tail: C-B01-090/091/092/094/127を今回読取。 | 取得・hash照合済み |
| `B01/data/b00-fixed-taxon-index.json` | root: 全241行をプログラムで構造・ID照合。使用種の名前を個別閲覧／ornament_growth: 各採用T番号と受理名を照合。種数・IDを変更しない。／anatomy: 索引の説明と採用する現行種名のレコードを照合／grasp_tail: 担当研究の学名を照合。未確定旧概念にはT番号を付けない。 | 取得・hash照合済み |
| `B01/data/b00-handoff-reference.json` | root: 分類・未解決・保存版の関連部分 | 取得・hash照合済み |
| `B01/data/distribution-cases.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/fossil-records.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/giles2022-additional-notes.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/regional-coding.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/sdm-data-audit.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/taxon-concept-links.json` | root: 全13レコード／ornament_growth: nasutum/gallusと2014 Bradypodion未記載型に関わるリンクを確認。／anatomy: 旧Chamaeleo名・旧種概念に関係する行を選択読解／grasp_tail: H-B01-001–013を読取。特にH009/H010/H011を採用。 | 取得・hash照合済み |
| `B01/data/tolley2013-supplement-notes.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/data/trait-comparisons.json` | root: 全25レコードの取得・構造照合、各内容の読解は担当別記録／ornament_growth: 対象文献の比較表を確認。／anatomy: 担当構造に関係する行を選択読解／grasp_tail: M-B01-001/002/003/005を読取。 | 取得・hash照合済み |
| `B01/figure-designs.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/id-aliases.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/input-manifest.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/project-state.json` | root: 全文 | 取得・hash照合済み |
| `B01/questions.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/additional-review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/additional-review.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/b00-preservation-check.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch03-review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch03-review.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch03-revisions.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch04-root-recount.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch04-root-review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch04-root-review.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch04-root-revisions.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch05-review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch05-review.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/ch05-revisions.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/giles-review.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/giles-review.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/claims.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/distribution-cases.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/figure-designs.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/revision-notes.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/search_log.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/sources.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/distribution/unresolved.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/claims.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/figure-designs.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/search_log.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/sources.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/trait-comparisons.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/diversity/unresolved.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/claims.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/figure-designs.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/fossil-records.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/search_log.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/sources.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/evolution/unresolved.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/claims.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/figure-designs.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/regional-coding.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/sdm-data-audit.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/search_log.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/sources.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial/root/unresolved.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial-id-aliases.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial-manifest.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/initial-report.md` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/reviews/integration-edits.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/search-log.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/sources.json` | root: CH05関連と同一DOI照合。全76資料を原著再読した意味ではない／ornament_growth: 指定再開対象と関係文献のレコードを読了。原著URLを再開して閲覧状態を更新。／anatomy: 頭骨・歯・骨格関連レコードを選択読解（S-B01-003,049,051,059等）／grasp_tail: S-B01-050/058/059/062/063/064を選択読取。 | 取得・hash照合済み |
| `B01/unresolved.json` | root: Q05関連の全項目／ornament_growth: 頭飾り、成長、SVL、nana、Parcher、Type A/Bに関わる未解決を検索・該当レコード参照。全47件の新規解決はしていない。／anatomy: 担当形態・比較に関係する未解決項目を選択読解／grasp_tail: U-B01-029/033を今回読取。他項目は出力された一部を閲覧したが担当外の検証はしない。 | 取得・hash照合済み |
| `B01/verification.json` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |
| `B01/verify_records.py` | 取得・hash照合のみ。内容は未読または今回の読解記録なし | 取得・hash照合済み |

## 取得できなかった原資料

論文ごとの「要旨のみ」「書誌のみ」「入手不能」は `sources.json` と `02-sources.md` に残した。入手できなかった理由と再取得先は `unresolved.json`、実行した探索は `search-log.json` を参照する。全文の保存キャッシュを公開リポジトリへ入れていないことと、原著を読めなかったことは別である。
