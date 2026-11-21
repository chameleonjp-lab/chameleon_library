# odoleon B00 分布欄の注意点と、通称だけが似る例

確認日：2026-11-20 JST。調査対象は取得時点を保存した種ページの対象欄（`snapshots/species-page-fields-facts.json`。Commentの留保は本書と`taxa.json`に整理） の Distribution / Comment 全件。分類上の扱いが分布に影響する箇所では Subspecies も照合した。以下は再調査のための注意であり、原著を再検討して分布や分類を確定した結果ではない。この点検から受理種数や学名を変更していない。主張番号は05-claims.mdの該当記録に統合した。

## Q01-01に使える具体例：Anolis carolinensis

**「American Chameleon」と呼ばれていても、この本で対象とするカメレオン科の動物とは限らない。** Bishop Museumの種ページは *Anolis carolinensis* に「American Chameleon」という名を表示している。一方、The Reptile Databaseの同種ページは Higher Taxa に Anolidae を表示する。したがって、通称の単語だけで対象に含めず、学名と採用する分類資料で確認する例にできる。

| 実際に開いた資料 | 確認箇所と確認範囲 | 引き継ぐ注意 |
| --- | --- | --- |
| Bishop Museum, *Anolis carolinensis at Bishop Museum*、年表示未確認。https://explore.bishopmuseum.org/taxa/Anolis_carolinensis | ページ見出しと直下の「American Chameleon」。資料: S-B00-049。 | この博物館のページの分類階層は Dactyloidae 表記。通称の用例と、採用する科名の根拠を別に保存する。 |
| The Reptile Database, *Anolis carolinensis*、動的ページ。https://reptile-database.reptarium.cz/Anolis/carolinensis | Higher Taxa＝Anolidae。Common Namesには Green anole 等。資料: S-B00-051。 | カメレオンの保存一覧へ加えるための記録ではない。命名者・年をこのメモで新規決定しない。 |
| University of Florida / IFAS, *Florida's Introduced Reptiles: Veiled Chameleon (Chamaeleo calyptratus), Oustalet’s Chameleon (Furcifer oustaleti), and Panther Chameleon (Furcifer pardalis)*。https://ask.ifas.ufl.edu/publication/UW501 | Similar-looking Speciesのアノール段落でも、*A. carolinensis* と American chameleon の対応を確認。資料: S-B00-050。 | 呼び名の対応に限って採用。体色の理由やすべての識別説明をこの確認だけで採用しない。 |

「green chameleon」という表記と *A. carolinensis* の対応は、今回開いた公式資料では確認できなかった。本文の例には確認できた **American Chameleon / American chameleon** を使い、green anole を green chameleon に書き換えない。USGSを含む検索は行ったが、今回の確定用例は上記の博物館・大学である。

検索語：`site:usgs.gov "Anolis carolinensis" "chameleon"`、`"Anolis carolinensis" "American chameleon" museum`、`site:reptile-database.reptarium.cz "Anolis carolinensis" "Anolidae"`、`"Anolis carolinensis" "green chameleon"`、`"green chameleon" "USGS"`、`"green chameleon" "Anolis" museum`。他の動物には調査を広げていない。

## 分布図・国別表へ移す前に止める箇所

表の「記載」は保存データの内容を意味する。`Introduced` と書かれた場所は他の分布場所と別欄にする。ただし、それ以外の地名をすべて自然分布と自動判定することも避ける。Type localityは命名に関わる標本の産地の記録であり、そこに古い誤記・訂正がある場合は現在の分布欄に転記しない。

| 種ページ | 保存データで確認した問題 | 引き継ぎ時の処理 |
| --- | --- | --- |
| [Chamaeleo calyptratus](https://reptile-database.reptarium.cz/Chamaeleo/calyptratus) | Distributionにイエメン・サウジアラビア南西部と、フロリダへの移入が併記される。タイプ産地にはアフリカのナイル地域という記載も残り、calcariferのBembatukaについては誤りとの注記がある。 | フロリダを別欄へ。タイプ産地のアフリカ／マダガスカル関係の文を自然分布へ足さない。S-B00-155、Distribution / Comment。 |
| [Furcifer oustaleti](https://reptile-database.reptarium.cz/Furcifer/oustaleti) | マダガスカル・Nosy Falyと、フロリダへの移入を併記する。 | フロリダを自然分布の国数へ加えない。定着の有無・時期は元の記録で別に確認する。S-B00-178、Distribution。 |
| [Furcifer pardalis](https://reptile-database.reptarium.cz/Furcifer/pardalis) | Distributionにレユニオンへの移入と「Mauritiusへの移入（iNaturalistによる）」を載せる一方、CommentはMauritiusに生息しないとする。同じ島を指すIle de Franceのタイプ産地は誤りと記す。 | Mauritiusは「同一ページ内で記述が不一致」と保存し、自然分布・移入・不在のいずれにも即決しない。観察の同定、記録日、移入・定着の根拠を確認する。S-B00-179、Distribution / Comment。 |
| [Trioceros jacksonii](https://reptile-database.reptarium.cz/Trioceros/jacksonii) | ケニア・タンザニアの分布と、Hawaii・Californiaへの移入を併記する。タイプ産地Ugandaは後にケニアへ訂正されたとする。 | 米国での記録を自然分布と混ぜない。旧タイプ産地のUgandaを分布国へ追加しない。亜種に付いた移入情報も保持する。S-B00-270、Distribution。 |
| [Chamaeleo africanus](https://reptile-database.reptarium.cz/Chamaeleo/africanus) | DistributionはGreeceを含むが、この保存ページではGreeceが自然分布か移入かの説明を確認できない。CommentではGabon・Ethiopia・Eritreaの記録を否定・訂正する。 | ギリシャについて「分布欄に載る」ことと自然分布であることを分け、移入史の原著へ渡す。除外・誤同定の注記を保持する。S-B00-151、Distribution / Comment。 |
| [Chamaeleo chamaeleon](https://reptile-database.reptarium.cz/Chamaeleo/chamaeleon) | 欧州・地中海の複数地域を列挙し、Madeiraには移入と明記する。他の欧州各地域の由来は、この欄だけでは確定しない。 | 「欧州全域が自然分布」「欧州全域が移入」のどちらにもまとめない。国・島・個体群ごとに確認する。S-B00-156、Distribution。 |
| [Chamaeleo dilepis](https://reptile-database.reptarium.cz/Chamaeleo/dilepis) | Uganda、Gabon、Central African Republicを分布欄に含めるが、CommentはUgandaの確実な記録がないという文献、Gabon不在、Central African Republicの記録のC. gracilisへの訂正を記す。 | この3地域は確定分布として自動採用しない。年代の違う記録と、同定・分類範囲の違いを照合する。S-B00-157、Distribution / Comment。 |
| [Chamaeleo laevigatus](https://reptile-database.reptarium.cz/Chamaeleo/laevigatus) | 分布欄にCameroonとCentral African Republicがある。CommentにはCameroonで文献に掲載されないことと、Central African Republicの既報標本がC. senegalensisへ再同定された旨がある。 | 後者は誤同定訂正の問題として保留。前者の「文献に載らない」を、そのまま「不在の証明」とはしない。S-B00-159、Distribution / Comment。 |
| [Trioceros bitaeniatus](https://reptile-database.reptarium.cz/Trioceros/bitaeniatus) | Somaliaを列挙するが、CommentはLanza 1990には載らないとする。South Sudanは断定的な列挙とprobably付きの記載が重なる。 | 国名だけへ平らにせず、出典・留保を保存する。旧亜種kinetensisの分離が旧記録の範囲に影響するかも確認する。S-B00-255、Distribution / Comment。 |
| [Rhampholeon boulengeri](https://reptile-database.reptarium.cz/Rhampholeon/boulengeri) | Tanzaniaを分布欄に載せる一方、Commentは1991年資料には記載がなく1997年資料にはあるとする。 | 文献間の差であり、そのままページの誤り・不在とは断定しない。標本・新記録を確認する候補として保存する。S-B00-223、Distribution / Comment。 |

補足：今回アノールの呼び名を確認したフロリダ大学の同じ資料は、*F. pardalis* のフロリダへの移入・定着も扱う（Mode of Introduction to Florida / Florida Range and Habitats、記述の基準は2022年）。保存済みの同種のDistribution欄はフロリダを列挙していないため、一覧の欠落もありうる。この記事から現在の全分布を補完したわけではない。URL・資料番号は上表の大学資料を参照。

## 分類の変更と分布の記録がそろっていない箇所

| 種ページ | 保存データの状態 | 引き継ぎ時の処理 |
| --- | --- | --- |
| [Bradypodion melanocephalum](https://reptile-database.reptarium.cz/Bradypodion/melanocephalum) | Comment自身が、kentanicumの独立種扱いへの変更を分布に反映していないと明記する。 | 分布欄を完成済みの現行範囲として使わない。分離後の種ごとの記録に照合する。S-B00-063、Comment。 |
| [Calumma gallus](https://reptile-database.reptarium.cz/Calumma/gallus) | Commentは、過去にC. gallusとされた記録の多く（分布記録を含む）がC. pinocchioを指すと説明する。 | 過去の名で検索した産地を一括統合しない。Glaw et al. 2025を手掛かりに記録ごとの対応を確認する。S-B00-117、Comment。 |
| [Kinyongia fischeri](https://reptile-database.reptarium.cz/Kinyongia/fischeri) | DistributionはNguru Mountains。CommentはUsambara・Uluguruを除外し、以前まとめられていた名の分離を記す。 | 旧名・旧分類範囲の広い記録を、現在の同種の分布へ移さない。S-B00-194、Distribution / Comment。 |
| [Chamaeleo gracilis](https://reptile-database.reptarium.cz/Chamaeleo/gracilis) | Subspeciesにetienneiを置き、Distributionにもその分布を載せる一方、Commentは独立種扱いと記す。 | 科全体の種数や受理名をここで変更せず、分類担当の採用基準に渡す。etienneiに付く分布を無条件で統合しない。S-B00-158、Subspecies / Distribution / Comment。 |
| [Rieppeleon kerstenii](https://reptile-database.reptarium.cz/Rieppeleon/kerstenii) | Subspeciesにrobecchiiがあり、Somalia・Ethiopia・NE Kenyaをrobecchiiの分布として載せる。一方Commentはrobecchiiを独立種へ移したと記す。年の表記も欄によって1891／1892と異なる。 | 分類・年・分布を未解決として保存する。このコメントだけで別種の行を追加したり、分布を振り分けたりしない。S-B00-252、Subspecies / Distribution / Comment。 |
| [Trioceros quadricornis](https://reptile-database.reptarium.cz/Trioceros/quadricornis) | Subspeciesにeisentrautiを置く。Commentは独立種とする扱いと、Barej et al. 2010による亜種扱いの両方を説明する。 | これは見解・時点の違いを含む記述。Rumpi Mountainsの分布をどの単位へ結び付けるか、採用する分類に合わせて確認する。S-B00-284、Subspecies / Distribution / Comment。 |

## 原産地や標高を誤って地図へ移しやすい例

| 種ページ | 注意する記載 | 処理 |
| --- | --- | --- |
| [Furcifer verrucosus](https://reptile-database.reptarium.cz/Furcifer/verrucosus) | Distributionにはマダガスカル、タイプ産地には原表記「Ile Bourhon」。CommentはRéunionからの報告を誤りとする。 | タイプ産地・旧報告・現在の分布を別欄で保持する。誤記の訂正は原資料に当たってから。S-B00-185。 |
| [Chamaeleo monachus](https://reptile-database.reptarium.cz/Chamaeleo/monachus) | DistributionはSocotra。CommentのMadagascarには誤りと明記される。 | Madagascarを分布へ足さない。S-B00-160。 |
| [Calumma crypticum](https://reptile-database.reptarium.cz/Calumma/crypticum) | Distributionの標高1000–1300 mに対し、同欄のタイプ産地は1570–1580 m。 | 上限値を一方から決めない。標高の元記録・転記を確認する。S-B00-112。 |
| [Calumma radamanus](https://reptile-database.reptarium.cz/Calumma/radamanus) | Distributionの標高7–500 mに対し、タイプ産地には1000 mと約547 mの記載がある。 | 古い産地表記の再解釈を含むため、単純な数値の統一で済ませない。S-B00-140。 |
| [Kinyongia mulyai](https://reptile-database.reptarium.cz/Kinyongia/mulyai) | タイプ産地は1700 m、Commentの同じholotypeの生息場所説明は1800 m。 | 元の記載を確認するまで、正確な標高を確定しない。S-B00-201。 |

このほか旧タイプ産地に訂正がある *Bradypodion damaranum*（Damaraland→Knysna：S-B00-059）と、産地Usaramoが誤りらしいと記す *Kinyongia vosseleri*（S-B00-210）も、タイプ産地を自然分布の追加根拠にしない。

## 確認の範囲

保存されたDistribution / Commentを通読し、移入、原産地・記録の留保、分類変更に伴う分布の未反映、同一ページ内の数値差に絞った。単に分布地が狭い、標本数が少ない、地図への参照があるというだけの種は抽出していない。歴史上の異名が載るだけの例も、分布の誤結合に直接つながる注記がある場合を除き追加していない。

分布の注意点は保存データの確認であり、個々の元論文の結論まで再確認したとはしない。各資料番号は保存データ内の取得記録を引き継いだもの。原論文の入手、最新の分布の調査、科名や命名の最終判断は次の担当へ渡す。
