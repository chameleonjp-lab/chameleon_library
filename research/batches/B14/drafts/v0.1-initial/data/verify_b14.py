#!/usr/bin/env python3
"""B14 scope/reference checks. Passing is not scientific validation."""
from pathlib import Path
import json
import hashlib
import re
import subprocess

BATCH=Path(__file__).resolve().parents[1]
ROOT=BATCH.parents[2]
TABLES={'S':'sources.json','C':'claims.json','Q':'questions.json','L':'search-log.json','U':'unresolved.json','M':'study-comparisons.json','H':'history-records.json','F':'figure-designs.json'}
def read(name):return json.loads((BATCH/name).read_text())
def hash_bytes(b):return hashlib.sha256(b).hexdigest()
def record_hash(r):return hash_bytes(json.dumps(r,ensure_ascii=False,sort_keys=True).encode())
rows={k:read(v) for k,v in TABLES.items()}
idx={k:{r['id']:r for r in a} for k,a in rows.items()}
checks=[]
def ck(label,ok,detail=None):checks.append({'check':label,'passed':ok,'detail':detail})
ck('現行の記録番号が一意',all(len(idx[k])==len(a) for k,a in rows.items()))
formal={m[0]:m[1] for m in re.findall(r'^\| (Q25-\d{2}) \| (.*?) \|', (ROOT/'docs/research/01-book-outline.md').read_text(),re.M)}
ck('正式5問と文言が正本に一致',{r['id']:r['title'] for r in rows['Q']}==formal)
ck('本文にも正式5問を維持',all(v in (BATCH/'report.md').read_text() for v in formal.values()))
ck('Qの根拠と未解決が存在',all(all(x in idx['C'] for x in r['claim_ids']) and all(x in idx['S'] for x in r['source_ids']) and all(x in idx['U'] for x in r['unresolved_ids']) for r in rows['Q']))
ck('全Cが重要で根拠・問い・位置・範囲を持つ',all(r['importance']=='重要' and r['exact_locations'] and r['limitations'] and all(s in idx['S'] for s in r['sources']) and all(q in formal for q in r['q_ids']) for r in rows['C']))
ck('各Cの対象数とSの対象数が一致',all(r['sample_by_source']=={s:idx['S'][s]['sample'] for s in r['sources']} for r in rows['C']))
ck('SにURL・閲覧範囲・不足・条件・締切を明記',all(all(s.get(k) for k in ['url','range','limitations','conditions','publication_cutoff']) and s['publication_cutoff']=='2026-11-20' for s in rows['S']))
ck('保留2資料のアクセス範囲を維持',idx['S']['S-B14-016']['access']=='目録のみ' and '保留' in idx['S']['S-B14-016']['adoption'] and idx['S']['S-B14-017']['access']=='要旨・導入・書誌' and '保留' in idx['S']['S-B14-017']['adoption'])
ck('歴史資料と再同定化石に現生種番号を割り当てない',all(not idx['S'][f'S-B14-{n:03d}']['taxon_ids'] for n in [1,2,3,4,5,9,10,16]))
tax=json.loads((ROOT/'research/batches/B00/species-index.json').read_text())
tr=tax['records'];tmap={r['id']:r['scientific_name'] for r in tr}
ck('固定分類241種12属を保持',len(tr)==241 and len({x.split()[0] for x in tmap.values()})==12)
expected={'T0127':'Furcifer pardalis','T0218':'Trioceros jacksonii','T0224':'Trioceros melleri','T0040':'Brookesia nana','T0103':'Chamaeleo calyptratus','T0104':'Chamaeleo chamaeleon','T0199':'Rieppeleon brevicaudatus','T0046':'Brookesia superciliaris'}
ck('現代の種の名称接続が固定台帳と一致',all(tmap.get(i)==v for i,v in expected.items()))
sam=read('data/sample-checks.json')
ck('自作の足し算が一致',all(sum(c['operands'])==c['result'] for c in sam['calculations']))
s6=idx['S']['S-B14-006']['sample'];s8=idx['S']['S-B14-008']['sample'];s12=idx['S']['S-B14-012']['sample']
ck('個体と試行と解析単位を混ぜない',s6['dissection']['total']==5 and s6['high_speed_video']['Chamaeleo pardalis']['recordings']==13 and s6['high_speed_video']['Chamaeleo melleri']['recordings']==25 and s6['unique_total'] is None and s8['full_taxon']['taxa']==174 and s8['reduced_taxon']['chameleon_taxa']==25 and s8['unique_individuals'] is None)
ck('視神経の不明な分母を確定しない',s12['embryo_n_each'] is None and s12['results_species']==34 and s12['methods_datasets']==31 and not s12['total_reconciled'] and s12['corroborating_dissection']['same_as_CT_specimen'] is None)
ck('共有Bu154と追加2点を区別',idx['S']['S-B14-010']['sample']['specimens']==3 and idx['S']['S-B14-010']['sample']['additional_relative_to_2016']==2 and 'JZC Bu154' in idx['S']['S-B14-010']['sample']['paratype'])
ck('訂正と広報を新しい独立研究へ数えない',idx['S']['S-B14-013']['study_group']==idx['S']['S-B14-012']['study_group'] and idx['S']['S-B14-014']['study_group']==idx['S']['S-B14-009']['study_group'] and idx['S']['S-B14-015']['study_group']==idx['S']['S-B14-010']['study_group'] and idx['S']['S-B14-013']['sample']['new_animals']==0)
audit=read('data/input-audit.json');mismatches=[]
for a in audit['inputs']:
 p=ROOT/a['path']
 if not p.exists() or hash_bytes(p.read_bytes())!=a['sha256']:mismatches.append(a['path'])
ck('読み始めた既存入力のSHA256が不変',not mismatches,mismatches)
cross=read('data/cross-batch-inputs.json');cross_bad=[]
for r in cross['records']:
 try:
  old=json.loads(subprocess.check_output(['git','show',r['commit']+':'+r['path']],cwd=ROOT))
  now=json.loads((ROOT/r['path']).read_text())
  a=next(x for x in old if x['id']==r['record_id']);b=next(x for x in now if x['id']==r['record_id'])
  if record_hash(a)!=r['record_sha256'] or record_hash(b)!=r['record_sha256']:cross_bad.append(r['key'])
 except Exception:cross_bad.append(r['key'])
ck('B11の採用版と現行レコードの実在・hashを照合',not cross_bad,cross_bad)
ck('出典の版固定キーが実在',all(k in {x['key'] for x in cross['records']} for s in rows['S'] for k in s.get('input_reference_keys',[])))
state=read('project-state.json');counts={k:len(a) for k,a in rows.items()}
ck('引継ぎの件数が現行台帳と一致',counts==state['counts'])
nexts=state['next_ids'];ns={'source':'S','claim':'C','search':'L','unresolved':'U','comparison':'M','history':'H','figure':'F'}
ck('次番号が現行最大値の次',all(int(nexts[k].split('-')[-1])==max(int(r['id'].split('-')[-1]) for r in rows[v])+1 for k,v in ns.items()))
raw=[p.relative_to(BATCH).as_posix() for p in BATCH.rglob('*') if p.is_file() and p.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.tif','.tiff','.xml','.zip','.gz'}]
ck('原著PDF・原文XML・第三者画像・元データを複製しない',not raw,raw)
manifest=BATCH/'drafts/v0.1-initial/manifest.json'
if manifest.exists():
 m=json.loads(manifest.read_text());bad=[]
 for r in m['files']:
  p=manifest.parent/r['path']
  if not p.exists() or hash_bytes(p.read_bytes())!=r['sha256']:bad.append(r['path'])
 ck('固定初稿の全SHA256が一致',not bad and len(m['files'])==m['file_count'],{'files':len(m['files']),'mismatches':bad})
else:ck('固定初稿の全SHA256が一致',None,'初稿固定前。固定後に実施する。')
integrity=BATCH/'data/review-integrity.json'
if integrity.exists():
 d=json.loads(integrity.read_text());bad=[]
 for r in d['files']:
  p=BATCH/r['path']
  if not p.exists() or hash_bytes(p.read_bytes())!=r['sha256']:bad.append(r['path'])
 ck('受領した独立レビューを作成者が変更していない',not bad,bad)
result={'status':'fail' if any(c['passed'] is False for c in checks) else 'pass_with_limits','checks':checks,'counts':counts,'errors':sum(c['passed'] is False for c in checks),'pending':sum(c['passed'] is None for c in checks),'scientific_validation':False,'limit':'参照・範囲・分母・入力・保存状態の検査。史料解釈や科学的結論の正しさ、調査完了を証明するものではない。'}
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(1 if result['errors'] else 0)
