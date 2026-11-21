#!/usr/bin/env python3
"""Validate B04 IDs, references, source scopes and frozen-draft integrity.

This checks record structure and explicit audit invariants, not biological truth.
Run: python research/batches/B04/validate_records.py --write
"""
from pathlib import Path
import argparse
import collections
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]


def read(name):
    return json.loads((HERE / name).read_text())


def verify_input_snapshot(audit):
    """Check what was read at the recorded commit; report later edits separately."""
    base = audit['base_commit']
    result = {'base_commit': base, 'files_checked': len(audit['read_files']),
              'snapshot_mismatches': [], 'current_differences': [],
              'current_file_protection': 'scripts/validate_research.py and docs/research/validation-policy.json'}
    if not re.fullmatch(r'[0-9a-f]{40}', base):
        result['snapshot_mismatches'].append({'error': 'Invalid recorded base commit'})
        return result
    for entry in audit['read_files']:
        path = entry['path']
        try:
            original = subprocess.check_output(
                ['git', 'show', f'{base}:{path}'], cwd=REPO, stderr=subprocess.PIPE)
        except subprocess.CalledProcessError:
            result['snapshot_mismatches'].append(
                {'path': path, 'error': 'Recorded input unavailable at base commit'})
            continue
        original_sha = hashlib.sha256(original).hexdigest()
        if original_sha != entry['sha256']:
            result['snapshot_mismatches'].append(
                {'path': path, 'recorded_sha256': entry['sha256'],
                 'base_commit_sha256': original_sha})
        current = REPO / path
        current_sha = hashlib.sha256(current.read_bytes()).hexdigest() if current.is_file() else None
        if current_sha != original_sha:
            result['current_differences'].append(
                {'path': path, 'base_commit_sha256': original_sha,
                 'current_sha256': current_sha})
    return result


def run(write=False):
    checks=[]
    def check(name, ok, detail):
        checks.append({'name': name, 'passed': bool(ok), 'detail': detail})
    kinds={'sources':'S-B04-', 'claims':'C-B04-', 'questions':'Q09-',
           'search-log':'L-B04-', 'unresolved':'U-B04-', 'figure-designs':'F-CH09-'}
    data={k:read(k+'.json') for k in kinds}
    ids={k:{x['id'] for x in v} for k,v in data.items()}
    for k,prefix in kinds.items():
        check(k+' unique IDs',len(ids[k])==len(data[k]) and all(x.startswith(prefix) for x in ids[k]),
              f'{len(data[k])} records, {len(ids[k])} distinct IDs')
    refs=[]
    for c in data['claims']:
        refs.append(c['q'] in ids['questions'])
        refs.extend(s in ids['sources'] for s in c['sources'])
        refs.append(bool(c.get('exact_locations')))
    for q in data['questions']:
        refs.extend(c in ids['claims'] for c in q['claim_ids'])
        refs.extend(s in ids['sources'] for s in q['source_ids'])
        refs.extend(u in ids['unresolved'] for u in q['unresolved_ids'])
        refs.extend(l in ids['search-log'] for l in q['search_record'])
    for f in data['figure-designs']:
        refs.extend(c in ids['claims'] for c in f['claim_ids'])
        refs.extend(s in ids['sources'] for s in f['sources'])
    for u in data['unresolved']:
        refs.extend(s in ids['sources'] for s in u['sources'])
    check('cross-record references',all(refs),f'{len(refs)} referenced fields checked')
    state=read('project-state.json')
    actual={'sources':len(data['sources']), 'claims':len(data['claims']),
            'important_claims':sum(c['importance']=='重要' for c in data['claims']),
            'questions':len(data['questions']), 'search_records':len(data['search-log']),
            'unresolved':len(data['unresolved']), 'figures':len(data['figure-designs'])}
    check('state counts',state['counts']==actual,actual)
    check('five questions remain limited',len(data['questions'])==5 and all(q['status']=='限定的回答' for q in data['questions']),
          '調査全体の完了や回答ありへ変更しない。')
    scopes={'全文の該当箇所','一部','要旨','書誌','入手不能'}
    check('access and limitations explicit',all(s['access'] in scopes and s['range'] and s['unread_scope'] and s['limitations'] for s in data['sources']),
          dict(collections.Counter(s['access'] for s in data['sources'])))
    check('important claims carry scope and review state',all(c['importance']=='重要' and c['sample'] and c['conditions'] and c['generalization_limit'] and c['independent_review']['status'] for c in data['claims']),
          '重要は確証の強さではない。独立検証の状態を別項目に記録。')
    taxa=json.loads((REPO/'research/batches/B00/species-index.json').read_text())
    taxon_ids={t['id'] for t in taxa['records']}
    used=set()
    for k,v in data.items():
        used.update(re.findall(r'\bT\d{4}\b',json.dumps(v,ensure_ascii=False)))
    check('fixed taxonomy',len(taxa['records'])==241 and used<=taxon_ids,
          {'used':sorted(used),'unknown':sorted(used-taxon_ids),'fixed_species':len(taxa['records'])})
    audit=read('input-audit.json')
    snapshot=verify_input_snapshot(audit)
    check('read input snapshot matches base commit',not snapshot['snapshot_mismatches'],snapshot)
    quantitative=read('data/quantitative-audit.json')
    collins=quantitative['collins_2025']
    check('Collins audit arithmetic',collins['table_species_rows']==collins['non_chameleon_rows']+collins['chameleon_rows']
          and abs(collins['ratio_example']['value']-10.94/5.78)<1e-12,
          '34=31+3; 10.94/5.78=1.89273356…（原著訂正・統計再解析ではない）')
    originals=[]
    for p in HERE.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.pdf','.docx','.xlsx','.tiff','.tif','.mp4','.zip','.xml'}:
            originals.append(str(p.relative_to(HERE)))
    check('no original article files in deliverable',not originals,originals)
    freeze=HERE/'reviews/freeze.json'
    if freeze.exists():
        f=json.loads(freeze.read_text()); bad=[]
        for x in f['files']:
            p=HERE/x['frozen_path']
            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:bad.append(x['frozen_path'])
        check('frozen draft intact',not bad,bad)
    else:
        checks.append({'name':'frozen draft intact','passed':True,'detail':'初稿固定前。独立検証開始前に別途固定する。'})
    broken=[]
    for p in HERE.rglob('*.md'):
        if 'drafts' in p.relative_to(HERE).parts:continue
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' in link or link.startswith('#'):continue
            target=link.split('#',1)[0]
            if target and not (p.parent/target).exists():broken.append([str(p.relative_to(HERE)),link])
    check('local markdown links',not broken,broken)
    result={'checked_at':'2026-11-21','scope':'ID・参照・件数・初期読解時点の入力・算術・公開物の機械確認。現行ファイルの保護は共通validator/policyが担う。科学的な独立検証とは別。',
            'checks':checks,'passed':all(c['passed'] for c in checks),
            'passed_count':sum(c['passed'] for c in checks),'failed_count':sum(not c['passed'] for c in checks),
            'independent_review_status':state['independent_review_status'],
            'scientific_completion':False,'limits':['未取得原著・未解決の矛盾は残る','原データを用いた統計再現はしていない']}
    if write:
        (HERE/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        md=['# B04 番号と保存内容の確認','',f"確認日：{result['checked_at']}。機械確認 {result['passed_count']}項目成功、{result['failed_count']}項目失敗。",'',result['scope'],'',
            '| 確認 | 結果 |','|---|---|']
        md += [f"| {c['name']} | {'成功' if c['passed'] else '失敗'} |" for c in checks]
        md += ['',f"独立した原著照合の状態：**{state['independent_review_status']}**。番号検証の成功は、科学的な結論の確定や調査完了を意味しない。",'',
               f"初期入力は記録した基点 `{snapshot['base_commit']}` のGit内の内容と照合する。現在との差 {len(snapshot['current_differences'])}件は`verification.json`へ履歴として記録し、初期ハッシュを上書きしない。基点のGit履歴が取得できない場合は、この検査を成功としない。",'',
               '再実行：`python research/batches/B04/validate_records.py --write`。詳細は`verification.json`。']
        (HERE/'09-verification.md').write_text('\n'.join(md)+'\n')
    print(json.dumps({'passed':result['passed'],'passed_count':result['passed_count'],'failed_count':result['failed_count'],
                      'failures':[c for c in checks if not c['passed']]},ensure_ascii=False,indent=2))
    return 0 if result['passed'] else 1


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true')
    raise SystemExit(run(parser.parse_args().write))
