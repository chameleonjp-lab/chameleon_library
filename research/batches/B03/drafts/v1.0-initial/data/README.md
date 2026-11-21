# B03 照合用データ

原報値の転記と今回の集計を分けて保存した。原著の統計解析を再現したファイルではない。

| ファイル | 内容と制約 |
|---|---|
| S001-crystal-numeric-audit.json | 補足表1の12行。結晶直径・間隔の測定数を別々に合計。45.2%は図の表示値の算術 |
| S002-lineages.json | 21行の原名・地点・雄n。名称一致は検索候補で、確定T対応ではない |
| S006-public-data-audit.json | 公開10ファイルのMD5・個体と行数・不一致。原値未補正 |
| S008-selected-specimens.json | 波長・組織・図の選択標本の区別。全TableS4転記ではない |
| S009-table1.json | 原表の20/35°C全・可視・赤外反射率、95%CI、検定値を転記。統計再実行なし |
| specimen-crosswalk.json | 13標本の後続タイプ列との番号対応。全旧名・全標本の再同定ではない |
| genus-coverage.json | 固定12属について今回の取得範囲。未取得を文献不存在としない |
| source-acquisition-manifest.json | 原著複製の入手先候補・確認範囲・SHA256。取得と読了を区別 |
| prior-batch-change-proposals.json | B00〜B02への変更候補。元ファイルを編集しない |
| protected-input-manifest.json | B00〜B02全106ファイルの開始時SHA256 |
| id-assignment.json | 調査担当の一時キーと永続S/C/U番号の対応。番号を再利用しない |

論文PDF・補足動画の全文はこのディレクトリへ再配布していない。取得した原著のURL・版・確認日を資料台帳からたどる。未完了の元統計や全標本照合は未解決票に残す。
