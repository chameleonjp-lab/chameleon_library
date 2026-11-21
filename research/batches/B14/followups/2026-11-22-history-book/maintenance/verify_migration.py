"""Read-only author checks for the B14 relocation; not independent review."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REPO = next(p for p in ROOT.parents if (p / 'docs/research/00-research-plan.md').is_file())
BATCH = REPO / 'research/batches/B14'
BACKUP = Path('/workspace/scratch/1fb5b16a06ba/b14-ours-before-collision')
errors = []


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition, message):
    if not condition:
        errors.append(message)


records = read(ROOT / 'records.json')
initial_relocation_path = ROOT / 'migration/file-relocation-manifest.json'
revision_relocation_path = ROOT / 'reviews/migration-revision-manifest.json'
relocations = read(revision_relocation_path if revision_relocation_path.exists() else initial_relocation_path)
if revision_relocation_path.exists():
    check(sha(initial_relocation_path) == relocations['previous_manifest_sha256'],
          'initial migration manifest changed')
identity = read(ROOT / 'migration/identity-map.json')
mapping = {r['old_id']: r['new_id'] for r in identity['records']}
views = read(ROOT / 'migration/view-register.json')['views']
for view in views:
    check(read(ROOT / view['path']) == records[view['canonical_array']], 'view differs: ' + view['path'])
    check(len(records[view['canonical_array']]) == view['records'], 'view count: ' + view['path'])

fields = ['new_sources', 'new_claims', 'new_searches', 'new_unresolved', 'new_figures', 'new_comparisons', 'new_history_records']
defined_ids = [r['id'] for field in fields for r in records[field]]
check(len(defined_ids) == 97 and len(set(defined_ids)) == 97, '97 unique record definitions')
check(set(mapping.values()) == set(defined_ids), 'identity map must cover every definition')
check(len({(r['origin'], r['original_path'], r['old_id']) for r in identity['records']}) == 97, 'origin-qualified identity uniqueness')

for item in relocations['external_root_files']:
    check(sha(BATCH / item['path']) == item['sha256'], 'external root changed: ' + item['path'])
for item in relocations['relocations']:
    target = REPO / item['new_path']
    check(sha(target) == item['new_sha256'], 'relocation current hash: ' + item['new_path'])
    check(sha(BACKUP / item['original_path'].removeprefix('research/batches/B14/')) == item['original_sha256'], 'protected backup hash: ' + item['original_path'])
    if item['protected_bytes_unchanged']:
        check(sha(target) == item['original_sha256'], 'historical bytes changed: ' + item['new_path'])
    else:
        check(sha(REPO / item['pre_collision_snapshot']) == item['original_sha256'], 'pre-collision snapshot changed: ' + item['pre_collision_snapshot'])

old_reuse = read(BACKUP / 'data/cross-batch-reuse.json')
reuse = records['additional_readings']
check([r['source_id'] for r in reuse] == [r['source_id'] for r in old_reuse], '11 reused source IDs changed')
check(len(reuse) == 11, '11 reused sources')
for row in reuse:
    sid = row['source_id']
    batch = sid.split('-')[1]
    if batch == 'B01':
        check(sid in (REPO / 'research/batches/B01/02-sources.md').read_text(), 'missing existing source ' + sid)
    else:
        check(any(r.get('id') == sid for r in read(REPO / f'research/batches/{batch}/sources.json')), 'missing existing source ' + sid)

source_ids = {r['id'] for r in records['new_sources']} | {r['source_id'] for r in reuse}
claim_ids = {r['id'] for r in records['new_claims']}
audit_ids = {r['id'] for r in records['new_claims'] if not r['book_adoption']}
check(audit_ids == {'C-B14-060', 'C-B14-061'}, 'post-cutoff claim separation')
old_claims = read(BACKUP / 'claims.json')
for old, current in zip(old_claims, records['new_claims']):
    check(current['id'] == mapping[old['id']], 'claim ID mapping')
    check(current['claim'] == old['claim'], 'claim factual text changed: ' + current['id'])
    check(set(current['sources']) <= source_ids, 'claim source missing: ' + current['id'])
    check(set(current['sources']) == {r['source_id'] for r in current['exact_locations']}, 'claim location source mismatch: ' + current['id'])
    check(current['sources'] == [mapping.get(s, s) for s in old['sources']], 'claim source conversion: ' + current['id'])

old_map = read(BACKUP / 'manuscript-candidate/paragraph-map.json')
paragraphs = read(ROOT / 'manuscript-candidate/paragraph-map.json')['paragraphs']
manuscript = (ROOT / 'manuscript-candidate/CH25-v0.1.md').read_text()
check(len(paragraphs) == 28, '28 paragraphs')
for old, current in zip(old_map['paragraphs'], paragraphs):
    check(current['paragraph_id'] == old['paragraph_id'], 'paragraph ID changed')
    check(current['text'] == old['text'], 'paragraph body changed: ' + current['paragraph_id'])
    check(current['text'] in manuscript, 'manuscript/map text mismatch: ' + current['paragraph_id'])
    check(current['claim_ids'] == [mapping.get(c, c) for c in old['claim_ids']], 'paragraph claim conversion: ' + current['paragraph_id'])
    check(current['source_ids'] == [mapping.get(s, s) for s in old['source_ids']], 'paragraph source conversion: ' + current['paragraph_id'])
    check(not set(current['claim_ids']) & audit_ids, 'audit claim in manuscript')
    check(set(current['claim_ids']) <= claim_ids, 'missing paragraph claim')
    check(set(current['source_ids']) <= source_ids, 'missing paragraph source')
characters = sum(sum(not c.isspace() for c in p['text']) for p in paragraphs)
with_spaces = sum(len(p['text']) for p in paragraphs)
check((characters, with_spaces) == (5909, 5928), 'paragraph character counts')

for row in records['question_updates']:
    check(set(row['claim_ids']) <= claim_ids, 'question claim reference: ' + row['id'])
    check(not set(row['claim_ids']) & audit_ids, 'audit claim in question book evidence')
for row in records['new_figures']:
    check(not set(row['claim_ids']) & audit_ids, 'audit claim in figure book evidence')
statuses = {r['id']: r['status'] for r in records['question_updates']}
check(Counter(statuses.values()) == Counter({'限定的回答': 4, '調査中': 1}), 'question status counts')
check(statuses['Q25-05'] == '調査中', 'Q25-05 status')
expected_next = {'source': 'S-B14-027', 'claim': 'C-B14-066', 'search': 'L-B14-042', 'unresolved': 'U-B14-025', 'comparison': 'M-B14-021', 'history': 'H-B14-029', 'figure': 'F-CH25-07'}
check(records['next_ids'] == expected_next, 'next IDs')
check(records['migration_independently_reviewed'] is False, 'migration independent review must remain pending')
check(records['scientifically_accepted_questions'] == 0, 'scientific acceptance')

for path in ROOT.rglob('*.json'):
    try:
        read(path)
    except Exception as exc:
        errors.append(str(path.relative_to(ROOT)) + ': ' + str(exc))

reference_run = subprocess.run([sys.executable, str(ROOT / 'maintenance/check_reference_conversion.py')],
                               capture_output=True, text=True)
try:
    reference_check = json.loads(reference_run.stdout)
    check(reference_run.returncode == 0 and reference_check['passed'], 'embedded ID conversion check')
except Exception as exc:
    reference_check = {}
    errors.append('embedded ID conversion check: ' + str(exc))

result = {
    'author_agent': 'research_b14', 'date_jst': '2026-11-22',
    'check_type': '作成担当による移行の構造・bytes・参照の検査。独立検証ではない。',
    'passed': not errors, 'errors': errors,
    'external_root_unchanged_files': len(relocations['external_root_files']),
    'relocated_original_files': len(relocations['relocations']),
    'historical_files_preserved': relocations['historical_files_preserved'],
    'pre_collision_current_files': relocations['pre_collision_current_files'],
    'identity_mapping_records': len(identity['records']), 'reused_other_batch_sources': len(reuse),
    'claims_with_unchanged_factual_text': len(old_claims), 'body_paragraphs_unchanged': len(paragraphs),
    'body_characters_excluding_whitespace': characters, 'body_characters_with_internal_spaces': with_spaces,
    'question_statuses': statuses, 'book_claims': len(claim_ids - audit_ids),
    'audit_claims': sorted(audit_ids),
    'embedded_id_values_checked': reference_check.get('id_bearing_json_values_matched'),
    'inherited_markdown_id_lines_checked': len(reference_check.get('all_inherited_markdown_id_lines', [])),
    'independent_migration_review': '初回独立レビューの指摘を修正。修正後の独立再確認待ち。',
    'scientific_acceptance': False,
}
print(json.dumps(result, ensure_ascii=False, indent=2))
sys.exit(0 if not errors else 1)
