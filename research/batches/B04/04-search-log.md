# B04 検索・取得・採否の記録

実施日：2026-11-21。仮情報締切：2026-11-20。日本語・英語、旧学名、題名、DOI、引用先、原著の公開補足を探索した。

これは主要な検索・取得経路の記録であり、検索エンジンの全ヒットを保存したものではない。初期検索で検索語の逐語記録を保持していない操作は、実際に開いたURLと結果だけを記す。記載した検索語は実施したものに限る。検索に結果が出ないこと、403や認証表示で取得できないこと、原著に証拠がないことは区別する。

## L-B04-001 — 先行研究と固定分類の引継ぎ

対象：Q09-01, Q09-02, Q09-03, Q09-04, Q09-05。検索先：ローカルrepo。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：docs/research/00-research-plan.md / docs/research/01-book-outline.md / docs/research/02-research-batches.md / docs/research/03-evidence-templates.md / docs/research/04-deep-research-prompts.md / research/batches/B00/species-index.json / research/batches/B03/08-handoff.md / research/batches/B03/unresolved.json / research/batches/B02/followups/2026-11-21/07-next-roadmap.md

結果：固定241種、Q09-01〜05、B02 U043とB03 UV/蛍光課題を確認。。資料：採用資料なし。

次：先行IDをsource crosswalkへ。

## L-B04-002 — Bowmaker一次要旨・書誌

対象：Q09-03。検索先：Web検索→出版社/PubMed。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://link.springer.com/article/10.1007/s00359-005-0014-4](https://link.springer.com/article/10.1007/s00359-005-0014-4) / [https://pubmed.ncbi.nlm.nih.gov/16025336/](https://pubmed.ncbi.nlm.nih.gov/16025336/)

結果：要旨を取得。4種・視物質吸収の証拠に限定。。資料：S-B04-001。

次：本文の種別表とn。

## L-B04-003 — Bowmaker公開版の探索

対象：Q09-03。検索先：OpenAlex公開API→大学リポジトリ。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://api.openalex.org/works/https://doi.org/10.1007/s00359-005-0014-4](https://api.openalex.org/works/https://doi.org/10.1007/s00359-005-0014-4) / [https://discovery.ucl.ac.uk/id/eprint/37673/](https://discovery.ucl.ac.uk/id/eprint/37673/)

結果：OpenAlexでUCL候補を得た。UCLは取得不可/404、出版社は要旨。。資料：S-B04-001。

次：著者公開版・別の機関所在。

## L-B04-004 — Bowmakerの他の公開経路

対象：Q09-03。検索先：Web検索/ResearchGate。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.researchgate.net/publication/7720156_The_cone_photoreceptors_and_visual_pigments_of_chameleons](https://www.researchgate.net/publication/7720156_The_cone_photoreceptors_and_visual_pigments_of_chameleons)

結果：Request full-textの表示。メールや依頼送信は行わず本文未取得。。資料：S-B04-001。

次：公開される版を待つ。

## L-B04-005 — Bowmaker訂正の探索

対象：Q09-03。検索先：Web検索system2。

検索語："10.1007/s00359-005-0014-4" correction erratum retraction

入口：[https://link.springer.com/article/10.1007/s00359-005-0014-4](https://link.springer.com/article/10.1007/s00359-005-0014-4)

結果：今回の結果では明確な訂正文を同定せず。不存在の証明ではない。。資料：S-B04-001。

次：本文取得時に出版社の更新履歴も確認。

## L-B04-006 — Harkness原著

対象：Q09-01, Q09-03。検索先：Web検索→Nature/PubMed。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.nature.com/articles/267346a0](https://www.nature.com/articles/267346a0) / [https://pubmed.ncbi.nlm.nih.gov/865631/](https://pubmed.ncbi.nlm.nih.gov/865631/)

結果：Nature要旨、PubMed書誌。PDFは認証へ遷移し取得できず。。資料：S-B04-002。

次：合法公開版・Oxford学位論文。

## L-B04-007 — Harknessリポジトリ候補

対象：Q09-03。検索先：Web検索→所蔵先。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://hdl.handle.net/2027.42/62797](https://hdl.handle.net/2027.42/62797)

結果：隣接論文と冒頭断片を含む候補。全原著として取得できず。。資料：S-B04-002。

次：題名で照合してから全文扱いにする。

## L-B04-008 — Ott1995光学

対象：Q09-01。検索先：出版社/PubMed/OpenAlex。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.nature.com/articles/373692a0](https://www.nature.com/articles/373692a0) / [https://pubmed.ncbi.nlm.nih.gov/7854450/](https://pubmed.ncbi.nlm.nih.gov/7854450/)

結果：一次要旨を確認。直接PDF要求はHTML応答または認証。。資料：S-B04-003。

次：本文全体。

## L-B04-009 — Ott1995末尾画像

対象：Q09-01。検索先：Web検索→大学の公開PDF。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://vision.psychol.cam.ac.uk/jdmollon/papers/WebsterMollon1995.pdf](https://vision.psychol.cam.ac.uk/jdmollon/papers/WebsterMollon1995.pdf)

結果：別論文PDFのp.1が原誌p.694。画像で原著末尾を確認、全3頁とはしない。。資料：S-B04-003。

次：原誌692–693頁。

## L-B04-010 — Ott1998の一次要旨

対象：Q09-01, Q09-03。検索先：出版社。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://link.springer.com/article/10.1007/s003590050182](https://link.springer.com/article/10.1007/s003590050182)

結果：種名2つと捕食時の焦点・眼位の記述を確認。。資料：S-B04-004。

次：本文と個体別方法。

## L-B04-011 — Ott1998本文候補の不一致

対象：Q09-01。検索先：Web検索→Academia。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://doi.org/10.1007/s003590050182](https://doi.org/10.1007/s003590050182)

結果：検索候補のリンク先本文が無関係の内容。本文として採用せず。。資料：S-B04-004。

次：出版社/著者公開版。

## L-B04-012 — Ott2001の一次要旨とPDF候補

対象：Q09-02。検索先：出版社/PubMed/CiteSeer。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://link.springer.com/article/10.1007/s002210100774](https://link.springer.com/article/10.1007/s002210100774) / [https://pubmed.ncbi.nlm.nih.gov/11497059/](https://pubmed.ncbi.nlm.nih.gov/11497059/) / [https://citeseerx.ist.psu.edu/document?doi=a69cdd3b66b4611ad3b99519a401945a6c8a19c8&repid=rep1&type=pdf](https://citeseerx.ist.psu.edu/document?doi=a69cdd3b66b4611ad3b99519a401945a6c8a19c8&repid=rep1&type=pdf)

結果：一次要旨は取得。CiteSeerは403。。資料：S-B04-005。

次：種・個体・解析法を全文で確認。

## L-B04-013 — 2015追跡原著

対象：Q09-02, Q09-05。検索先：出版社HTML。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://journals.biologists.com/jeb/article/218/13/2097/13789/Eye-movements-in-chameleons-are-not-truly](https://journals.biologists.com/jeb/article/218/13/2097/13789/Eye-movements-in-chameleons-are-not-truly)

結果：本文Results/Discussion/Methodsを確認。初期の誤った記事番号URLは捨て、13789で本文同定。。資料：S-B04-006。

次：補足を照合。

## L-B04-014 — 2015補足の原表確認

対象：Q09-05。検索先：出版社PDF・画像。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://journals.biologists.com/jeb/article-supplement/13789/pdf/jeb113084supp/](https://journals.biologists.com/jeb/article-supplement/13789/pdf/jeb113084supp/)

結果：12頁補足を取得。p.1 TableS1とp.4 TableS4を画像照合。個体/試行数の相違を未解決化。。資料：S-B04-006。

次：解析用行と本文の選別基準を照合。

## L-B04-015 — 2012脅威課題

対象：Q09-02。検索先：PubMed/出版社/著者公開ページ。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://pubmed.ncbi.nlm.nih.gov/22460630/](https://pubmed.ncbi.nlm.nih.gov/22460630/) / [https://www.academia.edu/83928594/Threat_perception_in_the_chameleon_Chamaeleo_chameleon_evidence_for_lateralized_eye_use](https://www.academia.edu/83928594/Threat_perception_in_the_chameleon_Chamaeleo_chameleon_evidence_for_lateralized_eye_use)

結果：要旨と抽出本文の方法を確認。段組混在に注意。。資料：S-B04-007。

次：条件ごとの原表画像とn。

## L-B04-016 — 2016脅威回避課題

対象：Q09-02。検索先：出版社。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://link.springer.com/article/10.1007/s00359-016-1106-z](https://link.springer.com/article/10.1007/s00359-016-1106-z)

結果：要旨確認。正DOI末尾は1106-z。誤った1105候補は採用せず。。資料：S-B04-008。

次：全文とn。

## L-B04-017 — 2017解像度課題

対象：Q09-03, Q09-05。検索先：出版社PDF→ローカル抽出。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://ecronicon.net/assets/ecop/pdf/ECOP-06-00181.pdf](https://ecronicon.net/assets/ecop/pdf/ECOP-06-00181.pdf)

結果：10頁PDFを取得。Methods/Results/Discussion、Fig5画像と数値を確認。。資料：S-B04-009。

次：原時系列と反応再増加の説明。

## L-B04-018 — 三次元眼位置と視野の区別

対象：Q09-01。検索先：PubMed/出版社/機関リポジトリ。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://pubmed.ncbi.nlm.nih.gov/11448716/](https://pubmed.ncbi.nlm.nih.gov/11448716/) / [https://repub.eur.nl/pub/66756/](https://repub.eur.nl/pub/66756/) / [https://www.sciencedirect.com/science/article/pii/S0042698901001110](https://www.sciencedirect.com/science/article/pii/S0042698901001110)

結果：要旨と書誌。種名は後続引用から独立確認としない。。資料：S-B04-010。

次：原著全文、視野測定の原著。

## L-B04-019 — 日本語の視野検索

対象：Q09-01。検索先：Web検索。

検索語：カメレオン 視野 眼 論文

入口：一般検索。採用候補は後続記録で個別に記載。

結果：動物園の概数、人の仮想体験の研究などを検討。動物の視野の一次測定として採用せず。。資料：採用資料なし。

次：英語の視野/眼位原著に戻る。

## L-B04-020 — Collins本文

対象：Q09-01, Q09-05。検索先：出版社/Europe PMC。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.nature.com/articles/s41598-025-20357-3](https://www.nature.com/articles/s41598-025-20357-3) / [https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12603110/fullTextXML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12603110/fullTextXML)

結果：本文HTML/XML取得。Methods、Results、Discussionを照合。。資料：S-B04-011。

次：補足表を取得。

## L-B04-021 — Collins訂正

対象：Q09-05。検索先：出版社/Europe PMC。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.nature.com/articles/s41598-026-37237-z](https://www.nature.com/articles/s41598-026-37237-z) / [https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12848111/fullTextXML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12848111/fullTextXML)

結果：訂正本文を取得。HTMLFig4のみと確認。。資料：S-B04-012。

次：比や標本数の訂正と混ぜない。

## L-B04-022 — Collins補足の取得・計算

対象：Q09-05。検索先：出版社静的ファイル→ZIP/XML抽出。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-025-20357-3/MediaObjects/41598_2025_20357_MOESM1_ESM.docx](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-025-20357-3/MediaObjects/41598_2025_20357_MOESM1_ESM.docx)

結果：58,615,634byteのDOCX取得。34種行、比の欄、旧綴り、標本番号を確認。C.calyptratus左比を再計算。。資料：S-B04-011。

次：B02直下の既存記録と再確認結果を対応させる。既知の不一致で未解決票を進めない。

## L-B04-023 — 中耳の構造比較

対象：Q09-04。検索先：出版社Wiley。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/ar.24879](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/ar.24879)

結果：本文該当節は取得。Appendix1と3は403。。資料：S-B04-013。

次：標本ごとの一覧、古い生理論文。

## L-B04-024 — Barnett1999

対象：Q09-04。検索先：JSTOR/著者の大学業績一覧。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.jstor.org/pss/1447408](https://www.jstor.org/pss/1447408) / [https://cocroftr.mufaculty.umsystem.edu/publications](https://cocroftr.mufaculty.umsystem.edu/publications)

結果：要旨・書誌を確認。業績一覧から全文リンクを得られず。。資料：S-B04-014。

次：原著4頁を探す。

## L-B04-025 — Denny2023 PartI

対象：Q09-04, Q09-05。検索先：Oxford出版社と公開表。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://academic.oup.com/icb/article/63/2/484/7208014](https://academic.oup.com/icb/article/63/2/484/7208014) / [https://academic.oup.com/view-large/414935914](https://academic.oup.com/view-large/414935914)

結果：本文連続取得は認証・403で失敗。一次検索索引の方法/結果とTable1は取得。成体N不一致を記録。。資料：S-B04-015。

次：本文全体と補足。

## L-B04-026 — Denny2023 PartII

対象：Q09-04, Q09-05。検索先：Oxford出版社PDF・一次索引。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://academic.oup.com/icb/article/63/2/498/7208015](https://academic.oup.com/icb/article/63/2/498/7208015) / [https://academic.oup.com/icb/article-pdf/63/2/498/51232966/icad084.pdf](https://academic.oup.com/icb/article-pdf/63/2/498/51232966/icad084.pdf)

結果：PDF初部と一次索引の本文箇所を確認。11個体・82試行・398振動を分ける。。資料：S-B04-016。

次：PartIとの個体対応と全条件表。

## L-B04-027 — 日本語の非視覚感覚検索

対象：Q09-04。検索先：Web検索。

検索語：カメレオン 振動 味覚 研究

入口：一般検索。採用候補は後続記録で個別に記載。

結果：一般解説を起点に一次研究を追跡。一般解説を個体数や機序の根拠にはしない。。資料：採用資料なし。

次：英語の原著題名と旧学名で追う。

## L-B04-028 — Herrel2001の原著

対象：Q09-04。検索先：大学保存PDF/PubMed。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://in.nau.edu/wp-content/uploads/sites/44/2018/08/Herrel-et-al.-2001a-ek.pdf](https://in.nau.edu/wp-content/uploads/sites/44/2018/08/Herrel-et-al.-2001a-ek.pdf) / [https://pubmed.ncbi.nlm.nih.gov/11466743/](https://pubmed.ncbi.nlm.nih.gov/11466743/)

結果：原PDFを取得、方法と舌表面結果を確認。電子顕微鏡の1個体と別の方法の個体を分離。。資料：S-B04-017。

次：引用されたSchwenk1985とLarsen1992へ。

## L-B04-029 — Herrel2001のDOI照合

対象：Q09-04。検索先：Web検索system2。

検索語："Morphology and Histochemistry of the Hyolingual Apparatus" DOI

入口：[https://pubmed.ncbi.nlm.nih.gov/11466743/](https://pubmed.ncbi.nlm.nih.gov/11466743/)

結果：10.1002/jmor.1047を一次書誌で確認。推測した番号は使用しない。。資料：S-B04-017。

次：書誌と本文の同一性を維持。

## L-B04-030 — Larsen1992の原著探索

対象：Q09-04。検索先：Web検索→公開転記。

検索語："Larsen" "chameleon" "1992" "butterflies" pdf / site.troplep.org Larsen 1992 101 104 chameleon

入口：[https://abdb-africa.org/library/bibliography/2177.pdf](https://abdb-africa.org/library/bibliography/2177.pdf)

結果：転記の冒頭と表・後半索引を確認。再取得403。原誌4頁の画像未確認。。資料：S-B04-018。

次：原誌の公開所蔵先。

## L-B04-031 — Larsen1992の味と視覚の区別

対象：Q09-04。検索先：Web検索system1。

検索語："A chameleon as predator" "powder" OR "taste" OR "wings"

入口：[https://abdb-africa.org/library/bibliography/2177.pdf](https://abdb-africa.org/library/bibliography/2177.pdf)

結果：明るさ・翅の見え方、捕獲後放出、後日の拒否の記述を確認。感覚の切り分けは保留。。資料：S-B04-018。

次：全手続を原誌で確認。

## L-B04-032 — Wever1968原著の入口

対象：Q09-04。検索先：PubMed/出版社。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://pubmed.ncbi.nlm.nih.gov/5749141/](https://pubmed.ncbi.nlm.nih.gov/5749141/) / [https://onlinelibrary.wiley.com/doi/pdf/10.1002/jez.1401680403](https://onlinelibrary.wiley.com/doi/pdf/10.1002/jez.1401680403)

結果：書誌のみ確認。具体的な聴覚閾値は引用しない。。資料：S-B04-019。

次：1969原著も種名・刺激経路を区別して追う。

## L-B04-033 — 色対比モデルの入力を確認

対象：Q09-03。検索先：著者公開PDF。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://devistuartfox.com/wp-content/uploads/2013/06/stuart-fox-moussalli-whiting-2007-am-nat_natural-selection-on-social-signals.pdf](https://devistuartfox.com/wp-content/uploads/2013/06/stuart-fox-moussalli-whiting-2007-am-nat_natural-selection-on-social-signals.pdf)

結果：p.920と謝辞でB.pumilumの未公表データを確認。。資料：S-B04-020。

次：Bowmaker本文と混ぜず、行動弁別課題を探す。

## L-B04-034 — 蛍光原著の再確認

対象：Q09-03。検索先：Web検索/出版社/PubMed/PMC。

検索語："Widespread bone-based fluorescence in chameleons" original

入口：[https://www.nature.com/articles/s41598-017-19070-7](https://www.nature.com/articles/s41598-017-19070-7) / [https://pubmed.ncbi.nlm.nih.gov/29335580/](https://pubmed.ncbi.nlm.nih.gov/29335580/) / [https://pmc.ncbi.nlm.nih.gov/articles/PMC5768862/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5768862/)

結果：一次要旨は確認。Nature認証遷移、PMC表示確認画面により本文再取得は未了。。資料：S-B04-021。

次：B03未解決を維持し、本文/補足再照合は別作業。

## L-B04-035 — 2025蛍光形態比較

対象：Q09-03。検索先：Web検索→出版社。

検索語："Barends" "chameleon" fluorescence 2025 70032

入口：[https://zslpublications.onlinelibrary.wiley.com/doi/10.1111/jzo.70032](https://zslpublications.onlinelibrary.wiley.com/doi/10.1111/jzo.70032)

結果：要旨、補足の説明、データ所在を確認。全データを読了としない。。資料：S-B04-022。

次：本文・Figshare・補足の公開取得。

## L-B04-036 — Schwenk1985の一次本文

対象：Q09-04。検索先：著者名義公開ページ。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.academia.edu/322075/Occurrence_Distribution_and_Functional_Significance_of_Taste_Buds_In_Lizards](https://www.academia.edu/322075/Occurrence_Distribution_and_Functional_Significance_of_Taste_Buds_In_Lizards)

結果：抽出本文Methods/Results、Fig2D説明を確認。幼体C.jacksoniと味蕾。表の記号位置は壊れるため転写しない。。資料：S-B04-023。

次：原誌画像と標本一覧。

## L-B04-037 — 嗅覚と触覚の探索

対象：Q09-04。検索先：Web検索system2。

検索語："chameleon" olfaction taste touch "experiment" / "chameleon" "olfactory" experiment odor discrimination / "chameleon" "tactile" sensory receptors experiment

入口：一般検索。採用候補は後続記録で個別に記載。

結果：魚のchameleon cichlid、人のchameleon effect、人工皮膚を除外。2014大学要旨と2017研究室紹介を発見。。資料：採用資料なし。

次：学術原著・学位論文へ追跡。

## L-B04-038 — 2014非視覚餌刺激の要旨

対象：Q09-04。検索先：大学公式PDF。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.geneseo.edu/sites/default/files/sites/oip/2014%20GREAT%20Day%20Program.pdf](https://www.geneseo.edu/sites/default/files/sites/oip/2014%20GREAT%20Day%20Program.pdf)

結果：poster13全文確認。統計差なし、個体数不明。原著として能力確証にしない。。資料：S-B04-024。

次：Clark/Cheung/Smith/Holtzmanの後続原著を探す。

## L-B04-039 — 2017風/視覚刺激の研究紹介

対象：Q09-04。検索先：研究室・研究者ページ。

検索語："Cryptic walking" "chameleons" 2017

入口：[https://www.abg.eriophora.com.au/2017/08/15/cryptic-walking-of-chameleons/](https://www.abg.eriophora.com.au/2017/08/15/cryptic-walking-of-chameleons/) / [https://www.angelasimms.com.au/research.html](https://www.angelasimms.com.au/research.html) / [https://www.angelasimms.com.au/publications.html](https://www.angelasimms.com.au/publications.html)

結果：雌1個体の記述を確認。Publicationsを確認したが該当原著を同定できず、再アクセス502。。資料：S-B04-025。

次：原著・学位資料を追跡。

## L-B04-040 — Smithsonian検索候補の対象を確認

対象：Q09-04。検索先：所蔵PDF。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://repository.si.edu/server/api/core/bitstreams/901ef084-7367-4d35-9377-ae7646d2e3ad/content](https://repository.si.edu/server/api/core/bitstreams/901ef084-7367-4d35-9377-ae7646d2e3ad/content)

結果：ミミズ抽出物の嗅覚試験はhellbenderの節だった。カメレオンは別の視覚観察節。カメレオン嗅覚証拠から除外。。資料：採用資料なし。

次：検索抜粋の隣接節混入を避ける。

## L-B04-041 — 主要原著の訂正探索

対象：Q09-01, Q09-02, Q09-04。検索先：Web検索system2。

検索語："Chameleons use accommodation cues to judge distance" correction / "Chameleons have independent eye movements" correction / "Independent origins" "atympanic" correction / "A negatively powered lens in the chameleon" correction

入口：一般検索。採用候補は後続記録で個別に記載。

結果：今回の結果で明確な訂正文を同定せず。検索は網羅的ではない。。資料：S-B04-002, S-B04-003, S-B04-005, S-B04-013。

次：取得版ごとに更新履歴を再確認。

## L-B04-042 — 2015/2023の訂正探索

対象：Q09-05。検索先：Web検索system1。

検索語："10.1242/jeb.113084" correction retraction / "10.1093/icb/icad085" correction erratum

入口：一般検索。採用候補は後続記録で個別に記載。

結果：訂正を同定せず。原著内の不一致は解消済みにしない。。資料：S-B04-006, S-B04-015。

次：公開データ・出版社履歴。

## L-B04-043 — 新しい眼追跡研究の対象確認

対象：Q09-02。検索先：Web検索/PLOS索引。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://doi.org/10.1371/journal.pbio.3004066](https://doi.org/10.1371/journal.pbio.3004066)

結果：新規装置の実験対象はPogona vitticeps等。カメレオンを引用するだけの結果を新しいカメレオン実験として採用せず。。資料：採用資料なし。

次：他群との方法比較の候補としてのみ保存。

## L-B04-044 — 総説から古い原著を追う

対象：Q09-04。検索先：著者公開章・出版社検索。

検索語：検索語の逐語記録はなし。下記の実アクセス経路を記録。

入口：[https://www.anthonyherrel.fr/publications/Herrel%202013%20Physiology%20-%20Chameleon%20Book.pdf](https://www.anthonyherrel.fr/publications/Herrel%202013%20Physiology%20-%20Chameleon%20Book.pdf) / [https://www.sciencedirect.com/science/article/pii/S108495211930240X](https://www.sciencedirect.com/science/article/pii/S108495211930240X)

結果：Herrelの感覚概説を原著探索の起点に使用。本文再取得timeout、視覚総説は403。総説を独立実験に数えず。。資料：採用資料なし。

次：Wever/Schwenk/Harknessへ接続。

## L-B04-045 — B02直下の元台帳と監査を照合

rootの指摘を受け、B02 sources/claims/unresolvedとdata/optic-data-audit.jsonを確認した。同じSHAの補足、34行、左比の不一致、平均値と標本旧綴が既に記録されていた。今回の再確認を新規の前進として加算しない。S-B02-063/071は同じ訂正DOIとして対応を保存した。

## L-B04-046 — Table S4の画像再照合

独立指摘後に出版社補足p.4を再取得・画像確認した。方向別の割合と収束時間の表であり、初稿の27件は本調査の誤記と確認して削除。S1の集計と本文の解析対象対応は別の未解決として残す。

## L-B04-047 — 2017形態計算の再計算

原著PDF pp.149–150の式・PND・密度参照値を独立担当と別に計算した。幼体の著者値2.5と15%補正・密度の対応は未解決。元値は訂正せず、details/lev-ari-2017-audit.mdに計算条件を記録。
