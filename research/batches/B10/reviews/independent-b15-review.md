# B10 独立AIレビュー（B15担当）

対象は `drafts/v0.1-initial`、閲覧日は2026-11-22（日本時間）。初稿manifestのSHA-256は `a5b2ab010ec255fde0bded821ab31be0ab3707a1e3682d9d4b2e677b71146f6f`。40ファイルのhashは全件一致した。初稿と著者ファイルは変更していない。

## 判断

**条件付きで編集候補へ進める。修正2件の再確認が必要。** 全58重要主張、30種・12属、質問×種150組、本文候補6種30段落を読んだ。主張56件は再取得した根拠の範囲で整合した。残る2件は調査年と出典表番号の修正であり、中心的な生物学的結論の逆転ではない。全質問の状態は、限定的回答3・調査中2を維持する。

## 修正が必要な箇所

| ID | 重要度 | 対象 | 指摘と根拠 |
|---|---|---|---|
| R-B10-IND-B15-001 | 中 | C-B10-004、tigris段落4ほか | 「2008年調査」は公表年と区別する。Gerlach原著Methods p.32では46島の調査2000–2005年、定期線調査1995–2005年等。[原著PDF](https://islandbiodiversity.com/Phelsuma%2016-3.pdf) |
| R-B10-IND-B15-002 | 低 | C-B10-036、関連する出典位置 | コモロの島別分布表はTable 1、p.29。Table 2は土地被覆面積。島名不整合という主張そのものは支持。[研究者公開版](https://www.researchgate.net/publication/51971399_Integrating_field_surveys_and_remote_sensing_data_to_study_distribution_habitat_use_and_conservation_status_of_the_herpetofauna_of_the_Comoro_Islands) |

## どこまで原資料を読んだか

37資料のうち、本文の該当箇所25、原著要旨の範囲8、固定入力照合2、再取得しなかった資料2である。未再取得はS-B10-015と035で、どちらも重要主張の直接根拠に使われていない。表・方法・種別節へ到達したことを、全論文を最初から最後まで読んだこととはしていない。取得先、確認箇所、制限は `independent-b15-source-audit.json` に37件すべて記録した。

舌実験のTable 1全対象行を読み、個体数と試行数、kersteniiとbrevicaudatus/spinosusを分けた記述を確認した。nanaの2026年Table 1は統計量の説明不足を残しており、最小記録更新としない判断を保つ。Comoroでは本文内部の島名不整合が実在する。affinisの旧記録は2006年pp.35–36でGobaを含み、2021年の新種記載要旨と一括では対応できない。[舌実験](https://doi.org/10.1038/srep18625)、[nana追跡報告](https://herpetologynotes.org/index.php/hn/article/download/265/155/3008)、[旧Ethiopia資料](https://www.lacerta.de/AF/Bibliografie/BIB_6820.pdf)。

labordiでは40個体、雌雄各20、打切りと途中から飼育された16か月雌を再確認した。franklinaeではTable 5の7標本、成熟卵を持つ雌5、森林面積を個体数にしない区別を確認した。chapmanorumでは2016年調査と2021年公表を区別し、自然林と移植先、観察個体と個体群全体、森林面積減少を分けている。[labordi原著](https://doi.org/10.1038/s41598-017-11701-3)、[Nadzikambia原著](https://doi.org/10.3897/vz.76.e178403)、[chapmanorum原著](https://www.cambridge.org/core/journals/oryx/article/clinging-to-survival-critically-endangered-chapmans-pygmy-chameleon-rhampholeon-chapmanorum-persists-in-shrinking-forest-patches/29F333043481BA6F54A7DEA029EDDD8A)。

## 構造と本文の確認

B00の241種・12属を変更せず、30候補のT番号と採用名が一致した。150組は5質問×30種の全組合せと一致し、重複や欠落はなかった。状態は89組が限定的回答、61組が調査中で、保全や原記載等の未完了を明示している。6本文30段落は本文を読み、段落ごとの主張参照を確認した。各段落のhashと判定を別の段落監査ファイルへ残した。

## 残す限界

このレビューは科学的全面受入や人間の専門査読ではない。原データ・実験映像・全図表の精読や統計再計算、原記載と標準和名の網羅確認、訂正・撤回の網羅探索はしていない。現在の保全・制度情報は対象名と評価日をそろえた追加確認が必要である。要旨だけの資料や原著自身の未解決は、レビュー後もそのまま残す。
