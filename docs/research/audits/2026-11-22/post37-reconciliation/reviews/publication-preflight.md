# 公開前のファイル確認 — post37 reconciliation

最終状況: 管理最終v0.2を含む4 ZIPと294ファイルを確認済み。詳細は末尾の「最終確認追記」に記録する。以下の286ファイル・3 ZIPという数は初回時点の履歴である。


確認担当: `/root/b15_ch27`。本確認はファイルの混入と既存記録の保護を対象とし、科学的内容の再レビューではない。

## 結論

**下記の時点・ハッシュで確定した今回の286ファイルから、第三者のPDF・写真・原図・元測定データの混入を示すファイルは検出しなかった。既存の追跡済み `research/` 配下の変更・削除も0件だった。**

固定ZIPは3個を実際に開いて確認した。B19統合稿のv0.1/v0.2と、管理資料のv0.1初稿である。いずれも中身は自作の原稿・書誌・編集台帳・索引・図の計画・検査記録・作成コードであり、第三者の原資料本体を格納したものではなかった。管理資料の最終v0.2は作成予定の段階であり、この時点の確認へ含めない。通知後に別途確認を追記する。

この結論は検査したファイルの内容に限る。後から追加・差替えしたZIPへ自動的に継承しない。自作成果だけを固定する条件と、ZIP/各内部ファイルのハッシュ一致を、新しい版でも確認する。

## 確認時点と範囲

- 基準HEAD: `6dcf4125033b68b701e249ffefe08ce70841f27a`。
- 最終走査: `2026-11-21T20:08:51+00:00` から `2026-11-21T20:08:52+00:00`（UTC、2026年11月22日05時08分台の日本時間）。
- 報告作成直前の既検査ファイル再照合: `2026-11-21T20:09:27+00:00`。286件すべての内容ハッシュが走査時と一致した。
- 対象は `git diff --name-only HEAD` と `git ls-files --others --exclude-standard` の和集合。`__pycache__` を除いた。既存の未変更ファイル全体を再監査した記録ではない。

本報告は検査一覧を作成した後に新しく保存した自作監査文書であり、286件という数には含めない。監査のために対象の本文・台帳・コード・ZIPを変更していない。

| 区分 | 件数 |
|---|---:|
| 追跡済みファイルの変更 | 10 |
| 新規・未追跡ファイル（除外後） | 276 |
| 合計 | 286 |
| UTF-8の文字ファイル | 283 |
| ZIP | 3 |
| 除外したPythonキャッシュ | 3 |

文字ファイルの内訳はMarkdown 90件、JSON 182件、Python 10件、自己作成テストの出力ログ1件だった。PDF、写真の画像形式、SVG原図、CSV/TSV/表計算ファイル、数値配列の専用バイナリは対象に存在しなかった。

## 混入の確認方法と結果

各対象の拡張子だけでなく先頭バイトとUTF-8としての読取可否を確認した。PDF、PNG、JPEG、GIF、TIFFなどのファイル識別子は検出しなかった。ZIP内部も全ファイルを読み、同じ検査を行った。

文字ファイル内では、画像のMarkdown埋込、画像タグ、画像/PDFのdata URI、長いBase64の塊、PDF本文識別子、SVG本文、HTML文書全体の混入候補を調べた。該当候補は0件だった。出典のPDFへのURLや一時読取場所のパスはあるが、URL・パスの記載と原資料本体の格納は区別した。

JSONでは元データ・元測定値・全文を示す項目名、長い数値配列、数値項目の多い辞書配列も確認した。全文に関係する項目は既存論文への `fulltext_url` だけで、内容はURLだった。数値の多い配列は章の文字数・段落数、段落対応表、書誌などの自作管理情報であり、動物ごとの元測定データを保存した配列ではなかった。研究の集計値を短く記した主張票や、原表の数値差を比較した自作メモは含まれる。これらを原著の全表・元データ一式と同一視していない。

本文と台帳には、独自に書いた日本語の要約、書誌、URL、取得・閲読範囲、出典番号、自己加算、ハッシュが含まれる。全原著本文を保存したファイル、原表・図版の画像ファイル、原測定記録のファイルは、今回の確認範囲では見つからなかった。

## 固定ZIPの確認

| ZIP | バイト数 | 内部ファイル | 内訳 |
|---|---:|---:|---|
| `v0.1-management-initial.zip` | 439,516 | 25 | Markdown 9、JSON 10、Python 6 |
| `v0.1-initial.zip` | 441,627 | 24 | Markdown 10、JSON 13、Python 1 |
| `v0.2-revised.zip` | 455,123 | 29 | Markdown 12、JSON 16、Python 1 |

各ZIP自身のSHA-256、内部のファイル集合、全内部ファイルのSHA-256とバイト数は、対応するmanifestと一致した。B19の2 ZIPはZIP自身のバイト数もmanifestと一致した。管理初稿manifestはZIP自身のバイト数を持たないため、表にこの監査での実測サイズを記す。CRCによる読取検査も通った。絶対パス、`..` を含む内部パス、シンボリックリンク、入れ子のZIP、PDF・画像などの内部ファイルはなかった。

### v0.1-management-initial.zip

保存先: `docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.1-management-initial.zip`

SHA-256: `13fa5f9f3aca23a4c9dd1098cb3c30dab3398b2ab583ef9a161ac9df72127698`

対応manifest: `docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.1-management-initial-manifest.json`

### v0.1-initial.zip

保存先: `research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.1-initial.zip`

SHA-256: `bb8a37966e7aa748caa772a2858dd1489976531afa61af3d8e9e9e8bea62fb35`

対応manifest: `research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.1-initial-manifest.json`

### v0.2-revised.zip

保存先: `research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.2-revised.zip`

SHA-256: `358f45e5fdf65c9fba3f9501ef2a900399cf114b366d7ce3fc1a190e1fb52d97`

対応manifest: `research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.2-revised-manifest.json`

### 自作成果の固定である条件

B19の2 ZIPの作成処理は `research/batches/B19/followups/2026-11-22-integrated-book/build_integrated_book.py` にあり、同追補内の成果を収集し、`drafts` と `__pycache__` を除外している。管理初稿はrootが別に指定した25ファイルを固定したものである。今回の3 ZIPすべてで、内部に入った実際のファイル集合と内容を確認した。ディレクトリ名や「固定稿」という名前だけを根拠に自作成果と判断していない。

今後の固定版でも、収集対象に第三者のPDF・写真・原図・元測定データを置かず、自作の本文・要約・書誌・検査記録・編集コードだけを含める。新しい内部ファイルが加わる場合は、その追加分を確認し、新しいmanifestとの一致を確認する。B19のv0.2追加分は、作成担当の応答、独立レビュー、修正差分の計5ファイルで、いずれも自作のMarkdown/JSONだった。管理初稿の25ファイルは、管理文書・JSON台帳・集計/検査コード・テスト・作成担当の応答で、Markdown 9、JSON 10、Python 6だった。

## 既存研究記録の保護

`git diff --name-status HEAD -- research` は空だった。既存の追跡済み `research/` 配下に変更・削除・移動はなく、今回の研究成果はB07、B10、B11、B15、B19の新しいfollowup配下に追加されている。追跡済みファイルで変更があるのは次の10件だけだった。

```text
README.md
docs/research/00-research-plan.md
docs/research/07-progress.md
docs/research/08-next-actions.md
docs/research/README.md
docs/research/chapter-register.json
docs/research/progress.json
docs/research/question-register.json
scripts/validate_research.py
tests/test_validate_research.py
```

ステージ済み差分も確認時点では空だった。push、merge、mainへの書込み、有料操作、外部宛て送信は行っていない。

## 除外と確認の限界

`scripts/__pycache__/` の3キャッシュは依頼どおり対象から除外した。第三者原資料の検索・取得場所であるリポジトリ外の一時ディレクトリは、今回の公開差分に含まれないため調査対象にしていない。ここでの「混入を検出しない」は、今回のファイル形式・文字内容・ZIP内部を調べた結果である。論文の結論や数値の科学的妥当性を再判定したものではない。

## 検査対象一覧

以下は走査時点の全286ファイルである。SHA-256はその時点の内容を示し、後続編集を検出するための記録となる。

一覧全体の管理用SHA-256: `c5da243d8920ba7ec6e9ddd500717c4ba78ad59d210ce39bc8298edffe4bbbbf`。Pythonの `json.dumps(files, ensure_ascii=False, sort_keys=True)` をUTF-8にした値に対するハッシュで、ZIPのハッシュとは別である。

```text
SHA256  bytes  repository-relative-path
1e0ed6d8162eaddd3664d37dd1c315ba67859cf7f5e24d235cecbb9d850ca923  2382  README.md
c3e67cdc1306e8269be820663bb4aeadcbef99ea54444c91d62929955e749fa1  25896  docs/research/00-research-plan.md
9c3aad761ab3eb0e326cd9ab63e2576632f86a71b36e17d3acc90adcce65ac79  5490  docs/research/07-progress.md
03ccbea7c4450a0409f7af1a7e648d4193d27e36082b202e9a3c2dcffa29aa0a  6470  docs/research/08-next-actions.md
507ba9a2e90fea4ae20d16c341f9e462e6184b15d218fac81c4356d519c9e4c9  4354  docs/research/09-chapter-acceptance.md
a0b116cb28a70820e965999c52ed43687f166c13695453115bb307e3703ded6f  1651  docs/research/README.md
e37a228ee326222cd79af2b3bbb68bc3e8c44da1a9192400a60cccb4bb00eca4  24001  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.json
4b09d10a6504bb35439efed670cc19cdd394b374d8299acec2cad54b26087775  6477  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.md
976431e0995bae67c0a475ed0146b8aa3a58064eef341cae8c3a2b9c1e1f5efa  190714  docs/research/audits/2026-11-22/post37-reconciliation/b10-origin-crosswalk-v2.json
e1ce7c5523ec423e1a437f73f6a6078895ed8192eb8651fc3e2c89a4eed43de6  190835  docs/research/audits/2026-11-22/post37-reconciliation/b10-origin-crosswalk-v3.json
f0920e87d33d710fe7fe37f7456bbec9b974a2760fd7a741bf5c959f5020b915  176400  docs/research/audits/2026-11-22/post37-reconciliation/b10-origin-crosswalk.json
5a267232c043c23e284f69e297e863d39b64816e858e575fb7b768509855002b  5427  docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.1-management-initial-manifest.json
13fa5f9f3aca23a4c9dd1098cb3c30dab3398b2ab583ef9a161ac9df72127698  439516  docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.1-management-initial.zip
ae72ad592837905228f696531e5400834c689fc91952cafd6b253f8a2b14ae88  365  docs/research/audits/2026-11-22/post37-reconciliation/existing-research-preservation.json
da137a76d8ce32d2718be2b4cce59700a6e2c55fc996913716a60ea84c44391c  71033  docs/research/audits/2026-11-22/post37-reconciliation/github-observed.json
e270d9084572360de761e8ff292da1da05300ebf2608969472f3ac7f1cc02e6a  1836094  docs/research/audits/2026-11-22/post37-reconciliation/proposal-ledgers-v0.1.json
0f0b3b116120bfc172239d178a9b14489d93f50e330d4ac468efce7114e54652  1912506  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final.json
6c19d80138e395023b68c1656a8815462e637838e4f8e1e4e7f47dbe40658cd4  1908804  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-v0.2.json
c3209f609780f7b25575ccbad4eeedd7cb27e2eebb2118f657db3b6a42f70823  1906861  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-v0.3.json
dd7e917b7e7a45802cfc3fa962ba99b28d112189c2d04d2ec2b86b23e3b67670  1911689  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-v0.4.json
1d3fdd1bcc70f5911c3ada29bcc6c6d484f7cf7276d2e289fe2e66b01b538f0f  6979  docs/research/audits/2026-11-22/post37-reconciliation/report.md
7b278ce1d1f15692410cafd0a06dc751a3a9e62390baafa65d67c37e3059910f  2746  docs/research/audits/2026-11-22/post37-reconciliation/reviews/author-response.json
b4011e640d444416317b0b872078ed87bc57fb7f6521a5d54667f2a68c0f325a  9896  docs/research/audits/2026-11-22/post37-reconciliation/reviews/independent-b10-initial.json
84547c02067096de47a60da7246a0f8f741193afe5161b672bb6a50b6608ecf3  4781  docs/research/audits/2026-11-22/post37-reconciliation/reviews/independent-b10-initial.md
2d9a797414b0f048b1dd31ff67fb75f75411936b4b787ac48d79a2f9ed5d4feb  8434  docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.log
f979e12bf5b7f2734d9bec036627e60bab5bd7a0083b2135678b9a5edd747d2a  346  docs/research/audits/2026-11-22/post37-reconciliation/source-origin-scope-check.json
4eebec5d3f6eb16c7f5051176b7d549b026f81b996fdd253f0bb3ff21ce9dcab  4192  docs/research/audits/2026-11-22/post37-reconciliation/source-origins.md
3aebcbe65ee540cabbd1167a453d330fe95633871e62e02b298f29a2a57389ac  2530  docs/research/audits/2026-11-22/post37-reconciliation/start-auxiliary-counts.json
a46f3e16e1e93391f76875380f15a6f1d3ab7c9ff345f40fb6dd5fcd918d3082  607  docs/research/audits/2026-11-22/post37-reconciliation/start-interpretation-corrections.json
03b47a7ac95090e439e6adeb6b7fd4cb6a84c0901806b7dbee77aecda0dc18a1  1803940  docs/research/audits/2026-11-22/post37-reconciliation/start-recount-v2.json
ae05d16967608dd818a6a0bb3283558e585ff3e2a0eb11cd3e4993c247de43da  1796409  docs/research/audits/2026-11-22/post37-reconciliation/start-recount.json
0ab761db90d7970aa7e61b5a9cc9f4d2ebb9c9a3d029df5e97c7b76808ce183e  437  docs/research/audits/2026-11-22/post37-reconciliation/submission.json
d5c1910490c460da80909bc7b4ceb4703610043905c54431ade550318fdc8672  32406  docs/research/chapter-register.json
8a2b563a7fce4478ad6e65f2d07c6331cd8b727a58bee2eb40f46aa2cad64955  2406  docs/research/current-manuscript-additions.json
374bf308407f7b61f186b79853ee4ac21a7ce32afbbe6f3b8fedbe14b9472d4e  116729  docs/research/progress.json
110e106aa9490e03e5f2f726eab6460175486b6bdf70056b56c76127897d7804  274071  docs/research/question-register.json
f7986a54a401bf54f0af0b545a6ca744e66e543dcce09412325ced5a42635b47  1806  research/batches/B07/followups/2026-11-22-table-image-check/README.md
b144e40021c98a4d8c1cea68325673129483a8a6e405a28b272851fea9b5e849  861  research/batches/B07/followups/2026-11-22-table-image-check/check_calculations.py
cf5397f26150ec62a750f6f374f420677465d05fbfe0dbcebae5b26b6da93a68  514  research/batches/B07/followups/2026-11-22-table-image-check/drafts/manifest.json
827b7d8a47c4883cc8e8bce9434ed7b887af0fe2715623d9edb4ae0692b58fb3  1673  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.1-initial/README.md
b144e40021c98a4d8c1cea68325673129483a8a6e405a28b272851fea9b5e849  861  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.1-initial/check_calculations.py
3d4cf8e47f58bdd0157138b4e6c31e914c5225401af093de32639a18f9bd723c  9231  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.1-initial/records.json
6e8d778b06811db7ce2ff4db22a36e345060ac853fb407e819e4ed0c9742ffe9  636  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.2-manifest.json
f7986a54a401bf54f0af0b545a6ca744e66e543dcce09412325ced5a42635b47  1806  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.2-revised/README.md
b144e40021c98a4d8c1cea68325673129483a8a6e405a28b272851fea9b5e849  861  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.2-revised/check_calculations.py
3fb54d0c7ecf56400231a1369d16ce396e042852e850bfaf6d406fd6e4d59355  9759  research/batches/B07/followups/2026-11-22-table-image-check/drafts/v0.2-revised/records.json
3fb54d0c7ecf56400231a1369d16ce396e042852e850bfaf6d406fd6e4d59355  9759  research/batches/B07/followups/2026-11-22-table-image-check/records.json
ed2db8f0ef8a9a841fddf74766afafa2e3b09915ee54ce711529935599d61419  362  research/batches/B07/followups/2026-11-22-table-image-check/reviews/author-response.json
603605abefc3afa1331110f3eb0c443326cb69a3245907594e11e4c0e7092eff  21716  research/batches/B10/followups/2026-11-22-species-expansion/CH20-additions.md
9f0dc15b3a5ef2fbb6a04ebba562aafd2555e3396ef4e146a0fb733d19cee97a  2010  research/batches/B10/followups/2026-11-22-species-expansion/CH20-replacements.md
261ed152732b3f1ad046678afc2a1e5a02bba53be97a9651789c0ce7ded14020  2083  research/batches/B10/followups/2026-11-22-species-expansion/README.md
ba278c688f011693b02bd900d849eeb201f5ffa4643cb689316acd4cb66a63a5  2665  research/batches/B10/followups/2026-11-22-species-expansion/drafts/manifest.json
01d61ad3058ece2ffdd55a41145fd391607abad951eeaf90c6407580afb06921  1255  research/batches/B10/followups/2026-11-22-species-expansion/drafts/nadzikambia-addendum-manifest.json
ff8cbcbeabd49d5db331b83c54e5efdec379c1ae04379d57aced982baeb3001f  3943  research/batches/B10/followups/2026-11-22-species-expansion/drafts/revision-manifest.json
b89c6d5445c0ffd7cb2d0725ea984e64661fc693e8c62b9d8ec54a826c9f8a1c  21680  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/CH20-additions.md
56c62f56381a99208173c222302937b701b856923cefc972bda9d5419ed5aa88  1440  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/README.md
9c19160731fb8aa11be555b51dc57692a40393eb96f972545a9d5922fd9b5c50  1249  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/handoff.md
e1e560bfc1f786d2cad9f61d5befef5944e8d88c465ee754db314f586a5509a7  22506  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/input-manifest.json
b5a89e66e2d62c6dc70073c4bd5b417e70aab632b0aca298be998e88ffd2cf21  61554  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/paragraph-map.json
006024926a29078c318523591d830821607d09419d5be2b6e76d125896e6aa93  5552  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/question-summaries.json
6563f0fec0d81778e57f87417bd8a7128ecd9bc13572683fa67c94a0ee818991  1708  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/question-summaries.md
f0dca8e896df3e6f70d55b5b1bf1eb36a21b02afbe26bd6eccff96873808d62d  12587  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/reading-notes.md
eead30571f7cc060d381cfe4b8d855dc4a31a1302941a10a1afe335482a562b5  142671  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/records.json
ad1c3c514294669f8de5aa344582ba082b3cdbda95f4ed093e457d9a064e4bcc  5180  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/report.md
a06a45349134fa4751a630b5fd0661d89bbd2940a5f53a5c7cb46aaab11f9a52  5069  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/search-log.md
8ded7a70fcb249fbbc04af5f248b9f7bce1269710a3efae3a2be74dc4d5a6632  39293  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/species-profiles.json
a0d67157f8d5258a61451ceade0ab7d2645ade55374c8b6c98ed6b6382b008a7  5406  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/species-profiles.md
e386a6d5a1c6c2348751092caaa9e8510cc18e2328cb860c4829e40e3225597d  1167  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.1-initial/verification.json
aa8d501a77747f6b42170592d6428b0c281f8db5bb5c7d355e31cb30f116011b  1973  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.3-nadzikambia-addendum/CH20-replacements.md
8181d9439c95df3eada6f71027a676112e199995f008976c1390482b59de9852  2162  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.3-nadzikambia-addendum/nadzikambia-image-check.json
f52c80fef2b5ea5c21875ad4bad77d02152f78222687809da402102503cab035  1849  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.3-nadzikambia-addendum/nadzikambia-image-check.md
98a4285471749463742619b0db66e76bd19c45dcdcf02795e5472210e0076e37  157877  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.3-nadzikambia-addendum/records.json
f732362accdacf40e4d6fa417994604465fe7454929ca002fa7de5ecca23db27  6013  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.3-nadzikambia-addendum/replacement-paragraph-map.json
603605abefc3afa1331110f3eb0c443326cb69a3245907594e11e4c0e7092eff  21716  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/CH20-additions.md
aa8d501a77747f6b42170592d6428b0c281f8db5bb5c7d355e31cb30f116011b  1973  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/CH20-replacements.md
466ed2019e157a6ddba20a90ed1fbe10653d3cc2b02c53ed2259f649c3af2a59  2091  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/README.md
44e74379b1d7470ed4b5bdea8c3523adb59db19c0419edee059c1404de230be8  2417  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/handoff.md
e1e560bfc1f786d2cad9f61d5befef5944e8d88c465ee754db314f586a5509a7  22506  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/input-manifest.json
49854c7680f4f93bfc17ff94a30b7ebb649a0f439947b1f562dfaa471e1e5e00  2506  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/nadzikambia-image-check.json
c9c31b120f2accba3edff078446d04fb4c6a59a06b77a617bab3782e3eeb20c8  2081  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/nadzikambia-image-check.md
96e5251e6a81f8946d637c87719a6380e2e20e3b0cbc59b2f3f4ebb6fa405708  68321  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/paragraph-map.json
6f44e05e96ab787987afaf3cb79334242d40ead77c1519e617f447e7f93e31e2  5943  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/question-summaries.json
8b692c168787e6ff8373148b68a481a79528f085492dd558ef59b722d9f4e11e  1765  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/question-summaries.md
ef22a7de402703ee0b132acf3ade54be5618340e9964ab8e9bb70061f170012b  14254  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/reading-notes.md
110c2211c02bf0c71db683ec7aec44926bea2a115bcab38db87f4f231cb0388e  167599  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/records.json
aa923bca069b1b0825d9f068618955348520dae1c1b9cea55f456750d378b2b6  6625  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/replacement-paragraph-map.json
7a67ebeaf4a2989924eab5036370aad1abb342bea5ded47a8895db3267d7e9b0  6733  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/report.md
bffea04f5eb483378955ecc489d4e4b31257ca3b563890f1f3ed52b3d60f268d  2897  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/review-response.json
7722773cad2f4d00d81198e315bf9c094bbba958eab7e8728b12af8a2ae39121  5407  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/search-log.md
cb876684ad02c54fb098a8a48c1543deea62208e2e0ad6a3bfef180bd3ef77ed  39738  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/species-profiles.json
fe69230a072034d1ab84380e76c4b7eee070f3301e170e156bb5ce38971db99d  5686  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/species-profiles.md
49f6f9cb84a7db8c6697d2e2db55710141ccb010e53c0768b2aad5c2e526455f  2637  research/batches/B10/followups/2026-11-22-species-expansion/drafts/v0.4-review-revisions/verification.json
1a11aa8e8f675c213f5c5dc57a8c5e9590e2ba5039adcae9d2ccf6b7f70e6019  2436  research/batches/B10/followups/2026-11-22-species-expansion/handoff.md
e1e560bfc1f786d2cad9f61d5befef5944e8d88c465ee754db314f586a5509a7  22506  research/batches/B10/followups/2026-11-22-species-expansion/input-manifest.json
49854c7680f4f93bfc17ff94a30b7ebb649a0f439947b1f562dfaa471e1e5e00  2506  research/batches/B10/followups/2026-11-22-species-expansion/nadzikambia-image-check.json
c9c31b120f2accba3edff078446d04fb4c6a59a06b77a617bab3782e3eeb20c8  2081  research/batches/B10/followups/2026-11-22-species-expansion/nadzikambia-image-check.md
b4c3f205677b169ef25b3a775421b6f72d26920bef012f56feb85a7a28d69a19  75041  research/batches/B10/followups/2026-11-22-species-expansion/paragraph-map.json
121e827e93959348948e28327d6a823193252594f12903e9de71656759aa56a8  5938  research/batches/B10/followups/2026-11-22-species-expansion/question-summaries.json
67d85338f65b9cac0a4a2c84fdf3469e35359fede01127b25246f57086dd8273  1760  research/batches/B10/followups/2026-11-22-species-expansion/question-summaries.md
ef22a7de402703ee0b132acf3ade54be5618340e9964ab8e9bb70061f170012b  14254  research/batches/B10/followups/2026-11-22-species-expansion/reading-notes.md
28e9aa887eb46a732cb2d2461459bcd81995fabe654c370d76d2efd02672c9ab  173606  research/batches/B10/followups/2026-11-22-species-expansion/records.json
a1b4a6f96346d33e905dfb598071706436c04928e4dd776b2b5e01abdaaf1ff7  6989  research/batches/B10/followups/2026-11-22-species-expansion/replacement-paragraph-map.json
bcc0730ca4b71a81340c70ba0fe2fbc1ebcc8c4f876d28c1e659011120c67c41  6785  research/batches/B10/followups/2026-11-22-species-expansion/report.md
b07e12e413c7512e3519ccc12a7f7b78928e7411884a7178c88b65c44652a50b  3745  research/batches/B10/followups/2026-11-22-species-expansion/review-response.json
f10fbcc84dfa29417d73cf67e46a086e0374cda07ea7049ca4f9d60dad727dbb  6474  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-nadzikambia-review.json
953e719fbd7d37754b16b8a11b2a1a8e2c1f8e121c36b47f0b68b1e68455a5a1  3321  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-nadzikambia-review.md
416e535b59b1781c595cd1001b23cc74cf8f3d52733f122f831239af0610d902  4889  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-recheck.json
1d74c0d81df92dff3c8571c2daa17e0f261942219fc387cfbef0faef2d38cb1a  2848  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-recheck.md
30f73f2830ce32ee16605d522fa5718590847d3e60cd44a5f783c09d92f1dcbe  38981  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-review.json
70078b559c5a24b874fc9437a55f92c4ff17fef50eaa9f0e4129af1b078dbc71  16295  research/batches/B10/followups/2026-11-22-species-expansion/reviews/independent-b15-review.md
e8573b056c68020c349b2e3bff71f09222c9efd52ebcb48f1e10fa940ad6ad20  3572  research/batches/B10/followups/2026-11-22-species-expansion/reviews/status-sync.json
7722773cad2f4d00d81198e315bf9c094bbba958eab7e8728b12af8a2ae39121  5407  research/batches/B10/followups/2026-11-22-species-expansion/search-log.md
cb876684ad02c54fb098a8a48c1543deea62208e2e0ad6a3bfef180bd3ef77ed  39738  research/batches/B10/followups/2026-11-22-species-expansion/species-profiles.json
fe69230a072034d1ab84380e76c4b7eee070f3301e170e156bb5ce38971db99d  5686  research/batches/B10/followups/2026-11-22-species-expansion/species-profiles.md
7c78dad6ab3ac4209e16a2a284072962081d9aa95fce199055c6eb4902d3780a  2712  research/batches/B10/followups/2026-11-22-species-expansion/verification.json
3dd27d017816727b1b4510878de6610682dcafdf0dec63e0aafe3a3bcab16b97  22032  research/batches/B11/followups/2026-11-22-history-chapters/CH21.md
4c3bf1511fd3abd83d8b73fa7b8614e6682e06ed0a4dcafa30bcc5bc68112d20  22098  research/batches/B11/followups/2026-11-22-history-chapters/CH22.md
82a2ae52a24d0eeca64ca00a600d34119f41e4a5456ddf1e51f7dd2cc759d549  1782  research/batches/B11/followups/2026-11-22-history-chapters/author-validation.json
3c37e066bad4a9cddcaa2a65ea970d91a19cfe8f221204e8bd3bc6e1c2510e85  29484  research/batches/B11/followups/2026-11-22-history-chapters/bibliography-candidates.json
1c555c8f40236358da7e2af1b90e96b09e2f87fcb3f87388076db3adc5fe844f  17750  research/batches/B11/followups/2026-11-22-history-chapters/bibliography-candidates.md
3d38c4764718aada52ccb24f56d402e1a9c1c3ab4909c685dfb77d13f27452c7  30812  research/batches/B11/followups/2026-11-22-history-chapters/claims.json
b98eb87b8ac667bd837752360743de99e2691fb8d882495232fba4aec260d5a6  22020  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/CH21.md
352caa3cc9eb17c12a73dcda333cdfaa9b3665aec460c8e565c25c8767119984  22086  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/CH22.md
82a2ae52a24d0eeca64ca00a600d34119f41e4a5456ddf1e51f7dd2cc759d549  1782  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/author-validation.json
a09d9d1c76f1e57dd8c3241ca59cbf6d80067beebd5fea06890a7bcf97c3d07a  28198  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/bibliography-candidates.json
a6cd2656d223c5b5c5251abc8d7ad2fe8d76e31465d2cc0c05fa19625f1bc87e  24760  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/claims.json
f718c9ef2c0187bd972aa92e693ffac92e3e9c4182cf10e5988e56ab12af5bd2  1421  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/manuscript-state.json
84230b8268e3826ea33209503ffc1bb474eaa5de8a4a74c4388a82a3516fa5be  11814  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/question-status-candidates.json
34f9239ca43d8905a9098661b94b4f297ab5c845267384cc6a2f58ab0a5b32ff  5248  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/report.md
ea16aaa3273ebddef8e22b66d979cb7aa938a2e41295153d0fbbf846cb6e96fa  9837  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/search-log.json
85fec3a9b6333999c1ec67d73a560af2c3d11cc9ba64bd54bf1f376fc9b303e5  3356  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/source-access-updates.json
c9bfe7e4d6083b578536b85bade46b7b78fe897eb9dcc4508fa35a6be1b3f9a0  15676  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/sources.json
e49507b09b193831bd3d10c64c4c1f9f21e89378735d59f4acb45e6ba9a97adc  6705  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/timeline-candidates.json
23d4c8b1588789e81dce0dd3526bd6ad98658652a20a9e4ed38721eeaf619805  1189  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/unresolved-update-candidates.json
54c0cd50aec3bfe12005734f24bed9cfd8baef652d1b1a39cf1dbf44b20d8c8e  3336  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/evidence/unresolved.json
7de1f9f3705303960956223724c30f99ad7ba6a457ee8cdad1a85003a660df34  111798  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.1-initial/paragraph-map.json
602578fe9861d97ebb420b96f1f69fc4c2ad2c0b12e4ed5756735293577757b4  2081  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-manifest.json
3dd27d017816727b1b4510878de6610682dcafdf0dec63e0aafe3a3bcab16b97  22032  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/CH21.md
4c3bf1511fd3abd83d8b73fa7b8614e6682e06ed0a4dcafa30bcc5bc68112d20  22098  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/CH22.md
a6cd2656d223c5b5c5251abc8d7ad2fe8d76e31465d2cc0c05fa19625f1bc87e  24760  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/claims.json
a2cedd7093a4f59a032c6179cd9905d1ab2684236af48d3395719270c13c224e  1799  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/manuscript-state.json
a2fec2c03e5b3f38ddb5b333915c39a287fbbd363751092770a80c7604b4fd1a  114537  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/paragraph-map.json
bc81003e0d51b2e31d6008c62ae25c505a182581b7eae39c27ecdd0a716366cb  79791  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/records.json
a896d15f8819b2ac136477b3028192057644f67cd5c4ddd5d62dd7f76a0f1c29  6176  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/report.md
33adeb5102ecc11af6d2bf5a2adf5ee50367cf9234b413b23203f69f84b0b505  403  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/reviews/author-post-review-validation.json
7ed6bcffad794fefcb7f347694a99513d1fcb5f504279eac936678e4f29ce967  1905  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/reviews/author-response.json
be3a75ac8455a8fbf4f07aa249df4829eb3bf62805557f311f32e1387ac78188  19561  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/evidence/sources.json
a2fec2c03e5b3f38ddb5b333915c39a287fbbd363751092770a80c7604b4fd1a  114537  research/batches/B11/followups/2026-11-22-history-chapters/drafts/v0.2-reviewed/paragraph-map.json
e7f4aa5e53f1a62cf4c2399e15a0a78f78d3092f111717e12fc8afce07f1e287  2956  research/batches/B11/followups/2026-11-22-history-chapters/manifest-sha256.json
bb13e5afd23ba0806de79998bc1b0a63bc0b2abdd8ccfc273166dd16a5cde3c9  1936  research/batches/B11/followups/2026-11-22-history-chapters/manuscript-state.json
9048277d82f2e88a398c1174c97253ae1c0dcf6826030fc86e77add7dceef34b  119519  research/batches/B11/followups/2026-11-22-history-chapters/paragraph-map.json
df1e7a51de8ce5617b1d8fa3589db4719326c61ea677c349d2b3c1e157bd60e3  12434  research/batches/B11/followups/2026-11-22-history-chapters/question-status-candidates.json
2ea7ec7f73829b19c0c03f625df47f8c087981a1d77f487f69a2cae8af4789e3  86906  research/batches/B11/followups/2026-11-22-history-chapters/records.json
809c409bd4f48472b16cd0d9413442343c4812ff57dd926dd9bb9f834532aa27  7008  research/batches/B11/followups/2026-11-22-history-chapters/report.md
02318c7abc595855c87597790ee80121a20dfc00e2948904f1e235ed63a54f9b  452  research/batches/B11/followups/2026-11-22-history-chapters/reviews/author-post-review-validation.json
c00c7c8259f6e2f387a823d8bf0fd5854801a18e051d638125f8b2a7f6a39753  2030  research/batches/B11/followups/2026-11-22-history-chapters/reviews/author-response.json
6cbb3a0c447469ca2da99f50b4db863c1ca7583f20e3ccfccd907c4111dc21ed  4086  research/batches/B11/followups/2026-11-22-history-chapters/reviews/independent-root-initial.md
8941b56492dcd8256dc16119c645967b9a51aefb83167c6d44a2e33af8604a53  992  research/batches/B11/followups/2026-11-22-history-chapters/reviews/independent-root-recheck.json
b393185e53282ca8d5831ce9ab95f69a8a8afc77e6cd55c66ac6f3485e73ac2d  1180  research/batches/B11/followups/2026-11-22-history-chapters/reviews/independent-root-recheck.md
ea16aaa3273ebddef8e22b66d979cb7aa938a2e41295153d0fbbf846cb6e96fa  9837  research/batches/B11/followups/2026-11-22-history-chapters/search-log.json
85fec3a9b6333999c1ec67d73a560af2c3d11cc9ba64bd54bf1f376fc9b303e5  3356  research/batches/B11/followups/2026-11-22-history-chapters/source-access-updates.json
be3a75ac8455a8fbf4f07aa249df4829eb3bf62805557f311f32e1387ac78188  19561  research/batches/B11/followups/2026-11-22-history-chapters/sources.json
e49507b09b193831bd3d10c64c4c1f9f21e89378735d59f4acb45e6ba9a97adc  6705  research/batches/B11/followups/2026-11-22-history-chapters/timeline-candidates.json
23d4c8b1588789e81dce0dd3526bd6ad98658652a20a9e4ed38721eeaf619805  1189  research/batches/B11/followups/2026-11-22-history-chapters/unresolved-update-candidates.json
54c0cd50aec3bfe12005734f24bed9cfd8baef652d1b1a39cf1dbf44b20d8c8e  3336  research/batches/B11/followups/2026-11-22-history-chapters/unresolved.json
25f1398e904377714609d88f3fdbb6413b7f0303b88ad556488e733aadaf9a8a  18098  research/batches/B15/followups/2026-11-22-husbandry-ch27/CH27-intake.json
f1349135804f13a6e2455d8d8689e523c38c2c96a8f6ae53396ae2827019171b  15812  research/batches/B15/followups/2026-11-22-husbandry-ch27/CH27-manuscript.md
abae60f3cf3854bd250b75ae5103249321560774e1534648607b7fef8eb5b958  13140  research/batches/B15/followups/2026-11-22-husbandry-ch27/CH27-references.md
9c86a5bd63d96609b5c5e75dcf1cf58697ea93a4652eb55124fe82f386c59d48  2957  research/batches/B15/followups/2026-11-22-husbandry-ch27/README.md
4a7a810c40b45d37bcf8719473d290429530032f63bee6fe49e4d6e3cb51ba09  20191  research/batches/B15/followups/2026-11-22-husbandry-ch27/claims.json
25f1398e904377714609d88f3fdbb6413b7f0303b88ad556488e733aadaf9a8a  18098  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/CH27-intake.json
876f43f8eb4a0cc713353907c7f64490fd7927ac449afb093c1321f496eea801  15693  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/CH27-manuscript.md
abae60f3cf3854bd250b75ae5103249321560774e1534648607b7fef8eb5b958  13140  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/CH27-references.md
27f5cd155cfe8a9efb01db4980dedd3d61bc620172069a51c88cd5ddfc5cd2a4  2466  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/README.md
d2899510c608996796cb6ef9773ca2166c42107fdf6fd9a51f6e4a3185d66777  18592  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/claims.json
229a632358f39fc6c611ee3fdf16276f9e9af108190c08ac884fb903cdc4c6dc  1749  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/handoff.json
affba083bab121b36e7403f713673e44a2f5fce2425a241fd85be72b6a381d6d  1163  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/handoff.md
58ca46c21d1e1bc0c3f14e3c09a4bb9a26b14537da403161f476af66213522a5  950  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/independence-audit.json
4e47aeda55d5ccc1c487e971090a6bc97beaa7c64cd16bc2d1029e2c155b82ba  38380  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/input-audit.json
221f7e904095a26fcd566086eacc1dfabf0ad8d4f04e267455591d2a2bd68e5b  891  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/manuscript-state.json
5c77bba48f0a399dc360b7a5428d4c42c35c640536444d192580bb6f6393c6aa  36652  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/paragraph-map.json
9c11f07ca00c3cf2418b9d9ed229458e68d097a31119666047c3d1c5ac0abbea  13695  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/question-status.json
e9590e286312161aa7afc6b2f370464f77684fedb3cf31159dfa5288e8996d46  12612  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/questions.json
6c41c8fe7ace57475af55320f8d45fdd98a30df35c2c0e0242bb6e70f6b1e68e  69670  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/records.json
f2e5f846a39c6f4431165f553bdc9b27df82f29182ab4eee95276de6835423bd  5173  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/report.md
23dcaae604c3f873888d6c4dcff6f468f89a3d4b2eccbea518e3b1a8e83f4dd5  3778  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/reviews/author-local-validation.json
4d0bd14febe300fd8770ba5a1586afd5c70a54f0ef589009ee987154e7c98506  11303  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/search-log.json
3fb982dd44fcb4e4e5c8373c3aa6cf2aa875d9fce6e9515a0810d3cbdb01e595  13499  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/source-access.json
e3afaf87a1648b2dda3ffa11a16b9927f1eb73f5ad8820e01868dfbc344ff6ec  4326  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/sources.json
87c0792ec98b413a2a4c9405d6eccbb2d2ed77e2849033f5257c22d792146f8b  3131  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/study-comparisons.json
0d4ca6a8f9ff6d63ba08a470b2e10902d94487fe1cd059bc07c1db233791c315  5605  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/unresolved-comparison.json
95c47a193ac1310c310e22373b37d39949f737c92a2013fc9e0a6b8e0763e5e7  2598  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-initial/unresolved.json
4380919f9dac300ae3f59a2fde2b47527e279f38db777486898ee28cfe7fe09a  4231  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.1-manifest.json
046b5cb544a7ef6d220ef41bda4186e8b5420aac1d8c3b850332ae99b503702b  4550  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-manifest.json
25f1398e904377714609d88f3fdbb6413b7f0303b88ad556488e733aadaf9a8a  18098  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/CH27-intake.json
f1349135804f13a6e2455d8d8689e523c38c2c96a8f6ae53396ae2827019171b  15812  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/CH27-manuscript.md
abae60f3cf3854bd250b75ae5103249321560774e1534648607b7fef8eb5b958  13140  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/CH27-references.md
34310b0bd9ce4d74bc36d64fa238d893067e9dc61c6dae6a6dae1842a2b9eae1  2494  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/README.md
d2899510c608996796cb6ef9773ca2166c42107fdf6fd9a51f6e4a3185d66777  18592  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/claims.json
4bf6cd9d5874b26bd285131868a5ef18c5ae45730ede2884c751877911f31dd0  1822  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/handoff.json
8c9f3744aa6fa6a07bf3cbebceebf627e46becfbeb1eca29c3aaaf5a44a2bf3f  1163  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/handoff.md
58ca46c21d1e1bc0c3f14e3c09a4bb9a26b14537da403161f476af66213522a5  950  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/independence-audit.json
4e47aeda55d5ccc1c487e971090a6bc97beaa7c64cd16bc2d1029e2c155b82ba  38380  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/input-audit.json
6270a4f66c68ac763db140a783b036a6327cacc0521f2ed85fdd8b30eac96edd  933  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/manuscript-state.json
cbc1b9beb16e05d6a9cb780a45e34bdb1b59744ae3debe5ada8fff2f632abb00  41713  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/paragraph-map.json
9c11f07ca00c3cf2418b9d9ed229458e68d097a31119666047c3d1c5ac0abbea  13695  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/question-status.json
e9590e286312161aa7afc6b2f370464f77684fedb3cf31159dfa5288e8996d46  12612  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/questions.json
5dc5d7e7b5f50b67b9a55ab5255d8aba38b39a1e800e3dfe93f15ad96bec953a  69931  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/records.json
f2e5f846a39c6f4431165f553bdc9b27df82f29182ab4eee95276de6835423bd  5173  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/report.md
5078f4308c37821d4ddec6ed1550756c5da48f5ea8756a36b65b64657a7ec148  3778  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/reviews/author-local-validation.json
b34dd8b67af3142375772fec866372feaf218349f7421e58c4e28dc9abc0dd1b  5000  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/reviews/author-response.json
880e3aeaaea88fcbbe1200dbd74ad53ee197662dfd6cc884eed744e539c4f12c  1068  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/reviews/author-response.md
4d0bd14febe300fd8770ba5a1586afd5c70a54f0ef589009ee987154e7c98506  11303  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/search-log.json
3fb982dd44fcb4e4e5c8373c3aa6cf2aa875d9fce6e9515a0810d3cbdb01e595  13499  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/source-access.json
e3afaf87a1648b2dda3ffa11a16b9927f1eb73f5ad8820e01868dfbc344ff6ec  4326  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/sources.json
87c0792ec98b413a2a4c9405d6eccbb2d2ed77e2849033f5257c22d792146f8b  3131  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/study-comparisons.json
0d4ca6a8f9ff6d63ba08a470b2e10902d94487fe1cd059bc07c1db233791c315  5605  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/unresolved-comparison.json
95c47a193ac1310c310e22373b37d39949f737c92a2013fc9e0a6b8e0763e5e7  2598  research/batches/B15/followups/2026-11-22-husbandry-ch27/drafts/v0.2-revised/unresolved.json
20bfec80ca3f9bf5b2518bb043b583b85da75c0e0b1a16d27670cde993729e4b  1947  research/batches/B15/followups/2026-11-22-husbandry-ch27/handoff.json
48d5b7ff3e58413eb7e2d4cf34cb3b88e34b8cd69b407b88650d533ca1f1f04d  1511  research/batches/B15/followups/2026-11-22-husbandry-ch27/handoff.md
58ca46c21d1e1bc0c3f14e3c09a4bb9a26b14537da403161f476af66213522a5  950  research/batches/B15/followups/2026-11-22-husbandry-ch27/independence-audit.json
4e47aeda55d5ccc1c487e971090a6bc97beaa7c64cd16bc2d1029e2c155b82ba  38380  research/batches/B15/followups/2026-11-22-husbandry-ch27/input-audit.json
43e42c62b2ea2aab957502aabb8b53c8f3ef22116355352175d25d8f83e15b2a  1027  research/batches/B15/followups/2026-11-22-husbandry-ch27/manuscript-state.json
9ff6711aed548ccf206b2e514321fe62186dc7ff3270bd072554e03ab8f40c40  43323  research/batches/B15/followups/2026-11-22-husbandry-ch27/paragraph-map.json
9c11f07ca00c3cf2418b9d9ed229458e68d097a31119666047c3d1c5ac0abbea  13695  research/batches/B15/followups/2026-11-22-husbandry-ch27/question-status.json
e9590e286312161aa7afc6b2f370464f77684fedb3cf31159dfa5288e8996d46  12612  research/batches/B15/followups/2026-11-22-husbandry-ch27/questions.json
631a7bd9a39bc66f1f3a319614164998c74c4691a7a20bd82abf21dd2fd4b931  71976  research/batches/B15/followups/2026-11-22-husbandry-ch27/records.json
f2e5f846a39c6f4431165f553bdc9b27df82f29182ab4eee95276de6835423bd  5173  research/batches/B15/followups/2026-11-22-husbandry-ch27/report.md
d3c19d6fd9fff9f0ac5eaf8f75cf99f720c7171bc9a84d192623f9a3fc8551db  805  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/adoption-after-recheck.json
a732c082faeb5c3df3efd26f129f20285fa975bec6fb9702601ea4f5f624f029  1060  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/author-additional-access.json
7030cf53cae0d3a02011279bec3bfe667c1d75213548f4b102ccc1c4633eba2d  3778  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/author-local-validation.json
c68a125d028f9166f1134b7da51d0c0fe385b109ca365880401cae306e00a46d  6381  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/author-response.json
c0429b83f6d174b8bdb00908497ab311e81bb7ceac64a789e74d18162992d7ac  1645  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/author-response.md
5a6ee616b3b0ff4de9301a1ae32d1effea286689d99781cba12f02d34f9b34cd  2330  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/independent-b11-recheck.json
9b24be0f6a2a902101d4aba721545c636932f7fa31755550dda15c6de0ea9b98  1006  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/independent-b11-recheck.md
d5dfcf0c8bfffcd5dc7b1e89a92c7ef2d0982ca32a401e503e6bacecc72e668a  21001  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/independent-b11-review.json
d276e81cd9a9a657e059d47dede0776e52a54313a4fb094c1122ddf0d14dd1d6  3290  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/independent-b11-review.md
150e0f6b456e5df8361954be7c7954a2d902a7f269231473778239def0f99f81  608  research/batches/B15/followups/2026-11-22-husbandry-ch27/reviews/review-assignment.json
4d0bd14febe300fd8770ba5a1586afd5c70a54f0ef589009ee987154e7c98506  11303  research/batches/B15/followups/2026-11-22-husbandry-ch27/search-log.json
3fb982dd44fcb4e4e5c8373c3aa6cf2aa875d9fce6e9515a0810d3cbdb01e595  13499  research/batches/B15/followups/2026-11-22-husbandry-ch27/source-access.json
e3afaf87a1648b2dda3ffa11a16b9927f1eb73f5ad8820e01868dfbc344ff6ec  4326  research/batches/B15/followups/2026-11-22-husbandry-ch27/sources.json
87c0792ec98b413a2a4c9405d6eccbb2d2ed77e2849033f5257c22d792146f8b  3131  research/batches/B15/followups/2026-11-22-husbandry-ch27/study-comparisons.json
0d4ca6a8f9ff6d63ba08a470b2e10902d94487fe1cd059bc07c1db233791c315  5605  research/batches/B15/followups/2026-11-22-husbandry-ch27/unresolved-comparison.json
95c47a193ac1310c310e22373b37d39949f737c92a2013fc9e0a6b8e0763e5e7  2598  research/batches/B15/followups/2026-11-22-husbandry-ch27/unresolved.json
9c7c85a1129f46475ee90462f8d15f1c4340e83b4ac079d38b5a45af9feb4648  1004  research/batches/B19/followups/2026-11-22-integrated-book/README.md
25429ce429a7c5243e40bfbee92af770a3ece4f932e3cc502246880cc7d2ac63  337780  research/batches/B19/followups/2026-11-22-integrated-book/bibliography.json
37e733720634f1be47aa4a78817c7f0708e7dba02611d76c2243bd9c4724da81  52312  research/batches/B19/followups/2026-11-22-integrated-book/build_integrated_book.py
5c661ceaf47ae85b51ceda9aae6485c685fa2f4855deff9c7d040bff4c6c92f4  465896  research/batches/B19/followups/2026-11-22-integrated-book/chameleon-library-integrated.md
1a9626178914f4e4bad519dd654161055ecdce7080ddaee10ff81b68a916bb90  4169  research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.1-initial-manifest.json
bb8a37966e7aa748caa772a2858dd1489976531afa61af3d8e9e9e8bea62fb35  441627  research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.1-initial.zip
1198cba0065998cbbdfa79962894d6876ab6a8c0737b88bc73dd9cb49efba26b  4993  research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.2-revised-manifest.json
358f45e5fdf65c9fba3f9501ef2a900399cf114b366d7ce3fc1a190e1fb52d97  455123  research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.2-revised.zip
04d014b219db6b4200cc0472b36dc3f61385984fe026b16a69ff14e3180bed74  108605  research/batches/B19/followups/2026-11-22-integrated-book/figure-plan.json
bd2b015e9178389eb733b7066c06d3236fb3d48eb0271e2ba3f01c102e02a1df  23890  research/batches/B19/followups/2026-11-22-integrated-book/figure-plan.md
88f87ef28c63925822eb4f57a3b47c492d7a7fa3008b6d22c2b9bb80484e9c24  967  research/batches/B19/followups/2026-11-22-integrated-book/handoff.md
ced2c0d3c7f4741a26fa897767651bed1e75a35fe41b84e6b59ed66bfd4384a3  37456  research/batches/B19/followups/2026-11-22-integrated-book/index-candidates.json
13717e393fe98c56045785ab002da4b4f5a15548837580375de644b0672d7f38  33199  research/batches/B19/followups/2026-11-22-integrated-book/index-candidates.md
564e65fabfe88f945014c0d0c029748c838e0f4c3c8365854748b1b5dad34dc0  28881  research/batches/B19/followups/2026-11-22-integrated-book/input-manifest.json
e83237b1f9a6dc4974ffc361d5a33bad82181c82164b8f949b669a1cdefcb601  32217  research/batches/B19/followups/2026-11-22-integrated-book/manuscript-state.json
76dcbe877322074d2861b2a2e2b4279558c714972100dd762b8b84f177b1ac82  808264  research/batches/B19/followups/2026-11-22-integrated-book/paragraph-map.json
77b1e135256794d45924e2a43f09c0ae960e51e0e329a36e3fa95768b0de4b01  1285  research/batches/B19/followups/2026-11-22-integrated-book/records.json
2f5e2a65655c108f90ceb9e58b00d0cd90206228a424fe9f74b9071fe7112c0f  173084  research/batches/B19/followups/2026-11-22-integrated-book/references.md
2940858d5845d5a2290956f2b2c129f71418d0ba1c6043b1610a24f225fa286c  4282  research/batches/B19/followups/2026-11-22-integrated-book/report.md
b7ab71dbdd386c4f3a1c12b23891019e543854efb920e91870ad9763542048ae  879  research/batches/B19/followups/2026-11-22-integrated-book/reviews/author-post-review-validation.json
5efc9ce4d1dda2dbd9edae8a5d939ab0453615a37b48e27b353d129e8cee873d  1778  research/batches/B19/followups/2026-11-22-integrated-book/reviews/author-response.json
ce6a8c82290eb3147ee12a871dbf3e6b56188148d9f8abd6722dcae76b03127f  1422  research/batches/B19/followups/2026-11-22-integrated-book/reviews/author-response.md
0801212d584f9216ce2155c4908cccd22bdcd63584f515238a06a7ccf6eb6fbf  1045  research/batches/B19/followups/2026-11-22-integrated-book/reviews/author-validation.json
ca4eebdf26682a4a366a46a4b64434f82d5d2da9555463cfd39c43699669d138  4439  research/batches/B19/followups/2026-11-22-integrated-book/reviews/independent-b10-recheck.json
c197fcd28d450cd9c6feca2f8319f37b8a66a0ed4243fdcf7dcee9057903cb4a  2091  research/batches/B19/followups/2026-11-22-integrated-book/reviews/independent-b10-recheck.md
aeb9f60b2d2af5bfcc446706d9e65c8b238f91a9affcef33871bfe48d2c9d647  7415  research/batches/B19/followups/2026-11-22-integrated-book/reviews/independent-b10-review.json
a4163e7bd893da28b7610784913e523af5d3fde4c49559c6bafd7cc114801eaf  4075  research/batches/B19/followups/2026-11-22-integrated-book/reviews/independent-b10-review.md
367f6fc7a35782600891e99f28c1e4853f3cf260c42a375bb685a17df8b9b2ef  283  research/batches/B19/followups/2026-11-22-integrated-book/reviews/local-link-and-figure-check.json
d7a40d6fad5be550658372b02740a4c1ec496c2e0bc282fed41f47da8a56f0d2  2067  research/batches/B19/followups/2026-11-22-integrated-book/reviews/pre-freeze-author-response.json
7a72ad4cf1be0e7a3b8dda69d78c3ca6719c504549d492e3b981407fad7f4d03  1481  research/batches/B19/followups/2026-11-22-integrated-book/reviews/pre-freeze-author-response.md
dd19a48e5e106fe2817d31a08a39ab1bbb5e3b1b50faed1b6b1eb7cf795a4451  47357  research/batches/B19/followups/2026-11-22-integrated-book/reviews/revision-diff.json
27f144bd10325a155ddaf054632e75ee67bad03ab1ecd75a8b9f49fd7f8a7033  110457  research/batches/B19/followups/2026-11-22-integrated-book/species-index.json
b08d988a8ca86da9f1ab96efb1ba29049b844d382e431b096e352a0800ec663a  33210  research/batches/B19/followups/2026-11-22-integrated-book/species-index.md
3f89be0406dfc3652a60aed468eabfb53067c6274145db3d43dc056362a5e01c  21506  research/batches/B19/followups/2026-11-22-integrated-book/timeline-candidates.json
fd6b6d2a53c2fc3ee5173875492ba1624b6ec9ae3255727459c5f7292d4e06fd  9162  research/batches/B19/followups/2026-11-22-integrated-book/timeline-candidates.md
43e8ccec08f29760d3407786b3b577fc418629b9a2a7edac0818ce78ed9cd51d  1350  research/batches/B19/followups/2026-11-22-integrated-book/verification.json
5c9b0ee6d6ca9f45633854956ff4f8089870b6a2148595c4d132d8cd5ebf9ce0  7526  scripts/check_source_origins.py
1f287b8ae58ee540e18f7c6b78145d5966a5f8ddeabbb6d769f3ca64bbcf687a  13558  scripts/reconcile_post37_management.py
401c3d1e8bd1eb1763149078523b15386595b6a4e13029495a5f2a1c2b1145d1  19050  scripts/recount_post37.py
6a78346811ed307f3a454d270e822406add6e30bc07cca6950875ccd10e05467  62849  scripts/validate_research.py
ec34c8ff4f199b65465c9a5ebb6e2a3f68f2a147b972b3f5ab3e51015fc4988f  5216  tests/test_post37_recount.py
344cc759498eb4b47c56de5c4f0e6b3c35236bd6289da8af1b600f4d1e1ae161  33840  tests/test_validate_research.py
```

## ZIP内の確認対象一覧

```text
docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.1-management-initial.zip
  1e0ed6d8162eaddd3664d37dd1c315ba67859cf7f5e24d235cecbb9d850ca923  2382  README.md
  a0b116cb28a70820e965999c52ed43687f166c13695453115bb307e3703ded6f  1651  docs/research/README.md
  c3e67cdc1306e8269be820663bb4aeadcbef99ea54444c91d62929955e749fa1  25896  docs/research/00-research-plan.md
  9c3aad761ab3eb0e326cd9ab63e2576632f86a71b36e17d3acc90adcce65ac79  5490  docs/research/07-progress.md
  03ccbea7c4450a0409f7af1a7e648d4193d27e36082b202e9a3c2dcffa29aa0a  6470  docs/research/08-next-actions.md
  507ba9a2e90fea4ae20d16c341f9e462e6184b15d218fac81c4356d519c9e4c9  4354  docs/research/09-chapter-acceptance.md
  110e106aa9490e03e5f2f726eab6460175486b6bdf70056b56c76127897d7804  274071  docs/research/question-register.json
  d5c1910490c460da80909bc7b4ceb4703610043905c54431ade550318fdc8672  32406  docs/research/chapter-register.json
  374bf308407f7b61f186b79853ee4ac21a7ce32afbbe6f3b8fedbe14b9472d4e  116729  docs/research/progress.json
  8a2b563a7fce4478ad6e65f2d07c6331cd8b727a58bee2eb40f46aa2cad64955  2406  docs/research/current-manuscript-additions.json
  401c3d1e8bd1eb1763149078523b15386595b6a4e13029495a5f2a1c2b1145d1  19050  scripts/recount_post37.py
  1f287b8ae58ee540e18f7c6b78145d5966a5f8ddeabbb6d769f3ca64bbcf687a  13558  scripts/reconcile_post37_management.py
  5c9b0ee6d6ca9f45633854956ff4f8089870b6a2148595c4d132d8cd5ebf9ce0  7526  scripts/check_source_origins.py
  6a78346811ed307f3a454d270e822406add6e30bc07cca6950875ccd10e05467  62849  scripts/validate_research.py
  ec34c8ff4f199b65465c9a5ebb6e2a3f68f2a147b972b3f5ab3e51015fc4988f  5216  tests/test_post37_recount.py
  344cc759498eb4b47c56de5c4f0e6b3c35236bd6289da8af1b600f4d1e1ae161  33840  tests/test_validate_research.py
  1d3fdd1bcc70f5911c3ada29bcc6c6d484f7cf7276d2e289fe2e66b01b538f0f  6979  docs/research/audits/2026-11-22/post37-reconciliation/report.md
  4eebec5d3f6eb16c7f5051176b7d549b026f81b996fdd253f0bb3ff21ce9dcab  4192  docs/research/audits/2026-11-22/post37-reconciliation/source-origins.md
  e37a228ee326222cd79af2b3bbb68bc3e8c44da1a9192400a60cccb4bb00eca4  24001  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.json
  4b09d10a6504bb35439efed670cc19cdd394b374d8299acec2cad54b26087775  6477  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.md
  0f0b3b116120bfc172239d178a9b14489d93f50e330d4ac468efce7114e54652  1912506  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final.json
  a46f3e16e1e93391f76875380f15a6f1d3ab7c9ff345f40fb6dd5fcd918d3082  607  docs/research/audits/2026-11-22/post37-reconciliation/start-interpretation-corrections.json
  f979e12bf5b7f2734d9bec036627e60bab5bd7a0083b2135678b9a5edd747d2a  346  docs/research/audits/2026-11-22/post37-reconciliation/source-origin-scope-check.json
  ae72ad592837905228f696531e5400834c689fc91952cafd6b253f8a2b14ae88  365  docs/research/audits/2026-11-22/post37-reconciliation/existing-research-preservation.json
  7b278ce1d1f15692410cafd0a06dc751a3a9e62390baafa65d67c37e3059910f  2746  docs/research/audits/2026-11-22/post37-reconciliation/reviews/author-response.json
research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.1-initial.zip
  53f98ab4a529ed544e3747fded88e6ac04022326c6d91f09f2cb62fd9b6efc3b  555  README.md
  25429ce429a7c5243e40bfbee92af770a3ece4f932e3cc502246880cc7d2ac63  337780  bibliography.json
  d65ccffe8a47c788e7c33f7657a3ac2363b05032a20e814f6e542ff9eddae69d  50049  build_integrated_book.py
  5c661ceaf47ae85b51ceda9aae6485c685fa2f4855deff9c7d040bff4c6c92f4  465896  chameleon-library-integrated.md
  04d014b219db6b4200cc0472b36dc3f61385984fe026b16a69ff14e3180bed74  108605  figure-plan.json
  bd2b015e9178389eb733b7066c06d3236fb3d48eb0271e2ba3f01c102e02a1df  23890  figure-plan.md
  067c701e1665984fc3b1b4b3cad556bdb3f061cf7c150328fc853ada454ab7f7  760  handoff.md
  ced2c0d3c7f4741a26fa897767651bed1e75a35fe41b84e6b59ed66bfd4384a3  37456  index-candidates.json
  13717e393fe98c56045785ab002da4b4f5a15548837580375de644b0672d7f38  33199  index-candidates.md
  416c49d37609dd359b03b0b1e56669a7c910de892a45f3046dedcd95110fbed0  28881  input-manifest.json
  df4d14765eec04b09982ab84cfb508ed3b053df1eacd01f7336a9fd7e3d691fa  24774  manuscript-state.json
  1dcfc9b1d428741b538396a44795835bc8d4153ee8c3ac21c566493947355e6f  716301  paragraph-map.json
  2cb4e915cf5203f5c0b71e41c9e98067dd9c9070ec1bcd988a5053b9df54cd12  1093  records.json
  2f5e2a65655c108f90ceb9e58b00d0cd90206228a424fe9f74b9071fe7112c0f  173084  references.md
  fd0074eda2116dec0d0efe73caef7db42422aee04f95d7726ca9277b68439805  2733  report.md
  70396c87e14565f517484a97638f908cf1b950c8ec257944062f9a1890e09461  1045  reviews/author-validation.json
  367f6fc7a35782600891e99f28c1e4853f3cf260c42a375bb685a17df8b9b2ef  283  reviews/local-link-and-figure-check.json
  d7a40d6fad5be550658372b02740a4c1ec496c2e0bc282fed41f47da8a56f0d2  2067  reviews/pre-freeze-author-response.json
  7a72ad4cf1be0e7a3b8dda69d78c3ca6719c504549d492e3b981407fad7f4d03  1481  reviews/pre-freeze-author-response.md
  27f144bd10325a155ddaf054632e75ee67bad03ab1ecd75a8b9f49fd7f8a7033  110457  species-index.json
  b08d988a8ca86da9f1ab96efb1ba29049b844d382e431b096e352a0800ec663a  33210  species-index.md
  3f89be0406dfc3652a60aed468eabfb53067c6274145db3d43dc056362a5e01c  21506  timeline-candidates.json
  fd6b6d2a53c2fc3ee5173875492ba1624b6ec9ae3255727459c5f7292d4e06fd  9162  timeline-candidates.md
  70396c87e14565f517484a97638f908cf1b950c8ec257944062f9a1890e09461  1045  verification.json
research/batches/B19/followups/2026-11-22-integrated-book/drafts/v0.2-revised.zip
  53f98ab4a529ed544e3747fded88e6ac04022326c6d91f09f2cb62fd9b6efc3b  555  README.md
  25429ce429a7c5243e40bfbee92af770a3ece4f932e3cc502246880cc7d2ac63  337780  bibliography.json
  37e733720634f1be47aa4a78817c7f0708e7dba02611d76c2243bd9c4724da81  52312  build_integrated_book.py
  5c661ceaf47ae85b51ceda9aae6485c685fa2f4855deff9c7d040bff4c6c92f4  465896  chameleon-library-integrated.md
  04d014b219db6b4200cc0472b36dc3f61385984fe026b16a69ff14e3180bed74  108605  figure-plan.json
  bd2b015e9178389eb733b7066c06d3236fb3d48eb0271e2ba3f01c102e02a1df  23890  figure-plan.md
  067c701e1665984fc3b1b4b3cad556bdb3f061cf7c150328fc853ada454ab7f7  760  handoff.md
  ced2c0d3c7f4741a26fa897767651bed1e75a35fe41b84e6b59ed66bfd4384a3  37456  index-candidates.json
  13717e393fe98c56045785ab002da4b4f5a15548837580375de644b0672d7f38  33199  index-candidates.md
  564e65fabfe88f945014c0d0c029748c838e0f4c3c8365854748b1b5dad34dc0  28881  input-manifest.json
  dc35cfece529fda248333d129c09c200d0d01a0877dbf03bec2f964b57a0f515  30537  manuscript-state.json
  1e279e7c23e7877431537da504adbf2414e9427deed9a995bcf22a08aafc967f  807915  paragraph-map.json
  2cb4e915cf5203f5c0b71e41c9e98067dd9c9070ec1bcd988a5053b9df54cd12  1093  records.json
  2f5e2a65655c108f90ceb9e58b00d0cd90206228a424fe9f74b9071fe7112c0f  173084  references.md
  8fec5d8e1d8820c3ec55dd805fada450e37b0d78d6dc3e38cf67aed562f5d519  3431  report.md
  e736be2f0c516fe5127095d8aba7744e6898f216c7e65636c9059e2d13b607bf  1473  reviews/author-response.json
  f04b926e96e11ddd6c628f411c6a8399bfce9a76ae04ff4fbb708b90ed3f8a48  1047  reviews/author-response.md
  0801212d584f9216ce2155c4908cccd22bdcd63584f515238a06a7ccf6eb6fbf  1045  reviews/author-validation.json
  aeb9f60b2d2af5bfcc446706d9e65c8b238f91a9affcef33871bfe48d2c9d647  7415  reviews/independent-b10-review.json
  a4163e7bd893da28b7610784913e523af5d3fde4c49559c6bafd7cc114801eaf  4075  reviews/independent-b10-review.md
  367f6fc7a35782600891e99f28c1e4853f3cf260c42a375bb685a17df8b9b2ef  283  reviews/local-link-and-figure-check.json
  d7a40d6fad5be550658372b02740a4c1ec496c2e0bc282fed41f47da8a56f0d2  2067  reviews/pre-freeze-author-response.json
  7a72ad4cf1be0e7a3b8dda69d78c3ca6719c504549d492e3b981407fad7f4d03  1481  reviews/pre-freeze-author-response.md
  dd19a48e5e106fe2817d31a08a39ab1bbb5e3b1b50faed1b6b1eb7cf795a4451  47357  reviews/revision-diff.json
  27f144bd10325a155ddaf054632e75ee67bad03ab1ecd75a8b9f49fd7f8a7033  110457  species-index.json
  b08d988a8ca86da9f1ab96efb1ba29049b844d382e431b096e352a0800ec663a  33210  species-index.md
  3f89be0406dfc3652a60aed468eabfb53067c6274145db3d43dc056362a5e01c  21506  timeline-candidates.json
  fd6b6d2a53c2fc3ee5173875492ba1624b6ec9ae3255727459c5f7292d4e06fd  9162  timeline-candidates.md
  0801212d584f9216ce2155c4908cccd22bdcd63584f515238a06a7ccf6eb6fbf  1045  verification.json
```

## 最終確認追記 — 管理修正版と最終差分

確認時点: `2026-11-21T20:13:07+00:00`〜`2026-11-21T20:13:08+00:00`（UTC、2026年11月22日05時13分台の日本時間）。保存直前のハッシュ再照合: `2026-11-21T20:14:49+00:00`。

**管理資料の最終v0.2も確認した。今回の最終差分294ファイルは、文字ファイル290件と自作固定ZIP 4件であり、第三者のPDF・写真・原図・元測定データを含むファイルは検出しなかった。既存 `research/` の変更・削除は引き続き0件である。**

初回監査後にrootがステージしたため、最後の確認は `git diff HEAD` に追加283件・既存変更11件として現れた。未追跡は0件、除外した `__pycache__` は3件である。ステージ状態の変更を「既存研究の変更」と混同せず、基準HEADにある研究ファイルの変更・削除・型変更・移動を `git diff --name-status --diff-filter=DMRT HEAD -- research` で別に確認した。同コマンドの出力は空だった。

| 最終対象 | 件数 |
|---|---:|
| 既存ファイルの変更 | 11 |
| 新しいファイルの追加 | 283 |
| 合計 | 294 |
| Markdown | 93 |
| JSON | 187 |
| Python | 10 |
| ZIP | 4 |

追加の既存変更は `docs/research/validation-policy.json` であり、`research/` 配下ではない。書籍の対象章1〜30を表す数値配列はこの検査方針の設定値であり、動物の元測定データではない。数値配列の機械的な検出候補をこのように内容で判別した。

### 管理最終ZIPの実確認

保存先: `docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.2-management-revised.zip`

SHA-256: `12da54840feeedc3dfbdbc792517ceb84d4adb6568931ddd7468f48b191c0502`

実測サイズ: 768,508 bytes。内部31ファイル（Markdown 11、JSON 14、Python 6）。対応manifest: `docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.2-management-revised-manifest.json`。

ZIP自身のSHA-256、全内部ファイルの集合・SHA-256・バイト数がmanifestと一致した。ZIP自身のバイト数はmanifestにないため、この監査で実測した。CRC検査にも問題はなかった。画像やPDFの識別子、埋込媒体、シンボリックリンク、親ディレクトリを参照するパス、入れ子のZIPはなかった。

管理初稿から増えた内部ファイルは次の6件で、いずれも自作の管理資料・レビュー・記録である。

```text
docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final-v2.json
docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.md
docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.json
docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.md
docs/research/audits/2026-11-22/post37-reconciliation/reviews/policy-update.json
docs/research/validation-policy.json
```

既存25内部ファイルのうち内容が更新されたのは、question-register、chapter-register、progress、管理report、作成担当responseの5件である。内部ファイルの削除はなかった。方針の承認記録・レビュー記録の追加を確認したが、この監査が承認を代行したり、科学的受入を行ったりしたわけではない。

### テストログの移し替え

`docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.log` は今回の未追跡作成物で、基準HEADにある旧研究資料ではなかった。最終版では `docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.md` になっている。Markdownに見出しとコード囲みが付いたためファイル全体のSHAは変わったが、コード囲み内のログ本文は元と同じ 8,434 bytes、SHA-256 `2d9a797414b0f048b1dd31ff67fb75f75411936b4b787ac48d79a2f9ed5d4feb` だった。ログ内容の保持をバイト単位で確認した。

### 初回監査からの差分一覧

以下の新規9件と更新5件、ログ旧パス1件の消失を確認した。新規9件には本監査報告自身も含まれる。本報告の行のハッシュはこの最終追記を書く直前の版を指す。今回の追記は自作の確認記録だけであり、第三者の原資料本体を追加していない。

```text
NEW OR CHANGED: SHA256  bytes  repository-relative-path
1b6efc711eb8b54c8e4ad7068f8863fa2ce175cf04d3041fb1f2ce00c52e005f  6943  docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.2-management-revised-manifest.json
12da54840feeedc3dfbdbc792517ceb84d4adb6568931ddd7468f48b191c0502  768508  docs/research/audits/2026-11-22/post37-reconciliation/drafts/v0.2-management-revised.zip
aac6d7f0d6336dc0ce597a95a42078d6a6327a87fdfd78e14063fb62bf00fcaf  1912506  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final-v2.json
88bceb4d2e30000386996662cd24444713aff63a83bf411c3de1692a3d7008c8  8603  docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.md
189f34e4e453ba5121cc97fcf77065a6646696eb0a1dfe75a2132400446ef3c4  7146  docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.json
f0665e8f9bfa2988abfa920a0ee157e292eb4b31aa2e36e39b742412260fa9d0  3410  docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.md
cab204829d28f2228000c97f589dc918852b1e8b9052e4951c41cbe3fa5b05b1  4474  docs/research/audits/2026-11-22/post37-reconciliation/reviews/policy-update.json
ff285b54acb8c6b1c7312856a47a6068b9e4387d0c4505d301e89bba83c7b974  63078  docs/research/audits/2026-11-22/post37-reconciliation/reviews/publication-preflight.md
9f37c1da232b0a1b13f2e8c41301103a6e28108a1801ec14a778bab408887c61  16090  docs/research/validation-policy.json
f329c1fa53072120676880e8bec736a341e7669d5aa1c9ec498bce8a701883cd  7826  docs/research/audits/2026-11-22/post37-reconciliation/report.md
89b3c87aafd8f8bf64b42a388d6f1f13d8d8ca51e6b099c691a32dd4e911ab8f  4005  docs/research/audits/2026-11-22/post37-reconciliation/reviews/author-response.json
2388856d17fe9a9a4d19e99f73f9bfe9be971483a04f8eec756a97e7ffca8241  32406  docs/research/chapter-register.json
96b5a7666f0b637d2fe14f91e9ccf049d286252c163c281e5f204dc6ea5642cb  116732  docs/research/progress.json
eb1ead8f026af0e414cc692480afac23ef22c12a78a9c504603ed2abed013af2  274074  docs/research/question-register.json
REMOVED NEW WORKING PATH (not a baseline research file):
docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.log
```

### 管理最終ZIPの内部ハッシュ

```text
SHA256  bytes  archive-relative-path
1e0ed6d8162eaddd3664d37dd1c315ba67859cf7f5e24d235cecbb9d850ca923  2382  README.md
a0b116cb28a70820e965999c52ed43687f166c13695453115bb307e3703ded6f  1651  docs/research/README.md
c3e67cdc1306e8269be820663bb4aeadcbef99ea54444c91d62929955e749fa1  25896  docs/research/00-research-plan.md
9c3aad761ab3eb0e326cd9ab63e2576632f86a71b36e17d3acc90adcce65ac79  5490  docs/research/07-progress.md
03ccbea7c4450a0409f7af1a7e648d4193d27e36082b202e9a3c2dcffa29aa0a  6470  docs/research/08-next-actions.md
507ba9a2e90fea4ae20d16c341f9e462e6184b15d218fac81c4356d519c9e4c9  4354  docs/research/09-chapter-acceptance.md
eb1ead8f026af0e414cc692480afac23ef22c12a78a9c504603ed2abed013af2  274074  docs/research/question-register.json
2388856d17fe9a9a4d19e99f73f9bfe9be971483a04f8eec756a97e7ffca8241  32406  docs/research/chapter-register.json
96b5a7666f0b637d2fe14f91e9ccf049d286252c163c281e5f204dc6ea5642cb  116732  docs/research/progress.json
8a2b563a7fce4478ad6e65f2d07c6331cd8b727a58bee2eb40f46aa2cad64955  2406  docs/research/current-manuscript-additions.json
401c3d1e8bd1eb1763149078523b15386595b6a4e13029495a5f2a1c2b1145d1  19050  scripts/recount_post37.py
1f287b8ae58ee540e18f7c6b78145d5966a5f8ddeabbb6d769f3ca64bbcf687a  13558  scripts/reconcile_post37_management.py
5c9b0ee6d6ca9f45633854956ff4f8089870b6a2148595c4d132d8cd5ebf9ce0  7526  scripts/check_source_origins.py
6a78346811ed307f3a454d270e822406add6e30bc07cca6950875ccd10e05467  62849  scripts/validate_research.py
ec34c8ff4f199b65465c9a5ebb6e2a3f68f2a147b972b3f5ab3e51015fc4988f  5216  tests/test_post37_recount.py
344cc759498eb4b47c56de5c4f0e6b3c35236bd6289da8af1b600f4d1e1ae161  33840  tests/test_validate_research.py
f329c1fa53072120676880e8bec736a341e7669d5aa1c9ec498bce8a701883cd  7826  docs/research/audits/2026-11-22/post37-reconciliation/report.md
4eebec5d3f6eb16c7f5051176b7d549b026f81b996fdd253f0bb3ff21ce9dcab  4192  docs/research/audits/2026-11-22/post37-reconciliation/source-origins.md
e37a228ee326222cd79af2b3bbb68bc3e8c44da1a9192400a60cccb4bb00eca4  24001  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.json
4b09d10a6504bb35439efed670cc19cdd394b374d8299acec2cad54b26087775  6477  docs/research/audits/2026-11-22/post37-reconciliation/all-batch-triage.md
0f0b3b116120bfc172239d178a9b14489d93f50e330d4ac468efce7114e54652  1912506  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final.json
a46f3e16e1e93391f76875380f15a6f1d3ab7c9ff345f40fb6dd5fcd918d3082  607  docs/research/audits/2026-11-22/post37-reconciliation/start-interpretation-corrections.json
f979e12bf5b7f2734d9bec036627e60bab5bd7a0083b2135678b9a5edd747d2a  346  docs/research/audits/2026-11-22/post37-reconciliation/source-origin-scope-check.json
ae72ad592837905228f696531e5400834c689fc91952cafd6b253f8a2b14ae88  365  docs/research/audits/2026-11-22/post37-reconciliation/existing-research-preservation.json
89b3c87aafd8f8bf64b42a388d6f1f13d8d8ca51e6b099c691a32dd4e911ab8f  4005  docs/research/audits/2026-11-22/post37-reconciliation/reviews/author-response.json
9f37c1da232b0a1b13f2e8c41301103a6e28108a1801ec14a778bab408887c61  16090  docs/research/validation-policy.json
aac6d7f0d6336dc0ce597a95a42078d6a6327a87fdfd78e14063fb62bf00fcaf  1912506  docs/research/audits/2026-11-22/post37-reconciliation/proposal-recount-final-v2.json
189f34e4e453ba5121cc97fcf77065a6646696eb0a1dfe75a2132400446ef3c4  7146  docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.json
f0665e8f9bfa2988abfa920a0ee157e292eb4b31aa2e36e39b742412260fa9d0  3410  docs/research/audits/2026-11-22/post37-reconciliation/reviews/management-initial-review.md
cab204829d28f2228000c97f589dc918852b1e8b9052e4951c41cbe3fa5b05b1  4474  docs/research/audits/2026-11-22/post37-reconciliation/reviews/policy-update.json
88bceb4d2e30000386996662cd24444713aff63a83bf411c3de1692a3d7008c8  8603  docs/research/audits/2026-11-22/post37-reconciliation/reviews/local-unittest.md
```

最終入力一覧の管理用SHA-256: `7737cf54d1a0af321fdc4a4e9f11d7d5b2f6943244f0f79eb37970bdcd5e9d36`（前記と同じJSON直列化条件）。

確認済みの4 ZIPの内容は変更していない。本最終追記による作業ツリーの変更は `publication-preflight.md` だけである。rootによる提出/API実結果がこの後に新規保存される場合、それはこの確認時点より後の記録になる。commit・push・merge・有料操作・外部宛て送信は、この確認担当では行っていない。
