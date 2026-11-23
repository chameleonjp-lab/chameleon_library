"""Build this follow-up only; never overwrite frozen drafts or earlier manuscripts."""
from pathlib import Path
import json, hashlib, re, copy

ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
SCRATCH = Path('/workspace/scratch/ff30c1aff7b2/history-human-sources')
BASE = ROOT/'research/batches/B19/followups/2026-11-22-main-recovery-integrated-book'
REL = str(OUT.relative_to(ROOT))
DATE = '2026-11-23'
UTC_DATE = '2026-11-22'
CUTOFF = '2026-11-20'

def dump(name, obj):
    (OUT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def fingerprint(name):
    p = SCRATCH/name
    return {'filename': name, 'sha256': digest(p), 'bytes': p.stat().st_size,
            'stored_in_repository': False} if p.exists() else None

old_map = json.loads((BASE/'paragraph-map.json').read_text())
old = {x['paragraph_id']: x for x in old_map['paragraphs']}
questions = [x for x in json.loads((ROOT/'docs/research/question-register.json').read_text())['questions']
             if 21 <= int(x['chapter_id'][2:]) <= 29]

access = []
def read_record(aid, sid, title, authors, publication, edition, region, url, locator, read_scope,
                unread, qids, cids, uids, method='原資料の該当本文', raw=None, refs=None, note=''):
    r = dict(access_id=aid, source_id=sid, title=title, authors=authors,
             publication_date=publication, date_checked=DATE, checked_utc_date=UTC_DATE,
             timezone='Asia/Tokyo', edition_cutoff=CUTOFF, edition=edition, region=region,
             url=url, pages_figures_tables=locator, read_scope=read_scope, unread_scope=unread,
             access_method=method, original_source_reopened=True, whole_work_read=False,
             question_ids=qids, claim_ids=cids, unresolved_ids=uids, retrieval_refs=refs or [],
             limitations=note, raw_file=fingerprint(raw) if raw else None,
             independent_review={'status':'未実施', 'human_peer_review':False})
    access.append(r)
    return r

read_record('SA-HH-001','S-B11-023','Les observations de plusieurs singularitez et choses memorables',
 ['Pierre Belon'],'1553','Paris: Gilles Corrozet, Getty所蔵個体本','記述の地域はエジプト、ロゼッタ付近とカイロ／ナイル川沿い',
 'https://archive.org/details/gri_observations00belo',
 '標題紙 PDF5。II.25 f.99v–100v（PDF226–228）、II.34末尾 f.106v（PDF240）。',
 '標題紙、II.25の章見出しとロゼッタ・カメレオン・胃内容物・絶食の段落、およびII.34末尾と次章境界を画像で確認。II.25は今回新たに読んだ箇所。',
 '全冊、全異版、著者の観察帳。II.34冒頭の今回は文字抽出を参照し、画像の前回確認を継承。',
 ['Q22-03','Q22-04','Q25-01','Q25-02'],['C-B11-051','C-B11-052','C-B14-066'],['U-B11-018','U-B11-020','U-B11-021'],
 '原刊PDFの該当ページ画像と文字抽出', 'gri_observations00belo.pdf',note='解剖したと書いた本人の一人称記述を確認。現存標本で実験を再検証した意味ではない。個体数・解剖年月・現代種同定は未確定。')
read_record('SA-HH-002','S-B11-026','Les observations de plusieurs singularitez et choses memorables',
 ['Pierre Belon'],'1555','Anvers: Jean Steelsius, Rome国立中央図書館所蔵、Google/Internet Archive複製','エジプト、カイロ／ナイル川沿い',
 'https://archive.org/details/bub_gb_V8RN-i5LdmIC',
 '標題紙 PDF7。II.34 pp.185–186（PDF393–394）、II.35開始 PDF395。',
 '標題紙のAnvers・Jean Steelsius・1555を画像確認。II.34の2頁を画像で読み、消化器官の存在を食物不要説への反論とする章末文を確認。次章開始は文字抽出で確認。',
 '全冊。1555年パリ版の原刊。電子抜粋が掲げる104r–105vとの同一底本・刊行順。1554年のII.34。',
 ['Q22-03','Q22-04','Q25-01','Q25-02'],['C-B11-051','C-B14-066'],['U-B11-018','U-B11-021'],
 '原刊PDFの該当ページ画像と文字抽出','belon1555.pdf',note='1553年Getty本と1555年Anvers本の本文差を確認した。文の初出が1555年だとは判定しない。胃・腸への言及それ自体を胃内容物の観察と読まない。')
read_record('SA-HH-003','S-B11-027','Les obseruations de plusieurs singularitez et choses memorables',
 ['Pierre Belon'],'1554','Paris: Guillaume Cavellat／Benoist Prevost、Smithsonian Libraries本（標題葉ほか欠葉あり）','エジプト、ロゼッタ付近',
 'https://archive.org/details/obseruationsdep00belo',
 'II.25 f.98r（PDF223）、続きf.98v（PDF224）。刊記PDF446、III標題PDF363は文字抽出。',
 'II.25カメレオン段落を画像で確認。続きの絶食・ヘビ観察文、刊記1554、III標題は文字抽出。所蔵館メタデータの欠葉情報を確認。',
 '欠けている標題葉、f.106–107。II.34はこの個体本で照合できない。全冊・全異版。',
 ['Q22-03','Q22-04','Q25-01','Q25-02'],['C-B11-052','C-B14-066'],['U-B11-020','U-B11-021'],
 '原刊該当ページ画像、文字抽出、所蔵館書誌','obseruationsdep00belo.pdf',['turn402799601view0'],
 '1553年本f.100r–vと1554年本f.98r–vは同じ章の異なる組版。丁番号の差を年代差・独立観察としない。')
read_record('SA-HH-004','S-B12-002','Contes de Madagascar, deuxième partie',
 ['Charles Renel（編）'],'1910','Paris: Ernest Leroux, 第2部の刊本','資料表記：Tananarive／Merina、Soanierana（Tamatave）／Betsimisaraka',
 'https://archive.org/details/contesdemadagasc02rene',
 '129話 pp.229–232（PDF241–244）、148話 pp.296–297（PDF308–309）。',
 '2話の全文を刊本の文字抽出で読み直し、結末pp.232、297を画像で確認。改訂時にはpp.229、296の見出し画像も開き、採録地・資料上の集団名・異話指定を再確認。',
 '原語の採録帳、話者名、個別採録年月日、個別の記録者・訳者。第2部全体の全文読了ではない。',
 ['Q23-02','Q23-04','Q23-05'],['C-B12-008','C-B12-011','C-B12-027'],['U-B12-004','U-B12-014'],
 '刊本PDFの対象2話本文・結末画像','renel1910-II.pdf',note='編者の1910年刊本の文言を確認。語り手本人がこの教訓を意図したという直接証拠ではない。')
read_record('SA-HH-005','S-B13-020','Примечания: Чехов. Полное собрание сочинений и писем, Сочинения, т.3',
 ['М. П. Громов','Л. М. Долотова','М. А. Соколова','А. П. Чудаков'],'1975',
 'Moscow: Nauka, АН СССР・Gorky文学研究所の全集第3巻 pp.525–605、FEB電子化','ロシア語作品。初出はロシア帝国の雑誌Осколки。',
 'https://feb-web.ru/feb/chekhov/texts/sp0/sp3/sp3-525-.htm?cmd=p',
 'p.550「ХАМЕЛЕОН」注、pp.527–528略号・底本書誌。',
 '初出誌・号・誌面日付・頁・筆名・副題、1886年収録時の変更、底本と1箇所の校訂を記す注を読んだ。',
 '1884年Oskolki原誌p.4、1886年原刊、1900年Marx版、注が引く書簡原本、日本語訳本文。全集全巻ではない。',
 ['Q24-04','Q24-05'],['C-B13-031'],['U-B13-008'],
 '学術校訂版の編集者による注釈の電子全文該当節',refs=['turn549671888view0','turn330091709view1'],
 note='初出に関しては校訂者の調査結果であり、今回の原誌画像確認ではない。日付は注にある1884年9月8日の表記を保ち、暦の換算をしない。')
read_record('SA-HH-006','S-B15-009','Influence of feeding and UVB exposition on the absorption mechanisms of calcium in the gastrointestinal tract of veiled chameleons (Chamaeleo calyptratus)',
 ['D. Haxhiuほか'],'2014-05-22','Journal of Animal Physiology and Animal Nutrition 98(6):1021–1030, DOI 10.1111/jpn.12206','スイスの管理下飼育実験',
 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4280901/fullTextXML',
 'Materials and methods: Experimental design、Immunohistochemistry、Immunohistochemical methods。Results、DiscussionのHoby2010参照。',
 '56個体（雌27雄29）、6群、群別数、Hoby2010に記載済みとする方法、日々の健康点検・終了条件、6か月の表現、染色結果と解釈をXML本文で再確認。',
 '個体ID対応、全標本の採取日、2010原誌の今回の図版再読、図画像の染色強度の独立評価。',
 ['Q27-02','Q27-03','Q27-05'],['C-B15-095'],['U-B15-022','U-B15-032'],
 'Europe PMC公開原著XMLの該当節','haxhiu2014.xml',note='論文数を独立個体数にしない。染色された受容体・たんぱく質の分布を、生体でのカルシウム吸収量や長期的な健康の測定と同一視しない。')
read_record('SA-HH-007','S-B15-036','Darwin Core: An Evolving Community-Developed Biodiversity Data Standard',
 ['John Wieczorekほか'],'2012-01-06','PLOS ONE 7(1): e29715, DOI 10.1371/journal.pone.0029715','生物多様性データの共有様式',
 'https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0029715',
 'Defining Darwin Core節、Figure 2説明、文書・版履歴の説明。',
 '出来事・場所・出現記録・分類・同定・測定・権利情報を区別する説明を読んだ。',
 '現在の動的用語一覧全件、各観察サイトの規約、提案した記録票の効果検証。',
 ['Q26-03','Q26-05'],['C-B15-096'],[],refs=['turn549671888view4'],
 note='2012年論文の概念説明に限る。具体的な観察票は本稿の編集案であり、原著が検証した実験手順とはしない。')
read_record('SA-HH-008','S-B16-001','A guide to using the CITES Trade Database',
 ['CITES Secretariat','UNEP-WCMC'],'2022-09','Version 9','締約国・地域の国際取引年次報告',
 'https://trade.cites.org/cites_trade_guidelines/en-CITES_Trade_Database_Guide.pdf',
 '印刷pp.1–3,6–11,12–19。特に§3.1、§4.2、Annex 1 Table A1.1 p.16、Annex 2 Table A2.2・note13 p.18、Annex3 p.19。',
 '刊年・版、年次報告、比較表の集約、両報告側、年・由来・目的・対象物・単位、原産国空欄の2理由、遅延・不一致・再輸出・許可量の説明を本文で再確認。Table A1.1とA2.2は画像照合。',
 'Annex4–6国一覧・連絡先の全件精査、国別年別の報告提出履歴、締切時点のデータ全行。',
 ['Q28-02','Q28-03','Q28-04'],['C-B16-035','C-B16-036','C-B16-037','C-B16-038'],['U-B16-003','U-B16-004','U-B16-009'],
 'CITES公式PDF本文・表画像','cites-guide.pdf',['turn130057812view1','turn161732663view0'],
 '手引きの制度版は締切前。現在取得した動的データの数量を締切時点の数量としない。本文・比較表欄の定義と個別許可の適法性確認を分ける。')
read_record('SA-HH-009','S-B16-008','Resolution Conf. 10.16 (Rev. CoP19): Specimens of animal species bred in captivity',
 ['CITES Conference of the Parties'],'2022（CoP19改訂）','Conf.10.16 (Rev.CoP19)、英語本文2頁、InforMEA掲載原文','CITES上の定義。個別国の許可判断を代行しない。',
 'https://www.informea.org/sites/default/files/decisions/cites/b0f1f983-29c7-40da-b1c0-1c7c31119684/E-Res-10-16-R19.pdf',
 'pp.1–2、¶1(a)–(d)、¶2(a)–(b)(ii)(A)–(C)、¶3–4・脚注。',
 '文書2頁の全本文と脚注を検索サービスのPDFテキストで取得・閲読。飼育環境、親の交配、適法取得、野生への非有害性、繁殖群維持、F2生産実績又は能力の条件を確認。',
 '原PDF画像の今回のローカル取得（403）、特定個体・施設の繁殖履歴、国内法による個別判断。',
 ['Q28-01','Q28-02','Q28-04'],['C-B16-038'],['U-B16-006','U-B16-011'],
 '国連条約情報ポータルの原文PDFを全文テキスト閲読',refs=['turn510787403view0','turn510787403view1','turn960751621view0'],
 note='ECOLEXの1997-06-20は元決議の採択日で、CoP19改訂日とは区別する。直URL再取得が失敗しても、成功した取得refの全72行を読んだ事実のみ記録。')
access[-1]['whole_work_read'] = True
access[-1]['whole_work_read_qualification'] = '2頁の決議本文テキストのみ。画像確認・関連制度一式の読了ではない。'
read_record('SA-HH-010','S-B17-016','A reptilian smoking gun: first record of invasive Jackson’s chameleon predation on native Hawaiian species',
 ['Brenden S. Holland','Steven L. Montgomery','Vincent Costello'],'2009-12-25オンライン／2010年5月号',
 'Biodiversity and Conservation 19:1437–1441, DOI 10.1007/s10531-009-9773-5、Hawaii大学公開5頁PDF','ハワイOahuの移入個体群。原産地の危険度評価とは別。',
 'https://manoa.hawaii.edu/hpicesu/DPW/2010_YER/024.pdf',
 'PDF pp.1–5、Abstract、Methods、Results、Discussion、Figs1–2説明。',
 '5頁の本文・図説明をテキストで再読。採集計12、希少陸貝調査中の偶発発見と後続探索、解剖・実体顕微鏡、野生在来獲物の摂食を確認。',
 '個体ごとの全食餌表、獲物個体群の前後比較、誤差・減少率。図画像はローカルに描画したが本文判断の根拠は記載本文。',
 ['Q29-02','Q29-05'],['C-B17-036'],['U-B17-012','U-B17-015'],
 '大学掲載原著PDFの本文・図説明','holland2010.pdf',['turn139351411view0','turn130057812view2'],
 'A. mustelinaは要旨4、Resultsは1+2で一致しないため正確な被食個数を本文へ採用しない。食べた証拠から減少率や絶滅寄与率を求めない。')
read_record('SA-HH-011','S-B15-027','Nutritional Metabolic Bone Disease in Juvenile Veiled Chameleons (Chamaeleo calyptratus) and Its Prevention',
 ['Stefan Hobyほか'],'2010-09-29オンライン／2010年11月号',
 'The Journal of Nutrition 140(11):1923–1931, DOI 10.3945/jn.110.120998。著者公開の刊行版転写。','スイスで管理飼育したC. calyptratus幼体',
 'https://www.academia.edu/11604627/Nutritional_metabolic_bone_disease_in_juvenile_veiled_chameleons_Chamaeleo_calyptratus_and_its_prevention',
 '刊行版pp.1924–1926のMethods・Results該当部。Table4はp.1927（Web本文抽出の頁区切りによる位置、原PDF画像未確認）の見出し・群別数。',
 '初稿固定後、二段組の本文抽出で終了基準、No群10個体とUV群6/10の予定前終了、Table4の臨床症状件数を再確認した。AIの要約欄は根拠にしない。',
 '原PDF画像・補足図表、全個体ID、Haxhiu2014標本との採材日対応、全本文の通読。抽出で単位や段組が崩れるため用量を新たに採用しない。',
 ['Q27-02','Q27-03','Q27-05'],['C-B15-095'],['U-B15-032'],
 '著者公開原著の本文テキスト該当範囲。出版社直本文は403。',refs=['turn290238145view1','turn961445412view0','turn961445412view2'],
 note='S-B15-008と同じDOIの既存S-B15-027を再使用。個体数や独立実験を加算しない。早期終了自体の再確認が進んでも2014年の全個体6か月表現との対応は未解決。')

attempts = [
 {'attempt_id':'AT-HH-01','source_id':None,'question_ids':['Q24-05'],'url':'https://rusneb.ru/catalog/000199_000009_011287942/',
  'result':'原誌Oskolki1884年第36号の所蔵・複製を探索。原誌p.4未閲読。',
  'related_urls':['https://commons.wikimedia.org/wiki/File:Осколки_1884_36.pdf'],
  'failure':'Russian National Electronic Libraryの取得失敗。Commons原PDFはwebサイズ制限、ローカル取得403。表紙の検索表示を本文読了にしない。',
  'next':'適法な図書館複製でp.4を取得し、1975年校訂注・1886年版と照合。'},
 {'attempt_id':'AT-HH-02','source_id':'S-B17-018','question_ids':['Q29-01','Q29-03'],
  'url':'https://nc.iucnredlist.org/redlist/content/attachment_files/Green_Status_Supplementary_Information_193482_Calumma_tarzan.pdf',
  'result':'403。原評価・補足を今回取得できず。2025-1変更表のNを回復の実証に変更しない。',
  'next':'正式評価本文と補足の適法な公開版。Red ListとGreen Statusを区別。'},
 {'attempt_id':'AT-HH-03','source_id':'S-B12-006','question_ids':['Q23-03','Q23-05'],
  'url':'https://chikyu.repo.nii.ac.jp/record/974/files/r08_zentai.pdf',
  'result':'429。既存の2016年Jinghpaw採録確認を継承し、今回は再読済みにしない。',
  'next':'原誌の別の適法な提供先。語名と現代のカメレオン科を同一視しない。'},
 {'attempt_id':'AT-HH-04','source_id':'S-B12-005','question_ids':['Q23-03','Q23-05'],
  'url':'https://publication.aa-ken.jp/contes_madagascar_1.pdf',
  'result':'2018年第2版の序文で採録者・対象地域・22話・正書法方針を確認。今回、追加採用できるカメレオン話の原語対照箇所には至らず。',
  'next':'原語の話単位で動物語・採録地・日付を確かめる。全冊に該当話がないとは結論しない。'},
 {'attempt_id':'AT-HH-05','source_id':None,'question_ids':['Q25-01','Q25-02'],
  'url':'https://archive.org/details/McGillLibrary-rbsc_nature-diuersite-poissons_QL615B456-21596',
  'result':'1555年La nature & diversité des poissonsの書誌とChameleon pp.49–51のOCRを探索。胃内容の追加原記述としては不採用。解剖の記述は別著Observations II.25で確認できた。',
  'next':'魚類書の必要箇所は原画像で再確認する。未閲覧画像を読了としない。'},
]
for a in attempts:
    a.update(date_checked=DATE, checked_utc_date=UTC_DATE, whole_work_read=False,
             counts_as_new_primary_read=False)

new_sources = []
for sid in ['S-B11-026','S-B11-027','S-B13-020']:
    a=next(x for x in access if x['source_id']==sid)
    new_sources.append({'id':sid,'title':a['title'],'authors':a['authors'],
      'year':1555 if sid.endswith('026') else 1554 if sid.endswith('027') else 1975,
      'url':a['url'],'type':'原史料の刊本画像' if sid.startswith('S-B11') else '学術校訂版の注釈（電子化）',
      'edition':a['edition'],'access':a['access_method'],'range':a['pages_figures_tables'],
      'limitations':a['limitations'],'unread_scope':a['unread_scope'],'date_checked':DATE,
      'checked_utc_date':UTC_DATE,'timezone':'Asia/Tokyo','publication_cutoff':CUTOFF,
      'prior_ids':[],'taxon_ids':[],'adoption':'制限を明記して採用','source_access_id':a['access_id'],
      'retrieved_file':a['raw_file'],'independent_evidence_increment':0})

claims=[]
def claim(cid, qids, sids, text, loc, limitations, evidence_type='原資料確認', updates=None):
    claims.append({'id':cid,'q_ids':qids,'sources':sids,'claim':text,
      'evidence_type':evidence_type,'exact_locations':loc,'conditions':'指定した版・対象・閲覧範囲に限定。',
      'limitations':limitations,'importance':'重要','status':'条件付き','adoption':'制限を明記して採用',
      'date_checked':DATE,'source_recheck':'作成者による今回の確認。別担当確認は未実施。',
      'independent_review':{'status':'未実施','human_peer_review':False},'updates_existing_claims':updates or []})
claim('C-B11-051',['Q22-03','Q22-04','Q25-01'],['S-B11-023','S-B11-026'],
 '1553年Paris・Corrozet本II.34末尾にはない、舌・胃・腸の存在から食物不要説を批判する文が、1555年Anvers・Steelsius本II.34末尾にはある。',
 ['S-B11-023 f.106v PDF240','S-B11-026 pp.185–186 PDF393–394'],
 '比較した2個体本に限定。1554年や別1555年刊本を照合しておらず、初出時点や改訂理由は未確定。電子抜粋の104r–105vと本書のpp.185–186は別の頁付け。',updates=['C-B11-045'])
claim('C-B11-052',['Q22-04','Q25-01','Q25-02'],['S-B11-023','S-B11-027'],
 'ベロンObservations II.25はロゼッタのカメレオンを述べる文脈で、昆虫を食べ、解剖時に胃にそれを見つけたと一人称で記す。1553年f.100r–vと1554年f.98r–vで確認した。',
 ['S-B11-023 II.25 f.100r–v PDF227–228','S-B11-027 II.25 f.98r–v PDF223–224'],
 '個体数・試行数・実施日・保存標本は不明。続く一年の絶食という主張はヘビの十か月観察との類推も含み、カメレオンの統制実験として採用しない。',updates=['C-B11-046'])
claim('C-B12-027',['Q23-02','Q23-04','Q23-05'],['S-B12-002'],
 'Renel129話は競走後に他の動物の鳴き声で逃げ惑うsanglierが人と犬に殺され、刊本は小さなカメレオンの知恵を結びにする。148話は競走の同着後にsanglierが相手の力を認めて終わる。',
 ['129話pp.229–232','148話pp.296–297'],
 '1910年のフランス語刊本の筋・結末。話者の意図や地域全体の思想、現代の信仰を示すものではない。',updates=['C-B12-010','C-B12-013'])
claim('C-B13-031',['Q24-04','Q24-05'],['S-B13-020'],
 '1975年学術全集注は「Хамелеон」の初出をОсколки1884年第36号9月8日p.4、副題Сценка・筆名А.Чехонтеとし、1886年『Пестрые рассказы』への収録では副題削除と小改訂があったと記す。',
 ['1975年第3巻p.550「ХАМЕЛЕОН」注、p.528略号'],
 '注釈の記述を確認した。1884年原誌画像そのもの、1886年版、日本語訳の比較ではない。注の日付を西暦の別暦へ換算しない。')
claim('C-B14-066',['Q25-01','Q25-02'],['S-B11-023','S-B11-027','S-B14-018','S-B11-008'],
 'ベロン本人の解剖記述の存在は1553年II.25へ遡れる。一方、Browneがどの版を直接又は間接に使ったかは、この対応文の発見だけでは確定しない。',
 ['Belon1553 II.25 f.100r–v','Belon1554 II.25 f.98r–v','Browne III.21のBelon言及（既存1646・1672版確認）'],
 'Browneの引用経路、Belonの解剖実施日・種・個体数は未解決。最初の観察者という優先権は主張しない。',
 '原資料と引用文を比較した判断',updates=['C-B14-038'])
claim('C-B15-095',['Q27-02','Q27-03','Q27-05'],['S-B15-009','S-B15-008','S-B15-027'],
 'Haxhiu2014の方法は56個体・6群をHoby2010既報へ明示的に結び、腸のビタミンD受容体とcalbindin-D28kの染色を扱う。別の独立した56個体として二重加算する根拠はない。',
 ['Haxhiu2014 Materials and methods: Experimental design、Immunohistochemistry、Immunohistochemical methods;Results;Discussion','Hoby2010 pp.1924–1926 Methods/Results；Table4 p.1927（Web本文抽出による位置、原PDF画像未確認。初稿固定後の部分再読）'],
 '個体ID・全採材日対応は未確認。6か月表現と2010年の早期終了記録の関係も未解決。染色は吸収量の直接測定でも、全種・生涯の健康効果でもない。',updates=['C-B15-042','C-B15-064'])
claim('C-B15-096',['Q26-03','Q26-05'],['S-B15-036'],
 'Darwin Core2012論文は出来事・場所・出現記録・同定・分類・測定・権利情報を分ける。日時、努力量、原写真、同定判断を結ぶ本稿の記録例は、この区別に既存野外研究の限界を加えた編集案である。',
 ['Defining Darwin Core、Figure2説明','既存P26-03–16,20–24の原資料対応'],
 '記録例そのものの効果検証はしていない。2012年文献を現在の全用語・全投稿規約として適用しない。','原資料に基づく編集上の提案')
claim('C-B16-035',['Q28-02'],['S-B16-001'],
 '比較表のYearは取引年、quantityは報告側別の数量。年・国・分類・対象物・単位・由来・目的等が同じ発送をまとめるため一行は一匹や一発送ではない。SourceとPurposeは由来と取引目的を表し、Table A1.1では（再）輸出側報告に基づく欄とされる。',
 ['§3.1 pp.8–9','§4.2 pp.13–14','Annex1 Table A1.1 p.16','Annex3 p.19'],
 '報告欄の意味の説明であり、個体の履歴や取引目的が現物監査で確証されたことではない。実数系列は締切版不一致のため不採用。',updates=['C-B16-010'])
claim('C-B16-036',['Q28-02'],['S-B16-001'],
 '2022年第9版Annex2はNARを標本数とし、単位空欄も数と扱う。note13は2021年5月の報告様式改訂より前のno.／空欄がデータ上空欄となったため、分析で空欄とNARを両方考慮するよう説明する。',
 ['Annex2 Table A2.2・note13 p.18','Annex2 term LIV p.17','Annex1 p.16'],
 '対象物欄を同時に確認する。標本数をすべて生体個体数にしない。数量欄の空欄をゼロとする話とは別。',updates=['C-B16-012','C-B16-033'])
claim('C-B16-037',['Q28-02','Q28-03'],['S-B16-001'],
 '年次報告の遅延、許可発行と実取引、年をまたぐ発送、分類・対象物・単位等の不一致を公式手引きが説明する。原産国空欄には直接輸出だけでなく原産国未報告も含まれるため、直接輸出確定群と扱わない。',
 ['§1.2–1.3 pp.2–3','§4.2 pp.14–15','Table A1.1 p.16'],
 '不一致原因の一般的候補であり、ある数量差の原因が特定できたのではない。再輸出を合算して固有個体数を推定しない。')
claim('C-B16-038',['Q28-01','Q28-02','Q28-04'],['S-B16-008','S-B16-001'],
 '決議10.16 Rev.CoP19 ¶2は管理された環境での生産と親の交配等、繁殖群の適法取得・種の野生での存続を損なわない取得・維持方法・F2生産実績又は実証された能力を条件とする。野生からの追加には適法性、野生での種の存続への非有害性と認められた例外目的の条件がある。Cを個体のF2、Fを個体のF1だけに置き換えられない。',
 ['Conf.10.16 Rev.CoP19 pp.1–2 ¶1–2','Guide version9 Annex3 p.19 C/F'],
 'Fの定義はF1以降を含む。C/Fは個別施設・個体の適法性や野生採集削減をこの文書だけで実証する記号ではない。',updates=['C-B16-019'])
claim('C-B17-036',['Q29-02','Q29-05'],['S-B17-016'],
 '2009年Oahuの採集計12個体を扱う胃内容物研究は、導入個体群が在来の陸貝・昆虫を食べた直接証拠を示す。希少陸貝調査中の偶発発見に、後のカメレオン探索が続く標本であり、島全体の無作為標本ではない。',
 ['MethodsとResults PDF2','Discussion PDF3–5'],
 '食べたことと在来獲物の減少率・絶滅寄与は別。A.mustelina4対1+2の不一致を保留。原産地個体群の保全評価を導入先へ移さない。',updates=['C-B17-016'])

patches=[]
def replace(old_id, text, qids, cids=None, sids=None, access_ids=None, reason='原資料と説明の範囲を合わせる。'):
    base=old[old_id]
    chapter=base['chapter_id']
    suffix=re.search(r'(\d+)$',old_id).group(1).zfill(3)
    pid=f'HH-{chapter}-P{suffix}'
    p={'paragraph_id':pid,'chapter_id':chapter,'section':base.get('section',''),
       'text':text,'text_sha256':hashlib.sha256(text.encode()).hexdigest(),
       'body_characters_excluding_whitespace':len(re.sub(r'\s','',text)),
       'replaces_paragraph_id':old_id,'replaces_text_sha256':base.get('text_sha256',hashlib.sha256(base['text'].encode()).hexdigest()),
       'previous_text':base['text'],'question_ids':qids,'claim_ids':cids or base['claim_ids'],
       'source_ids':sids or base['source_ids'],'source_access_ids':access_ids or [],
       'change_reason':reason,'scientific_acceptance_completed':False,'whole_chapter_accepted':False,
       'source_locations':[], 'claim_record_paths':[],
       'editorial_scope':'該当段落の置換。章全体の新稿や全面原著再読ではない。'}
    for cid in p['claim_ids']:
        c=next((x for x in claims if x['id']==cid),None)
        if c:
            p['claim_record_paths'].append(REL+'/records.json')
            for loc in c['exact_locations']:
                p['source_locations'].append({'claim_id':cid,'source_ids':c['sources'],'locator':loc,
                   'source_record_path':REL+'/records.json','current_pass':'source-access.jsonの対応範囲を確認。'})
        else:
            p['claim_record_paths'] += base.get('claim_record_paths',[])
            pool=[base]+[z for z in old.values() if z['chapter_id']==chapter and z['paragraph_id']!=old_id]
            locations=next(([z for z in other.get('source_locations',[]) if z.get('claim_id')==cid]
                            for other in pool if any(z.get('claim_id')==cid for z in other.get('source_locations',[]))),[])
            batch_dir=ROOT/'research/batches'/cid.split('-')[1]
            canonical_paths=[batch_dir/'claims.json']+sorted((batch_dir/'followups').glob('*/claims.json'))
            for canonical_path in canonical_paths:
                if not canonical_path.exists():
                    continue
                canonical=json.loads(canonical_path.read_text())
                canonical=canonical if isinstance(canonical,list) else canonical.get('claims',[])
                inherited=next((z for z in canonical if z.get('id',z.get('claim_id'))==cid),None)
                if inherited:
                    p['claim_record_paths'].append(str(canonical_path.relative_to(ROOT)))
                    if not locations:
                        locations=[{'claim_id':cid,'source_ids':inherited.get('sources',inherited.get('source_ids',[])),
                                    'locator':loc,'source_record_path':str(canonical_path.relative_to(ROOT)),
                                    'current_pass':'既存確認範囲を継承。今回の原著再読とはしない。'}
                                   for loc in inherited.get('exact_locations',[])]
                    break
            p['source_locations'] += locations
            for other in pool:
                p['claim_record_paths'] += [z['record_path'] for z in other.get('inherited_claim_records',[])
                                            if z.get('claim_id')==cid]
    p['claim_record_paths']=list(dict.fromkeys(p['claim_record_paths']))
    patches.append(p)

replace('CH21-P022',
 'では、古代のカメレオンは現在のどの種だったのだろう。目を覆う皮膚、二つに分かれて枝をつかむ足、巻く尾を合わせた記述は、現在のカメレオン科と対応を考える手掛かりになる。ただし、科に似た特徴がそろうことと、一種まで決まることは違う。照合できる標本、詳しい採集地、似た種を区別する特徴が足りないため、地中海やエジプトという広い地域名だけで現在の一種へ割り当てない。名称だけでなく、その文章がどの体や暮らしを述べるかを合わせて読む。本書は古代の記述に個別の種番号を付けず、現代の研究対象と区別する。',
 ['Q21-05'],cids=['C-B11-012'],reason='既存根拠の範囲内で、科と種の同定の確かさと必要な情報を順序立てて説明。')
replace('CH22-P012',
 '版の違いは、文章にも残る。1553年パリのコロゼ本では、第34章は舌で虫を捕らえる説明で終わる。これに対し、1555年アントウェルペンのステールシウス本では、その後に、舌、胃、腸があるのに食物が不要なのは不合理だという趣旨の文がある。今回は二つの刊本画像で、この差を確認できた。ただし、1554年や別の1555年版の同章はそろっておらず、この文が最初に加わった年や理由はまだわからない。電子抜粋に付いた1555年という年だけで、同年のすべての版や1553年初版に同じ文があるとは考えない。',
 ['Q22-03','Q22-04'],['C-B11-051'],['S-B11-023','S-B11-026'],['SA-HH-001','SA-HH-002'],
 '未取得だった1555年原刊を確認したため、二版の具体的差へ更新。')
replace('CH22-P014',
 '胃の中の餌については、舌を扱う第34章とは別の場所に記述があった。1553年本の第2巻第25章、100丁の表裏で、ベロンはロゼッタ付近のカメレオンが虫を食べ、解剖したときに胃の中で虫を見つけたと、自分の経験として記す。1554年本の98丁にも同じ趣旨の文がある。ただし、何匹をいつ解剖したかは示されていない。その後には、カメレオンは長く食べずに生きるという説明と、ヘビを十か月飼った経験が続く。虫の発見と、この別の動物からの類推は分けて読む必要がある。ブラウンが使った版や引用の経路までは、この対応文だけで確定できない。',
 ['Q22-04'],['C-B11-052','C-B14-066'],['S-B11-023','S-B11-027','S-B14-018','S-B11-008'],['SA-HH-001','SA-HH-003'],
 '胃内容物の原記述を新たに発見。未確認だった範囲を狭め、個体数・引用経路の保留を残す。')
replace('R2-CH23-P009',
 'ルネルの1910年第2部には、同じフランス語題「Le Sanglier et le Caméléon」の129話と148話がある。見出しによると、129話はMerinaの寓話で、Tananarive地方のTananariveで採録された。148話はBetsimisarakaの寓話で、Tamatave地方のSoanieranaで採録されたとされ、129話の異話であるとも明記される。同じ題でも、採録地と資料上の集団名が異なる二つの話として読み進める必要がある。',
 ['Q23-02','Q23-04'],['C-B12-008','C-B12-011'],['S-B12-002'],['SA-HH-004'],
 '存在しない比較表への参照を除き、原刊見出し画像で再確認した採録地と資料上の集団名を本文へ戻す。既存の主張番号を再使用。')
replace('R2-CH23-P010',
 'ここに挙げた地域・集団名は、1910年の刊本が付けた記載である。各地域の全住民がこの筋を共有した、現在も同じように信じている、という意味ではない。sanglierを現代の特定種へ結び付ける同定もしていない。129話の殺害までの展開を148話へ足したり、尾につかまる場面を129話へ移したりすると、実際にはない合成した話になる。',
 ['Q23-02'],access_ids=['SA-HH-004'],
 reason='前段落の修正に合わせ、存在しない表への参照を除く。二話を合成しないという既存の限定は保つ。')
replace('R2-CH23-P014',
 '129話では、カメレオンが相手の背に飛び乗り、到着すると草へ降りて、相手より前にいると告げる。再び同じ手を使うと、刊本ではいつも先着したと語られる。148話では、相手の尾につかまり、到着すると地面に降りる。競走を繰り返しても同時に着く。小さい側が大きい側の移動を利用する点は似ているが、利用する場所と勝敗の見せ方は違う。ここまでが競走の場面で、その後の結末も同じではない。',
 ['Q23-02','Q23-05'],['C-B12-009','C-B12-012'],['S-B12-002'],['SA-HH-004'],
 'v0.2固定後の自己点検。話番号と動作の対応を明記し、競走場面の終わりを物語全体の結末と呼ばない。')
replace('R2-CH23-P015',
 '結末をたどると、二つの話の違いはさらに明らかになる。129話では、カメレオンが助けを頼んだ動物たちの鳴き声に相手が逃げ惑い、最後には人と犬に殺される。刊本は、小さなカメレオンの知恵が大きな相手を負かした、と結ぶ。148話では、競走で再び同時に着いたあと、相手がカメレオンの力を認めて終わる。前者の殺害や、刊本が言い添える教訓を後者へ足すことはできない。ここで比べているのは1910年のフランス語刊本に残った筋であり、語り手自身の意図や地域全体の考えまで確かめたものではない。',
 ['Q23-02','Q23-04','Q23-05'],['C-B12-027'],['S-B12-002'],['SA-HH-004'],
 '結末と刊本の教訓、現地話者の意図の違いを、2話の再読で具体化。')
replace('R2-CH24-P026',
 'チェーホフの「カメレオン」では、初出と後の本文を分ける手掛かりが増えた。1975年の学術全集の注は、初出を雑誌『オスコルキ』1884年第36号の4頁、誌面の日付を9月8日と記し、「寸景」という副題と「A・チェホンテ」という筆名を挙げる。また、1886年の作品集へ入れる際、副題を外し、小さな修正をしたと説明する。これは校訂者の調査を読んだ結果で、今回1884年の誌面画像を読めたわけではない。先に読んだ1983年全集に基づく電子本文や、書誌だけを確認した日本語訳を初出そのものとは扱わず、翻訳による人物像の違いはなお保留する。',
 ['Q24-04','Q24-05'],['C-B13-031','C-B13-017','C-B13-019'],['S-B13-020','S-B13-011','S-B13-012'],['SA-HH-005'],
 '学術校訂注の原誌・号・頁・筆名・改訂情報を追加し、原誌未取得との区別を明示。')
replace('R3-CH25-P004',
 'ベロンの食物の記述は、二つの章を分けると整理できる。1553年の旅行記の第2巻第25章には、解剖時に胃の中で虫を見つけたという本人の記述があり、第34章には舌で虫を捕らえる説明がある。1554年本の第25章でも前者を確認した。いっぽう、消化器官があるのに食物が不要なら不合理だという第34章の結びは、1553年コロゼ本にはなく、1555年ステールシウス本にはある。解剖の記録と、器官の働きから考える議論は同じ根拠ではない。ブラウンがベロンに結び付けた胃内容物の話は原著へたどれたが、ブラウンの参照版や孫引きの有無、解剖した個体数はまだわからない。',
 ['Q25-01','Q25-02'],['C-B11-051','C-B11-052','C-B14-066'],['S-B11-023','S-B11-026','S-B11-027','S-B14-018','S-B11-008'],['SA-HH-001','SA-HH-002','SA-HH-003'],
 'CH22と同じ版・章・観察者の区別を反映。前回の胃内容物未確認を更新。')
replace('P26-24',
 '例えば、夜の探索で側面写真を撮り、種群まではわかったが一種に決められなかった場合を考えよう。日時と時間帯、天候、調べた経路と人数・時間を写真に結び付け、休息中だったか、近づいて反応が変わったかを残す。位置には測定方法と精度、同定には判断者・日付・根拠となる特徴を添え、種番号が空欄になる理由も書く。公開位置を粗くする場合も、元の測定誤差と、公開のために粗くした範囲を分ける。これは本章の編集した記録例であり、すべての誤差を除くと実証された様式ではない。それでも、後で別の人が判断し直すために必要な条件を、種名だけの記録より多く残せる。',
 ['Q26-02','Q26-03','Q26-05'],['C-B15-096','C-B15-053','C-B15-057','C-B15-059','C-B15-060'],
 ['S-B15-036']+old['P26-24']['source_ids'],['SA-HH-007'],
 '本文が述べた方法の違いを一つの仮想観察例へまとめ、再検討に必要な欄の説明を補う。')
replace('CH27-P013',
 '2014年の関連論文では、腸の組織を染めて、ビタミンDに反応する受容体と、カルシウムの扱いに関わるたんぱく質の分布を調べた。方法には56個体・6群とあり、その飼育条件を2010年論文に記載済みとしている。この結び付きがあるため、二つの論文を独立した計112個体の実験とは数えない。ただし、全個体の番号や組織を採った日まで対応を確認できたわけではない。染色で見える分布も、生きた個体が餌から吸収したカルシウムの量そのものではない。骨や血液の検査とは測る対象が異なり、この結果だけで生涯の健康や他種に必要な条件を決めることもできない。',
 ['Q27-02','Q27-03','Q27-05'],['C-B15-095'],['S-B15-009','S-B15-008','S-B15-027'],['SA-HH-006','SA-HH-011'],
 '方法節のHoby2010への明示的参照と測定対象を追記。個体数と長期効果の外挿を抑える。')
replace('R2-CH28-P009',
 '各国の年次報告を集めたCITES Trade Databaseを読むときは、数量の前に欄の意味を確かめる。年は報告書の発行年ではなく、取引が起きた年である。由来の欄は野生採集や飼育繁殖などの区別、目的の欄は商業、動物園、個人用など、その取引について報告された目的を表す。商業という記号だけで小売店に売れた数とは決まらない。同じ年、分類名、輸出入国、原産国、対象物、単位、由来、目的などをそろえて、両報告側の数量を並べるのが比較表である。同じ条件の複数の発送がまとまるので、一行を一匹や一回の発送と読まない。',
 ['Q28-02'],['C-B16-035'],['S-B16-001'],['SA-HH-008'],
 '正式質問の年・由来・目的の意味が省略されていたため、公式手引きの欄定義に沿って説明。')
replace('R2-CH28-P011',
 '対象物と単位は組にして読む。2022年の公式手引きでは、生体をLIV、標本の数をNARとし、単位の空欄も数として扱う。2021年5月の報告様式改訂より前には、数を表す表記や単位の無記入がデータ上の空欄になったという経緯も説明されている。これは取引年を2021年で分ける指示ではない。ただし、標本数には生体以外もあるため、空欄やNARだけを選んですべてを生きたカメレオンの個体数にはできない。生体を数えるなら対象物も生体にそろえ、重量の単位を混ぜない。また、単位欄の空欄の意味がわかることと、数量欄の空欄をゼロで埋めてよいことは別である。元の欄を保ち、どの条件を合わせたかを記録する。',
 ['Q28-02'],['C-B16-036'],['S-B16-001'],['SA-HH-008'],
 '単位空欄・NAR・対象物LIVの関係を明記し、数量欠測との混同を防ぐ。')
replace('R2-CH28-P022',
 '繁殖由来のCとFは、世代数だけでは分けられない。締切前の決議10.16の第19回締約国会議改訂版は、管理された環境で生まれ、親の交配もそこで行われることに加え、繁殖群を適法に、種の野生での存続を損なわない形で得ることや、繁殖群を維持する方法などを条件にする。野生からの補充も、適法で野生の種の存続を損なわず、認められた例外に限られる。二代目以降を生産した実績、または安定して生産できることが示された管理も求めるが、これは取引される一匹が必ず二代目だという条件ではない。公式手引きのFには、こうした定義を満たさない飼育下生まれの一代目以降が含まれる。記号を読むだけで、個別の施設や動物がこれらの条件を満たすと確かめられるわけではない。',
 ['Q28-01','Q28-02','Q28-04'],['C-B16-038'],['S-B16-008','S-B16-001'],['SA-HH-008','SA-HH-009'],
 '検索抜粋のみだった決議の原文を再取得。個体の世代と繁殖群の条件を具体的に区別。')
replace('R2-CH28-P025',
 old['R2-CH28-P025']['text'].replace('この表は', 'ここで説明した由来区分は', 1),
 ['Q28-04'],reason='別担当再確認HH-ME-R07を採用。存在しない表への参照を実在する由来区分の説明へ直す。科学的主張・出典は継承する。')
replace('R2-CH29-P013',
 '人に運ばれた場所では、カメレオンが他の生物へ与える影響も保全の対象になる。2009年にハワイのOahuで計12個体を採集した研究は、胃の内容を調べ、在来の陸貝や昆虫を食べた証拠を得た。最初は希少な陸貝を探している途中に見つかり、その後はカメレオンを探す調査が続いた。島全体から無作為に選んだ標本ではなく、全12個体が同じ獲物を食べたという意味でもない。固定分類ではTrioceros jacksoniiで、原著の旧属名Chamaeleo jacksoniiと同じ対象に対応させる。この研究が直接示すのは移入先での摂食であり、獲物の減少率や絶滅への寄与ではない。原産地でのこの種の保全評価とも分ける。',
 ['Q29-02','Q29-05'],['C-B17-036'],['S-B17-016'],['SA-HH-010'],
 '捕食研究の採集対象と調査方法を追加。原産地と移入先、標本数と被食個数を区別。')

review_path='research/batches/B19/followups/2026-11-23-mechanisms-evolution/reviews/history-human-v0.3-recheck.json'
review_hash='623f94c89b3238efc50a186b377041d54dc9e90d2eb9dd6ada76b882a2a812ce'
for a in access:
    a['independent_review']={'status':'v0.3の指定範囲は別担当再確認済み。v0.4の位置/参照修正の差分確認待ち。',
      'reviewer':'/root/mechanisms_evolution','review_path':review_path,'review_sha256':review_hash,
      'scope':'初稿レビューとv0.3再確認票が明示する部分再読の範囲。資料全体の独立通読を意味しない。',
      'human_peer_review':False,'v03_recheck_completed':True,'v04_delta_recheck_completed':False}
for c in claims:
    c['source_recheck']='作成者の原資料確認と、v0.3本文への別担当再確認。原資料の独立再読範囲はレビュー票に限定する。'
    c['independent_review']={'status':'本主張を用いたv0.3段落への別担当再確認済み。v0.4差分は確認待ち。',
      'reviewer':'/root/mechanisms_evolution','review_path':review_path,'review_sha256':review_hash,
      'human_peer_review':False,'v03_recheck_completed':True,'v04_delta_recheck_completed':False}

for ch in sorted({p['chapter_id'] for p in patches}):
    ps=[p for p in patches if p['chapter_id']==ch]
    txt=f'# {ch} 本文改訂（2026年11月23日）\n\n'
    txt+='現行統合本文に対する置換段落。置換元・根拠・閲覧範囲は paragraph-map.json と source-access.json に保存する。\n\n'
    for p in ps:
        txt+=f'## {p["paragraph_id"]}（{p["replaces_paragraph_id"]} を置換）\n\n{p["text"]}\n\n'
        txt+='根拠：'+', '.join(p['claim_ids'])+'。資料：'+', '.join(dict.fromkeys(p['source_ids']))+'。\n\n'
    (OUT/'chapters'/f'{ch}.md').write_text(txt)
    for p in ps:
        p['manuscript_path']=REL+'/chapters/'+ch+'.md'
        p['manuscript_sha256']=digest(OUT/'chapters'/f'{ch}.md')

dump('paragraph-map.json',{'schema_version':1,'version':'v0.4-reviewed','base_paragraph_map':str((BASE/'paragraph-map.json').relative_to(ROOT)),
 'base_paragraph_map_sha256':digest(BASE/'paragraph-map.json'),'scope':'CH21–29の個別段落置換。未変更段落は正本を継承。',
 'newly_written_paragraphs':len(patches),'paragraphs':patches})
dump('source-access.json',{'schema_version':1,'version':'v0.4-reviewed','date_checked':DATE,'checked_utc_date':UTC_DATE,
 'edition_cutoff':CUTOFF,'all_chapter_primary_sources_reread':False,
 'scope_note':'担当9章の本文は全段落を点検した。原資料の今回の確認は下記11件の明示範囲のみ。SA-HH-011は初稿固定後の追加確認。全原著の全面再読ではない。',
 'sources':access,'access_attempts':attempts,'third_party_fulltexts_in_repository':False})

searches=[]
def search(lid,qids,query,result,sids,urls,next_step):
    searches.append({'id':lid,'date':DATE,'utc_date':UTC_DATE,'timezone':'Asia/Tokyo',
      'method':'Web検索・公開原資料の取得／該当箇所閲読','query':query,'q_ids':qids,
      'sources':sids,'urls':urls,'result':result,'limitations':'記載した取得・閲読範囲のみ。未取得資料を読了としない。','next':next_step})
search('L-B11-036',['Q22-03','Q22-04','Q25-01'],'Belon Observations1555 original edition Jean Steelsius',
 '1555年Anvers本の標題紙とII.34を取得。1553年Getty本の章末と画像照合。',
 ['S-B11-023','S-B11-026'],[access[0]['url'],access[1]['url']],
 '1554年II.34の完本、1555年Paris本、電子抜粋の底本を照合。')
search('L-B11-037',['Q22-04','Q25-01','Q25-02'],'Belon1554 98 estomach anatomie; archive creator Belon year1554',
 '2019年Malpartida論文の引用を探索の手掛かりとし、1554年II.25 f.98rと1553年II.25 f.100r–vの原画像で胃内容物の記述を確認した。',
 ['S-B11-023','S-B11-027'],[access[0]['url'],access[2]['url']],
 'Browne参照版の特定。先行研究の引用だけで根拠を済ませない。')
search('L-B12-016',['Q23-02','Q23-04','Q23-05'],'Renel1910 Contes Madagascar II CXXIX CXLVIII; 現地語資料',
 '129・148話を全文再読、結末画像を確認。現地語追加候補は今回採用に至らず。',
 ['S-B12-002','S-B12-005','S-B12-006'],[access[3]['url']],
 '語り手・採録年月・原語原帳。2016Jinghpawの再取得失敗は別に保持。')
search('L-B13-025',['Q24-04','Q24-05'],'Чехов Хамелеон Осколки1884 36 оригинал ФЭБ1975',
 '原誌複製の候補を発見したがp.4未閲読。1975年学術全集の該当注を取得。',
 ['S-B13-020'],[access[4]['url'],attempts[0]['url']],
 '原誌p.4、1886作品集、訳文を実際に照合。')
search('L-B15-063',['Q27-02','Q27-03','Q27-05'],'Haxhiu2014 PMC4280901 fullTextXML Hoby2010',
 '56個体・6群・既報参照・染色測定を再確認。採材年月・個体対応は未確定。',
 ['S-B15-009'],[access[5]['url']], '個体IDと終了時点をHoby2010原表・補足と対応。')
search('L-B15-064',['Q26-03','Q26-05'],'Darwin Core2012 定義 categories record-level',
 '2012年原論文の区分を再読し、観察例を編集。新しい効果試験は追加していない。',
 ['S-B15-036'],[access[6]['url']], '場所ごとの公開・許可条件は個別資料で確認。')
search('L-B15-065',['Q27-02','Q27-03','Q27-05'],'Hoby2010 10.3945/jn.110.120998 euthanized early 56 hatchlings',
 '初稿固定後に著者公開本文の終了基準とNo10/10・UV6/10の予定前終了を部分再読。出版社直本文は403。2014年の個体・採材日対応は解けない。',
 ['S-B15-008','S-B15-027'],[access[10]['url'],'https://jn.nutrition.org/article/S0022-3166%2822%2907132-2/fulltext'],
 '全個体IDと標本採取時点を両論文の補足・原記録で照合する。')
search('L-B16-025',['Q28-02','Q28-03'],'CITES Trade Database Guide Version9 Annex1 Annex2 unit blank NAR origin',
 '公式PDF本文・表を再取得。6つの欄の定義、空欄・再輸出・報告側の説明を確認。',
 ['S-B16-001'],[access[7]['url']], '数量を採用する前に締切時点のデータ版と国別提出履歴をそろえる。')
search('L-B16-026',['Q28-01','Q28-02','Q28-04'],'CITES Conf10.16 RevCoP19 ECOLEX InforMEA',
 'CITES直PDFの失敗を経て、InforMEA掲載の2頁原文を全文テキストで取得。世代と繁殖群条件を確認。',
 ['S-B16-008'],[access[8]['url'],'https://www.ecolex.org/details/decision/specimens-of-animal-species-bred-in-captivity-ecb02662-4d50-4f4a-b815-938e2642247a/'],
 '個別施設や動物の合法性を論じるには別途個票が必要。')
search('L-B17-023',['Q29-02','Q29-05'],'A reptilian smoking gun Holland2009 2010 fulltext',
 '出版社要旨、著者公開本文、Hawaii大学公開PDFを取得。12個体のMethods/Resultsと数値不一致を再確認。',
 ['S-B17-016'],[access[9]['url']], '被食個数の訂正、獲物個体群影響の後続研究。')
search('L-B17-024',['Q29-01','Q29-03'],'Calumma tarzan IUCN2025 assessment Green Status supplementary',
 '公式補足URLは403。2025-1変更表の確認を原評価全文へ格上げしない。',
 ['S-B17-018'],[attempts[1]['url']], '正式評価・補足の適法な公開版を取得し、評価年月と判定根拠を確認。')

unresolved=[
 {'id':'U-B11-021','q_ids':['Q22-03','Q22-04','Q25-01','Q25-02'],'sources':['S-B11-023','S-B11-026','S-B11-027','S-B11-008','S-B14-018'],
  'topic':'ベロン刊本の改訂順とBrowne引用の経路','status':'一部進展・未解決','closed':False,
  'resolved_scope':'胃内容物の原記述を1553年II.25で確認。1553年と1555年Anvers本のII.34章末差を確認。',
  'remaining':'Browneの参照版・直接引用か孫引きか、1554年II.34完本、1555年Paris本、文の初出。個体数・実施日時・現代種は未確定。',
  'next':'欠葉のない1554年本と1555年Paris本を比較し、Browneの周辺注・蔵書記録・引用系列を確認。',
  'related_existing_ids':['U-B11-018','U-B11-020','U-B14-002'],'owner':'B11','date_updated':DATE},
 {'id':'U-B15-032','q_ids':['Q27-02','Q27-03','Q27-05'],'sources':['S-B15-009','S-B15-027'],
  'topic':'2010/2014研究の個体対応と採材時点','status':'確認待ち','closed':False,
  'resolved_scope':'2014Methodsが56個体・6群をHoby2010既報に結び付ける点は確認。初稿固定後にHoby2010の予定前終了（No10/10、UV6/10）を公開原著テキストで部分再読した。',
  'remaining':'2014の全個体6か月という表現と、2010で既存確認された群別早期終了の記述の関係。個体IDと標本採取日をそろえていない。',
  'next':'Hoby2010原誌Methods/Resultsと両論文補足・個体対応表を確認。矛盾が解けるまで全員6か月完遂と書かない。',
  'related_existing_ids':['U-B15-022'],'owner':'B15','date_updated':DATE}
]
updates=[
 {'existing_id':'U-B11-018','candidate_status':'一部進展・未解決','resolved_scope':'1555年Anvers原刊II.34画像を確認。1553年Getty本との末尾異同を確認。','remaining_id':'U-B11-021','closed':False},
 {'existing_id':'U-B11-020','candidate_status':'原記述所在は解消・引用経路は継続','resolved_scope':'1553年II.25 f.100r–v、1554年II.25 f.98r–vに本人の胃内容物記述を確認。','remaining_id':'U-B11-021','closed':False},
 {'existing_id':'U-B14-002','candidate_status':'一部進展・未解決','resolved_scope':'Belonの胃内容物原記述とBrowne言及を区別できた。参照版・引用経路は未確定。','remaining_id':'U-B11-021','closed':False},
 {'existing_id':'U-B15-022','candidate_status':'一部進展・未解決','resolved_scope':'2014原著MethodsのHoby2010参照を再確認。','remaining_id':'U-B15-032','closed':False},
 {'existing_id':'U-B16-006','candidate_status':'定義原文の取得は前進・個票は未解決','resolved_scope':'決議10.16 Rev.CoP19本文2頁を取得。C/FとF1/F2を区別。','closed':False},
 {'existing_id':'U-B16-011','candidate_status':'一部進展・未解決','resolved_scope':'決議10.16の原文を確認。取引データの締切版・日本国内制度の全履歴は別に保留。','closed':False},
 {'existing_id':'U-B17-012','candidate_status':'再確認・継続','resolved_scope':'Hawaii大学原著PDFを再取得し12個体の方法・捕食証拠を確認。A.mustelina4対1+2は残る。','closed':False}
]
dump('records.json',{'schema_version':1,'batch':'B19','followup':'2026-11-23-history-human','version':'v0.4-reviewed',
 'base_commit':'1b91d3ebfc904563159bce564c10bdd705fd7035','research_date':DATE,'checked_utc_date':UTC_DATE,'timezone':'Asia/Tokyo',
 'edition_cutoff':CUTOFF,'taxonomy_baseline':{'species':241,'genera':12,'range':'T0001–T0241','modified':False},
 'scope':'CH21–29正式45問の本文十分性点検と、優先した原資料の実調査・個別段落改訂。',
 'new_sources':new_sources,'new_claims':claims,'new_searches':searches,'new_unresolved':unresolved,'issue_updates':updates,
 'new_figures':[],'new_history_records':[],'question_updates':[],
 'source_access_updates':access,'closed_issue_ids':[],
 'independent_studies_added':0,'independent_study_note':'追加した刊本・校訂注や同じ研究の再取得を、新しい独立実験数に加えない。',
 'scientific_completion':False,'whole_chapter_accepted':False,'review_stage':'v0.3別担当再確認を反映。軽微な出典位置/参照修正のv0.4差分確認待ち。',
 'source_storage_policy':'第三者PDF・画像・全文はscratchのみ。repoには自作本文、書誌、確認範囲、ハッシュを保存。',
 'id_allocation':{'registered_max_before':{'B11':{'S':25,'C':50,'L':35,'U':20},'B12':{'S':7,'C':26,'L':15,'U':14},'B13':{'S':19,'C':30,'L':24,'U':12},'B14':{'S':26,'C':65,'L':41,'U':24},'B15':{'S':38,'C':94,'L':62,'U':31},'B16':{'S':26,'C':34,'L':24,'U':11},'B17':{'S':19,'C':35,'L':22,'U':15}},
 'method':'実登録id/source_id/claim_id/search_id/issue_idを全researchで再計数。draftsとnext_ids予約値を除く。既存同一資料は再利用。'},
 'counts':{'new_sources':len(new_sources),'new_claims':len(claims),'new_searches':len(searches),'new_unresolved':len(unresolved),'replacement_paragraphs':len(patches)}})

print(json.dumps({'out':str(OUT),'paragraphs':len(patches),'sources':len(new_sources),'claims':len(claims)},ensure_ascii=False))
