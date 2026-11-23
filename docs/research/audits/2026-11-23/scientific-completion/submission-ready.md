# 提出に用いる最終版と確認範囲

全30章205,847字・985段落、本文の対応150問、科学的受入2問、章全体の受入0章である。ここから先の実際の提出番号・コミット・Actionsは[提出記録](github-submission.json)で確認する。Draft PRのマージ先はmainとし、マージは行わない。

| 対象 | 固定版・後続の確認票 |
|---|---|
| 科学本文4担当群 | [初稿・指摘・採否・改訂・再確認の接続](review-cycles.json) |
| 案内6文書 | [旧現況・読了区分の修正と再確認](navigation-recheck.json) |
| 統合稿 | [v0.3の独立再確認](../../../../../research/batches/B19/followups/2026-11-23-integrated-book/reviews/independent-editorial-recheck-v0.3.json) |
| 資料確認範囲の集計 | [補足限定の反例も修正したv0.3再確認](source-coverage-review/independent-recheck-v0.3.json) |
| 全書の管理 | [20ファイル83項目の最終照合](tooling/management-output-recheck-v0.2.json) |
| 報告と集計の説明 | [報告の最終再確認](report-final-recheck.json)・[資料範囲説明の最終再確認](source-summary-recheck.json) |

元の書誌・読書記録と旧固定稿を保ち、同じ内容を二重に数えない。別担当AIの検証は人間の学術査読ではない。全814資料を今回全面精読したという扱いもしない。

[実行した109テスト](test-results.md)は成功、[構造検査](quality-validation.json)はエラー0・警告117件。117件は開始mainと全内容が一致し、[新規構造警告は0件](warning-diff.json)である。別の補助検査である[空白検査](whitespace-check.json)は非0で、差分パッチの空行文脈18件と固定/同一現行原稿の末尾空行45件を記録した。固定履歴を書き換えて消していない。

[保全照合](preservation.json)は、開始mainの2,803ファイル中2,790が同一で、13件の変更を現在案内・管理・集計コードとして列挙する。過去の固定稿・レビュー・監査・原台帳に当たる1,766ファイルは同一である。資料804、主張1,711、公開検索860、未解決417の既存番号と、全241種の固定索引を保持した。

残る原資料は[150問の点検](chapter-acceptance-assessment.md)と[20単位の引継ぎ](batch-review.md)にある。Q20-01の選定理由を30種の自然史の完成へ、Q28-02の欄定義を正しい取引量や個別許可の証明へ広げない。
