# B00〜B05提案の限定横断照合

確認日：2026-11-21、照合時点：`2026-11-21T10:01:18.765400+00:00`。担当：archive_audit。既存B00〜B03と、別作業木のB04/B05現行提案について、指定された番号・同一資料・進捗の扱い・仮締切だけを照合した。原著の追加取得や全面的な科学レビューは行っていない。

## 結果

対象の対応関係は一致した。独立PRを併用する際の次番号と、feeding追補に残っていた検証段階の表示はrootへ返し、修正後の記述も確認した。既存ファイルは本担当では変更していない。

| 確認項目 | 結果と根拠 |
|---|---|
| B00検索番号 | 復旧原記録 `research/archives/B00-original/original/search_log.json` はL001〜L028の28件。現行feedingの `new_searches` はL029、sensesの `search_records` はL030で、定義の重複は0件。固定稿の同じ番号は現行定義へ加算していない。両追補とも新規S/Cは0件 |
| Anderson2016 | B00 `04-sources.md` のS-B00-017、B05 `sources.json` のS-B05-003、feeding `additional_readings` は同じDOI `10.1038/srep18625`。B05の `crosswalk` と `independent_new_study=false` も対応。本文の追加読解であり、独立研究が増えたとは扱わない |
| Collins訂正文 | B02 `sources.json` のS063と `followups/2026-11-21/records.json` のS071は、ともにDOI `10.1038/s41598-026-37237-z`。B04 `data/source-crosswalk.json` はS-B04-012から両IDへ対応し、番号を削除・再利用していない |
| Collins既知資料 | B02 `data/optic-data-audit.json` には同一DOCXのSHA、34行、左比・平均の不一致が既存記録としてある。B04 `details/collins-2025-audit.md` は再確認と明記。sensesの該当読解は `is_new_progress_for_b00_issue=false`、U-B02-043の新規解消とはしていない |
| 仮締切 | B00保存原記録・B01〜B05の状態ファイルと両B00追補は、すべて `2026-11-20`。B04は「仮」と明示。調査日・レビュー日2026-11-21を本全体の締切へ置き換えていない |

## 併用時の表示を修正して再確認した点

feeding単独の `next_ids.L=L-B00-030` は、その追補だけを読んだ次候補である。sensesがL030を使うため、**両提案を採用した後の追加検索はL031以降**となる。rootがfeedingの `next_id_scope` とREADMEへこの範囲を明記したことを確認した。将来の採番では、その時点の全追補・進行中PRを確認する。

feedingの `verification.stage` に残っていた「初稿・独立科学検証待ち」は、別AI担当による独立確認・修正後の再確認済みへ更新された。`review_record` と `scientific_issue_closed=false` も確認した。固定稿と比較すると、recordsの変更は `verification` と追加された `next_id_scope` に限られ、追加読解・U009継続・Q01-02確認待ちなどの科学内容は同一だった。固定稿は残している。

## 150問の一覧とB19の受入を分ける

管理用 `question-register.json` は150件・150個の一意な質問番号を持ち、観測main `78bf621eb552798218d3da98fbc38748a27f6f5a` の状態集計は「確認待ち3、回答あり12、限定的回答25、未着手110」で `progress.json` と一致する。B04/B05の提案欄とmainの状態は別に保持されている。この一覧を作成・点検したことは、150問の科学的な回答が完了したことではない。

同じ管理記録でB19は `owns_initial_questions=false`、`research_complete=false`、`manuscript_acceptance=未実施`。執筆の受入章数は0である。今回の限定照合をB19完了や章受入とは宣言しない。提案の工程表示には観測時刻の違いがあるため、現在の段階は各提案の状態ファイルとレビュー記録を併読する。

## 照合した版

| 作業木 | HEADと対象 |
|---|---|
| 管理 | `9f56eaa8339c3738bfa49a30ef2c2b1919106bf3`。B00〜B03の既存資料、管理用の質問・進捗記録 |
| B04提案 | `1dd266582071a2d1a41e18fa0d23f65eca3be1a1`。B04とsenses追補の現行版 |
| B05提案 | `43b8ad251915b554d5e5ee0005f9fc38d5645e01`。現行の修正には未コミット分を含むため、以下のSHA-256も保存 |

| 現行の照合対象 | SHA-256 |
|---|---|
| `research/batches/B00/followups/2026-11-21-feeding/records.json` | `e269802aca7b17b4eb967773eb10fe1251f9c4cbe8c96d793446235d009c74a7` |
| `research/batches/B00/followups/2026-11-21-senses/records.json` | `23335f89940c17297cd5c00218b06d439dffd91427d623a7838c43da26d223fa` |
| `research/batches/B04/data/source-crosswalk.json` | `b153acd5c9e9ec785086cfd1e51e5674e9cd79e8b9cc3dcc3ddfad8f8457fda2` |
| `research/batches/B05/sources.json` | `ae6c197f46e3f2113dba77aef693f490505c27eac8fc1536077b0cdde0bd0525` |
| `docs/research/question-register.json` | `deeebcda0a51bc017c6b95a5c769ae99640e609eae99b5325526a24aaf387b76` |
| `docs/research/progress.json` | `853b50d70d1f2b5e1352fbf970575cf2141c2308be2c6588460b79ec185f4698` |
