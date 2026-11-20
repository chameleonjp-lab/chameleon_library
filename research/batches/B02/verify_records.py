#!/usr/bin/env python3
"""B02 records validator. Only validates structure and declared review coverage.

Original-source accuracy is a separate, documented human/agent review process.
Run from any directory: python3 /path/to/B02/verify_records.py
"""
import hashlib
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parent
errors=[];warnings=[];checks=[]
def check(name,ok,detail=''):
    checks.append(dict(check=name,passed=bool(ok),detail=detail))
    if not ok:errors.append(name+(': '+detail if detail else ''))
def read(name):
    p=ROOT/name
    try:return json.loads(p.read_text())
    except Exception as e:
        errors.append(f'{name}: {type(e).__name__}: {e}');return []

files={'S':'sources.json','C':'claims.json','L':'search-log.json','U':'unresolved.json','F':'figure-designs.json','M':'study-comparisons.json'}
records={k:read(v) for k,v in files.items()}
ids={k:{r.get('id') for r in rows} for k,rows in records.items()}
for k,rows in records.items():
    expected={f'{k}-B02-{i:03d}' for i in range(1,len(rows)+1)}
    check(k+'番号の一意性・連続性',ids[k]==expected and len(ids[k])==len(rows),str(len(rows)))

source_req=['id','title','authors','year','doi','urls','read_scope','read_locations','accessed_at','study_group_id','prior_ids','scope','methods','limitations','adoption']
source_scopes={'全文の該当箇所','一部','要旨のみ','書誌のみ','入手不能'}
for s in records['S']:
    missing=[k for k in source_req if k not in s]
    check(s['id']+'資料必須項目',not missing,','.join(missing))
    check(s['id']+'閲覧範囲',s.get('read_scope') in source_scopes,str(s.get('read_scope')))
    check(s['id']+'取得URL',bool(s.get('urls')), '')
    if s.get('read_scope') in ('書誌のみ','入手不能') and s.get('verification_status')=='原著内容を全面検証済み':errors.append(s['id']+'未読を全面検証と表示')

def normal_doi(d):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',str(d or '').strip().lower())
dc=Counter(normal_doi(r.get('doi')) for r in records['S'] if r.get('doi'))
check('同一DOIの重複カードなし',all(v==1 for v in dc.values()),str({k:v for k,v in dc.items() if v>1}))

claim_req=['id','q_ids','text','source_ids','source_locations','conditions','importance','importance_reason','evidence_status','adoption','inference_type','caveats','handoff_batches']
qs={f'Q06-{i:02d}' for i in range(1,6)}
for c in records['C']:
    missing=[k for k in claim_req if k not in c]
    check(c['id']+'主張必須項目',not missing,','.join(missing))
    check(c['id']+'Q番号',bool(c.get('q_ids')) and set(c['q_ids'])<=qs,str(c.get('q_ids')))
    check(c['id']+'資料参照',bool(c.get('source_ids')) and set(c['source_ids'])<=ids['S'],str(c.get('source_ids')))
    check(c['id']+'重要度',c.get('importance') in ('重要','補足'),str(c.get('importance')))
    check(c['id']+'根拠状態',c.get('evidence_status') in ('裏付けあり','条件付き','見解が分かれる','不明'),str(c.get('evidence_status')))
    check(c['id']+'採用判断',c.get('adoption') in ('採用','範囲限定で採用','保留','除外'),str(c.get('adoption')))

for k in ['U','F','M']:
    for r in records[k]:
        check(r['id']+'資料参照',set(r.get('source_ids',[]))<=ids['S'])
        if k=='F':check(r['id']+'主張参照',set(r.get('claim_ids',[]))<=ids['C'])
        if k=='U':
            check(r['id']+'検索参照',set(r.get('attempts',[]))<=ids['L'])
            if r.get('status')=='調べても不明':
                check(r['id']+'複数探索経路',len(r.get('attempts',[]))>=3)
                routes=r.get('search_routes',{})
                check(r['id']+'探索種別を区別',all(routes.get(k) for k in ['priority_sources','alternate_names','references_and_later_work']))
                check(r['id']+'経路の検索参照',all(set(v)<=ids['L'] for v in routes.values()))
for r in records['L']:
    check(r['id']+'採用資料参照',set(r.get('selected_source_ids',[]))<=ids['S'])

tax=read('data/b00-fixed-taxon-index.json')
tr=tax.get('records',[]) if isinstance(tax,dict) else []
tax_ids={x['taxon_id'] for x in tr}
check('B00種ID固定',tax_ids=={f'T{i:04d}' for i in range(1,242)} and len(tr)==241)
check('B00属数12',len({x['genus'] for x in tr})==12)
check('採用名の重複なし',len({x['adopted_name'] for x in tr})==241)
for name in files.values():
    for tid in set(re.findall(r'\bT\d{4}\b',(ROOT/name).read_text())):
        check(name+' '+tid+'既存ID',tid in tax_ids)

questions=read('questions.json')
check('5問の状態を記録',{x.get('q_id') for x in questions}==qs)
states={'未着手','調査中','回答あり','限定的回答','調べても不明','確認待ち'}
for q in questions:
    check(q.get('q_id','?')+'状態値',q.get('status') in states)
for u in records['U']:
    check(u['id']+'未解決状態値',u.get('status') in states)

state=read('project-state.json')
check('情報締切を維持',isinstance(state,dict) and state.get('edition_cutoff')=='2026-11-20')
check('調査日は日本時間',isinstance(state,dict) and state.get('research_date')=='2026-11-21' and state.get('timezone')=='Asia/Tokyo')

manifest_path=ROOT/'drafts/v1.0/draft-manifest.json'
check('初稿の保存',manifest_path.exists())
if manifest_path.exists():
    manifest=json.loads(manifest_path.read_text());good=True;bad=[]
    for path,h in manifest.get('sha256',{}).items():
        p=manifest_path.parent/path
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:good=False;bad.append(path)
    check('凍結初稿のSHA256一致',good,','.join(bad))
    old_alias=read('drafts/v1.0/id-aliases.json').get('aliases',{})
    new_alias=read('id-aliases.json').get('aliases',{})
    check('初稿で発行した番号の対応を維持',all(new_alias.get(k)==v for k,v in old_alias.items()))

report=(ROOT/'01-report.md').read_text()
bad_short=re.findall(r'[SCLUFM]-B02-\d{3}[–〜～・、,/]\s*\d{3}',report)
check('本文の省略ID端点なし',not bad_short,str(bad_short[:10]))
bad_temp=re.findall(r'[SCLUFM]-(?:AN|GT|OG|RT)-(?:\d{3}|xxx)',report)
check('本文の仮番号なし',not bad_temp,str(bad_temp[:10]))
for prefix,number in re.findall(r'\b([SCLUFM])-B02-(\d{3})\b',report):
    check('本文参照 '+prefix+'-B02-'+number, prefix+'-B02-'+number in ids[prefix])
for name in files.values():
    txt=(ROOT/name).read_text()
    malformed=re.findall(r'[SCLUFM]-B02-\d{3}[–〜～・、,/]\s*\d{3}',txt)
    check(name+'省略ID端点なし',not malformed,str(malformed[:5]))
    missing={p+'-B02-'+n for p,n in re.findall(r'([SCLUFM])-B02-(\d{3})',txt) if p+'-B02-'+n not in ids[p]}
    check(name+'文字列中の全B02参照が実在',not missing,str(sorted(missing)))

reviews=read('review.json')
if isinstance(reviews,dict):
    rc=reviews.get('claim_checks',[])
    reviewed={r.get('claim_id') for r in rc}
    important={c['id'] for c in records['C'] if c['importance']=='重要'}
    check('全重要主張のレビュー記録',important<=reviewed,str(len(important-reviewed)))
    check('全主張のレビュー記録',ids['C']<=reviewed,str(len(ids['C']-reviewed)))
    check('レビューの過剰IDなし',reviewed<=ids['C'])
    check('初稿→レビュー→修正版の時刻記録',bool(reviews.get('draft_frozen_at')) and bool(reviews.get('review_started_at')) and bool(reviews.get('revised_at')))
    try:
        parse=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
        check('初稿→レビュー→修正版の順序',parse(reviews['draft_frozen_at'])<parse(reviews['review_started_at'])<parse(reviews['revised_at']))
    except Exception as e:errors.append('レビュー時刻の解析失敗: '+str(e))
    for finding in reviews.get('findings',[]):
        for path in finding.get('recheck_records',[]):check(finding['id']+'再確認記録 '+path,(ROOT/path).is_file())
else:errors.append('review.json形式が不正')

routes=read('handoff-routing.json')
check('指定6担当への引継ぎ',{'B03','B05','B07','B08','B09','B19'}<={r.get('batch') for r in routes})
for r in routes:
    check(r['batch']+'引継ぎ資料参照',set(r['source_ids'])<=ids['S'])
    check(r['batch']+'引継ぎ主張参照',set(r['claim_ids'])<=ids['C'])
    check(r['batch']+'引継ぎ未解決参照',set(r['unresolved_ids'])<=ids['U'])

for p in ROOT.rglob('*'):
    if p.is_file() and p.suffix.lower() in {'.pdf','.docx','.html','.xml','.zip','.png','.jpg','.jpeg'}:
        errors.append('公開対象に原著・生画像の可能性: '+str(p.relative_to(ROOT)))
check('原著全文ファイルを公開対象に含めない',not any(e.startswith('公開対象に原著') for e in errors))

result={'schema_version':'1.0','result':'pass' if not errors else 'fail','counts':{k:len(v) for k,v in records.items()},'checks_run':len(checks),'checks_passed':sum(c['passed'] for c in checks),'errors':errors,'warnings':warnings,'scope_note':'ID・参照・固定分類・初稿保存・レビュー記録の構造検証。原著の科学的正しさや全文閲覧を機械的に証明しない。','checks':checks}
(ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},ensure_ascii=False,indent=2))
sys.exit(0 if not errors else 1)
