# 提出版の検証

最終保存前の構造検査はエラー0、警告113だった。警告は固定履歴の相対リンク111と、公開保管の範囲が限られるB00/B01の2件である。初回の79警告との差34件は今回固定した管理初稿内の相対リンクに由来する。固定稿の内容を変えて警告を消していない。

[機械検査の全結果](submission-validation.json)、[37テストの結果](unit-test-result.md)、[字数・件数・209固定ファイルの照合](submission-proposal-check.json)を保存した。既存mainの研究ファイルの変更・削除は0件。読み取り専用の確認コードはリポジトリの `scripts/verify_current_proposal_20261122.py` にある。

管理資料は[独立最終管理レビュー](reviews/final-proposal-review.md)、書籍はB19の独立統合レビューと修正後再確認へ接続する。資料数と独立研究数、AI確認と人間の学術査読、構造検査と科学的受入を区別する。

GitHub上の最新コミットと検査結果は [PR #37のChecks](https://github.com/chameleonjp-lab/chameleon_library/pull/37/checks) から確認する。保存前のローカル検査を、未実行のGitHub検査へ読み替えない。
