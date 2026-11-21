# GitHub上の実行で分かったcheckoutの更新

PR #8のGitHub Actions run 44891682743は成功したが、checkout v4が使うNode20について非推奨の警告があり、実行環境がNode24へ切り替えていた。成功した初回結果は保持する。

公式の[最新release v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1)と[tag参照](https://api.github.com/repos/actions/checkout/git/ref/tags/v7.0.1)を取得し、2026-07-20公開、固定SHA `3d3c42e5aac5ba805825da76410c181273ba90b1`を確認した。[固定版action.yml](https://raw.githubusercontent.com/actions/checkout/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml)はNode24を使用する。rootと別AI担当record_validatorが、このSHA・fetch-depth:0・persist-credentials:falseを照合した。

変更はcheckoutの固定SHAと版コメントだけである。公開リポジトリの標準環境、contents:read、2分上限、mainへの直接書込みを行わない設定を維持する。新しい自動検査は提出後のrunで確認し、観測結果をsubmission-observations.jsonへ追記する。

新しい固定版を使ったPR #10のrun 44893255589は成功した。checkout・37試験・共通検査の各stepがsuccessであることをGitHubから取得した。PR #11でも同じ固定版のrun 44893391758が成功した。
