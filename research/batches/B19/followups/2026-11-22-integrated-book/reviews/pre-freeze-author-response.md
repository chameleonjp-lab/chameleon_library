# 固定前の指摘対応

初稿を固定する前に、親担当から受けた管理と図表一覧の指摘を反映しました。科学的受入と、統合版の別担当最終確認を済ませたという意味ではありません。

## B19-PREFREEZE-001

depends_on_followups は同じB内の累積件数を読む順序専用であり、他Bの記録を混ぜられない。

同一B19の依存先だけをdepends_on_followupsへ保存。全ての根拠追補はevidence_followup_inputsへ保存し、input-manifestの元パスとSHAも維持。

## B19-PREFREEZE-002

B02の図案にはtitleではなくpurpose、statusではなくreview_status/data_readyを使う記録がある。

目的を題名相当として表示。レビュー状態とデータ準備の未完を明記。新しい図案や題名を創作していない。

## B19-PREFREEZE-003

B01の保存原物にあるFIG18件の収録範囲を確認する。

research/archives/B01-original/original/figure-designs.json の18件を原番号のまま追加。全図案113件。章番号を元記録から確定できない行は記載なしと表示。

## B19-PREFREEZE-004

Markdownを2階層深い固定フォルダへそのままコピーすると相対リンクの基準が変わる。

固定前なので、自作成果のZIPと全メンバーSHA一覧で初稿を固定する方式へ変更。現行本文は元フォルダで読み、ZIPに第三者PDF・画像・原データを入れない。
