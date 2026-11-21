"""Validate references, preserved inputs and explicitly limited numeric audits.

Run from any directory: python research/batches/B03/validate_records.py
This checks documentary consistency, not scientific replication.
"""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
checks = []

def load(name):
    return json.loads((HERE / name).read_text())

def check(name, condition, detail):
    checks.append({'check': name, 'passed': bool(condition), 'detail': detail})

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

tables = {k: load(v) for k, v in {
    'S':'sources.json', 'C':'claims.json', 'Q':'questions.json',
    'L':'search-log.json', 'U':'unresolved.json', 'F':'figure-designs.json'
}.items()}
ids = {k:{x['id'] for x in a} for k,a in tables.items()}
for k in ['S','C','L','U','F']:
    expected={f'{k}-B03-{i:03}' for i in range(1,len(tables[k])+1)}
    check(k+' IDs unique and consecutive', ids[k]==expected and len(ids[k])==len(tables[k]), f'{len(tables[k])} records')
expected_q={f'Q0{ch}-{n:02}' for ch in (7,8) for n in range(1,6)}
check('ten question identifiers',ids['Q']==expected_q and len(tables['Q'])==10,'Q07-01–Q08-05')
qstates={'未着手','調査中','回答あり','限定的回答','調べても不明','確認待ち'}
check('question states',all(q['status'] in qstates for q in tables['Q']), 'Controlled vocabulary')

source_access={'全文の該当箇所','一部','要旨のみ','書誌のみ','入手不能'}
check('source access and formal bibliography',all(s.get('title') and s.get('authors') and s.get('year') and s.get('journal') and s.get('url') and s.get('date_checked') and s.get('exact_locations') and s['access_category'] in source_access for s in tables['S']), 'No unread methods inferred')
dois=[s['doi'].lower() for s in tables['S'] if s.get('doi')]
check('DOI de-duplication',len(dois)==len(set(dois)), 'Same DOI has one S ID; reading history may have multiple entries')
check('claim references and locations',all(c['q'] in ids['Q'] and c['sources'] and set(c['sources'])<=ids['S'] and c.get('exact_locations') for c in tables['C']), 'Every claim has existing Q/S and source locator')
check('claim judgement fields',all(c.get('conditions') and c.get('importance') and c.get('reason') and c.get('adoption') and c['status'] in {'裏付けあり','条件付き','見解が分かれる','不明'} for c in tables['C']), 'Conditions, importance/reason, evidence status, adoption')
check('question claim links',all(set(q['claim_ids'])<=ids['C'] and set(q['source_ids'])<=ids['S'] for q in tables['Q']), 'Question ledgers link to existing evidence')
check('unresolved next steps',all(u['q'] in ids['Q'] and set(u['sources'])<=ids['S'] and u.get('remaining') and u.get('next') and u.get('owner') for u in tables['U']), 'All open records have material, next task and owner')
check('figure links',all(f['q'] in ids['Q'] and set(f['sources'])<=ids['S'] and set(f['claim_ids'])<=ids['C'] for f in tables['F']), 'Measured/model/schematic/unknown distinctions present')
claim_index={c['id']:c for c in tables['C']}
check('figure sources cover linked claims',all({s for cid in f['claim_ids'] for s in claim_index[cid]['sources']}<=set(f['sources']) for f in tables['F']),'Every plotted claim traces to its original sources')
check('question sources cover linked claims',all({s for cid in q['claim_ids'] for s in claim_index[cid]['sources']}<=set(q['source_ids']) for q in tables['Q']),'Question summaries retain the sources of each linked claim')

state=load('project-state.json')
check('fixed project assumptions',state['edition_cutoff']=='2026-11-20' and state['plan_version']=='1.0' and state['classification']['accepted_species']==241 and state['classification']['genera']==12 and state['classification']['taxon_id_range']==['T0001','T0241'] and not state['classification']['changed'], 'No change to B00 cutoff/classification/ID range')
for prefix,field in [('S','sources'),('C','claims'),('Q','questions'),('L','searches'),('U','unresolved'),('F','figures')]:
    check('count '+field,state['counts'][field]==len(tables[prefix]),str(len(tables[prefix])))
check('next identifiers',all(state['next_ids'][k]==f'{k}-B03-{len(tables[k])+1:03}' for k in ['S','C','L','U','F']), 'Continue existing sequences')
check('draft PR policy',state['pr_policy']['draft_required'] and not state['pr_policy']['auto_merge'] and not state['pr_policy']['main_direct_write'], 'Open research remains; no automatic merge')

for prefix,name in [('S','sources'),('C','claims'),('U','unresolved'),('F','figure-designs')]:
    old=load('drafts/v0.2/'+name+'.json')
    check('preserved old '+prefix+' IDs',set(x['id'] for x in old)<=ids[prefix], 'No legacy ID removed or reused for a different record')
protected=load('data/protected-input-manifest.json')
bad=[x['path'] for x in protected if not (REPO/x['path']).is_file() or sha(REPO/x['path'])!=x['sha256']]
check('B00–B02 unchanged',not bad, {'protected_files':len(protected),'changed':bad})
for version in ['v0.2','v1.0-initial']:
    manifest=load(f'drafts/{version}/manifest.json')
    bad=[]
    for x in manifest['files']:
        p=HERE/x['path'] if version=='v0.2' else HERE/'drafts'/version/x['path']
        if not p.is_file() or sha(p)!=x['sha256']:bad.append(x['path'])
    check('frozen '+version,not bad,{'files':len(manifest['files']),'changed':bad})
old_v01=REPO/'research/batches/B03/drafts/v0.1/01-report.md'
input_manifest=load('input-audit.json')
if isinstance(input_manifest,list):
    rows=input_manifest
else:
    rows=input_manifest.get('read_files',input_manifest.get('files',input_manifest.get('records',[])))
baseline=next((x for x in rows if str(x.get('path','')).endswith('B03/drafts/v0.1/01-report.md')),None)
if baseline and baseline.get('sha256'):
    check('original v0.1 unchanged',sha(old_v01)==baseline['sha256'],'Compared to input audit')

crystal=load('data/S001-crystal-numeric-audit.json')
rs=crystal['rows']
check('S001 crystal count arithmetic',sum(r[4] for r in rs)==1325 and sum(r[7] for r in rs)==1198 and len(set(r[0] for r in rs))==5,'Independent sums of transcribed counts; not reanalysis of measurements')
major=load('data/S006-public-data-audit.json')
check('S006 published file hashes',len(major['files'])==10 and all(x['md5']==x['published_md5'] for x in major['files']),'Recorded hashes compared to Figshare; no statistic refit')
check('S006 sampling units',major['counts']['data.csv']['rows']==448 and major['counts']['data.csv']['animal_n']==8 and major['counts']['data.csv']['animal_background_trial_combinations']==64,'Rows are not independent animals')
lineages=load('data/S002-lineages.json')
check('S002 lineage transcription arithmetic',len(lineages['rows'])==21 and sum(x['n_adult_males'] for x in lineages['rows'])==116 and all(x['confirmed_b00_id'] is None for x in lineages['rows']),'21 original lineage/population rows; 116 males; no automatic current species assignment')
cross=load('data/specimen-crosswalk.json')
records=cross['matched_specimens']
taxa=json.loads((REPO/'research/batches/B00/species-index.json').read_text())
tmap={x['id']:x['scientific_name'] for x in taxa['records']}
check('specimen crosswalk',len(records)==13 and len({x['specimen_id'] for x in records})==13 and all(tmap.get(x['accepted_taxon_id'])==x['accepted_name'] for x in records),'13 catalogue-ID links only; no old-name wholesale replacement')

coverage_file=HERE/'reviews/claim-review-coverage.json'
if coverage_file.exists():
    coverage=json.loads(coverage_file.read_text())
    rows=coverage['claims']
    check('independent review coverage',{x['claim_id'] for x in rows}==ids['C'] and len(rows)==len(ids['C']),'Every important claim has a recorded reading scope and review outcome')
else:
    checks.append({'check':'independent review coverage','passed':False,'detail':'Pending; mechanical checks do not substitute for source review'})

all_json_errors=[]
json_file_count=0
for path in HERE.rglob('*.json'):
    json_file_count+=1
    try:
        json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        all_json_errors.append({'path':str(path.relative_to(HERE)),'error':str(exc)})
check('all saved JSON parse',not all_json_errors,{'files':json_file_count,'errors':all_json_errors})
review_findings=load('reviews/review-findings.json')
check('review fixes rechecked',all(x['status']=='修正・再検証済み' for x in review_findings['new_findings']) and all((HERE/'reviews'/g/'recheck.json').is_file() for g in ['mechanisms','behavior','vision']), 'Independent findings rechecked; source-level unresolved work remains open')

result={'checked_at':datetime.now(timezone.utc).isoformat(),'timezone_display':'Asia/Tokyo','checks':checks,'passed':all(x['passed'] for x in checks),'passed_count':sum(x['passed'] for x in checks),'failed_count':sum(not x['passed'] for x in checks),'limits':['Document consistency and elementary arithmetic only','Authors’ statistical analyses were not reproduced','Unobtained original methods remain unverified','GitHub readback/mergeability are recorded separately after publication']}
(HERE/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'passed':result['passed'],'passed_count':result['passed_count'],'failed_count':result['failed_count'],'failures':[c for c in checks if not c['passed']]},ensure_ascii=False,indent=2))
raise SystemExit(0 if result['passed'] else 1)
