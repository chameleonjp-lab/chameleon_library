#!/usr/bin/env python3
"""Complete only the newly assigned follow-ups. Never edit historical records."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
RAW = ROOT.parent / "tongue-applications-source-work"
assert (ROOT / "scripts/recount_post37.py").exists()
if (HERE / "initial-manifest.json").exists():
    raise SystemExit("初稿は固定済みです。再生成は禁止します。")


def read(path):
    return json.loads(path.read_text())


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


BIB = {}
for batch in ("B05", "B18"):
    for r in read(ROOT / f"research/batches/{batch}/sources.json"):
        BIB[r["id"]] = r
for rel in ("B05/followups/2026-11-21-primary-recheck", "B18/followups/2026-11-22-data-recheck"):
    for r in read(ROOT / f"research/batches/{rel}/records.json").get("new_sources", []):
        BIB[r["id"]] = r

supp_sources = [
    {"id": "S-B05-020", "authors": BIB["S-B05-005"]["authors"], "year": 2016,
     "title": "Supplementary Information: Dynamics of prey prehension by chameleons through viscous adhesion",
     "publication": "Supplementary Information to Nature Physics 12, 931–935, 9 pages",
     "doi": "10.1038/nphys3795",
     "url": "https://static-content.springer.com/esm/art%3A10.1038%2Fnphys3795/MediaObjects/41567_2016_BFnphys3795_MOESM24_ESM.pdf",
     "source_type": "同一研究の公式補足", "same_work_as": "S-B05-005",
     "study_group": "Brau2016", "independent_study": False,
     "access_scope": "公式PDF9頁を取得。§I–III、VI、VII.C/F、VIIIの該当箇所。pp.1,3,5,6の図・式を画像でも確認。",
     "limitations": "動画は未視聴。5個体全体と粘度図3個体の完全な対応表なし。引用された105標本の原データは未取得。",
     "date_checked": "2026-11-22", "edition_cutoff": "2026-11-20"},
    {"id": "S-B05-021", "authors": BIB["S-B05-003"]["authors"], "year": 2016,
     "title": "Supplementary Materials: Off like a shot: scaling of ballistic tongue projection reveals extremely high performance in small chameleons",
     "publication": "Supplementary Materials to Scientific Reports 6, 18625, 7 pages",
     "doi": "10.1038/srep18625",
     "url": "https://static-content.springer.com/esm/art%3A10.1038%2Fsrep18625/MediaObjects/41598_2016_BFsrep18625_MOESM1_ESM.pdf",
     "source_type": "同一研究の公式補足", "same_work_as": "S-B05-003",
     "study_group": "Anderson2016", "independent_study": False,
     "access_scope": "公式PDF7頁を取得。TableS1 pp.2–3全55行を抽出し画像で確認、pp.4–6の追加解析説明を読取。",
     "limitations": "TableS1は個体別の最高値表。元の279映像や各試行の時系列を再解析したわけではない。",
     "date_checked": "2026-11-22", "edition_cutoff": "2026-11-20"},
    {"id": "S-B18-020", "authors": ["カメレオンライブラリー編集・管理担当"], "year": 2026,
     "title": "本書の固定入力と30章の完成・受入・更新規則（2026-11-22 main回復後入力）",
     "publication": "カメレオンライブラリー編集規則", "doi": None,
     "url": "https://github.com/chameleonjp-lab/chameleon_library/tree/0e1af3103efe7e27b2075cd9b76ea99187b8beba/docs/research",
     "source_type": "本プロジェクトの編集資料", "study_group": "editorial-input",
     "independent_study": False,
     "access_scope": "00-research-plan.md、01-book-outline.md、03-evidence-templates.md、09-chapter-acceptance.mdとscripts/recount_post37.py。",
     "limitations": "科学的な一次実験資料ではない。受入規則の説明と編集提案にのみ使う。",
     "date_checked": "2026-11-22", "edition_cutoff": "2026-11-20",
     "version": "0e1af3103efe7e27b2075cd9b76ea99187b8beba"},
]
for r in supp_sources:
    BIB[r["id"]] = r

ACCESS = []


def access(sid, files, locations, subjects, sample, conditions, limits, urls=None, images=None, status="原著の該当箇所を確認"):
    b = BIB[sid]
    row = {"source_id": sid, "title": b["title"], "authors": b["authors"], "year": b["year"],
           "doi": b.get("doi"), "publication": b.get("publication", b.get("journal")),
           "primary_url": b["url"], "consulted_urls": urls or [b["url"]],
           "access_status": status, "exact_locations": locations, "target_taxa_or_material": subjects,
           "individuals_trials_and_denominators": sample, "conditions_and_method": conditions,
           "access_limits": limits, "image_checked_pages": images or [],
           "same_work_as": b.get("same_work_as"), "independent_study": b.get("independent_study", True),
           "source_files": [{"work_filename": name, "bytes": (RAW / name).stat().st_size,
                "sha256": sha(RAW / name), "redistributed": False} for name in files],
           "edition_cutoff": "2026-11-20"}
    ACCESS.append(row)
    return row


access("S-B05-001", ["degroot2004.pdf"],
       "§2 pp.762–764; §3 pp.764–765; §4b–d pp.765–767; §5 pp.767–769; Fig.6 p.767",
       "原著名Chamaeleo pardalis / C. melleri。形態に他の旧分類名もある。",
       "通常映像は2個体: pardalis1個体13記録、melleri1個体25記録。X線は同じmelleri。形態は別標本。",
       "通常250fps、X線500fps、質点モデルP=mav。骨格と滑りの速度に分解。4g/6m s−1/2g/0.2sの仮定でエネルギー検算。",
       "公開再掲の出版社組版。電子付録Aは取得画面/空応答で未取得。鞘のひずみと潤滑の直接試験は未実施。原映像再解析なし。",
       ["https://umdberg.pbworks.com/f/deGroot2004.pdf", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1691657/"], ["Fig.6, PDF p.7 / journal p.767"])
access("S-B05-002", [],
       "PMC全文 Results/Table2/Materials and Methods。最終誌面pp.5495–5499。",
       "Chamaeleo calyptratus、頭胴長12.5–14.0cm。",
       "5個体135採食: 4×10×3＋1×5×3。筋質量比は別7個体。Table2は5個体の距離調整後推定値の平均±標準誤差。",
       "15/25/35℃で1h以上、直後口腔温度が目標±1℃の記録、3kHz撮影、吊った網上コオロギ。12.5cmへ距離調整。",
       "Webで本文該当箇所を確認。今回直接ダウンロードはPMC確認画面/EuropePMC500。補足・原動画未取得。15℃引戻し34.4対69±12 W/kgの違いは維持。",
       ["https://pmc.ncbi.nlm.nih.gov/articles/PMC2851764/"], status="Web本文の方法・表・結果を確認。今回PDF全頁取得ではない。")
access("S-B05-003", ["anderson2016.pdf"],
       "Results/Table1/Table2; Methods pp.4–7; Supplement TableS1を別S-B05-021で取得。",
       "論文表記20分類群9属。Bradypodion sp. emeraldを含むため現行受理20種と同一視しない。",
       "55個体、279採用採食記録。頭胴長40–198mm。",
       "採用体温20–25℃。1日最大5回、最大2か月に個体当たり最大10回。3kHz主体、一部保存1.5kHz。各個体の最高値を比較。",
       "原動画再解析なし。最高値の列が同じ発射の組とは限らない。野外成功率・年齢別成長曲線ではない。",
       ["https://www.nature.com/articles/srep18625.pdf", "https://www.nature.com/articles/srep18625"])
access("S-B05-021", ["anderson2016-supp.pdf"],
       "TableS1 pp.2–3全55行・脚注。追加解析説明pp.4–6。",
       "S-B05-003と同じ個体。spinosus02雄47mm n8、Brev01雄55mm n6。",
       "n合計279、個体数55、n最小1/最大10。著者表の全行を機械抽出し2頁を画像で確認。",
       "最大値列を個別選択（durationは最短）。spinosus02距離116mm、速度5.32、加速度2590、出力14040。Brev01速度5.41。",
       "補足の取得を独立新規実験と数えない。元試行時系列・失敗を含む全試行一覧は確認できない。",
       images=["Supplement pp.2–3 TableS1"])
access("S-B05-004", ["herrel2000.pdf"],
       "Methods pp.3256–3257; Fig.8/Table1/Results p.3261; Discussion p.3262",
       "撮影は7旧分類群。保持力は旧C. melleri2個体とC. calyptratus1個体。",
       "撮影28個体。筋電図は2個体準備・解析1個体3採食。保持力3個体、Table1反復和56。",
       "麻酔下、ガラス管開閉、筋刺激の有無、引き剥がす力。吸引約70％は当該条件。",
       "Table1の56反復と本文誤差自由度45の対応不明。同じF=5.14の異なるp表記も未解消。旧名と現行同定の未確定を維持。",
       images=["p.3261 Fig.8/Table1"])
access("S-B05-005", ["brau2016.pdf"],
       "Advance-online PDF pp.1–5: Fig.1/Eq.(1), Fig.2/Eqs.(2)–(4), discussion。最終誌面931–935と区別。",
       "Chamaeleo calyptratusの粘液、鋼球。本文Fig.1は3個体。",
       "本文Fig.1は7系列/3個体。実験全体5個体は補足で追加確認。Fig.2の代表捕食は頭胴長150mmと約0.5gコオロギ。",
       "鋼球0.175g、半径1.75mm、傾斜10°、vc6.58±0.06mm/s、膜厚25±10µm、表面張力70mN/m近似。粘度0.4±0.1 Pa s。",
       "粘度は間接推定。人唾液の比較は別文献値。保持可能質量はモデル予測。全種の粘液を直接測っていない。",
       ["https://nlpc.ulb.be/pdf/16.Brau_NaturePhys.pdf", "https://www.nature.com/articles/nphys3795"], ["PDF p.2 Figs1–2/equations"])
access("S-B05-020", ["brau2016-supp.pdf"],
       "§I–II pp.1–2、§III pp.2–3、§VI pp.4–5、§VII.C Eq16 p.5、§VII.F Eq23 pp.6–7、§VIII pp.7–8",
       "Chamaeleo calyptratus; モデル入力に既報105標本23種の形態値。",
       "実験全体5個体。蒸発5発射、粘度は別7発射。Fig1の3個体への全対応は不明。105標本23種はAndersonら2012の再利用。",
       "膜厚h0=2hsと仮定、蒸発τ21±1s、鋼球1回4–5s、250fps、既知3粘度silicone oilで較正。Σ≈2Stの半球近似。Eq16は舌運動エネルギー等を無視。Eq23は向きで有効面積を近似。",
       "動画未視聴。全5個体の発射割付、実接触面積の全試行直接計測なし。引用元105標本の原表自体は今回未取得。",
       images=["pp.1,3,5,6: Methods, Eqs, figures"])
access("S-B05-014", ["herrel2001.pdf"],
       "Methods pp.3622–3623; Results/Figs2–3 p.3623",
       "原著名C. oustaleti雌1、C. calyptratus雌2。別筋刺激C. calyptratus4（雄3雌1）。",
       "生体3個体各50試行以上。距離ごとの大きい力を選択。別筋刺激4個体。",
       "力計クリップのコオロギを捕獲させる生体試験。別の筋刺激は32℃。収納時長/ほどいた長さ/最適長を区別。",
       "選択された大きい値と全試行平均は別。刺激・電子顕微鏡も同一3生体の反復ではない。",
       images=["p.3623 Figs2–3"])
access("S-B05-016", ["so1992.pdf"],
       "Methods pp.48–51; Results pp.52–53; Discussion p.59",
       "原著名Chamaeleo jacksonii、ナイロビ産成体3個体（頭胴長117/121/123mm）。",
       "各個体各行動2～3周期、合計15周期。同採食から行動別最多1周期。判別明瞭例のみ。",
       "200fields/s、撮影後体温20–22℃、コオロギ。顎/舌骨/餌の外部像から咀嚼と口腔内輸送を比較。",
       "曖昧な周期を除外。解析15周期を15個体/15発射としない。食道内嚥下の定量ではない。")
access("S-B05-010", [],
       "出版社検索結果のSummary/Introduction抜粋、著者出版一覧の原著リンク。",
       "カメレオンとサンショウウオを含む。今回対象個体内訳を新規確定しない。",
       "新規/既報データと個体・試行分母は未確認。",
       "出版社本文、Cell本文リンクは403。著者公開ページは原著リンクを提示。",
       "STAR Methods、式、補足DataS1–S3を取得できない。旧モデルとの同一性/置換を判定しない。",
       [BIB["S-B05-010"]["url"], "https://yuzeng.org/publications/"], status="要旨・索引抜粋と書誌のみ。本文未取得。")
access("S-B18-001", ["suction2013.pdf"],
       "全4頁を取得、§§2–4/Figs1–5。Fig5全13条件を画像照合。",
       "人工吸着舌、金属/樹脂/紙/ゴム/凸面/凹面の標的。生体種はなし。",
       "先端1.55g、0.70mの16g実演。別0.72m比較13条件各5/10回、分母和115。独立製作機数不明。",
       "外部servoと弾性鋼板、先端受動吸着。成功は付いたまま保持。凸面18mm4/10、19mm10/10等。",
       "学会講演論文でありジャーナル査読と呼ばない。2013-05-22発表と2017-06-19オンライン公開を区別。母集団代表成功率を出さない。",
       ["https://www.jstage.jst.go.jp/article/jsmermd/2013/0/2013__1A2-A12_1/_pdf", BIB["S-B18-001"]["url"]], ["p.4 Fig.5全条件"])
access("S-B18-002", ["chou2015.pdf", "chou2015.xml"],
       "Results/Methods; Figs4–7; electrochromic response and integrated tactile measurement。",
       "人工圧力センサー、P3HT電気変色部品、統合試作品。生体を試験していない。",
       "独立製作数は今回確定できない。部品・統合・色保持・反復センサーは別測定。",
       "色部品±1V、550nm吸光、0％/20％伸長。赤1.4→3.1s、青1.2→1.7s。統合Fig6圧力各10s。追加biasなし色保持6h。",
       "Fig6bとFig7の圧力―色対応は未解消。全装置消費ゼロ/医療実用性を主張しない。",
       ["https://www.nature.com/articles/ncomms9011.pdf", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4560774/fullTextXML"])
access("S-B18-003", ["chou2015-supp.pdf"],
       "全3頁の図説明を読取。Fig2 p.1、Fig4 p.2。",
       "同一研究の人工圧力センサーPS10と色部品。",
       "Fig2は300cycle超。0/22kPa、1周期約2min。独立装置数は不明。",
       "抵抗反復はセンサー、色変化50％伸長は別補足図。色部品0/20％応答と混同しない。",
       "動画未視聴。補足を独立研究としない。",
       ["https://static-content.springer.com/esm/art%3A10.1038%2Fncomms9011/MediaObjects/41467_2015_BFncomms9011_MOESM926_ESM.pdf"])
access("S-B18-004", ["dong2019.pdf"],
       "Results/Methods pp.9918–9926; Fig2i p.9920; 拘束条件と23%本文p.9922; Figs3–5。",
       "人工pNIPAM応答ゲル・tetraPEG支持ゲル、粒子配列。生体なし。",
       "Fig2の誤差棒は3 independent measurements。Fig3cは3 measurements from3separate samples。全実演の製作数は不明。",
       "20→40℃、シャーレ2枚で面外変形制限。図の一方向長さを検算。白LED/自然光/レーザーの照射条件を分離。",
       "出版社403、著者研究室配信の出版社組版を取得。補足未取得。図の−17.2％と本文約−23％は不一致維持。全体積不変/擬装発見率は測定していない。",
       ["https://static1.squarespace.com/static/58c74c093e00be837cd7f69c/t/5daa2adda6cdd33e2a8de085/1571433189984/acsnano.9b04231.pdf", BIB["S-B18-004"]["url"]], ["Fig2 p.9920; Fig4/p.9922本文"])
access("S-B18-006", ["kim2021.xml"],
       "本文XML Results/Discussion/Methods/Figs1–4の説明。Fig2a/dの公開表を追加確認。",
       "熱液晶、銀ナノワイヤーヒーター、柔軟基板、人工ロボット。生体なし。",
       "1000曲げは本文Fig2d。1000on/offは補足Fig23。独立製作数不明。",
       "抵抗で温度を推定して制御。温度特性時間active RGB0.44/.45/.46s、passive3.04/3.44/3.52s。背景の色認識と事前模様制御を区別。",
       "今回本文はXMLで確認。動画本体は未視聴。特性時間の抽出定義と画像の人/捕食者検知率は未確認。",
       ["https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8355336/fullTextXML", BIB["S-B18-006"]["url"]])
access("S-B18-007", ["41467_2021_24916_MOESM1_ESM.pdf"],
       "補足PDF46頁を取得。Note2/Fig5 pp.8–10、Note5/Fig22 pp.31–33、Fig23 p.35、Notes6–7の該当説明。",
       "同一人工装置と数値モデル。1/2/4/8/16/32層はシミュレーション条件。",
       "Fig23は1000cycle反復、公開表101点。Fig22の16周波数6層数は計算出力。",
       "低温−5/5/15℃、−20℃の均一性制約、液晶25.5–36℃。Fig22正弦発熱振幅1e10W/m³、対流30W/m²K、AgNW熱容量等省略、上面中央温度。",
       "補足図を全頁画像確認したわけではない。32層実物試験ではない。MOESM2/動画本体は未読/未視聴。",
       ["https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8355336/supplementaryFiles"], ["Fig22 p.32; Fig23 p.35"])
access("S-B18-009", ["figshare14853753.json", "fig2.xlsx", "figs5.xlsx", "figs22.xlsx", "figs23.xlsx"],
       "Figshare version1全20ファイルのメタデータ。4xlsxを取得。Fig2a/d、FigS23は全数値行を読取。S22c全16行6層数を読取。S5は既存検算の入力として照合。",
       "S-B18-006と同一研究の実験系列および数値シミュレーション出力。",
       "S23は101点（0～1000、10間隔）。S22cは16周波数。Fig2dは6007数値行、周期位置の非整数値を含む。",
       "出版側MD5と4ファイルを一致確認。標準偏差をn−1/n両方で再計算。S22各層0.1Hz振幅=1の比を確認。",
       "残り16ファイルは未取得。元測定から公開列への後処理・特性時間抽出・独立試作品数は不明。原xlsxを再配布しない。",
       ["https://api.figshare.com/v2/articles/14853753/versions/1", "https://doi.org/10.6084/m9.figshare.14853753.v1"], status="公開メタデータと必要4ファイルを追加照合")
editorial = access("S-B18-020", [],
       "00-research-plan.md; 01-book-outline.md正式Q30-01～05; 03-evidence-templates.md; 09-chapter-acceptance.md; scripts/recount_post37.py",
       "編集規則（生体/人工試験ではない）", "個体/試行なし。固定241種12属、6部30章150問。",
       "正式質問・段落根拠・初稿固定・別担当レビュー・改訂・再確認・字数の規則。",
       "科学資料ではない。main統合・機械検査・AI確認と科学的受入を分離。", status="指定repo内の編集資料を読取")
editorial["local_input_hashes"] = [{"path": p, "sha256": sha(ROOT / p)} for p in (
    "docs/research/00-research-plan.md", "docs/research/01-book-outline.md", "docs/research/03-evidence-templates.md",
    "docs/research/09-chapter-acceptance.md", "scripts/recount_post37.py")]

dump(HERE / "source-access.json", {"version": "v0.1-initial", "edition_cutoff": "2026-11-20",
    "task_date": "2026-11-22", "source_scope_note": "取得したファイルの頁数と、実際に本文・図表を確認した範囲を分ける。要旨を全文と呼ばない。",
    "rights": "元PDF・全文抽出・原図・xlsxはrepo外の作業用に置き再配布しない。公開は書誌・URL・参照箇所・必要な検算入力・自作要約と計算。",
    "sources": ACCESS,
    "retrieval_failures": [
        {"source_id": "S-B05-001", "material": "電子付録A", "result": "PMCは確認画面。EuropePMC supplementaryFilesは292bytes XMLでZIPでなかった。"},
        {"source_id": "S-B05-010", "material": "本文・STAR Methods・補足", "result": "出版社/Cellへ直接進むと403。著者頁はリンクのみ。"},
        {"source_id": "S-B18-005", "material": "Dong2019補足", "result": "ACS本文403、EuropePMC全文500、supplementaryFiles292bytes XML。補足を読了扱いにしない。"},
        {"source_id": "S-B05-015", "material": "Butler2005再取得", "result": "今回著者URL404。既存台帳は変更せず、新規の野外成功率数値を採用しない。"},
        {"source_id": "S-B05-008", "material": "Herrel2014本文", "result": "今回は原表を追加取得できず、年齢別の新規性能数値を採用しない。"}
    ]})

searches = {
    "B05": [
        ("Q10-02", ["S-B05-001"], "de Groot 2004 elastic projection original PDF and electronic appendix", "本文式とFig6を再読、付録未取得。"),
        ("Q10-03", ["S-B05-002"], "Anderson Deban 2010 ballistic tongue low temperature methods Table2", "PMC本文方法・表を確認。定義/調整値と個体割付を確認。"),
        ("Q10-03", ["S-B05-003", "S-B05-021"], "srep18625 Supplementary Table S1", "公式補足を新規取得、55行n合計279・極値個体を照合。"),
        ("Q10-04", ["S-B05-005", "S-B05-020"], "nphys3795 Supplementary Information viscosity rolling beads", "公式補足9頁を取得しMethods/式16/23/形態入力を追加照合。"),
        ("Q10-01", ["S-B05-004", "S-B05-014", "S-B05-016"], "Herrel prey prehension 2000 2001 So Wainwright 1992 original PDF", "著者機関PDFからガラス管原表、生体引戻し図、口内周期選択方法を確認。"),
        ("Q10-02", ["S-B05-010"], "Zeng Anderson Deban convergently evolved linear actuators 2025 full text supplement", "出版社403、著者頁のリンクのみ。数式比較は未達。"),
        ("Q10-05", ["S-B05-015", "S-B05-008"], "Butler05.pdf / scaling tongue projection veiled chameleon Herrel Redding", "今回全文・原表の追加採用なし。既存野外値や齢別値を拡張しない。"),
    ],
    "B18": [
        ("Q30-03", ["S-B18-001"], "Biologically Inspired Artificial Suction Tongue Jstage original PDF", "全4頁とFig5全13条件を再確認。分母115を計算。"),
        ("Q30-03", ["S-B18-002", "S-B18-003"], "ncomms9011 full text supplementary pressure stretch switching", "本文と公式補足3頁を確認し部品応答/センサー反復を分離。"),
        ("Q30-03", ["S-B18-004", "S-B18-005"], "acsnano.9b04231 author PDF supporting information", "著者配信組版は取得。図2i9920頁と拘束記述9922頁を照合、補足は未取得。"),
        ("Q30-03", ["S-B18-006", "S-B18-007"], "s41467-021-24916-w Supplementary Note5 Fig22 Fig23", "本文XMLと補足46頁の必要箇所を確認。熱計算と実物試験を分離。"),
        ("Q30-03", ["S-B18-009"], "Figshare14853753 version1 FigureS22 source data", "公開APIと4xlsx取得。MD5一致、S22c/温度101点/曲げ6007点を読取。"),
        ("Q30-05", ["S-B18-020"], "指定repoの正式質問・受入基準・字数規則", "指定repo内の固定入力だけを参照。共通管理記録はroot担当。"),
    ],
}

new_issues = {
    "B05": [
        ("Q10-04", ["S-B05-005", "S-B05-020"], "研究全体5個体と本文粘度図3個体の対応", "全5個体のうち、どの個体の発射が蒸発5回/粘度7回へ使われたかを、元記録で確認する。"),
        ("Q10-04", ["S-B05-020"], "接触面積と初期膜厚の推定に対する生体での検証", "h0=2hsと半球面積近似、引く向きの近似を同じ捕食試行で直接測った結果は今回得られない。"),
        ("Q10-05", ["S-B05-003", "S-B05-021"], "最高値表と失敗を含む全試行との対応", "S1は最高値表で、全年齢/距離別の成功率分母や最高値各列の同一試行対応は確定できない。"),
    ],
    "B18": [
        ("Q30-03", ["S-B18-001"], "人工舌の独立製作数と現場対象分布", "13条件115試行から装置製作間の再現性や一般成功率を推定できる資料が必要。"),
        ("Q30-03", ["S-B18-007", "S-B18-009"], "多層熱計算と実物の対応", "S22の1～32層シミュレーションに対応する実物試験、パラメータ感度、公開表にない30Hz抽出手順は未確認。"),
        ("Q30-03", ["S-B18-006", "S-B18-009"], "曲げ原表の抵抗表示の分母", "Fig2d見出しΔR/R0なのに初期1を示す。著者の定義/処理が未確認なので記号や数値を勝手に訂正しない。"),
    ],
}
for batch in ("B05", "B18"):
    path = ROOT / f"research/batches/{batch}/followups/2026-11-22-main-recovery/records.json"
    data = read(path)
    data["new_sources"] = [r for r in supp_sources if r["id"].startswith("S-" + batch + "-")]
    data["additional_readings"] = [{"source_id": row["source_id"], "access": row["access_status"],
        "location": row["exact_locations"], "urls": row["consulted_urls"], "limits": row["access_limits"],
        "independent_new_study": False} for row in ACCESS
        if row["source_id"].startswith("S-" + batch + "-") and row["source_id"] not in {r["id"] for r in supp_sources}]
    data["new_searches"] = [{"id": f"L-{batch}-{50+i:03}", "date": "2026-11-22", "q": q,
        "sources": sources, "query": query,
        "query_note": "調査対象を示す検索・参照要約。個別操作ログの逐語転記ではない。",
        "method": "通常Web検索・一次資料の公開URL取得・原著照合、または指定repo内の編集規則読取",
        "urls": [BIB[s]["url"] for s in sources if s in BIB], "result": result}
        for i, (q, sources, query, result) in enumerate(searches[batch])]
    data["new_unresolved"] = [{"id": f"U-{batch}-{20+i:03}", "q": q, "sources": sources,
        "issue": issue, "pending": pending, "status": "未解決", "closed": False}
        for i, (q, sources, issue, pending) in enumerate(new_issues[batch])]
    data["question_status"] = {q["id"]: q["status"] for q in read(ROOT / f"research/batches/{batch}/questions.json")}
    data["question_status_promotions"] = []
    data["closed_issue_ids"] = []
    data["source_access_record"] = str((HERE / "source-access.json").relative_to(ROOT))
    data["calculation_record"] = str((HERE / "calculations.json").relative_to(ROOT))
    data["evidence_followup_inputs"] = [
        "research/batches/B05/followups/2026-11-21-primary-recheck/records.json" if batch == "B05" else
        "research/batches/B18/followups/2026-11-22-data-recheck/records.json"]
    data["depends_on_followups"] = list(data["evidence_followup_inputs"])
    data["carried_unchanged_note"] = "既存の未解決票を閉じない。2010出力不一致・2000統計対応・2025モデル比較・2015圧力色対応・2019寸法・2021特性時間/SDの保留を維持する。"
    dump(path, data)

dump(HERE / "records.json", {"schema_version": "1.0", "batch": "B19", "version": "v0.1-initial",
    "edition_cutoff": "2026-11-20", "research_date": "2026-11-22",
    "scope": "CH10/CH30の本文追補と段落・根拠・正式質問の接続。実体の新規台帳はB05/B18。",
    "classification": {"species": 241, "genera": 12, "changed": False},
    "new_sources": [], "new_claims": [], "new_searches": [], "new_unresolved": [],
    "evidence_followup_inputs": ["research/batches/B05/followups/2026-11-22-main-recovery/records.json",
                                  "research/batches/B18/followups/2026-11-22-main-recovery/records.json"],
    "scientific_completion": False, "scientific_acceptance": False, "chapter_acceptance": False,
    "review_stage": "初稿固定の準備。独立担当レビュー待ち。"})

rows = read(HERE / "paragraph-map.json")["paragraphs"]
remaining = {
    "Q10-01": "視覚の狙いはB04への接続が必要。食道内嚥下の定量と全種・全年齢の連続運動は未確認。",
    "Q10-02": "2004電子付録と2025本文/式/補足を取得できず、モデル間の同一性・置換は未判定。鞘ひずみの直接測定は未解決。",
    "Q10-03": "2010年15℃引戻し出力の不一致を維持。個体表の極値を同一試行へ結ぶ原系列なし。全種・全年齢の極値認定をしない。",
    "Q10-04": "全5個体の試行割付、自然捕食中の実接触面積・膜厚、吸引と粘性の同条件比較、2000年の統計対応は未確定。",
    "Q10-05": "成功例選択/最高値表から失敗を含む全分母は得られない。野外距離別成功率、幼成体連続比較は追加できていない。",
    "Q30-01": "舌・人工装置の測定量混同は訂正できるが、全書のよくある誤解の対象別総点検は未完。",
    "Q30-02": "人工装置の検知試験等の不足を示したのみ。生態・進化・感覚・繁殖・文化史の各分野の全未解決棚卸しは未完。",
    "Q30-03": "4研究の範囲に限る。独立製作数、実使用試験、2015色対応/2019寸法/2021特性時間・SDの差は未解決。全後続研究の網羅ではない。",
    "Q30-04": "編集提案と短い架空例。B11～B13の個別作品・作者意図・歴史的意味の照合は本追補では行っていない。",
    "Q30-05": "編集方法を示した。実際の全台帳更新や分類版変更・全章受入は行わない。",
}
questions = []
for batch in ("B05", "B18"):
    for q in read(ROOT / f"research/batches/{batch}/questions.json"):
        related = [r for r in rows if q["id"] in r["question_ids"]]
        questions.append({"question_id": q["id"], "question_text": q["title"],
            "source_question_ledger": f"research/batches/{batch}/questions.json",
            "existing_status": q["status"], "status_changed": False,
            "paragraph_ids": [r["paragraph_id"] for r in related],
            "sections": list(dict.fromkeys(r["section"] for r in related)),
            "claim_ids": [c for r in related for c in r["claim_ids"]],
            "source_ids": list(dict.fromkeys(s for r in related for s in r["source_ids"])),
            "additional_answer_scope": " / ".join(r["section"] for r in related if r == next(x for x in related if x["section"] == r["section"])),
            "remaining": remaining[q["id"]], "chapter_acceptance": False})
dump(HERE / "question-coverage.json", {"version": "v0.1-initial", "edition_cutoff": "2026-11-20",
    "formal_questions_count": len(questions), "question_status_promotions": [],
    "scientific_acceptance": False, "chapter_acceptance": False, "questions": questions})

print(json.dumps({"source_access_entries": len(ACCESS), "formal_questions": len(questions),
                  "new_source_ids": [r["id"] for r in supp_sources]}, ensure_ascii=False))
