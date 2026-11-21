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
integration_path = BATCH / 'data/integration-audit.json'
integration = read('data/integration-audit.json') if integration_path.exists() else None
accepted_changes = {r['path']: r for r in integration['changes']} if integration else {}
historical_wrong = []
unreviewed_changes = []
for record in audit['records']:
    original = subprocess.run(['git', 'show', audit['base_commit'] + ':' + record['path']],
                              cwd=ROOT, capture_output=True, check=True).stdout
    if hashlib.sha256(original).hexdigest() != record['sha256']:
        historical_wrong.append(record['path'])
    current_sha = hashlib.sha256((ROOT / record['path']).read_bytes()).hexdigest()
    if current_sha != record['sha256']:
        accepted = accepted_changes.get(record['path'])
        if not accepted or not accepted['accepted_for_integration'] or \
                accepted['initial_sha256'] != record['sha256'] or \
                accepted['integration_sha256'] != current_sha:
            unreviewed_changes.append(record['path'])
        else:
            upstream = subprocess.run(
                ['git', 'show', integration['integration_base_commit'] + ':' + record['path']],
                cwd=ROOT, capture_output=True, check=True).stdout
            if hashlib.sha256(upstream).hexdigest() != current_sha:
                unreviewed_changes.append(record['path'])
check('初期入力のSHA256を当時のbaseと照合', not historical_wrong, historical_wrong)
check('現在の入力との差は確認済みの統合記録に一致', not unreviewed_changes, unreviewed_changes)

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

review_path = BATCH / 'reviews/independent-review.json'
if review_path.exists():
    review = read('reviews/independent-review.json')
    coverage = read('reviews/independent-claim-coverage.json')
    frozen_claims = {c['id']: c for c in read('drafts/v0.1-initial/claims.json')}
    check('独立レビューが全重要主張を含む',
          len(coverage) == len(claims) and {c['claim_id'] for c in coverage} == set(claim_map)
          and all(c['reviewed'] for c in coverage), len(coverage))
    check('レビュー対象は固定稿の主張本文',
          all(hashlib.sha256(frozen_claims[c['claim_id']]['claim'].encode()).hexdigest()
              == c['claim_text_sha256'] for c in coverage)
          and hashlib.sha256(manifest.read_bytes()).hexdigest() == review['manifest_sha256'])
    response = read('reviews/revision-response.json')
    check('全指摘に担当者の応答がある',
          {f['finding_id'] for f in review['findings']}
          == {r['finding_id'] for r in response['changes']})
    recheck_path = BATCH / 'reviews/independent-recheck.json'
    if recheck_path.exists():
        recheck = read('reviews/independent-recheck.json')
        check('全指摘の修正を別AIが再確認',
              not recheck['unresolved_review_findings']
              and {r['finding_id'] for r in recheck['findings_rechecked']}
              == {f['finding_id'] for f in review['findings']})
        excluded = {'independent_review', 'source_recheck', 'date_checked'}
        science_match = []
        for row in recheck['findings_rechecked']:
            scientific = {k: v for k, v in claim_map[row['claim_id']].items() if k not in excluded}
            digest = hashlib.sha256(json.dumps(scientific, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
            science_match.append(digest == row['reviewed_scientific_content_sha256'])
        check('再確認後に対象の科学的記述を変更していない', all(science_match), science_match)

result = {'status': 'pass_with_limits' if all(c['passed'] for c in checks) else 'fail', 'checks': checks, 'scientific_complete': False, 'human_peer_review': False, 'limitations': '参照・件数・固定稿・表示単位の検査。原著の科学的結論を検証し終えた意味ではない。'}
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(0 if result['status'] == 'pass_with_limits' else 1)
