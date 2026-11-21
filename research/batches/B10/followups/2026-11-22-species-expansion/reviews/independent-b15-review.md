# B10追加原稿の独立AIレビュー

レビューID: REV-B10-B15-20261122-v01

執筆担当とは別の `/root/b15_ch27` が、固定初稿 `drafts/v0.1-initial` を確認した。人による査読ではない。

## 結論

14種・30段落・本文5,508字の数値と留保は、実際に読めた原資料の範囲で支持される。観察と実験、観察回数と個体数、収集数と解析数を本文が区別している。根拠頁と年の表現の修正、および追加の原画像確認の記録を求める。修正後に再確認し、章全体を完了にはしない。

固定14ファイルのSHA-256は全件一致した。30段落の本文ハッシュ・文字数も一致した。初稿の管理メモの形式問題は、著者とrootの申告を独立に再現し、現行版の修正を確認した。

## 指摘と採否の条件

### B10-STRUCT-01 — 比較メモの形式

固定recordsのnew_comparisonsは正式M票ではなく、comparison_idを付けた説明メモ2件である。検査器のid/M番号形式と一致しない。

**必要な対応:** 現行版のcomparison_notesへの移動を維持し、固定初稿は変更しない。

確認状況: 現行で修正済みを確認。

### R-B10-B15-002 — 根拠頁の訂正

C066のhofreiteri Holotypeは印刷p454、C067の雌の識別困難はp455。初稿のp453/p454では該当記述へ届かない。C073の向きの変化の説明はp45まで続く。

**必要な対応:** C066をp454、C067をp455（分布等p456は維持）、C073をpp42–45にする。現行recordsと段落表内のevidence、閲読メモへ必要な範囲で反映する。

確認状況: 修正要求。

### R-B10-B15-003 — 発表年と観察年の区別

P048の「Robinsonは1978年…色を記録した」は観察年と読めるが、確認できた1978は発表年である。P045の2022年も公表年と明示すると同じ混同を避けられる。

**必要な対応:** P048を「Robinsonの1978年公表の報告では」などにする。P045と必要ならC070も「2022年公表の実験」とする。観察年が未記載であることを推測で補わない。

確認状況: 修正要求。

### R-B10-B15-004 — 原画像の追加確認を来歴付きで反映

原PDF p153–154の画像でも117対76+42=118の不一致がある。初稿段階の「抽出文の差・画像未確認」から確認範囲が進んだ。

**必要な対応:** 初稿履歴を保護し、現行C085/U026/閲読記録に独立レビューで原画像を読んだ来歴を追記する。「原誌内の不一致、原因未確定」とし、解決済みにしない。本文の年齢割合を計算しない留保は維持する。

確認状況: 追補反映要求。

## 原資料を読んだ範囲

資料を取得しただけで全文読了とはしない。次の範囲を直接読み、段落別の対応はJSONに残した。

### Butler2005 B. pumilum

対象: CH20-P031, CH20-P032。出典: S-B06-017。

著者大学の公開PDFについて、直接取得は404。検索サービスの同URLの原文抽出を開いて方法・結果・解釈を読む。PDF画像は未確認。 pp.798–799 Methods/Results、Results: Foraging observations、Discussionの採食様式。

1999年10〜11月、24個体=幼5+雌8+雄11、計9.5時間、7個体で15採食を確認。遅い移動を著者の採食解釈として述べ、年間活動量に一般化しない本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://www2.hawaii.edu/~mbutler/PDFs/Butler05.pdf](https://www2.hawaii.edu/~mbutler/PDFs/Butler05.pdf)

### da Silva2014 B. thamnobates

対象: CH20-P033, CH20-P034。出典: S-B10-016。

出版社HTMLのMethods、Table1/2/5とResultsを読む。 Methods、Tables1–2、Table5。

研究全体171、対象種の能力45=雄20+雌25、微環境40=雄17+雌23を確認。前足の細棒で強い結果と尾の有意差なしを区別した本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.12210](https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.12210)

### Glaw2012 B. micra

対象: CH20-P035, CH20-P036。出典: S-B10-003。

出版社HTMLの当該種記載を読む。 B. micra: Diagnosis/Variation/Distribution/Natural history。

当時のNosy Hara島2地点、成体の橙色の尾、昼の地表付近と夜5–10cmを確認。種全体の平均・現在の全分布としない留保を支持。

留保: 全個体データの再解析はしていない。

出典: [https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0031314](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0031314)

### Randrianantoandro2008 B. perarmata

対象: CH20-P037, CH20-P038。出典: S-B10-006。

出版社HTMLの方法・結果・考察の該当節を読む。 Methods、Results、Discussion on B. perarmata/altitude。

5森林、192観察、公園内4森林で確認、公園外調査地で未確認、落葉層・下草との関連、標高と森林状態の重なりを確認。観察と操作実験を区別する本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://www.cambridge.org/core/journals/oryx/article/identifying-important-areas-for-the-conservation-of-dwarf-chameleons-brookesia-spp-in-tsingy-de-bemaraha-national-park-western-madagascar/3FB6442BF4A40D0AFC602F9F1895F5E5](https://www.cambridge.org/core/journals/oryx/article/identifying-important-areas-for-the-conservation-of-dwarf-chameleons-brookesia-spp-in-tsingy-de-bemaraha-national-park-western-madagascar/3FB6442BF4A40D0AFC602F9F1895F5E5)

### Marquis2026 Vohimana

対象: CH20-P039, CH20-P040, CH20-P042, CH20-P044。出典: S-B10-008。

公開原PDFを取得。該当頁の抽出本文とTable1の誌面画像を読む。 pp.104–107 Methods/Results/Table1、p.110 habitat discussion。

195調査日=夏158+冬37、個体標識なし、parsonii24=夏11+冬13、pinocchio118=59+59、nasutum group207と同定留保を確認。観察回数を個体数や季節間の増減にしない本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://www.herpconbio.org/Volume_21/Issue_1/Marquis_etal_2026.pdf](https://www.herpconbio.org/Volume_21/Issue_1/Marquis_etal_2026.pdf)

### Glaw2025 C. hofreiteri / C. pinocchio

対象: CH20-P041, CH20-P042, CH20-P043。出典: S-B10-007。

著者所属大学で公開する原PDFを取得し、該当頁の抽出本文を読む。 pp.453–456 hofreiteri、pp.456–459 pinocchio。

採集日、基準標本、雌の識別限界、旧名との対応の留保は支持。C066のHolotypeは印刷p454、C067の雌のDiagnosisはp455であり、初稿の頁番号を修正する必要がある。

留保: 全個体データの再解析はしていない。

出典: [https://www.bio.unifi.it/upload/sub/news/24_25/Glaw_et_al_Salamandra_2025.pdf](https://www.bio.unifi.it/upload/sub/news/24_25/Glaw_et_al_Salamandra_2025.pdf)

### Drown2022 C. calyptratus

対象: CH20-P045, CH20-P046。出典: S-B10-032。

出版社PDFの抽出本文で方法と結果を読む。 article pp.2–4、p.5/Results,Fig.4,Table2。

雄27収集と26解析、4条件×4回、体格・相対咬合力と攻撃、体長あたり速度・密な植生と逃避を確認。実験を行った年と発表年は分ける。雌・野外生存への一般化を避けた本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://journals.biologists.com/jeb/article-pdf/225/10/jeb242955/2145144/jeb242955.pdf](https://journals.biologists.com/jeb/article-pdf/225/10/jeb242955/2145144/jeb242955.pdf)

### Burrage1973 C. namaquensis

対象: CH20-P047, CH20-P049。出典: S-B10-017。

公開原PDFを取得。長篇全体ではなく該当頁の抽出本文を読む。 pp.42–45 thermoregulation、p.110 sexual/age pattern statement、pp.114–116 nesting。

地面のくぼみ、姿勢・向きの変化、地中の産卵穴と野外/飼育観察を確認。p110に雌雄・年齢による模様差を認めない記述がある。卵数を標準値へ変えない本文を支持。C073の追跡頁はpp42–45が適切。

留保: Table36の全行・個体対応は再検証していない。PDF全篇を通読したとはしない。

出典: [https://the-eis.com/elibrary/sites/default/files/downloads/literature/Comparative%20ecology%20and%20behavior%20of%20Chamaeleo%20pumilus%20pumilus%20and%20C_namaquensis.pdf](https://the-eis.com/elibrary/sites/default/files/downloads/literature/Comparative%20ecology%20and%20behavior%20of%20Chamaeleo%20pumilus%20pumilus%20and%20C_namaquensis.pdf)

### Robinson1978 C. namaquensis

対象: CH20-P048, CH20-P049。出典: S-B10-038。

公開原PDFの全3頁本文を読み、p82 Table1の誌面画像も確認。 pp.81–83、p.82 Table1。

生体雄31/雌27、若齢を含む、地域と成長段階を区別、刺激なし・近い体温条件で成体の地色の雌雄差、Burrageへの反対を確認。31+27を全成体としない本文は正しい。1978は確認できる発表年であり、観察年を確定できない。

留保: 原表の地域ごとの雌成体区分は一律でない。原データ、全58個体の色の再判定はしていない。

出典: [https://the-eis.com/elibrary/sites/default/files/downloads/literature/Sexual%20dichromatism%20in%20the%20Namaqua%20chamaeleon.pdf](https://the-eis.com/elibrary/sites/default/files/downloads/literature/Sexual%20dichromatism%20in%20the%20Namaqua%20chamaeleon.pdf)

### Measey/Tolley2011 K. boehmei

対象: CH20-P050, CH20-P051。出典: S-B10-019。

出版社HTMLのMethods/Results/Discussionと解析別対象説明を読む。 Methods sampling/genetic analyses、Results、Discussion。

4山域、2002–2008年、146試料の母集団と解析別の小集団を確認。森林史は遺伝情報からの推定であり、移動追跡や4新種ではない。

留保: 全個体データの再解析はしていない。

出典: [https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0026606](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0026606)

### Glaw2013 Palleon属

対象: CH20-P052。出典: S-B10-022。

直接取得は404。検索サービスで原誌PDFの抽出全2頁を開いて読む。画像と埋込3Dモデルは未確認。 pp.237–238, genus/type/content/diagnosis。

2013年12月30日、Palleon新属とnasus/lolontanyの移属を確認。現在の動的データベース件数は根拠にしていない。

留保: 全個体データの再解析はしていない。

出典: [https://www.salamandra-journal.com/index.php/contents/2013-vol-49/349-glaw-f-o-hawlitschek-b-ruthensteiner/file](https://www.salamandra-journal.com/index.php/contents/2013-vol-49/349-glaw-f-o-hawlitschek-b-ruthensteiner/file)

### 2015 Ranomafana河岸調査

対象: CH20-P052, CH20-P053。出典: S-B10-023。

公開原PDFを取得。方法・結果の該当本文とp153–154のTables2–5を誌面画像で読む。 pp.149–154、p.153 Tables2–3、p.154 Tables4–5。

6地点各3本50m、各季節1回、観察期1999–2000を確認。原画像にもTable2=117、Table3=114+3、Table5=76+42があり、抽出誤りだけではない。年齢割合を計算しない本文を支持し、U026の確認段階の更新を求める。

留保: 原誌内の合計不一致の原因は不明。誤植と断定せず、どちらの値も修正推定しない。

出典: [https://protectedareas.mg/content/documents/d3854a88-1caa-413c-9bbf-383a0bbcce7a/950f8b39c5c6421ba5e06930a6b86dfc.pdf](https://protectedareas.mg/content/documents/d3854a88-1caa-413c-9bbf-383a0bbcce7a/950f8b39c5c6421ba5e06930a6b86dfc.pdf)

### Wild1994 R. spectrum

対象: CH20-P054, CH20-P055, CH20-P056。出典: S-B10-025。

公開原PDFの該当頁の抽出本文を読む。 pp.32–34、p.33 Food/Table2、p.34 Reproduction。

322観察、昼27のうち落葉上25、食物はMt Kupe成体10標本、体内2卵の雌2個体と飼育下産卵2卵の雌1個体、8〜12月の成体雌未調査を確認。雌の重複可能性を残し3独立個体にしない本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://www.thebhs.org/publications/the-herpetological-bulletin/issue-number-49-autumn-1994/2572-hb049-08/file](https://www.thebhs.org/publications/the-herpetological-bulletin/issue-number-49-autumn-1994/2572-hb049-08/file)

### Håkansson2009 R. kerstenii

対象: CH20-P057, CH20-P058。出典: S-B10-034。

公開原PDFの該当頁の抽出本文を読む。 p.32 Methods、p.34 R. kerstenii。

夜の休息位置約20cm、捕獲時の低い音と振動、個体数・性別・音響測定の記載不足を確認。摘要と方法の滞在年に差があり、本文の1980年代という範囲を支持。

留保: 全個体データの再解析はしていない。

出典: [https://www.thebhs.org/publications/the-herpetological-bulletin/issue-number-107-spring-2009/175-06-reptiles-and-amphibians-from-the-kenyan-coastal-hinterland/file](https://www.thebhs.org/publications/the-herpetological-bulletin/issue-number-107-spring-2009/175-06-reptiles-and-amphibians-from-the-kenyan-coastal-hinterland/file)

### Koppetsch2021 T. affinis

対象: CH20-P059, CH20-P060。出典: S-B10-036。

公開原PDFの当該再記載・新種記載の本文を読む。 p.164 lectotype description、Abstract/new species account。

基準雄SMF16402、1834年、頭胴68.9+尾79.4=全長148.3mm、北Baleの別種記載を確認。1保存標本を種の平均/最大としない本文を支持。

留保: 全個体データの再解析はしていない。

出典: [https://evoinformatics.group/pdfs/Koppetsch_etal_2021.pdf](https://evoinformatics.group/pdfs/Koppetsch_etal_2021.pdf)

### R. kerstenii2006産卵論文

対象: CH20-P058。出典: S-B10-035。

原文はこのレビューでも読んでいない。C088は著者の取得履歴と本文の非採用を照合したもの。 初稿records C088、L033、P058。

新しい産卵数を本文へ追加していないことは確認できる。資料に生物学的記述が存在しないとは主張しない。

留保: 独立の原文確認なし。C088は取得状況を記した管理上の主張である。

### Largen/Spawls2006旧affinis記録

対象: CH20-P060。出典: S-B10-037。

出版社/公開PDF URLを再取得したが検索サービスの大容量制限で失敗。既存台帳のC055の範囲を確認。 既存C055のpp.35–36という位置情報。

P060の旧名記録を一括転用しない編集上の留保は妥当。2006年の個々の出産・活動記録は今回独立に再読したとはしない。

留保: 今回の独立原文確認なし。2021年の分類変更部分だけS036で再確認。

出典: [https://www.lacerta.de/AF/Bibliografie/BIB_6820.pdf](https://www.lacerta.de/AF/Bibliografie/BIB_6820.pdf)

## 残る限界

S035の産卵原著は今回も未読である。S037の2006年本文は再取得に失敗し、旧台帳を継承した。全個体データの再解析や、全原誌画像の点検はしていない。Palleonの数値不一致は誌面で確認したが、原因を断定しない。Nadzikambiaの新たな原表取得は、この固定初稿のレビューから分けて追補で扱う。

新規独立研究はRobinson1978の1件だけである。他batchの再利用、再閲読、表の追加確認を独立した追試に数えない。第三者の全文・画像・全データをリポジトリへ置かず、取得したPDFのURL・バイト数・ハッシュと自作の確認記録をJSONに保存した。

## 最初の送付後に追記した書誌指摘

### R-B10-B15-005 — 原題の綴り

S038の題名は原誌p81では `Sexual dichromatism in the Namaqua chamaeleon, Chamaeleo namaquensis` と記される。現行資料票の `chameleon` を書誌の題名に限って `chamaeleon` へ修正する。原稿本文と数値には影響しない。最初の4指摘を送付した後、新規S票の書誌照合で追記した。
