"""B14の自作要約・書誌を出力する。第三者本文や画像は保存しない。"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DATE = "2026-11-22"
CUTOFF = "2026-11-20"
BASE = "9f92f2a04164e15e2e5f9cf560a61f847c736db0"
RIGHTS = "第三者の原著本文・PDF・画像・元データは複製しない。書誌、閲覧URL、該当箇所、自作の要約だけを保存する。"

def save(name, obj):
    p = ROOT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def md(name, text):
    p = ROOT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip()+"\n", encoding="utf-8")

sources = []
def source(n, title, authors, year, url, kind, access, location, limits, group, **extra):
    r = dict(id=f"S-B14-{n:03}",title=title,authors=authors,year=year,url=url,source_type=kind,
             access=access,range=location,limitations=limits,study_group=group,date_checked=DATE,
             timezone="Asia/Tokyo",edition_cutoff=CUTOFF,rights=RIGHTS,
             adoption="制限を明記して採用",image_check=[],
             correction_check="本台帳の版・後続資料と照合した範囲。全版・全訂正を網羅したとはいわない。")
    r.update(extra); sources.append(r)

source(1,"Pseudodoxia Epidemica, Book III, Chapter XXI: Of the Chameleon（1646年初版）",
       "Thomas Browne; 電子転写 She-philosopher",1646,
       "https://www.she-philosopher.com/library/browne-chameleon_Pt2.html",
       "原史料の電子転写", "本文の該当章", "初版 III.21, pp.157–163。空気食説、伝聞の列挙、自身の観察経験の欠如を述べる段落。",
       "原刊画像未照合。1672年版との比較はこの章の転写同士。Peirescの一文がどの中間版で加わったかは未確認。",
       "browne-pseudodoxia-chameleon", edition="London: Thomas Harper for Edward Dod, 1646, first edition",
       related_source_ids=["S-B11-008"],publication_date="1646",observation_date=None,
       modern_transcription_date="2012-09-06公開、2014-08-20実質改訂との表示")
source(2,"World’s oldest chameleon", "Florida Museum of Natural History",2016,
       "https://www.floridamuseum.ufl.edu/science/worlds-oldest-chameleon/",
       "博物館の研究紹介・訂正追記", "記事本文と冒頭編集注", "冒頭 Editor’s note、2016年記事本文、2020年記事へのリンク。",
       "現在取得できた本文で訂正注を確認。2026-11-20当日の保存版は確認していない。旧本文の残存を現在の研究結論とはしない。",
       "daza2016-publicity",publication_date="2016",update_date="2020-11-05（ページ表示）",derived_from=["S-B01-004","S-B01-005"])
source(3,"World’s oldest chameleon found in amber fossil", "Stephenie Livingston / University of Florida News",2016,
       "https://archive.news.ufl.edu/articles/2016/03/worlds-oldest-chameleon-found-in-amber-fossil-1.html",
       "大学ニュースの保存記事", "記事本文", "2016-03-04の日付、見出し、本文末まで。",
       "取得した記事本文では訂正注が見当たらない。サイト全体の訂正不存在、全時点の表示、全文検索の網羅性は主張しない。",
       "daza2016-publicity",publication_date="2016-03-04",update_date=None,derived_from=["S-B01-004"])
source(4,"Earliest example of a rapid-fire tongue found in ‘weird and wonderful’ extinct amphibians", "Florida Museum of Natural History",2020,
       "https://www.floridamuseum.ufl.edu/science/earliest-rapid-fire-tongue-found-in-amphibians/",
       "博物館による研究者の説明・研究紹介", "記事本文", "Susan Evansの指摘、再検討、Adolf Perettiによる別標本の提供と画像、2020年論文へのリンク。",
       "取材で報告された研究経過を示す。技術的結論は原著を使う。最古・倫理・合法性をこの記事だけで保証しない。",
       "daza2020-publicity",publication_date="2020-11-05（ページ表示）",derived_from=["S-B01-005"])
source(5,"Les Observations de plusieurs singularitez & choses memorables（1555年版、カメレオンの章）", "Pierre Belon; 電子転写 James Eason",1555,
       "https://penelope.uchicago.edu/oddnotes/belonchamaeleon.html",
       "原史料抜粋の電子転写", "該当箇所の抜粋", "chap. XXXIIII, pp.104r–105v（転写サイトの表示）。カイロの生垣・ナイル岸、舌による昆虫捕獲と消化器の説明。",
       "原刊画像・章全体は未照合。この抜粋だけではBrowneがBelonに帰した胃内容物の解剖を裏付けられない。現代種、個体数、観察年は不明。",
       "belon-observations",edition="1555年の参照版。初版の年を独立確定していない。",observation_date=None,original_language="フランス語",taxon_ids=[])
source(6,"N. Claudii Peiresci Vita（1641）／The Mirrour of true Nobility and Gentility（1657年英訳）", "Pierre Gassendi; William Rand（英訳）; 電子転写 James Eason",1657,
       "https://penelope.uchicago.edu/oddnotes/pereiscchameleon.html",
       "伝記原史料の翻訳抜粋・電子転写", "該当箇所の抜粋", "Book V, pp.150–153。Peirescの飼育、8個体、冬の死亡、餌、眼、解剖。",
       "Peiresc自身の日記ではなくGassendiの伝記をRandが訳した本文。年1637は抜粋の角括弧表示もある。原ラテン語・原刊画像は未照合。",
       "gassendi-peiresc-vita",original_publication_year=1641,translation_year=1657,
       observation_date="1637年2月半ばとの編者補足を含む。前年夏からの8個体を記す。",
       taxon_ids=[],sample={"animals":8,"meaning":"当該越冬期の飼育群。Peirescの全生涯の飼育総数ではない。"})
source(7,"Exotericarum Exercitationum Liber, CXCVI §4（1607年参照版）", "Julius Caesar Scaliger; 電子転写 James Eason",1607,
       "https://penelope.uchicago.edu/oddnotes/scaligerchamaeleon.html",
       "原史料抜粋の電子転写", "該当節の抜粋", "CXCVI §4, pp.264v–265r。Landiusから得た情報と、他者からの情報を分ける箇所。",
       "Scaliger本人の直接観察とはしない。原刊画像・初版・観察年月未確認。5個体購入の報告と1個体の採餌エピソードを分ける。",
       "scaliger-exercitationes",edition="参照版1607。初版年ではない。",observation_date=None,original_language="ラテン語",taxon_ids=[])
source(8,"【動物学】カメレオンはフォトニック結晶をカムフラージュに利用する", "Nature Japan",2015,
       "https://www.natureasia.com/ja-jp/earth-env/research/9786",
       "出版社の日本語研究紹介", "記事本文", "2015-03-11、原著DOI表示、冒頭の対比と末段落の色素・構造色の組合せ。",
       "独立した生物実験ではない。見出しや冒頭だけで『色素は無関係』と要約しない。更新履歴は未確認。",
       "teyssier2015-publicity",publication_date="2015-03-11",derived_from=["S-B03-001"])
source(9,"季刊「生命誌」111号 PAPER CRAFT パンサーカメレオン", "JT生命誌研究館",2022,
       "https://www.brh.co.jp/publication/journal/111/papercraft",
       "研究館の日本語教育記事", "記事の色変化説明と参考文献", "111号（2022.12）、結晶間隔と黄色色素の説明、Nat. Commun. 6:6368 (2015)への参照。",
       "色説明の受容を確認した事例。舌の倍率など他の説明全体を検証・承認していない。現在の頁の更新履歴は不明。",
       "teyssier2015-publicity",publication_date="2022-12",derived_from=["S-B03-001"])

reuse=[]
def reused(id,title,url,reading,location,sample,limits,group, **extra):
    r=dict(source_id=id,title=title,url=url,access=reading,exact_locations=location,sample=sample,
           limitations=limits,study_group=group,date_checked=DATE,timezone="Asia/Tokyo",edition_cutoff=CUTOFF,
           new_source_id_issued=False,rights=RIGHTS)
    r.update(extra); reuse.append(r)

reused("S-B11-002","Aristotle, History of Animals II.11, D’Arcy Thompson英訳",
       "https://classics.mit.edu/Aristotle/history_anim.2.ii.html","本文の該当章","Book II, Part 11 全節（ウェブ行116–123）",
       {"animals":None},"原ギリシア語と原刊画像は今回再照合していない。章内の不在確認を著作全体の不在としない。","aristotle-ha-II11")
reused("S-B11-003","Pliny, Naturalis Historia VIII.51 §§120–122（Mayhoff校訂1909電子化）",
       "https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Pliny_the_Elder/8*.html","本文の該当節","VIII.51 §122のラテン語、飲食せず空気を栄養とする箇所",
       {"animals":None},"現代の生物事実の根拠ではなく、著作が伝える説明の根拠。最初の考案者・正確な観察日を決めない。","pliny-NH-VIII51")
reused("S-B11-008","Browne, Pseudodoxia Epidemica III.xxi（1672年第6版）",
       "https://penelope.uchicago.edu/pseudodoxia/pseudo321.html","本文の該当章","III.xxi pp.172–179、空気食説の引用群、直接観察経験の欠如、Peiresc/Vizzaniusの記述",
       {"animals":None},"電子転写。同著作1646年版との差分であって独立した動物実験ではない。中間版の変更時点は未確認。","browne-pseudodoxia-chameleon")
reused("S-B11-012","Perrault, Description anatomique d’un cameleon…（1669）",
       "https://archive.org/stream/BIUSante_05291/BIUSante_05291_djvu.txt","文字認識本文の該当箇所",
       "p.5（エジプトからの生体）、pp.11–12（色と反復）、p.21（死後解剖）、pp.33–34（採餌と消化管）、pp.36–38（解釈・道徳的使用）。OCRウェブ行332–349,529–562,857–860,1270–1317,1355–1435。",
       {"animals":1,"species":"現代種未確定","trials":None},
       "今回原刊画像は再取得できず、画像位置はB11記録を継承。古綴り・OCR誤りがあるため長い直接引用を採らない。1生体の観察と死後解剖を2個体に数えない。",
       "perrault1669-chameleon",bibliographic_url="https://archive.org/details/BIUSante_05291",image_scope_inherited_from="B11 S-B11-012")
reused("S-B05-001","de Groot & van Leeuwen 2004, Evidence for an elastic projection mechanism in the chameleon tongue",
       "https://www.researchgate.net/publication/8499253_Evidence_for_elastic_projection_mechanism_in_the_chameleon_tongue","著者公開原著の文字抽出・該当節",
       "pp.761–770、Abstract、Introduction、§2 Morphological observations、§3 Experimental methods、Discussion、末尾受理・公開日",
       {"dissection":{"Chamaeleo pardalis":2,"Chamaeleo jacksonii":1,"Chamaeleo chamaeleon":2},"video":{"Chamaeleo pardalis":{"animals":1,"recordings":13,"fps":250},"Chamaeleo melleri":{"animals":1,"recordings":25,"fps":250}},"xray":"同じC. melleri、500 frames/s"},
       "原著の旧学名を保持。撮影回数は個体数でない。解剖群と撮影群の個体重複は未確定。画像照合は今回未実施。直接の内部ひずみ等は未測定と論文が述べる。",
       "degroot2004",doi="10.1098/rspb.2003.2637",publication_date="2004-03-08オンライン、2004-04-07巻号日",prior_ids=[],
       official_url="https://research.wur.nl/en/publications/evidence-for-an-elastic-projection-mechanism-in-the-chameleon-ton/",taxon_ids=["T0127","T0218","T0104","T0224"])
reused("S-B03-001","Teyssier et al. 2015, Photonic crystals cause active colour change in chameleons",
       "https://pmc.ncbi.nlm.nih.gov/articles/PMC4366488/","原著HTMLの該当節","Abstract、Results、Figs.1–2 captions、Discussion、Methods Animals / Histology / Osmotic pressure experiments",
       {"Furcifer pardalis":{"adult_males":5,"adult_females":4,"juveniles":4},"other_species":"Chamaeleo calyptratus, Rhampholeon spectrum, Kinyongia matschiei；層比較の個体数は当該本文で未確定"},
       "13個体は組織観察の採集構成であり各実験の同一分母ではない。全241種の同一機構、赤外線反射の体温効果の実証、色素機能の否定へ広げない。",
       "teyssier2015",doi="10.1038/ncomms7368",publication_date="2015-03-10",prior_ids=["S-B11-016"],taxon_ids=["T0127"])
reused("S-B01-004","Daza et al. 2016, Mid-Cretaceous amber fossils illuminate the past diversity of tropical lizards",
       "https://www.researchgate.net/publication/296706990_Mid-Cretaceous_amber_fossils_illuminate_the_past_diversity_of_tropical_lizards","著者公開原著の文字抽出・該当節",
       "Science Advances 2:e1501080、Results Stem Chamaeleonidae、Figs.2K/3 caption、Methods Specimen origin、Acknowledgments（pp.1–8中の該当箇所）",
       {"amber_specimens_total":12,"putative_stem_chameleon":1,"specimen_id":"JZC Bu154"},
       "一部本文にJCZという綴りもあるが標本同一性は2020論文と照合。科の外に置いた2016仮説を現在の分類としない。原購入・発掘日の完全な履歴は不明。",
       "daza2016-amber",doi="10.1126/sciadv.1501080",publication_date="2016-03-04",received_date="2015-08-12",accepted_date="2016-01-13",taxon_ids=[])
reused("S-B01-005","Daza et al. 2020, Enigmatic amphibians in mid-Cretaceous amber were chameleon-like ballistic feeders",
       "https://www.academia.edu/179547425/Enigmatic_amphibians_in_mid_Cretaceous_amber_were_chameleon_like_ballistic_feeders","公開稿の文字抽出の該当箇所＋公式書誌",
       "公開稿 pp.3–7、Systematic palaeontology、Holotype / Paratype / Referred specimen、JZC Bu154の再同定、舌器官と系統解析。UCL書誌でScience 370:687–691を照合。",
       {"specimens":3,"holotype":"GRS-Ref-060829","paratype":"JZC Bu154（2016年と同じ幼体）","referred":"GRS-Ref-27746"},
       "UCL受理稿PDFの取得は失敗。別経路の稿にはSubmitted Manuscript: Confidentialのヘッダがあり最終版との逐語一致は未確認。500 m/sという速度の誤記らしき箇所は不採用。現生カメレオン科の資料数に含めない。",
       "daza2020-amber",doi="10.1126/science.abb6005",publication_date="2020-11-06",official_url="https://discovery.ucl.ac.uk/id/eprint/10114312/",taxon_ids=[])
reused("S-B02-047","Glaw et al. 2021, Extreme miniaturization of a new amniote vertebrate and insights into the evolution of genital size in chameleons",
       "https://pmc.ncbi.nlm.nih.gov/articles/PMC7844282/","原著HTMLの該当節","Taxonomy / Holotype / Paratype、Fig.1 captions、Methods Sampling / Morphological measurements、Acknowledgements、Author information",
       {"Brookesia_nana_types":2,"holotype":"ZSM 1660/2012, male, collected 2012-12-01","paratype":"UADBA-R/FGZC 3752, female, collected 2012-11-29","comparative_genital_dataset":"97 adult males of 52 species"},
       "新種2個体と属をまたぐ比較標本群を混同しない。細かな採集座標は本台帳に転載しない。個別協力者の全役割、未記名者の氏名はわからない。",
       "glaw2021-nana",doi="10.1038/s41598-020-80955-1",publication_date="2021-01-28",received_date="2020-08-09",accepted_date="2020-12-29",taxon_ids=["T0040"])
reused("S-B03-029","Glaw et al. 2025, Towards a revision of the Malagasy chameleons of the Calumma gallus complex: Redefinition of Calumma nasutum based on a museomics approach and descriptions of two new species",
       "https://www.researchgate.net/publication/397057380_Towards_a_revision_of_the_Malagasy_chameleons_of_the_Calumma_gallus_complex_Redefinition_of_Calumma_nasutum_based_on_a_museomics_approach_and_descriptions_of_two_new_species",
       "著者公開原著の文字抽出・該当節＋公式書誌",
       "Salamandra 61(4):442–466、pp.442–444 Introduction / Museomics、p.451 Molecular and morphological identity、Table 1、Acknowledgements。Zenodo v1書誌。",
       {"historical_lectotype_sequenced":1,"specimen":"MNHN-RA-1994.610 (= MNHN-RA-6643C)","broader_dataset":"表全行の数値画像照合は未完了。総数を採用しない。"},
       "文字抽出で数字・固有名に欠落。核の遺伝情報などの未解決を論文自体が挙げる。1836年原記載と2020年原論文の全面再読は未了。すべての旧C. nasutum記録を一括改名しない。",
       "glaw2025-gallus",doi="10.5281/zenodo.17482578",publication_date="2025-10-30",official_url="https://zenodo.org/records/17482578",prior_ids=["S-B02-049"],taxon_ids=["T0082","T0074","T0087"])
reused("S-B04-012","Collins et al. 2026, Correction: A novel mechanism of optic nerve elongation during binocular convergence in the veiled chameleon",
       "https://pmc.ncbi.nlm.nih.gov/articles/PMC12848111/","訂正文全文","2026-01-27訂正文、Fig.4のHTML読込み不具合、PDFには問題がなかったという説明、原記事訂正の記載",
       {"new_experiment":False},"表示上の訂正の対象を確認した。視神経の結論全体の撤回としない。原研究を新たに独立検証した訂正文でもない。",
       "collins2025-optic-nerve",doi="10.1038/s41598-026-37237-z",publication_date="2026-01-27",original_publication_date="2025-11-10",prior_ids=["S-B02-063"],original_source_id="S-B04-011")

claims=[]
def claim(n,qs,text,src,loc,kind,conditions,limits,importance="重要",taxa=None):
    if len(src)!=len(loc): raise ValueError(n)
    r=dict(id=f"C-B14-{n:03}",q_ids=[f"Q25-{q:02}" for q in qs],chapter_id="CH25",claim=text,
           sources=src,exact_locations=[dict(source_id=s,location=l) for s,l in zip(src,loc)],
           evidence_type=kind,importance=importance,importance_reason="章の結論・年代・帰属・訂正範囲を支えるため。",
           importance_judged_by="B14作成担当AI",conditions=conditions,limitations=limits,
           status="条件付き",adoption="制限を明記して採用",date_checked=DATE,review_status="独立AIレビュー待ち",
           taxon_ids=taxa or [],sample_by_source={s:next((x.get('sample') for x in reuse if x['source_id']==s), next((x.get('sample') for x in sources if x['id']==s),None)) for s in src})
    claims.append(r)

claim(1,[1],"プリニウス『博物誌』VIII.51 §122には、カメレオンは食物も飲み物も取らず空気だけを栄養にするという説明がある。",["S-B11-003"],["VIII.51 §122"],"歴史的記述","Mayhoff校訂ラテン語の電子本文。","最古の発明者や現代の生理を述べる主張ではない。")
claim(2,[1],"今回読んだアリストテレス『動物誌』II.11の英訳には体の形や色、内部構造が記されるが、空気だけで養われるという命題は見当たらない。",["S-B11-002"],["Book II Part 11 全節"],"限定した本文内の不在確認","当該節のD’Arcy Thompson英訳。","著作全体やすべての異本に無いとはいわない。古代の説明を一括してアリストテレスに帰さない。")
claim(3,[1,2],"Scaligerの参照版は、Landiusがシリアで買った5個体のうち1個体の採餌の話を伝え、Landiusから得た情報と他者からの情報を区別している。",["S-B14-007"],["CXCVI §4, pp.264v–265r, Landiusの段落とその直後"],"他者の観察を記す原史料","参照刊本1607、観察年不明、古名の現代種未確定。","5個体すべての同一試験ではない。Scaliger自身の直接観察とはしない。")
claim(4,[1,2],"Belonの1555年参照版の抜粋は、カイロ付近などで見たカメレオンと舌による昆虫捕獲を述べるが、今回の抜粋ではBrowneがBelonに帰した胃内容物の解剖までは確認できない。",["S-B14-005","S-B14-001"],["chap. XXXIIII, pp.104r–105v（サイト表示）","III.21, Belonの胃の内容に言及する段落"],"歴史的記述と出典照合","フランス語電子抜粋とBrowne1646転写。","Browneの帰属が誤りと断定するのでもない。Belonの該当原刊箇所を追加取得する。")
claim(5,[1,2],"Browneの1646年初版は空気食説を疑う際、古典の記述とLandius・Belonらの報告を比較し、自分の観察による知識は得られていないと明示する。",["S-B14-001"],["III.21, pp.157–163、観察経験の断りと採餌例列挙"],"歴史的記述","初版の電子転写。","自分で実験して空気食説を打ち破った、と書かない。全引用元の原本確認は未了。")
claim(6,[1,2],"1672年第6版にはPeirescとVizzaniusによる食餌の確認への言及があり、今回照合した1646年初版の同章にはその一文がない。",["S-B14-001","S-B11-008"],["初版 III.21、採餌報告の列挙箇所","第6版 III.xxi、Peiresc/Vizzaniusの一文"],"版の比較","同著作の二つの電子転写を比較。","追加された中間版と年は未確認。別版を独立実験として数えない。")
claim(7,[2],"Peirescの飼育を記すGassendiの伝記の1657年英訳は、前年夏から飼った8個体と冬の死亡・給餌を述べる。これは観察者自身の日記ではなく、伝記と翻訳を経た報告である。",["S-B14-006"],["Book V pp.150–153"],"伝記が伝える観察","原著1641、英訳1657、1637年2月との編者補足を含む。","現代種、温度、正確な試行数不明。8はこの群であり全飼育歴の総数ではない。")
claim(8,[2,3],"Perraultの1669年記述で中心となるのはエジプトから生きて運ばれた1個体であり、他地域の動物への文献上の言及を追加の観察個体に数えない。",["S-B11-012"],["p.5（生体の由来）、p.21（その死後解剖）"],"歴史的観察の対象範囲","生体観察と死後の内部観察。","現代種は確定していない。書名の5動物はカメレオン5個体を意味しない。")
claim(9,[2,3],"Perraultは舌でハエを捕えて飲み込む場面と、胃・腸内のハエや虫を記し、空気食説を疑う根拠としている。",["S-B11-012"],["pp.33–34、OCR行1270–1317"],"原史料が記す直接観察","C-B14-008と同じ1個体、実験回数は不明。","昆虫を消化する詳しい仕組みや現代種の食性範囲まで実証したとしない。")
claim(10,[2,3],"Perraultは布で包んだ後の白っぽさについて、別の日に繰り返しても同じ結果が出なかったことと、周囲の色をそのまま取らなかったことを記している。",["S-B11-012"],["pp.11–12、OCR行529–562; pp.36–37、行1355–1372"],"歴史的な反復と限界の記載","1個体。後段は寒さによる説明を推測する。","布が白かったとは確定しない。反復回数・温度の数値は不明。現代の対照実験とは扱わない。")
claim(11,[3],"2004年の舌研究は通常の高速撮影で旧名C. pardalis 1個体13記録、C. melleri 1個体25記録を用い、後者をX線撮影でも調べて外から見える運動と内部構造を結びつけた。",["S-B05-001"],["§3 Experimental methods"],"原著の方法・標本数","高速撮影250枚/秒、X線500枚/秒。同じC. melleri。","13と25を動物数にしない。解剖群5個体との重複は未確認。",taxa=["T0127","T0224"])
claim(12,[3],"2004年論文は舌に蓄えた弾性エネルギーの役割を形態と運動の測定から支持するが、2000年の先行提案も挙げており、2004年が発想の最初とはいえない。",["S-B05-001"],["Introduction、Morphological observations、Discussion"],"研究史と原著の解釈","解剖5個体は3種、撮影群は2種各1個体。","2000年原著の該当箇所をB14では独立再読していない。内部のひずみなど直接未測定の点を残す。")
claim(13,[3],"2015年の色変化研究の組織観察はパンサーカメレオンの成体雄5・成体雌4・若い個体4を含み、各測定や実験の分母を一律13にはできない。",["S-B03-001"],["Methods Animals、Histology、Results"],"原著の対象範囲","Furcifer pardalis、雌雄・成長段階を分ける。","他3種の層比較を241種の同一性の検証としない。",taxa=["T0127"])
claim(14,[3,5],"2015年論文は電子顕微鏡、切り出した皮膚への操作、光の計算を組み合わせ、細胞内結晶の間隔による色変化を支持しつつ、色素による明暗変化も認めている。",["S-B03-001"],["Results、Figs.1–2 captions、Osmotic pressure experiments、Discussion"],"原著の実験結果と解釈","主に成体雄F. pardalisの状態変化、皮膚組織、計算モデル。","色素は誤説だった、全種同じ、赤外線反射の保温効果を実証した、とは書かない。",taxa=["T0127"])
claim(15,[3,5],"2016年論文は琥珀標本12点のうちJZC Bu154の1点を、現生カメレオン科の外側に近縁な可能性がある標本として配置した。",["S-B01-004"],["Results Stem Chamaeleonidae、Figs.2K/3、Methods"],"当時の系統推定","JZC Bu154。CT形態と形質行列。","現代の受理分類ではない。12点すべてがカメレオンという主張でもない。")
claim(16,[3,5],"2020年の研究は新たな成体頭骨などと、2016年と同じ幼体JZC Bu154を比較し、その幼体を絶滅両生類Yaksha perettiiの標本として再同定した。",["S-B01-005"],["公開稿 pp.3–7、Systematic palaeontology、type specimens"],"後続研究による再同定","成体頭骨GRS-Ref-060829、同一幼体JZC Bu154、関連体部GRS-Ref-27746の3標本。","公開稿と最終版の逐語照合は未了。両生類内の全系統関係まで解決したとしない。")
claim(17,[4],"2016年論文の標本由来の節では購入された琥珀と私蔵標本への研究アクセスが説明され、AMNHで利用可能であることだけを同館の所有・寄贈と読み替えることはできない。",["S-B01-004"],["Materials and Methods: Specimen origin"],"標本来歴の記述","12点中AMNH経由10、MCZ2。私蔵のJZC等を含む。","発掘者から研究者までの全移動・採集日・個人名は追えない。合法性全体の保証には使わない。")
claim(18,[4],"2016年論文の謝辞にはJ. ZigrasとS. Andersonの標本提供、J. Hankenの購入・貸出、M. HillとH. TowbinのCT支援、D. A. Grimaldiの標本準備・撮影などが記録されている。",["S-B01-004"],["Acknowledgments、Author contributions"],"記載された協力の帰属","書かれた役割に限定して名を挙げる。","記載者を全員研究者以外と分類しない。発掘や流通の未記名者を推測で補わない。")
claim(19,[4],"Brookesia nanaの原記載は雄の基準標本を2012年12月1日、雌の比較基準標本を11月29日採集と記し、論文の公開日は2021年1月28日である。",["S-B02-047"],["Holotype、Paratype、Article information"],"採集日と出版日の区別","雄ZSM 1660/2012、雌UADBA-R/FGZC 3752、2個体。","採集年を命名論文の出版年や世界で最初に目撃された年と同一にしない。DOI中の2020も出版年ではない。",taxa=["T0040"])
claim(20,[4],"B. nanaの採集者欄は6名を列記し、著者にはアンタナナリボ大学所属研究者がいるため、現地の参加者をひとまとめに『研究者を助けた人』とは書けない。",["S-B02-047"],["Holotype / Paratypeのcollectors、Author information"],"原記載の人名と所属","F. Glaw、O. Hawlitschek、T. Rajoafiarison、A. Rakotoarison、F. M. Ratsoavina、A. Razafimanantsoa。","国籍・職種・役割は氏名から推定しない。採集者と著者の集合も同一ではない。",taxa=["T0040"])
claim(21,[4],"B. nana論文の謝辞はAngeluc RazafimanantsoaとTheo Rajoafiarisonに加えて案内人・料理人・荷物運搬者、MICETと運転者の協力を記すが、全員の個人名までは示していない。",["S-B02-047"],["Acknowledgements"],"謝辞が示す協力と記録の限界","原著が明記する範囲。","名がないことから貢献がなかったとも、特定の人の仕事だったとも結論しない。")
claim(22,[3,4],"B. nanaの2個体による記載と、同論文が生殖器の比較に使った52種の成体雄97個体は、異なる問いの標本群である。",["S-B02-047"],["Taxonomy、Methods Morphological measurements"],"原著の標本群の区別","新種記載群と種間比較群。","97個体のB. nanaを調べたとは書かない。",taxa=["T0040"])
claim(23,[3,4,5],"2025年の改訂は歴史的なC. nasutumの名前を固定する1標本から遺伝情報を得て、従来の一部の名前と集団の対応を見直した。",["S-B03-029"],["Introduction、Museomics、p.451 Molecular and morphological identity、Table 1"],"原著の分類改訂","MNHN-RA-1994.610 (=MNHN-RA-6643C)の1標本と現在の比較標本。","広い標本群の総数は文字抽出から採用しない。1836年原記載の独立再読は残る。",taxa=["T0082","T0074","T0087"])
claim(24,[5],"2025年改訂後でも、昔の論文にC. nasutumとあるだけで全記録をC. hofreiteriへ置き換えるのは避け、元標本・産地・同定根拠を確かめる必要がある。",["S-B03-029"],["Introduction、Molecular and morphological identity、taxonomic discussion"],"資料に基づく編集上の判断","旧名の適用範囲が変わったケース。","これは全旧研究を再同定できたという報告ではない。分布・生態データの一括移動は未実施。",taxa=["T0082","T0074"])
claim(25,[5],"2026年1月の視神経研究の訂正文が扱うのはHTML版Fig.4の読み込みでラベル等が隠れた問題であり、PDFは影響を受けなかったと明記される。",["S-B04-012"],["訂正文本文全体"],"公表された訂正範囲","2025年原著に対する2026-01-27訂正。","研究結論の全面撤回、追加実験、新しい独立研究と数えない。")
claim(26,[5],"Florida Museumの2016年紹介記事の現在読める冒頭には、琥珀の動物を両生類と訂正する編集注と2020年記事への案内がある。",["S-B14-002"],["冒頭Editor’s note"],"閲覧時のウェブ表示確認","2026-11-22日本時間の取得表示。ページは2020-11-05更新と示す。","2026-11-20当日の保存版そのものは見ていない。注の下の歴史的本文は別に読む。")
claim(27,[5],"University of Floridaのニュース保存頁では、今回取得した2016年記事本文に『最古のカメレオン』の説明が残り、同本文内の訂正注は確認できなかった。",["S-B14-003","S-B14-002"],["記事本文の先頭から末尾","冒頭編集注との比較"],"二つのウェブ頁の限定比較","同じ2016年研究を紹介する関連する2頁。","ネット全体・一般書全体への残存率、大学全体の未訂正を主張しない。更新履歴不明。")
claim(28,[5],"Nature Japanの2015年紹介は冒頭で色素と結晶の説明を対比する一方、末段落では色素と構造による色の組合せを説明している。",["S-B14-008","S-B03-001"],["冒頭と末段落","Results、Discussion"],"研究紹介と原著の対照","同一研究の日本語紹介。","冒頭だけを切り取り、この記事全体が色素を否定すると判定しない。")
claim(29,[5],"生命誌研究館の2022年12月号のパンサーカメレオン記事は、2015年原著を挙げ、結晶の間隔と黄色い色素の両方を使って色変化を説明している。",["S-B14-009"],["PAPER CRAFTの色説明と参考文献"],"日本語教育記事での受容確認","1施設・1記事という事例。","日本語の一般書全体が更新された、記事の全説明が正確だとはいわない。")
claim(30,[1,2,3],"この資料群では、古い文献を参照しながら観察を加え、同じ著作の版も更新されているので、『古代の迷信が一人の実験で終わった』という一本の筋には整理できない。",["S-B14-007","S-B14-001","S-B11-008","S-B11-012"],["Landiusからの情報を分ける箇所","III.21の引用と観察経験の断り","Peiresc等の追加","pp.33–38、観察・古典比較・道徳的解釈"],"複数史料に基づく編集上の解釈","今回確認した欧州の文献群。","世界の研究史全体、他地域での知識、未記録の観察を代表しない。")
claim(31,[4,5],"2020年の博物館記事は、2016年発表後にSusan Evansが標本に疑問を示し、別の成体標本の検討が進んだという研究者側の経過説明を載せている。",["S-B14-004"],["Evans、Daza、Perettiに言及する記事中段"],"研究者の説明を伝える公開記事","取材記事であり日付付きの研究室記録そのものではない。","疑問が生じた正確な日、全関与者、先行順位は確定しない。")

qtexts=[
"「空気だけで生きる」などの記述は、どの原典からどの文献へ引き継がれたか。",
"説を疑った人は、何を自分で観察し、何を他者の報告から採用したか。",
"解剖、顕微鏡、高速撮影、遺伝解析などで、どの問いが新しく検証できるようになったか。",
"研究者、現地の協力者、標本収集者、博物館は、記録と命名にどう関わったか。記録されない貢献はあるか。",
"訂正・再同定・後続研究は、一般書やウェブの説明にどこまで反映され、古い説明はどこに残るか。"]
answers=[
"プリニウスVIII.51 §122の空気食説を起点に、Browneが同説を古典や近世の報告と比較して論じる箇所を確認した。ScaligerがLandiusの報告を受け取ったことは本文で明示され、BrowneもLandiusとBelonを挙げる。一方、プリニウス→Solinus等の全区間、Browneが使った正確な刊本、Belonの胃内容物の原記述はまだつながらない。アリストテレスII.11に同じ空気食命題を一括して帰さない。1646年と1672年の版も分けた。",
"Browneは自身の観察経験の欠如を明示し、他者の報告で説を検討する。Scaligerも受け取った情報源を区別する。Peirescの飼育はGassendiの伝記の英訳を通じた報告である。対してPerraultは1個体の生前の採餌と死後の消化管を記し、色の試みを繰り返して同じ結果が出なかったことも残す。ただし現代種、温度、試行回数、原刊画像未照合の点は区別した。",
"方法の変化は問いごとに例示できる。解剖は食べた物と消化器を対応させ、高速・X線撮影は舌の運動と内部構造、電子顕微鏡と皮膚操作は色の微細構造、CTは琥珀内の頭骨、古い標本の遺伝解析は名前の基準と現在の集団を結びつけた。ただし2004年の撮影反復数を個体数とせず、2015年の組織標本群を各実験の分母とせず、2016/2020の同一標本を二つの独立発見としない。網羅的な発明史・世界初一覧ではない。",
"記名された貢献の例を原著の採集者欄・謝辞から追った。B. nanaの2012年採集と2021年出版、6名の採集者、著者でもある現地大学研究者、案内人・料理人・運搬者・運転者の記載を分けた。琥珀では私蔵標本、貸出、画像化、標本準備が研究を支える一方、実際の発掘者から研究までの全経路は記録から埋まらない。歴史的標本の保存は2025年の名前の再検討にも使われた。国籍や職種を名前から推定しない。",
"琥珀の2016年説明が2020年再同定を受けて更新された博物館頁と、今回取得した本文に旧説明が残る大学保存頁を対照した。日本語では2015年の出版社記事と2022年の教育記事が結晶と色素の説明を扱う例を確認した。2026年の視神経論文訂正は図のHTML表示の問題であり、分類再同定や論文全体の撤回とは別である。一般書・教科書の版を系統的に追えていないため、普及の割合や更新速度はわからない。"]

unresolved=[]
def unresolved_item(n,qs,what,reason,next_step):
    unresolved.append(dict(id=f"U-B14-{n:03}",q_ids=[f"Q25-{q:02}" for q in qs],issue=what,status="未解決",reason=reason,next_step=next_step,date_checked=DATE))
unresolved_item(1,[1],"空気食説の全継承経路と最古の提唱者","PlinyとBrowneは読んだが、Solinus、Ovid等の全原文・引用版を照合していない。","人物間の矢印は明示引用と文面一致に分け、原典と参照版を追加取得する。")
unresolved_item(2,[1,2],"BrowneがBelonに帰した胃内容物の記述","今回のBelon抜粋は昆虫捕獲を述べるが解剖部分を含まない。","1555年原刊の章全体と他のBelon著作を画像で照合する。")
unresolved_item(3,[1,2],"BrowneへのPeiresc/Vizzanius追加の初出版","1646・1672の両端のみ確認した。","1650年代を含む中間版を順に照合。初版へ後版の一文を混入しない。")
unresolved_item(4,[1,2],"Belon・Scaliger・Gassendi等の原刊画像と古名の現代種","電子転写・翻訳抜粋を使用。種同定用の標本証拠はない。","該当頁画像の照合を優先し、種IDは確定するまで付けない。")
unresolved_item(5,[3],"方法の先行研究の網羅と最初の実施","2004年原著が2000年案などを引用するが、全先行原著を再読していない。","B01〜B08台帳から独立研究単位で優先史料を絞り、年代と方法を追加する。『世界初』は保留。")
unresolved_item(6,[3,5],"2020年琥珀論文の最終版と公開稿の照合","UCL受理稿PDFは取得失敗、別経路の公開稿を読んだ。","正式最終版またはUCL受理稿の当該頁で標本3点・再同定を再確認。速度の単位誤記を採用しない。")
unresolved_item(7,[4],"協力者・採集者の記録されなかった仕事","謝辞・採集者欄には名前のない役割があり、琥珀発掘から研究への全経路も不明。","現地機関の記録、調査日誌、収集・受入台帳などを許可範囲で追加する。空白を創作で埋めない。")
unresolved_item(8,[4,5],"2025年Calumma改訂の歴史的原記載と旧研究再対応","1836年原記載と2020年論文の原刊箇所の独立再読、すべての旧標本照合は未了。","B00・B03の対応表を使い、標本番号・産地ごとに確認。全文文字抽出の数字は原図で照合。")
unresolved_item(9,[5],"一般書・教科書への訂正の浸透率","今回の対照は少数のウェブ記事と教育記事に限る。","刊行年・版を固定した日本語一般書の標本を設計し、空気食・色・琥珀を比較する。未取得書籍は書誌だけで内容判断しない。")
unresolved_item(10,[5],"ウェブの締切日当日の表示と更新時点","閲覧2026-11-22、情報締切2026-11-20。各頁の全変更履歴は不明。","必要な場合は締切以前の保存版を取得。今見えた表示は閲覧時の観察としてのみ扱う。")

searches=[]
def search(n,qs,method,query,urls,result,ids=None):
    searches.append(dict(id=f"L-B14-{n:03}",q_ids=[f"Q25-{q:02}" for q in qs],date=DATE,timezone="Asia/Tokyo",method=method,query_or_action=query,urls=urls,result=result,source_ids=ids or []))
search(1,[1,2,3,4,5],"共有リポジトリの既存台帳確認","B14既存ファイル・最大ID、B11/B01〜B08/B13/B18、計画4文書をrgと本文で確認",[],"B14未作成、001から採番。既存原著に新IDを重複発行しない。")
search(2,[1,2],"原典URL直接閲覧と本文照合","Pliny VIII.51 §122; Aristotle History of Animals Book II Part11",[reuse[0]["url"],reuse[1]["url"]],"ラテン語§122と英訳II.11を読んだ。全古典網羅ではない。",["S-B11-002","S-B11-003"])
search(3,[1,2],"原典転写URL閲覧・版比較","Thomas Browne chameleon 1646 1672 Pseudodoxia Peiresc",[sources[0]["url"],reuse[2]["url"]],"1646初版と1672第6版の同章。Peiresc等の一文の差を記録。",["S-B14-001","S-B11-008"])
search(4,[1,2],"Browneの注から原典抜粋へ移動","Belon Observations chameleon 1555; Scaliger Landius CXCVI",[sources[4]["url"],sources[6]["url"]],"フランス語とラテン語の抜粋を読んだ。Belon胃内容物は未確認。",["S-B14-005","S-B14-007"])
search(5,[2],"引用先の原史料英訳閲覧","Gassendi Peiresc chameleon Rand 1657",[sources[5]["url"]],"伝記原著1641・英訳1657と、観察対象の8個体を分離。",["S-B14-006"])
search(6,[2,3],"所蔵目録→文字認識本文・語句検索","Perrault 1669 BIUSante_05291; Egypte; avaler; mouches",[reuse[3]["bibliographic_url"],reuse[3]["url"]],"目録とOCR該当頁を確認。PDF再取得は不成功。OCRURLのfindが一度内部エラー、既読refで再試行成功。",["S-B11-012"])
search(7,[3],"学術機関書誌・原著公開版閲覧","de Groot van Leeuwen 2004 elastic projection tongue",[reuse[4]["url"],reuse[4]["official_url"]],"著者公開文字抽出で方法とn、先行提案、オンライン日を確認。RG上部月表示と原著日付を混同しない。",["S-B05-001"])
search(8,[3,5],"出版社・PMC原著閲覧","Teyssier 2015 photonic crystals chameleon",[reuse[5]["url"],"https://www.nature.com/articles/ncomms7368"],"Nature直接閲覧は制限、PMC数値ID経由で原著HTMLへ到達。各節と対象構成を読んだ。",["S-B03-001"])
search(9,[3,4,5],"原著・著者公開版探索","Daza 2016 amber fossils JZC Bu154",[reuse[6]["url"],"https://pmc.ncbi.nlm.nih.gov/articles/PMC4783129/"],"PMCは認証画面、出版社は403。著者公開の原著文字抽出で結果・方法・謝辞を読んだ。",["S-B01-004"])
search(10,[3,5],"機関リポジトリ→公開稿探索","Daza 2020 enigmatic amphibians chameleon ballistic Yaksha",[reuse[7]["official_url"],reuse[7]["url"]],"UCL公式書誌を確認。PDFはtimeout/403。別の公開稿を読み、最終版照合未了を記録。",["S-B01-005"])
search(11,[4,5],"研究機関の公開記事を直接比較","world oldest chameleon Florida Museum correction 2020",[sources[1]["url"],sources[2]["url"],sources[3]["url"]],"訂正追記ありと、取得本文内に追記が見当たらない2頁を分ける。2020記事の研究経過は取材説明として採用。",["S-B14-002","S-B14-003","S-B14-004"])
search(12,[3,4],"PMC原著本文閲覧","Brookesia nana 2021 holotype 2012 acknowledgements",[reuse[8]["url"]],"2標本の採集日、6採集者、所属、謝辞、97個体52種の別データ群を確認。",["S-B02-047"])
search(13,[3,4,5],"公式データ置場・機関要旨・原著公開版","Calumma nasutum museomics 2025 lectotype Bernier",[reuse[9]["url"],reuse[9]["official_url"],"https://flore.unifi.it/handle/2158/1438867"],"書誌と公開日、著者公開原著の該当箇所を確認。PDF取得・文字抽出に限界、1836年原記載は未取得。",["S-B03-029"])
search(14,[5],"PMC訂正文全文閲覧","chameleon optic nerve correction 2026 Fig 4",[reuse[10]["url"]],"HTMLのFig.4表示の訂正とPDF非影響を確認。",["S-B04-012"])
search(15,[5],"日本語公式紹介記事の本文閲覧","カメレオン フォトニック結晶 2015 Nature Japan",[sources[7]["url"]],"冒頭だけでなく末段落を読み、色素否定という過剰な要約を除く。",["S-B14-008"])
search(16,[5],"日本語教育記事の本文閲覧","パンサーカメレオン 生命誌 111 2022",[sources[8]["url"]],"結晶と黄色い色素、2015原著参照を確認。他の数値説明までは採用しない。",["S-B14-009"])
search(17,[5],"参考事例探索・取得失敗","カメレオン 色 変わる 仕組み レファレンス",["https://crd.ndl.go.jp/reference/entry/reference/show?id=1000152871"],"検索候補に上がるが本文取得できず。書籍内容の証拠として不採用、一般書比較の残件に接続。")

questions=[]
for i,(q,a) in enumerate(zip(qtexts,answers),1):
    qid=f"Q25-{i:02}"
    cc=[c for c in claims if qid in c['q_ids']]
    questions.append(dict(id=qid,question_id=qid,chapter_id="CH25",owner_batch="B14",question_text=q,status="限定的回答",answer=a,
                          claim_ids=[c['id'] for c in cc],source_ids=sorted({s for c in cc for s in c['sources']}),
                          unresolved_ids=[u['id'] for u in unresolved if qid in u['q_ids']],search_record=[l['id'] for l in searches if qid in l['q_ids']],
                          acceptance_note="初稿の限定範囲。全重要主張の独立AIレビュー待ち。科学的受入・章全体の完了ではない。",reviewed_at=None))

comparisons=[
dict(id="R-B14-001",topic="空気食説",old="Pliny VIII.51 §122",later="Scaligerの伝聞、Belonの観察記述、Browneの検討、Perraultの採餌・解剖",relationship="Browneは明示的にPliny・Landius・Belon等を挙げる。全員の間の直接継承は未確定。",claim_ids=["C-B14-001","C-B14-003","C-B14-004","C-B14-005","C-B14-009"],disposition="単線の矢印と『最初の反証者』を作らない。"),
dict(id="R-B14-002",topic="Browneの版",old="1646初版",later="1672第6版",relationship="Peiresc/Vizzaniusへの言及が後版にある。",claim_ids=["C-B14-006"],disposition="初版年と後版の文章を同じ文に混ぜない。"),
dict(id="R-B14-003",topic="舌の弾性",old="2000年の先行提案（2004原著による引用）",later="2004年の形態・高速・X線測定",relationship="提案から複数の測定へ。先行原著自体の再読は残る。",claim_ids=["C-B14-011","C-B14-012"],disposition="2004年の世界初発想とはいわない。"),
dict(id="R-B14-004",topic="色の説明",old="色素を中心にした説明",later="2015年の結晶間隔機構と色素の併存、2015/2022日本語紹介",relationship="色素の否定ではなく、特定の色変化について機構を追加・実証。",claim_ids=["C-B14-013","C-B14-014","C-B14-028","C-B14-029"],disposition="全種・全状況へ広げない。"),
dict(id="R-B14-005",topic="琥珀JZC Bu154",old="2016年：幹系統カメレオンの可能性",later="2020年：Yaksha perettii（絶滅両生類）",relationship="同一の幼体を新しい成体標本等と比較した再同定。",claim_ids=["C-B14-015","C-B14-016","C-B14-026","C-B14-027","C-B14-031"],disposition="正式な論文撤回と同義にしない。旧紹介の残存は頁単位で記録。"),
dict(id="R-B14-006",topic="C. nasutumの名前",old="旧来の一部のC. nasutumという適用",later="2025年の歴史的基準標本の遺伝情報による対応修正",relationship="名前を固定する標本と比較集団を結ぶ。",claim_ids=["C-B14-023","C-B14-024"],disposition="標本照合なしの一括学名置換をしない。"),
dict(id="R-B14-007",topic="視神経研究の訂正",old="2025原著HTML Fig.4の不完全表示",later="2026-01-27の訂正",relationship="PDFは影響なしと訂正文が明記。",claim_ids=["C-B14-025"],disposition="表示訂正・再同定・仮説更新・撤回を別の種類として記す。")]

methods=[
dict(id="M-B14-001",method="生体観察と死後解剖",example="Perrault1669",new_question="食べた場面と消化管の内容が対応するか。",scope="現代種未確定の1個体、回数不明",claims=["C-B14-008","C-B14-009","C-B14-010"],limits="不一致や未解決も記す。古い全解釈が現代的に正しいとはしない。"),
dict(id="M-B14-002",method="形態観察・高速撮影・X線撮影",example="de Groot & van Leeuwen2004",new_question="舌を動かす速さと内部構造から力の出し方を検討できるか。",scope="撮影2種各1個体、13/25記録。解剖別群5個体3種。",claims=["C-B14-011","C-B14-012"],limits="繰返し記録と独立個体を分ける。ひずみ等の直接未測定が残る。"),
dict(id="M-B14-003",method="電子顕微鏡・皮膚操作・光学計算",example="Teyssier et al.2015",new_question="細胞内の配置変化と見える色を結びつけられるか。",scope="主な組織群F. pardalis成体雄5雌4若齢4。実験別分母は別。",claims=["C-B14-013","C-B14-014"],limits="モデル一致だけに頼らず操作と観察を併用。色素も働く。"),
dict(id="M-B14-004",method="CTによる琥珀内構造と形質比較",example="Daza et al.2016/2020",new_question="外から見づらい頭骨・舌器官と近縁関係を比べられるか。",scope="2016の12点中1幼体、2020の3点中同じ幼体。",claims=["C-B14-015","C-B14-016"],limits="新しい比較標本で解釈が変わる。画像化できたことと分類の確実性は別。"),
dict(id="M-B14-005",method="基準標本の保存・解剖・遺伝情報",example="Glaw et al.2021 B. nana",new_question="小さい個体を成熟個体として識別し、他の種と比較できるか。",scope="新種記載2個体と、52種97成体雄の別比較。",claims=["C-B14-019","C-B14-022"],limits="採集から出版までの時間と対象群を区別。小ささだけで幼体と決めない。"),
dict(id="M-B14-006",method="古い博物館標本からの遺伝情報",example="Glaw et al.2025 Calumma",new_question="歴史的な名前の基準を現在の集団に対応させられるか。",scope="歴史的基準標本1点と比較群。",claims=["C-B14-023","C-B14-024"],limits="古い名前だけで過去の全観察を移し替えない。全系統関係の決着ではない。")]

histories=[]
for n,(label,src,event,pub,edition,form,location,notes) in enumerate([
    ("プリニウスの空気食説明","S-B11-003","具体的な観察日不明","古代。厳密な成立年は今回未検証","Mayhoff1909の電子本文","校訂本文転写","VIII.51 §122","現代種IDなし。"),
    ("Belonの昆虫捕獲記述","S-B14-005","観察年不明","初版年を今回独立確定せず","1555参照版","フランス語抜粋転写","chap.XXXIIII pp.104r–105v","原刊画像未照合。"),
    ("LandiusからScaligerへの情報","S-B14-007","観察年不明","初版年未確認","1607参照版","ラテン語抜粋転写","CXCVI §4 pp.264v–265r","観察者と著者を分ける。"),
    ("Peirescの越冬飼育","S-B14-006","前年夏から1637年2月との本文・編者表示","Gassendi原著1641","Rand英訳1657","伝記の翻訳抜粋","Book V pp.150–153","8個体、観察者自身の日記ではない。"),
    ("Browne初版と後版","S-B14-001","自身の観察経験なしと記す","1646初版","1646と1672第6版を比較","英語転写","III.21/III.xxi","追加の入った中間版は未確認。"),
    ("Perraultの採餌・解剖","S-B11-012","出版前の飼育・観察、正確な日不明","1669","1669所蔵本OCR","文字認識文","pp.5,11–12,21,33–38","1個体、原刊画像の再取得未了。"),
    ("舌の弾性研究","S-B05-001","実験実施日の全記録は未確認","オンライン2004-03-08、巻号2004-04-07","原著著者公開版","原著文字抽出","Methods / Discussion","DOI中の2003と公開年を分ける。"),
    ("細胞内結晶による色変化","S-B03-001","実験の正確な日付は不明","2015-03-10","原著PMC HTML","原著本文","Results / Methods","全種の同一性は主張しない。"),
    ("琥珀幼体の当初の同定","S-B01-004","発掘・購入日の全履歴不明","2016-03-04","著者公開原著","原著文字抽出","Results / Specimen origin","JZC Bu154、現在は両生類。"),
    ("琥珀幼体の再同定","S-B01-005","疑問と再検討の厳密な日付は不明","2020-11-06","公開稿＋UCL書誌","公開稿文字抽出","Systematic palaeontology","同一標本を独立発見として二重計数しない。"),
    ("B. nanaの採集と記載","S-B02-047","雌2012-11-29、雄2012-12-01","2021-01-28","原著PMC HTML","原著本文","Holotype / Paratype / Acknowledgements","6採集者と記名・未記名の協力者。"),
    ("歴史的Calumma標本の再解析","S-B03-029","原標本収集の詳細は2025論文による回顧、原記載未再読","2025-10-30","v1, Salamandra61:442–466","著者公開文字抽出＋公式書誌","Museomics / Table1 / p.451","歴史的基準標本1点、旧名の一括置換不可。"),
    ("視神経論文の表示訂正","S-B04-012","HTML不具合発生の正確な日不明","2026-01-27","訂正文PMC HTML","訂正文","全文","PDF非影響、研究結論撤回ではない。")
],1):
    histories.append(dict(id=f"H-B14-{n:03}",title=label,source_ids=[src],event_date=event,publication_date=pub,consulted_edition=edition,document_form=form,location=location,limitations=notes,date_checked=DATE,original_images_checked_here=False))

figures=[
dict(id="F-CH25-01",title="観察した人・伝えた人・読んだ版を分ける資料図",type="自作の関係図",claim_ids=["C-B14-001","C-B14-003","C-B14-004","C-B14-005","C-B14-006","C-B14-007","C-B14-009"],design="明示された引用・伝聞だけを実線。未確認区間は線を引かず疑問欄へ。1646と1672は別箱。",status="設計のみ",rights=RIGHTS),
dict(id="F-CH25-02",title="同じ標本が二つの研究でどう変わったか",type="自作の比較表",claim_ids=["C-B14-015","C-B14-016","C-B14-026","C-B14-027"],design="JZC Bu154を1行に固定し、2016仮説・2020再同定・訂正済頁・旧本文の残る頁を並べる。原図は転載しない。",status="設計のみ",rights=RIGHTS),
dict(id="F-CH25-03",title="道具が変えた問いと残った限界",type="自作の方法比較表",claim_ids=["C-B14-008","C-B14-011","C-B14-014","C-B14-016","C-B14-023"],design="方法、検証できる問い、標本群、未解決の4列。技術の一直線の進歩という配置にはしない。",status="設計のみ",rights=RIGHTS)]

save("sources.json",sources)
save("data/cross-batch-reuse.json",reuse)
save("claims.json",claims)
save("questions.json",questions)
save("unresolved.json",unresolved)
save("search-log.json",searches)
save("claim-inheritance-corrections.json",comparisons)
save("method-history.json",methods)
save("history-records.json",histories)
save("figure-designs.json",figures)
save("input-audit.json",dict(base_commit=BASE,checked_at=DATE,existing_B14=False,max_ids_before=None,first_new_ids={"S":"S-B14-001","C":"C-B14-001","H":"H-B14-001","L":"L-B14-001","U":"U-B14-001","F":"F-CH25-01"},
        required_inputs=["docs/research/00-research-plan.md","docs/research/01-book-outline.md","docs/research/02-research-batches.md","docs/research/03-evidence-templates.md","research/batches/B00/species-index.json"],
        related_batches=["B01","B02","B03","B04","B05","B06","B07","B08","B11","B13","B18"],
        input_scope="計画4文書、既存の報告・主要資料台帳を参照。B01〜B08の全原著再読を意味しない。今回再読した原資料はdata/cross-batch-reuse.jsonに限定。",
        classification=dict(batch="B00",species_count=241,genera_count=12,taxon_id_range="T0001–T0241",edition_cutoff=CUTOFF),
        canonicalization=[dict(canonical="S-B03-001",aliases=["S-B11-016"]),dict(canonical="S-B03-029",aliases=["S-B02-049"]),dict(canonical="S-B04-012",aliases=["S-B02-063"])],
        modifications_allowed="research/batches/B14/** only"))
save("project-state.json",dict(project="カメレオンライブラリー",batch="B14",chapter="CH25",version="0.1-initial",research_date=DATE,timezone="Asia/Tokyo",edition_cutoff=CUTOFF,base_commit=BASE,work_branch="research/reconcile-and-expand-20261122",is_complete=False,
        deliverable_stage="固定初稿。全重要主張の独立AIレビュー待ち。科学的受入0。",
        counts=dict(questions=len(questions),sources=len(sources),reused_sources=len(reuse),claims=len(claims),searches=len(searches),unresolved=len(unresolved),histories=len(histories),figures=len(figures),comparisons=len(comparisons),methods=len(methods)),
        next_ids={"S":"S-B14-010","C":"C-B14-032","L":"L-B14-018","U":"U-B14-011","H":"H-B14-014","F":"F-CH25-04"},
        question_statuses={q['id']:q['status'] for q in questions},scientifically_accepted_questions=0,human_peer_review=False,independent_recheck=None,
        independent_studies_added=0,study_count_note="新しいB14資料9件は史料の版・伝記訳・公開記事。既存11資料を再確認しており、原著の研究数を増やしていない。全資料件数20を独立研究20件とはしない。"))

header=f"実施・閲覧：{DATE}（日本時間）。情報締切：{CUTOFF}。基準コミット：`{BASE}`。B00の241種・12属を固定。\n\n科学的受入は0。5問とも限定的回答であり、章全体の完成・専門家査読済みを意味しない。"
md("README.md",f"# B14 研究史\n\n{header}\n\n原史料をどう引き継ぎ、何を観察し直し、どこまで訂正したかをCH25の5問に沿って整理しました。新規資料9件、既存資料の再読11件、主張31件です。\n\n[質問別報告](01-report.md)、[資料](02-sources.md)、[主張](03-claims.md)、[検索](04-search-log.md)、[継承・訂正比較](05-comparisons.md)、[方法史](10-method-history.md)、[協力者](11-contributors.md)、[未解決](06-unresolved.md)、[図表](07-figures.md)、[引継ぎ](08-handoff.md)、[検証](09-verification.md)を用意しています。\n\n本文化候補は[CH25本文案](manuscript-candidate/CH25-v0.1.md)と[段落対応](manuscript-candidate/paragraph-map.json)。固定初稿は`drafts/v0.1-initial/`、SHA-256は`drafts/v0.1-manifest.json`です。原著・原史料の全文や画像は転載していません。")
md("01-report.md","# B14 質問別報告\n\n"+header+"\n\n"+"\n\n".join(f"## {q['id']}　{q['question_text']}\n\n状態：{q['status']}。\n\n{q['answer']}\n\n主張：{', '.join(q['claim_ids'])}。\n\n残件：{', '.join(q['unresolved_ids'])}。" for q in questions)+"\n\n## 受入の条件\n\n本稿は原著と史料の確認範囲を固定した初稿です。全31重要主張を別担当AIが原資料・該当箇所・限定句・年代と照合し、その指摘を修正してから再確認します。それでも独立AI確認は人の専門家による査読ではありません。一般書の比較、原刊画像、未記名の協力の追跡は残っています。")
md("02-sources.md","# B14 資料台帳\n\n"+header+"\n\n新規IDは版・公開記事等9件だけです。既存原著は元のS番号を使い、再読記録を`data/cross-batch-reuse.json`へ保存しました。紙面・PDF画像を見た場合と、文字抽出を読んだ場合を区別します。\n\n"+"\n\n".join(f"## {s['id']}　{s['title']}\n\n{s['authors']}、{s['year']}。[{s['source_type']}]({s['url']})\n\n確認範囲：{s['access']}。{s['range']}\n\n制限：{s['limitations']}\n\n同じ研究・著作の群：`{s['study_group']}`。" for s in sources)+"\n\n## 既存資料を再確認した記録\n\n"+"\n\n".join(f"### {r['source_id']}　{r['title']}\n\n[閲覧URL]({r['url']})。確認範囲：{r['access']}。{r['exact_locations']}\n\n対象：{json.dumps(r['sample'],ensure_ascii=False)}\n\n制限：{r['limitations']}" for r in reuse))
md("03-claims.md","# B14 主張台帳\n\n全31件を重要主張として独立AI確認へ渡します。現時点では全件が確認待ちです。\n\n"+"\n\n".join(f"## {c['id']}\n\n{c['claim']}\n\n問い：{', '.join(c['q_ids'])}。性質：{c['evidence_type']}。\n\n根拠："+"；".join(f"{x['source_id']} — {x['location']}" for x in c['exact_locations'])+f"\n\n条件：{c['conditions']}\n\n限定：{c['limitations']}" for c in claims))
md("04-search-log.md","# B14 検索・閲覧記録\n\n各行は実際の調査のまとまりです。検索結果の全ヒットではなく、採否を判断した候補と取得失敗を記録します。閲覧日が締切後でも、研究・歴史的刊行が締切後なら採用しません。ウェブの現在表示は閲覧時の表示として別に扱います。\n\n"+"\n\n".join(f"## {l['id']}\n\n{l['method']}：{l['query_or_action']}\n\n結果：{l['result']}\n\n"+"\n".join(f"- <{u}>" for u in l['urls']) for l in searches))
md("05-comparisons.md","# B14 主張の継承・訂正を分ける\n\n| 対象 | 以前の説明 | 後の資料 | 関係と扱い |\n|---|---|---|---|\n"+"\n".join(f"| {r['topic']} | {r['old']} | {r['later']} | {r['relationship']} {r['disposition']}（{', '.join(r['claim_ids'])}） |" for r in comparisons)+"\n\n同じ本文の翻訳・新版・研究紹介は、独立した観察や実験を増やしません。2020年研究に出るJZC Bu154は2016年と同一です。更新には、説明の追加、基準標本との対応修正、動物群の再同定、表示だけの訂正という異なる種類があります。『撤回』という語は正式な撤回を確認した場合だけに使います。")
md("06-unresolved.md","# B14 未解決事項\n\n"+"\n\n".join(f"## {u['id']}　{u['issue']}\n\n未解決の理由：{u['reason']}\n\n次にすること：{u['next_step']}" for u in unresolved))
md("07-figures.md","# B14 図表の設計\n\n原図の転載ではなく、照合した関係を示す自作の表・関係図を予定します。原稿編集前の設計であり、図版完成ではありません。\n\n"+"\n\n".join(f"## {f['id']}　{f['title']}\n\n{f['design']}\n\n根拠：{', '.join(f['claim_ids'])}。" for f in figures))
md("10-method-history.md","# B14 方法が変えた問い\n\n| 方法 | 例 | 検証する問い | 対象と限界 |\n|---|---|---|---|\n"+"\n".join(f"| {m['method']} | {m['example']} | {m['new_question']} | {m['scope']} {m['limits']}（{', '.join(m['claims'])}） |" for m in methods)+"\n\n道具の使用年を発想・発見・初公開のすべてに置き換えません。精密な画像や計算を使っても比較材料が増えると結論は変わり得るため、方法だけで確実性を順位づけしません。これは今回読んだ例の比較であって、全時代の最初の使用を決める表ではありません。")
md("11-contributors.md","""# B14 研究を支えた人と標本

## 著者名だけからはわからないこと

原著の著者欄、標本の採集者欄、謝辞、所蔵・貸出欄を分けて読みます。同じ人が複数の役割を持つことがあります。名前や所属地域から、研究者か協力者か、国籍、仕事の範囲を推測しません。

| 資料 | 記録された関与 | まだわからない点 |
|---|---|---|
| 2016年琥珀研究 | J. Zigras、S. Andersonの標本提供、J. Hankenの購入・貸出、M. Hill・H. TowbinのCT支援、D. A. Grimaldiの準備・撮影。C-B14-017・018。 | 発掘者と流通経路全体。AMNHで利用可能という記載を寄贈・所有としない。 |
| 2020年の博物館記事 | Susan Evansによる疑問と、別標本の検討を進めた経過を研究者の言葉で紹介する。C-B14-031。 | 取材記事から正確な発見日や全関与者は復元できない。 |
| 2021年B. nana原記載 | 6名の採集者、現地大学所属の著者、記名された協力者に加え案内人・料理人・運搬者・運転者。C-B14-019〜021。 | 個々の未記名者の氏名や担当の全容。採集と出版の約8年の全作業経過。 |
| 2025年Calumma改訂 | 歴史的基準標本を保管してきた博物館と、そこから遺伝情報を得る研究。C-B14-023。 | 1836年原記載と当時の収集者についての独立原典照合。 |

誰の名が残り、誰の仕事がまとめて記されるかも、史料を読む対象になります。ただし記録の空白だけから特定の人の功績や不正を決めることはできません。今回の本文化候補では、この空白を明示したうえで、原著が実際に名を挙げた人と役割を紹介します。
""")
md("08-handoff.md",f"""# B14 引継ぎ

{header}

## 今回固定したもの

新規資料9件、既存資料の再読11件、重要主張31件、質問5件、検索17件、未解決10件、史的記録13件、比較7件、方法6件、図表設計3件を作成しました。質問の状態は全5件が限定的回答、科学的受入0です。既存原著の再読は研究の新規追加件数に含めません。

## 次に確認する担当者へ

最優先は31重要主張の独立した確認です。史料の観察者と著者、1646/1672版、2012採集/2021出版、2004年舌研究の個体と撮影回数、2015年の色素の併存、2016/2020の同じJZC Bu154、2026訂正の範囲を重点確認してください。公開稿・文字抽出・原刊画像未照合の制限を削らないでください。

Q25-01の全経路とQ25-05の一般書・教科書比較は広く残ります。Q25-04の未記名者の追跡には追加史料が必要です。これらを初稿の件数のために完了へ変えません。

## 他章との接続

B11は古典とPerraultの記述を詳しく扱い、B14はその観察・引用・訂正の関係を扱います。生物学的な機構の詳細はB03・B05等を参照します。B13の日本語名称・展示・文化表現と、B18の生物から技術への移し方を、この章だけの確認で上書きしません。分類基準はB00の241種・12属を維持し、Yakshaをカメレオン種に数えません。

B19向けの本文候補と段落対応は`manuscript-candidate/`内です。統合先の章ファイルや質問登録簿はB14担当では変更していません。次番号はS-B14-010、C-B14-032、L-B14-018、U-B14-011、H-B14-014、F-CH25-04です。

## 初稿の保存と修正

`drafts/v0.1-initial/`を固定し、ファイルごとのSHA-256を`drafts/v0.1-manifest.json`へ保存します。レビューは固定稿に対して行い、修正時に固定稿を上書きしません。レビュー結果・修正一覧・再確認は別ファイルとして保存してください。
""")
md("evidence.md","# B14 根拠の入口\n\n[資料台帳](02-sources.md)から閲覧URLと範囲を、[主張台帳](03-claims.md)から対応する箇所を確認できます。[機械可読の主張](claims.json)は全31件に原資料と箇所を結びつけています。既存原著は[data/cross-batch-reuse.json](data/cross-batch-reuse.json)に再読内容を残し、同一論文へ新しい番号を発行していません。\n\n原資料の内容についての主張、原著が示す解釈、複数資料からの編集判断を区別しています。欠けた原刊画像や最終版の確認は[未解決](06-unresolved.md)に残しました。")

if __name__ == "__main__":
    print(json.dumps(dict(sources=len(sources),reused_sources=len(reuse),claims=len(claims),questions=len(questions)),ensure_ascii=False))
