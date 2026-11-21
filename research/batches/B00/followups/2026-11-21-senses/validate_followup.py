#!/usr/bin/env python3
"""Check the U-B00-012 addendum without changing the original B00 files."""
from pathlib import Path
import hashlib
import json
import re

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
records=json.loads((HERE/'records.json').read_text())
claims={x['id'] for x in json.loads((REPO/'research/batches/B04/claims.json').read_text())}
sources={x['id'] for x in json.loads((REPO/'research/batches/B04/sources.json').read_text())}
checks=[]
def add(name,ok,detail):checks.append({'name':name,'passed':bool(ok),'detail':detail})
add('No new B00 S/C IDs',records['new_sources']==[] and records['new_claims']==[], 'B04既存S/Cを参照する。')
add('Question and issue remain open',all(x['question_status_after']=='確認待ち' and not x['closed'] for x in records['issue_updates']), 'Q01-02確認待ち、U012継続。')
add('Fixed taxonomy retained',records['classification']=={'species_count':241,'taxon_changes':False},'T番号・分類の追加なし。')
add('Reserved search ID', [x['id'] for x in records['search_records']]==['L-B00-030'],'L029は別担当、次候補031。')
bad=[]
for r in records['additional_readings']:
 for c in r['claim_refs']:
  if c not in claims:bad.append(c)
 for s in r['source_ids']:
  if s.startswith('S-B04-') and s not in sources:bad.append(s)
add('References resolve',not bad,bad)
add('Collins repeat excluded from new progress',all(not x['is_new_progress_for_b00_issue'] for x in records['additional_readings'] if 'S-B04-011' in x['source_ids']), 'B02既知資料の再確認を新規解消にしない。')
changed=[]
for x in records['originals_unchanged']:
 p=REPO/x['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:changed.append(x['path'])
add('Original B00 files unchanged',not changed,changed)
f=json.loads((HERE/'reviews/freeze.json').read_text());bad=[]
for x in f['files']:
 p=HERE/x['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:bad.append(x['path'])
add('Frozen initial draft intact',not bad,bad)
bad=[]
for p in HERE.glob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if '://' not in link and not link.startswith('#') and not (p.parent/link.split('#')[0]).exists():bad.append(link)
add('Local document links',not bad,bad)
result={'checked_at':'2026-11-21','scope':'参照・番号・原ファイル・初稿の整合。科学的レビューとは別。','checks':checks,
        'passed':all(x['passed'] for x in checks),'passed_count':sum(x['passed'] for x in checks),
        'independent_review_status':records['review']['independent_status']}
(HERE/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if result['passed'] else 1)
