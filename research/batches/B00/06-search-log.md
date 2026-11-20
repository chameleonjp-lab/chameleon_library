# odoleon B00 検索・取得・判断記録

実施日：2026-11-20 JST。以下は探索の経路を再現するための作業群の記録であり、ツールの呼出し総回数や検索結果件数を表すものではない。実際に開いたURL・頁節は資料台帳で補う。

「調べても不明」としたQはない。未入手・未照合を残した問いは確認待ちまたは限定的回答とし、未実施の探索を実施済みにしない。

## L-B00-001 — ユーザー指定の科指定検索を開く

**日付／Q：** 2026-11-20／Q02-01, Q02-02

**検索語・経路・URL：** https://reptile-database.reptarium.cz/advanced_search?taxon=Chamaeleonidae&submit=Search

**得られた結果：** 241件を取得。案内文字列を除き、学名・命名者年・元行を保存。

**採否・判断：** 単純検索の件数だけを種数にせず、全行を数える。

**資料：** S-B00-001

**制限：** 19:39:43〜19:39:46 JST。元facts JSONにUTCも保存。

## L-B00-002 — 公式サイトの配布ページ→Excel

**日付／Q：** 2026-11-20／Q02-01, Q02-02

**検索語・経路・URL：** https://www.reptile-database.org/data/／https://www.reptile-database.org/data/reptile_checklist_2026_10.xlsx

**得られた結果：** 公式Excelを取得。Family=Chamaeleonidaeを241行抽出、元一覧との名称差分0。

**採否・判断：** 集合で照合。release notesの日付を分離。

**資料：** S-B00-007／S-B00-002

**制限：** ローカル保存完了19:39:57 JST。ファイルの更新時刻から記録。

## L-B00-003 — 種・亜種CSVの確認

**日付／Q：** 2026-11-20／Q02-02

**検索語・経路・URL：** https://reptile-database.reptarium.cz/interfaces/export/taxa.csv

**得られた結果：** 検索ツールでは一部行を表示。直接ファイル取得は403。

**採否・判断：** 全CSVは未取得。件数の根拠にせずExcelを使用。

**資料：** S-B00-009

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-004 — 241学名を個別ページURLへ対応して開く

**日付／Q：** 2026-11-20／Q02-01, Q02-04, Q02-05

**検索語・経路・URL：** https://reptile-database.reptarium.cz/{Genus}/{epithet}

**得られた結果：** 対象欄を全241件取得。名前・科・履歴・分布を記録。

**採否・判断：** DBの読解と原記載の読解を分ける。

**資料：** S-B00-001

**制限：** 初回バッチ応答の保存完了19:43〜19:44 JST。参照URLはsources.json全種記録。

## L-B00-005 — 取得失敗のページを別の公開URL・行位置で再確認

**日付／Q：** 2026-11-20／Q02-01, Q02-04

**検索語・経路・URL：** https://reptile-database.reptarium.cz/Chamaeleo/dilepis／https://reptile-database.reptarium.cz/Trioceros/quadricornis

**得られた結果：** dilepisは該当行を再取得。quadricornisは旧形式の公開ページURLから取得に成功。

**採否・判断：** 再試行後に241件の対象欄を確認。

**資料：** S-B00-157／S-B00-284

**制限：** 再試行応答の保存完了19:45〜19:46 JST。保護された領域にはアクセスしていない。

## L-B00-006 — 採用方針と版情報の公式説明

**日付／Q：** 2026-11-20／Q02-01

**検索語・経路・URL：** https://www.reptile-database.org/／https://www.reptile-database.org/db-info/introduction.html／https://www.reptile-database.org/db-info/news.html／https://www.reptile-database.org/db-info/taxa.html

**得られた結果：** 方針、科の位置、更新日、リリース日を確認。

**採否・判断：** 複数の日付を統一せず取得版の表示を採用。

**資料：** S-B00-003／S-B00-005／S-B00-004／S-B00-006

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-007 — 旧名・引用文献から改訂原著へ

**日付／Q：** 2026-11-20／Q02-03, Q02-04

**検索語・経路・URL：** Calumma nasutum revision 2020 2025／Calumma gallus hofreiteri pinocchio

**得られた結果：** 2020原著と2025原著の該当節を取得。古い系統対応の見直しを確認。

**採否・判断：** 単純な全旧名置換を禁止。標本・地点・系統を引き継ぐ。

**資料：** S-B00-024／S-B00-025

**制限：** 一部直接URL再取得は404/403だったが、検索の保存本文で原論文の該当箇所を開けた。

## L-B00-008 — 最新改訂と著者所属機関・要旨の確認

**日付／Q：** 2026-11-20／Q02-01, Q02-03

**検索語・経路・URL：** Calumma krystalae 2026／Genome-scale molecular systematics of Madagascar occipital-lobed chameleons

**得られた結果：** 書誌・要旨を開いた。出版社・機関PDFの全文は403。

**採否・判断：** 要旨のみ。具体的な方法・診断を補わない。

**資料：** S-B00-026／S-B00-129

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-009 — 2026年原著の出版社→公開保管版

**日付／Q：** 2026-11-20／Q02-03

**検索語・経路・URL：** Nadzikambia 2026 Tolley Conradie／https://zenodo.org/records/19704774/files/VZ_article_178403.xml?download=1

**得られた結果：** 出版社本文403、PDF容量制限。公開XML本文を取得し方法・結果・議論を読んだ。

**採否・判断：** 4新種の提案と証拠の制約を併記。全記載節は未通読。

**資料：** S-B00-027

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-010 — 属改訂の原文・公開抜粋へ

**日付／Q：** 2026-11-20／Q02-01, Q02-04

**検索語・経路・URL：** Trioceros Tilbury Tolley 2009／Palleon Glaw 2013／Rieppeleon Matthee 2004／Archaius Townsend 2010 2011

**得られた結果：** 4改訂を確認。2009は冒頭1頁、2004は付録C未読、ほかは該当本文を確認。

**採否・判断：** 属移動・新属・属名復活を区別。

**資料：** S-B00-028／S-B00-029／S-B00-030／S-B00-031

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-011 — dilepis群の新名、旧階級、後続反論を探す

**日付／Q：** 2026-11-20／Q02-01, Q02-03, Q02-04

**検索語・経路・URL：** Chamaeleo incognitus Nečas 2025／Chamaeleo roperi martensi／Main Tilbury Chamaeleo ignotus 2026

**得られた結果：** Nečas公開PDFversion2取得。Main出版社要旨を確認、直接全文は403。

**採否・判断：** 提案と反論の帰属、名称適格性と種境界を分ける。

**資料：** S-B00-032／S-B00-033／S-B00-157

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-012 — 命名規約と個別登録履歴の確認

**日付／Q：** 2026-11-20／Q02-01

**検索語・経路・URL：** https://code.iczn.org/criteria-of-publication/article-8-what-constitutes-published-work/／urn:lsid:zoobank.org:pub:D48754CA-ED40-4331-9487-0A0CA12B8068

**得られた結果：** 規約Art8.5.3.3を確認。個別ZooBankページは取得不可。

**採否・判断：** 一般規則を確認済みとしても、個別の登録日を検証済みにしない。

**資料：** S-B00-034／S-B00-032／S-B00-033

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-013 — 原論文と比較研究の確認

**日付／Q：** 2026-11-20／Q01-01, Q01-03

**検索語・経路・URL：** Hand/foot splitting re-evolution mesopodial chameleons／Assisted walking Malagasy dwarf chamaeleons／Large-scale phylogeny chameleons Tolley 2013

**得られた結果：** 指・短尾・生活場所の該当本文を取得。

**採否・判断：** 種・個体数・飼育と野外を保持。全科例外表は専門担当へ。

**資料：** S-B00-010／S-B00-013／S-B00-011

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-014 — 色の原研究へ戻る

**日付／Q：** 2026-11-20／Q01-02

**検索語・経路・URL：** Photonic crystals cause active colour change in chameleons／Selection for Social Signalling Drives Evolution Chameleon Colour Change

**得られた結果：** 2015組織研究と2008社会的信号研究の本文の該当節を確認。

**採否・判断：** 雄の結果、当時の候補系統、色合い・明るさ・用途を分離。

**資料：** S-B00-014／S-B00-015

**制限：** PMC等は再取得時に認証画面になる場合あり。読めた該当節の確認範囲を資料カードに維持。

## L-B00-015 — 眼・舌の正式題名と原資料

**日付／Q：** 2026-11-20／Q01-02

**検索語・経路・URL：** Eye movements chameleons not truly independent／Off like a shot scaling ballistic tongue projection chameleons

**得られた結果：** 眼の方法・議論を取得。舌は原要旨・図説明、本文の一部は検索抜粋のみ。

**採否・判断：** 舌を本文確認済みに格上げしない。

**資料：** S-B00-016／S-B00-017

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-016 — 小型種の原記載と標本表

**日付／Q：** 2026-11-20／Q01-03

**検索語・経路・URL：** Extreme miniaturization new amniote vertebrate genital size chameleons／Brookesia nana Glaw 2021

**得られた結果：** 著者公開PDFの記載・Table1・方法と議論を確認。

**採否・判断：** 2標本の値と成熟の根拠を残し、現時点の最小順位としない。

**資料：** S-B00-018

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-017 — 訂正・後続研究・更新記録

**日付／Q：** 2026-11-20／Q01-02, Q01-05

**検索語・経路・URL：** 各原著の正式題名 + correction / erratum / corrigendum／Crossmark 10.1038/ncomms7368／Crossmark 10.1038/srep18625

**得られた結果：** Collins2025に2026の図訂正を確認。Crossmark2件を確認。

**採否・判断：** 訂正が見つからないことを不存在の証明にしない。別の眼研究の訂正と混同しない。

**資料：** S-B00-022／S-B00-023／S-B00-020／S-B00-021

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-018 — 分類原著の訂正・後続論文を探索

**日付／Q：** 2026-11-20／Q02-04, Q01-05

**検索語・経路・URL：** 著者・題名・年 + erratum / corrigendum／nasutum 2020 2025／incognitus 2025 2026 correction republication

**得られた結果：** nasutum後続再定義とdilepis反論を確認。再公表完了の一次確認は未取得。

**採否・判断：** 見つけた後続変更を記録し、未発見の訂正を不存在扱いしない。

**資料：** S-B00-024／S-B00-025／S-B00-032／S-B00-033

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-019 — 命名規約の公式本文

**日付／Q：** 2026-11-20／Q01-04, Q02-05

**検索語・経路・URL：** site:iczn.org code article 5 binominal nomenclature article 51 parentheses／site:iczn.org glossary species genus family synonym available name valid name／site:iczn.org Fourth Edition 1999

**得られた結果：** 前文・Glossary・Art5/22/50/51・表紙を確認。

**採否・判断：** 学名の規則と受理分類を分離。紙版年と改訂を含むウェブ版を区別。

**資料：** S-B00-035

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-020 — 基本語の機関教材

**日付／Q：** 2026-11-20／Q01-04

**検索語・経路・URL：** site:nhm.ac.uk species what is a species classification genus family／site:catalogueoflife.org accepted names synonyms taxonomy

**得られた結果：** 博物館の種・分類とCOLの定義を確認。

**採否・判断：** 一般定義の出典として使用。COLを241種の別の集計元とはしない。

**資料：** S-B00-036／S-B00-037／S-B00-041

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-021 — 進化・適応の公式教材

**日付／Q：** 2026-11-20／Q01-04

**検索語・経路・URL：** site:evolution.berkeley.edu evolution definition adaptation heritable trait／Evolution101 → Mechanisms → Adaptation / Natural Selection

**得られた結果：** 該当本文を確認。

**採否・判断：** 個体の変色と進化を分け、個別の適応機能の実証とはしない。

**資料：** S-B00-038／S-B00-039／S-B00-040

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-022 — 自然分布・導入の定義

**日付／Q：** 2026-11-20／Q01-04

**検索語・経路・URL：** site:cbd.int invasive alien species definition introduction natural past present distribution

**得られた結果：** 決定VI/23附属書注57まで確認。

**採否・判断：** 用語の出典。現在の国内法の判断には使わない。

**資料：** S-B00-042

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-023 — 国内の動物園・協会・大学で和名を探す

**日付／Q：** 2026-11-20／Q02-05

**検索語・経路・URL：** カメレオン 学名 和名 site:tokyo-zoo.net／カメレオン 学名 site:city.sapporo.jp/zoo／site:jaza.jp/animal カメレオン／ウスタレカメレオン site:kyoto-u.ac.jp／site:env.go.jp Brookesia perarmata

**得られた結果：** 5種の名称対応を本文・PDF画像で確認。

**採否・判断：** 確認した使用例として採用。世界共通の公式和名とはしない。

**資料：** S-B00-043／S-B00-044／S-B00-045／S-B00-046／S-B00-047

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-024 — 別候補の名前を機関資料で探す

**日付／Q：** 2026-11-20／Q02-05

**検索語・経路・URL：** カメレオン 学名 パーソン／カメレオン Calumma site:ac.jp／https://www.asafas.kyoto-u.ac.jp/dl/publications/no_2301/FW.pdf

**得られた結果：** ASAFASの候補PDFは10MB制限で本文未取得。正式題名・著者・頁未確定。

**採否・判断：** 名前の確定5例には加えない。未入手として残す。

**資料：** S-B00-052

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-025 — 現地語・販売表示の使用例を探す

**日付／Q：** 2026-11-20／Q02-05

**検索語・経路・URL：** chameleon tanalahy site:ac.uk／chameleon vernacular name Furcifer／タマタブ カメレオン 動物園／爬虫類倶楽部大宮店2024年6月入荷記事

**得られた結果：** 種単位の現地名は確定できなかった。売り手自身のタマタブ等の表示を確認。

**採否・判断：** 現地名・地名由来ラベル・種名を分ける。「調べても不明」に格上げせず未確認。

**資料：** S-B00-048

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-026 — 通称の似る別動物を機関資料で確認

**日付／Q：** 2026-11-20／Q01-01

**検索語・経路・URL：** site:usgs.gov Anolis carolinensis chameleon／Anolis carolinensis American chameleon museum／site:reptile-database.reptarium.cz Anolis carolinensis Anolidae／Anolis carolinensis green chameleon

**得られた結果：** Bishop Museumと大学でAmerican Chameleon、RDBでAnolidaeを確認。green chameleonは確定できず。

**採否・判断：** Americanの用例だけを採用。別科なので241には加えない。

**資料：** S-B00-049／S-B00-051／S-B00-050

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-027 — 取得した全種のDistribution/Commentを通読し突き合わせる

**日付／Q：** 2026-11-20／Q02-04, Q01-03

**検索語・経路・URL：** species_parsed.json の全241件／Introduced、Type locality、invalid、not、分割・再同定に関する記述

**得られた結果：** 移入・型産地誤記・分類未反映・欄間の相違を抽出。

**採否・判断：** 個別の注意を各Tに付け、確定分布図にしない。

**資料：** S-B00-179／S-B00-063／S-B00-117／S-B00-158／S-B00-252

**制限：** 確認日は日単位。個々の検索時刻は保存していない。

## L-B00-028 — 元一覧と整理後台帳の再照合

**日付／Q：** 2026-11-20／Q02-02, Q02-04, Q02-05

**検索語・経路・URL：** family-query-facts.json／checklist-family-facts.json／taxa.json／sources.json／claims.json

**得られた結果：** ID・件数・名称集合・欄・出典の照合を実施。

**採否・判断：** 検査結果をverification.jsonに記録。名称網羅と全原記載読了を区別。

**資料：** S-B00-001／S-B00-002

**制限：** 確認日は日単位。個々の検索時刻は保存していない。
