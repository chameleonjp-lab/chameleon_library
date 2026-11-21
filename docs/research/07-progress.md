# 全20単位の進捗

GitHub確認日：2026年11月21日（日本時間）。確認したmain：`47e94326bb0717c80f3c41b2845c5d215762899b`。正規リポジトリ：[chameleonjp-lab/chameleon_library](https://github.com/chameleonjp-lab/chameleon_library)。実状態の根拠は[GitHub観測記録](audits/2026-11-21/submission-observations.json)、機械処理用の正本は[progress.json](progress.json)です。

**mainでは40問に調査記録があり、回答あり12問・限定的回答25問・確認待ち3問です。残る110問は未着手です。** B04・B05では追加の10問に限定的回答を作成しましたが、未マージ成果として提案欄へ分けます。資料を作ったこと、引継げること、原著確認、書籍へ採用できること、PRのマージは別々です。

## 調査別の状態

件数欄は「資料 / 主張 / 検索記録 / 未解決票」。独立研究の本数ではありません。B00の資料293件には同じデータベースの241種ページが含まれます。B02はv1.1と追補の合算で、古い状態JSONだけを読むと追補が落ちます。0件は未着手であることを示し、不明が解消した意味ではありません。

| 調査 | 章 / 質問数 | mainの回答状態 | 件数 S/C/L/U | GitHub | 今回の提案・作業 |
|---|---|---|---|---|---|
| [B00](../../research/batches/B00/README.md) 基礎・分類 | CH01・CH02 / 10 | 確認待ち3 / 回答あり3 / 限定的回答4 | 293/522/28/19 | [#2](https://github.com/chameleonjp-lab/chameleon_library/pull/2) マージ済み | U009・U012への読解追補を提案。両票は継続、Q01-02は確認待ち。 |
| [B01](../../research/batches/B01/README.md) 進化・分布・多様性 | CH03・CH04・CH05 / 15 | 限定的回答6 / 回答あり9 | 76/152/102/47 | [#3](https://github.com/chameleonjp-lab/chameleon_library/pull/3) マージ済み | — |
| [B02](../../research/batches/B02/README.md) 体の構造 | CH06 / 5 | 限定的回答5 | 71/131/95/52 | [#5](https://github.com/chameleonjp-lab/chameleon_library/pull/5) マージ済み、[#4](https://github.com/chameleonjp-lab/chameleon_library/pull/4) マージ済み | — |
| [B03](../../research/batches/B03/README.md) 色の仕組みと使い方 | CH07・CH08 / 10 | 限定的回答10 | 29/67/120/19 | [#7](https://github.com/chameleonjp-lab/chameleon_library/pull/7) マージ済み、[#6](https://github.com/chameleonjp-lab/chameleon_library/pull/6) マージ済み | — |
| B04 眼と感覚 | CH09 / 5 | 未着手5 | 0/0/0/0 | [#11](https://github.com/chameleonjp-lab/chameleon_library/pull/11) Draft | 5問限定的回答。25資料/40主張/47検索/14未解決。独立照合と7指摘の再確認済み。 |
| B05 舌と捕食機構 | CH10 / 5 | 未着手5 | 0/0/0/0 | [#9](https://github.com/chameleonjp-lab/chameleon_library/pull/9) Draft | 5問限定的回答。14資料/34主張/29検索/14未解決。独立照合と3指摘の再確認済み。 |
| B06 環境と生理 | CH11・CH12 / 10 | 未着手10 | 0/0/0/0 | なし | — |
| B07 行動と生存 | CH13・CH14 / 10 | 未着手10 | 0/0/0/0 | なし | — |
| B08 繁殖と生活史 | CH15 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B09 地域と多様性 | CH16・CH17・CH18・CH19 / 20 | 未着手20 | 0/0/0/0 | なし | — |
| B10 種別解説 | CH20 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B11 古代から近世の歴史 | CH21・CH22 / 10 | 未着手10 | 0/0/0/0 | なし | — |
| B12 地域文化 | CH23 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B13 日本と現代文化 | CH24 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B14 研究史 | CH25 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B15 観察と飼育 | CH26・CH27 / 10 | 未着手10 | 0/0/0/0 | なし | — |
| B16 取引と制度 | CH28 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B17 保全 | CH29 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B18 誤解・未解決事項・応用 | CH30 / 5 | 未着手5 | 0/0/0/0 | なし | — |
| B19 全体照合 | CH01・CH02・CH03・CH04・CH05・CH06・CH07・CH08・CH09・CH10・CH11・CH12・CH13・CH14・CH15・CH16・CH17・CH18・CH19・CH20・CH21・CH22・CH23・CH24・CH25・CH26・CH27・CH28・CH29・CH30 / 150 | 全章照合は未着手 | 0/0/0/0 | なし | — |

B19の150問は、B00〜B18の質問を全体照合する範囲です。初期150問へ追加で足しません。新たな問いを増やす場合は目次に理由と担当を記録します。

## 次の順序と読み方

B04を先に始め、B00の基盤が使えるB05〜B08・B16、歴史・文化の史料探索B11〜B13は並行できます。B09はB01の分布整理を確認して始め、B10は代表種選定後です。B14・B15・B17・B18は[正本の依存関係](02-research-batches.md)に従います。相互照合先は、互いの全問完了を待つという意味ではありません。

質問の全文とmainの状態は[150問の質問一覧](question-register.json)、具体的な残件・次番号は[後続対応](08-next-actions.md)にあります。B19前半の章受入は0章、書籍本文も0章です。資料保管の回復や自動検査の成功だけでは、章を執筆可へ変更しません。

更新時は最新mainとPRを取り直し、`observed_main`・確認日時・提案欄を同時に更新します。履歴の下書き表示を現在のPR状態として集計しません。

## 今回の提案とmainを分ける

管理整備の[PR #8](https://github.com/chameleonjp-lab/chameleon_library/pull/8)はマージ済み。B04・B05の各5問は、読めた範囲を明記した限定的回答である。両方が取り込まれた場合でも、本全体の調査が完了した意味にはならない。現存40問と提案10問を合わせても、B06〜B18の100問、既存の未解決票、B19の受入が残る。

原著全文を読めた数と資料総数は区別し、内訳をprogress.jsonの提案欄へ残す。B00の追補は同じ原著の追加読解であり、新しい研究を増やしていない。両追補の採用後の検索番号はL031以降を確認する。

## 提出したPRの取り込み順

管理整備#8はマージ済み。[管理追補#10](https://github.com/chameleonjp-lab/chameleon_library/pull/10)を先に取り込み、その後に[B04 #11](https://github.com/chameleonjp-lab/chameleon_library/pull/11)を確認する。B04は同じ管理追補の履歴を含むため、この順序で共通ファイルを重複して扱わずに済む。[B05 #9](https://github.com/chameleonjp-lab/chameleon_library/pull/9)は独立している。両調査はDraftであり、資料の保存と研究完了を分ける。現在の状態は各PR画面が正本である。
