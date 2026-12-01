# ウェブ版の公開候補を確かめる

## 本文と画面

採用原稿は `120b6400eef8c843889a026ab3a205ce27727690`。全6部30章、正式150問、994段落を掲載した。現行章に付いた延べ2,233件の段落別出典は489個の資料番号を指す。本文に結べなかった問いは0件。個別に確認済みの2問はQ20-01とQ28-02で、それぞれに決定文の範囲を併記した。章全体の受入は0章。

| 表紙・縦 402×700 | 表紙・横 874×402 | 第9章で出典を開いたところ |
| --- | --- | --- |
| ![眼の接写と第9章への入口](screens/cover-portrait.webp) | ![顔全体を選んだ表紙](screens/cover-landscape.webp) | ![段落の下にある論文名、著者、年、取得範囲](screens/chapter-sources.webp) |

写真の画角・表示条件は[写真の記録](../../web/photo.md)にある。第22章では1566年刊本の61頁について、所蔵本へのリンクを本文に添えた。読者が展開したときだけ外部のページ画像を読み、同じ版の木版と詩の位置関係を見比べられる。

## 自動で試したこと

配信先と同じ `/chameleon_library/` の下で33ページを開ける構成にした。内部リンク・画像などの参照2,314件、段落本文の順序、脚注と資料番号、表の30行、写真の表示条件を検査した。改訂前の段落65件は現行段落へ案内する。

Chromium 158とWebKit 26.5で、第9章と2件の出典、戻る、読みかけの記録と削除、日本語の変換確定、部の絞り込み、検索結果への復帰、画像失敗と再試行を試した。WebKitで履歴を復元すると画角が消える場合があり、同じタブで戻った場合の復元を修正して再確認した。縦402×700・横874×402で本文へのボタンは初期画面内。幅320pxと基準文字200%を組み合わせてもページの横はみ出しはなかった。JavaScriptを止めた状態で目次、全問、章、脚注を開いた。端末の読み上げは未測定。

## 読み込みの実測

ローカルの圧縮配信、Chromium 158、402×700、画素比3。各回で新しいブラウザコンテキストを使い、下り1.6Mbps・上り0.75Mbps・遅延150msで3回測定した。主な内容が表示されるまでの時間（LCP）と初期転送量の中央値は次の通り。表紙の接写画像の最大ファイルは約32KB。実利用者の測定値は公開後の項目。

| 画面 | 主な内容の表示・3回（ミリ秒） | 中央値 | 圧縮後の初期転送量の中央値 |
| --- | --- | --- | --- |
| 表紙 | 896、1016、768 | 896ms | 53,976バイト |
| 第9章 | 548、568、724 | 568ms | 31,115バイト |
| 問いの検索 | 668、584、908 | 668ms | 23,791バイト |

## 再現と公開

リポジトリのルートで次を実行する。生成物には本文、画像、操作用のファイル、件数と原稿版を記した `edition.json` が入る。

```sh
python scripts/build_site.py
python tests/web/check_site.py
python -m pip install playwright==1.62.0
python -m playwright install --with-deps chromium webkit
python tests/web/browser.py --browser chromium
python tests/web/browser.py --browser webkit
python tests/web/performance.py
python tests/web/release_check.py
```

「Web reader」は main に変更が取り込まれるたびに、本文・出典、全ページの正式なURL、サイトマップ、ブラウザでの読書操作を検査する。合格した生成物を配信用ブランチ `gh-pages` に保存し、GitHub Pages に再配信を依頼する。配信元は `gh-pages` のルート。公開URLの `site-version.txt` が検査した版の識別値と一致すると更新完了となる。PRの段階では検査だけを実行する。

表紙・目次・問いの一覧・各章を [サイトマップ](https://chameleonjp-lab.github.io/chameleon_library/sitemap.xml) からたどれる。[AI向けの案内](https://chameleonjp-lab.github.io/chameleon_library/llms.txt) にも各章と出典の読み方を載せる。正式な本文・出典・確認範囲は各章のHTMLに含まれる。

**実機と読者の試験は未実施。** この試験の結果は公開後も版ごとに記録できる。iPhone 17 ProのSafariで縦横、短い縦画面、文字拡大、VoiceOver、視差効果を減らす設定、出典との往復を確認する。初めて訪れる5人には手助けをせず、①表紙から30秒以内に第9章を開いて見比べた部分を言えるか、②研究資料と読んだ範囲を見つけて元の一文へ戻れるかを記録する。課題ごとに4人以上を合格条件とする。

結果は `tests/web/reader-acceptance.json` に記録する。公表する記録に氏名は不要。候補の識別値 `site_sha256` は「Web reader」の実行結果にある。以下は記入形式。実測した5人分の行で置き換え、実機で通った項目を true にする。画像や本文が変わって識別値が異なる場合は、新しい候補を試す。

```json
{
  "site_sha256": "候補の識別値",
  "iphone17pro_safari": {
    "portrait": false, "landscape": false, "short_402x700": false,
    "text_200": false, "voiceover": false, "reduced_motion": false,
    "reading_round_trip": false
  },
  "first_readers": [
    {"seconds": null, "identified_views": false, "found_source_scope_and_returned": false}
  ]
}
```

公開後に差し戻す場合は「Web reader」をmainから手動実行し、revisionに以前公開したmain上のコミットの完全なSHAを指定する。その時点の入力で生成と検査をやり直し、配信した版の識別値も照合する。配信後は表紙と `chapters/ch09/#para-ch09-p001` の共有リンクを開いて確認する。
