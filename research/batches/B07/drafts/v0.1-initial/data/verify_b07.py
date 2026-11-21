#!/usr/bin/env python3
"""B07の参照・単位・固定稿を読むだけの追加検査。科学的完成を判定しない。"""
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
BATCH = ROOT / 'research/batches/B07'
checks = []

def read(name):
    return json.loads((BATCH / name).read_text(encoding='utf-8'))

def check(name, condition, details=None):
    checks.append({'check': name, 'passed': bool(condition), 'details': details})

sources = read('sources.json')
claims = read('claims.json')
questions = read('questions.json')
unresolved = read('unresolved.json')
logs = read('search-log.json')
figures = read('figure-designs.json')
comparisons = read('study-comparisons.json')
state = read('project-state.json')
all_ids = [x['id'] for table in [sources, claims, questions, unresolved, logs, figures, comparisons] for x in table]
check('現行IDが一意', len(all_ids) == len(set(all_ids)), len(all_ids))

outline = (ROOT / 'docs/research/01-book-outline.md').read_text(encoding='utf-8')
canonical = dict(re.findall(r'^\|\s*(Q\d{2}-\d{2})\s*\|\s*(.*?)\s*\|\s*$', outline, re.M))
expected = {f'Q{chapter:02d}-{n:02d}' for chapter in [13, 14] for n in range(1, 6)}
check('正規10問と完全一致', {q['id'] for q in questions} == expected and all(q['title'] == canonical[q['id']] for q in questions))
check('未完成の状態を維持', state['is_complete'] is False and all(q['status'] in ['限定的回答', '調査中', '確認待ち'] for q in questions))
claim_map = {c['id']: c for c in claims}
source_map = {s['id']: s for s in sources}
check('質問の主張参照と所属', all(c in claim_map and q['id'] in claim_map[c]['q_ids'] for q in questions for c in q['claim_ids']))
check('全主張を質問へ接続', set(claim_map) == {c for q in questions for c in q['claim_ids']} and all(c['sources'] for c in claims))
check('主張の根拠は採用資料のみ', all(s in source_map and '保留' not in source_map[s]['adoption'] for c in claims for s in c['sources']))
check('全重要主張に範囲と限界', all(c['importance'] == '重要' and c['exact_locations'] and c['limitations'] and c['sample_by_source'] for c in claims))
check('全資料にURL・閲覧範囲・単位', all(s['url'].startswith('https://') and s['range'] and s['access'] and s['sample'] and s['unread_scope'] for s in sources))
check('要旨/未再取得の限界を保持', source_map['S-B07-007']['access'] == '要旨と書誌のみ' and '未読' in source_map['S-B07-019']['access'])
counts = {'sources': len(sources), 'claims': len(claims), 'questions': len(questions), 'searches': len(logs), 'unresolved': len(unresolved), 'figures': len(figures), 'comparisons': len(comparisons)}
check('状態の件数と実台帳が一致', state['counts'] == counts, counts)
check('固定分類241種12属を維持', state['classification'] == {'accepted_species': 241, 'genera': 12, 'changed': False})

audit = read('input-audit.json')
mismatches = [r['path'] for r in audit['records'] if hashlib.sha256((ROOT / r['path']).read_bytes()).hexdigest() != r['sha256']]
check('入力資料のSHA256が一致', not mismatches, mismatches)

units = {
    'gap_successes': 175 + 13 + 139,
    'parasite_sex_minus_species': [92 + 99 - 183, 114 + 128 - 224, 41 + 133 - 164],
    'nicosiai_sample_sum': 27 + 24 + 30 + 17 + 10 + 9,
    'Denny_visible_CM1': 13 + 14 + 110 + 5 + 3 + 23,
    'Denny_visible_CM5': 17 + 15 + 19 + 85 + 24 + 27,
    'pair_trials': 36 + 60 + 25,
    'observed_animals': 17 + 19 + 2,
    'observed_hours': round(102.0 + 65.1 + 4.0, 1),
}
check('自作照合計算', units == {'gap_successes': 327, 'parasite_sex_minus_species': [8, 18, 10], 'nicosiai_sample_sum': 117, 'Denny_visible_CM1': 168, 'Denny_visible_CM5': 187, 'pair_trials': 121, 'observed_animals': 38, 'observed_hours': 171.1}, units)
check('数値差を未解決として保持', any(u['id'] == 'U-B07-006' and u['status'] != '解決済み' for u in unresolved) and any(u['id'] == 'U-B07-011' and u['status'] != '解決済み' for u in unresolved))

unexpected = [str(p.relative_to(BATCH)) for p in BATCH.rglob('*') if p.is_file() and p.suffix.lower() in ['.pdf', '.xml', '.png', '.jpg', '.jpeg', '.zip', '.mp4']]
check('第三者原資料を同梱しない', not unexpected, unexpected)

status = subprocess.run(['git', 'status', '--porcelain', '-uall'], cwd=ROOT, capture_output=True, text=True, check=True)
outside = [line for line in status.stdout.splitlines() if line[3:] and not line[3:].startswith('research/batches/B07/')]
check('変更はB07内のみ', not outside, outside)

manifest = BATCH / 'drafts/v0.1-initial/manifest.json'
if manifest.exists():
    fixed = json.loads(manifest.read_text(encoding='utf-8'))
    wrong = [r['path'] for r in fixed['files'] if not (manifest.parent / r['path']).exists() or hashlib.sha256((manifest.parent / r['path']).read_bytes()).hexdigest() != r['sha256']]
    check('固定初稿のSHA256は不変', not wrong, wrong)

result = {'status': 'pass_with_limits' if all(c['passed'] for c in checks) else 'fail', 'checks': checks, 'scientific_complete': False, 'human_peer_review': False, 'limitations': '参照・件数・固定稿・表示単位の検査。原著の科学的結論を検証し終えた意味ではない。'}
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(0 if result['status'] == 'pass_with_limits' else 1)
