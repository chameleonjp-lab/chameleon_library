#!/usr/bin/env python3
"""Verify B01 deliverable integrity, not the truth of every scientific result."""
from pathlib import Path
import json, re, hashlib, collections, datetime, sys

ROOT=Path(__file__).resolve().parent
checks=[]
def load(name):return json.loads((ROOT/name).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,passed,details=None):
    checks.append({'check':name,'passed':bool(passed),'details':details})
def ids(rows,key,prefix):
    values=[r[key] for r in rows]
    check(prefix+' unique',len(values)==len(set(values)),len(values))
    check(prefix+' consecutive',values==[f'{prefix}{i:03d}' for i in range(1,len(values)+1)])
    return set(values)

errors=[]
for p in ROOT.rglob('*.json'):
    try:json.loads(p.read_text())
    except Exception as e:errors.append({'file':str(p.relative_to(ROOT)),'error':str(e)})
check('all JSON parse',not errors,errors)
S=load('sources.json');C=load('claims.json');Q=load('questions.json');U=load('unresolved.json');L=load('search-log.json')
sid=ids(S,'source_id','S-B01-');cid=ids(C,'claim_id','C-B01-');uid=ids(U,'unresolved_id','U-B01-');ids(L,'search_id','L-B01-')
qid={f'Q{ch:02d}-{i:02d}' for ch in [3,4,5] for i in range(1,6)}
check('exact 15 questions',{q['question_id'] for q in Q}==qid and len(Q)==15)
statuses={'未着手','調査中','回答あり','限定的回答','調べても不明','確認待ち'}
check('valid question states',all(q['status'] in statuses for q in Q))
check('every Q linked to claims',all(q['claim_ids'] and set(q['claim_ids'])<=cid for q in Q))
check('every Q source refs valid',all(set(q['source_ids'])<=sid for q in Q))
check('every Q unresolved refs valid',all(set(q['unresolved_ids'])<=uid for q in Q))
check('each claim has a Q',all(c['q_ids'] and set(c['q_ids'])<=qid for c in C))
check('claim source refs valid',all(c['evidence'] and all(e['source_id'] in sid and e['locator'] for e in c['evidence']) for c in C))
check('claim states valid',all(c['evidence_status'] in ['裏付けあり','条件付き','見解が分かれる','不明'] for c in C))
check('claim importance and conditions present',all(c['importance'] in ['重要','補足'] and c['importance_reason'] and c['conditions'] for c in C))
check('sources bibliographic minimum',all(s['title'] and s['authors'] and s['urls'] and s['locations_read'] and s['date_checked'] and s['decisions'] for s in S))
check('sources access level explicit',all(s['read_scope'] in ['全文の該当箇所','一部','要旨','書誌','書誌のみ','入手不能'] for s in S))
check('issues have Q owner action',all(u['q_ids'] and set(u['q_ids'])<=qid and u['owner_next'] and u['next_action'] for u in U))

taxa=load('data/b00-fixed-taxon-index.json')['records'];tids={t['taxon_id'] for t in taxa}
expected_tids={f'T{i:04d}' for i in range(1,242)}
check('B00 fixed 241 T IDs',len(taxa)==241 and tids==expected_tids)
genus_counts=dict(collections.Counter(t['genus'] for t in taxa))
expected_genus={'Archaius':1,'Bradypodion':20,'Brookesia':32,'Calumma':45,'Chamaeleo':14,'Furcifer':24,'Kinyongia':23,'Nadzikambia':6,'Palleon':2,'Rhampholeon':30,'Rieppeleon':3,'Trioceros':41}
check('B00 fixed 12 genera',genus_counts==expected_genus,genus_counts)
check('claim taxon refs valid',all(set(c['taxon_ids'])<=tids for c in C))
concepts=load('data/taxon-concept-links.json')
check('historical concepts preserve T IDs',all(set(x['related_taxon_ids'])<=tids and not x['new_project_taxon_id_allocated'] for x in concepts))
reg=load('data/regional-coding.json')
reg_ids={x['taxon_id'] for x in reg['records']}
check('regional coding 241 records',len(reg['records'])==241 and reg_ids==tids)
check('regional set counts',all(x['count']==len(set(x['taxon_ids'])) and set(x['taxon_ids'])<=tids for x in reg['summary']))
check('no invented endemic counts',all(x.get('endemic_count') is None for x in reg['summary']))
sdm=load('data/sdm-data-audit.json')
check('SDM 6915 rows / 134 labels / tree tips',sdm['data_rows']==6915 and sdm['species_labels']==134 and sdm['phylogeny_tip_count']==134 and sdm['tree_and_occurrence_name_sets_equal'])
check('SDM observation categories sum',sdm['basisOfRecord_counts']=={'HUMAN_OBSERVATION':6757,'MACHINE_OBSERVATION':152,'MATERIAL_CITATION':6} and sum(sdm['basisOfRecord_counts'].values())==sdm['data_rows'])
check('SDM crosswalk valid',len(sdm['crosswalk'])==134 and all(x['lexical_match_taxon_id'] in tids for x in sdm['crosswalk']))
fos=load('data/fossil-records.json')['records']
check('fossils not counted as extant',all(x.get('count_in_b00_extant_241') is False for x in fos),len(fos))
check('fossil IDs unique',len({x['fossil_id'] for x in fos})==len(fos))

initial=load('reviews/initial-manifest.json')
snapshot_mismatch=[]
for f in initial['files']:
    p=ROOT/'reviews/initial'/f['path']
    if not p.exists() or sha(p)!=f['sha256']:snapshot_mismatch.append(f['path'])
check('initial snapshot unchanged',not snapshot_mismatch,snapshot_mismatch)
check('initial report unchanged',sha(ROOT/'reviews/initial-report.md')=='ac46349a00e3970678d80cb68dffe9dc4631dcabeb9fb65af532954a3bc8d42d')
initial_alias=load('reviews/initial-id-aliases.json');alias=load('id-aliases.json')
changed_alias=[k for k,v in initial_alias.items() if k in alias and alias[k]!=v]
check('first-draft S/C identifiers preserved',not [k for k in changed_alias if initial_alias[k].startswith(('S-B01-','C-B01-'))],changed_alias)
review=load('review.json')
check('all claims independently cross-reviewed',review['matched_claim_reviews']==len(C),{'matched':review['matched_claim_reviews'],'claims':len(C)})
check('review does not imply all original analyses reproduced',review['original_analyses_reproduced'] is False and review['review_means_all_sources_verified'] is False)

st=load('project-state.json')
check('cutoff and taxonomy preserved',st['book_provisional_cutoff']=='2026-11-20' and st['accepted_species']==241 and st['genera']==12 and st['b00_changed'] is False and not st['sources_after_cutoff_adopted'])
check('counts match state',st['counts']['source_records']==len(S) and st['counts']['claim_records']==len(C) and st['counts']['search_record_groups']==len(L) and st['counts']['unresolved_records']==len(U))
check('resume IDs correct',st['next_source_id']==f'S-B01-{len(S)+1:03d}' and st['next_claim_id']==f'C-B01-{len(C)+1:03d}')
report=(ROOT/'01-report.md').read_text()
check('report contains all Qs',qid<=set(re.findall(r'Q0[345]-0[1-5]',report)))
bad_refs=sorted(set(re.findall(r'S-B01-\d{3}',report))-sid)
check('report source refs resolve',not bad_refs,bad_refs)
bad_claims=sorted(set(re.findall(r'C-B01-\d{3}',report))-cid)
check('report claim refs resolve',not bad_claims,bad_claims)
left=re.findall(r'(?<![A-Za-z])(?:EV|DI|DV|RT)(?:-[A-Z]+)?\d{3}',report)
check('report provisional source aliases resolved',not left,sorted(set(left)))
links=[]
for p in ROOT.glob('*.md'):
    for dest in re.findall(r'\]\(([^\s)]+)\)',p.read_text()):
        if '://' not in dest and not dest.startswith(('#','mailto:','sandbox:')):
            if not (p.parent/dest.split('#')[0]).exists():links.append({'file':p.name,'target':dest})
check('local Markdown links resolve',not links,links)

now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat()
result={'checked_at_jst':now,'scope':'ファイル・参照・分類固定・保存済み事実の件数・レビュー網羅性を確認。科学的結論の全再現ではない。','passed':all(c['passed'] for c in checks),'checks':checks,'failures':[x for x in checks if not x['passed']]}
(ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
labels={
'all JSON parse':'全JSONファイルを読み込める',
'exact 15 questions':'指定された15問がそろっている',
'valid question states':'質問の状態が指定された区分で記録されている',
'every Q linked to claims':'各問いから主張をたどれる',
'every Q source refs valid':'各問いの資料番号が実在する',
'every Q unresolved refs valid':'各問いの未解決番号が実在する',
'each claim has a Q':'全主張に対象のQ番号がある',
'claim source refs valid':'全主張の出典番号と箇所がある',
'claim states valid':'主張の裏付けの区分が適切に記録されている',
'claim importance and conditions present':'重要度・理由・適用条件がある',
'sources bibliographic minimum':'書誌・URL・閲覧箇所・確認日・採否がある',
'sources access level explicit':'全文該当箇所／一部／要旨／書誌を区別している',
'issues have Q owner action':'未解決事項にQ・担当・次の作業がある',
'B00 fixed 241 T IDs':'B00の241種のT番号を保持している',
'B00 fixed 12 genera':'B00の12属と各属の件数が一致する',
'claim taxon refs valid':'主張のT番号がB00固定名簿にある',
'historical concepts preserve T IDs':'旧概念の対応で種IDを新設していない',
'regional coding 241 records':'地域索引は241件そろっている',
'regional set counts':'地域ごとの番号集合と件数が一致する',
'no invented endemic counts':'未確定の固有種数を数値で埋めていない',
'SDM 6915 rows / 134 labels / tree tips':'公開分布資料6,915行・134名称・134末端の照合値が一致する',
'SDM observation categories sum':'観察記録の種類別件数と合計が一致する',
'SDM crosswalk valid':'公開資料の名称対応が固定名簿へつながる',
'fossils not counted as extant':'化石を現生241種へ加えていない',
'fossil IDs unique':'化石記録番号が重複していない',
'initial snapshot unchanged':'保存した初稿ファイルが固定時と一致する',
'initial report unchanged':'初稿報告書が固定時と一致する',
'first-draft S/C identifiers preserved':'初稿の資料・主張番号を振り直していない',
'all claims independently cross-reviewed':'全主張に担当を変えた点検記録がある',
'review does not imply all original analyses reproduced':'原解析の全再現・全原資料検証済みとは記録していない',
'cutoff and taxonomy preserved':'仮締切日と固定分類を維持している',
'counts match state':'成果の件数と状態ファイルが一致する',
'resume IDs correct':'次に使う資料・主張番号が正しい',
'report contains all Qs':'報告書に15問すべてがある',
'report source refs resolve':'報告書の資料番号が台帳へつながる',
'report claim refs resolve':'報告書の主張番号が台帳へつながる',
'report provisional source aliases resolved':'報告書の作業用番号を正式番号へ変換している',
'local Markdown links resolve':'文書内の相対リンク先が存在する'}
for prefix,label in [('S-B01-','資料'),('C-B01-','主張'),('U-B01-','未解決事項'),('L-B01-','検索')]:
    labels[prefix+' unique']=label+'番号が重複していない'
    labels[prefix+' consecutive']=label+'番号が連続している'
md=['# B01 ファイル・台帳の検証記録',f'\n確認日時：{now}。\n',result['scope'],'\n| 確認項目 | 結果 |','|---|---|']
md.extend('| '+labels.get(x['check'],x['check'])+' | '+('一致・確認' if x['passed'] else '不一致・要修正')+' |' for x in checks)
md.append('\n原資料の閲覧範囲と内容への批判的な点検は `08-review-log.md` と `reviews/` を参照する。この一覧の通過は、未読の原資料を検証済みに変更しない。')
(ROOT/'09-verification.md').write_text('\n'.join(md)+'\n')
print(json.dumps({'passed':result['passed'],'checks':len(checks),'failures':result['failures'],'date':now},ensure_ascii=False))
sys.exit(0 if result['passed'] else 1)
