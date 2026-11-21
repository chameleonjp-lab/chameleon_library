#!/usr/bin/env python3
"""B19統合担当の実装を使わず、保存された元稿・台帳から再照合する。

読取専用。原著の再取得・科学的受入・Git操作は行わない。
標準出力のJSONを、新しいレビュー記録へ保存して使う。
"""
from pathlib import Path
import collections
import datetime
import hashlib
import json
import re


HERE = Path(__file__).resolve().parent
P = HERE.parent
R = next(p for p in P.parents if (p / 'docs/research').is_dir())
checks = []
cache = {}


def read(p):
    return json.loads(p.read_text())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(name, condition, detail=None):
    checks.append({'check': name, 'passed': bool(condition), 'detail': detail})


def source_rows(path, kind):
    if path not in cache:
        cache[path] = read(R / path)
    data = cache[path]
    if isinstance(data, list):
        return data
    keys = ['new_claims', 'claims'] if kind == 'claim' else ['new_sources', 'sources']
    return [row for key in keys for row in data.get(key, [])]


def resolve(path, kind, identifier):
    rows = [r for r in source_rows(path, kind)
            if r.get('id', r.get('source_id')) == identifier]
    check('one canonical record', len(rows) == 1, {'path': path, 'id': identifier})
    return rows[0] if len(rows) == 1 else {}


def markdown_body(path):
    blocks = [b.strip() for b in re.split(r'\n\s*\n', path.read_text())
              if b.strip() and not b.lstrip().startswith('#')]
    return [clean for block in blocks
            if (clean := re.sub(r'<!--.*?-->\s*', '', block, flags=re.S).strip())]


paragraphs = read(P / 'paragraph-map.json')['paragraphs']
by_id = {r['paragraph_id']: r for r in paragraphs}
check('94 unique paragraphs', len(paragraphs) == len(by_id) == 94)
counts = {}
for chapter in sorted({r['chapter_id'] for r in paragraphs}):
    rows = [r for r in paragraphs if r['chapter_id'] == chapter]
    check('manuscript paragraphs match map',
          markdown_body(P / f'{chapter}-manuscript.md') == [r['text'] for r in rows], chapter)
    counts[chapter] = {
        'paragraphs': len(rows),
        'characters': sum(len(re.sub(r'\s', '', r['text'])) for r in rows),
        'new_in_this_execution': True,
    }

for row in paragraphs:
    pid = row['paragraph_id']
    check('paragraph SHA-256', hashlib.sha256(row['text'].encode()).hexdigest() == row['text_sha256'], pid)
    check('paragraph character count', len(re.sub(r'\s', '', row['text'])) == row['body_characters_excluding_whitespace'], pid)
    check('source manuscript has identical body', row['text'] in (R / row['source_manuscript']).read_text(), pid)
    check('paragraph to evidence claims', row['claim_ids'] == [e['claim_id'] for e in row['evidence']], pid)
    check('paragraph to evidence source union', set(row['source_ids']) == {s for e in row['evidence'] for s in e['source_ids']}, pid)
    check('paragraph scientific acceptance false', row['scientific_acceptance_completed'] is False, pid)
    for evidence in row['evidence']:
        claim = resolve(evidence['record_path'], 'claim', evidence['claim_id'])
        check('claim source set copied', set(claim.get('source_ids', claim.get('sources', []))) == set(evidence['source_ids']), [pid, evidence['claim_id']])
        check('claim exact locations copied', bool(evidence['exact_locations']) and claim.get('exact_locations') == evidence['exact_locations'], [pid, evidence['claim_id']])
        check('claim limitations copied', claim.get('limitations') == evidence['limitations'], [pid, evidence['claim_id']])

bibliography = read(P / 'bibliography.json')
bib = {r['source_id']: r for r in bibliography['entries']}
check('50 unique bibliography entries', len(bib) == len(bibliography['entries']) == 50)
check('bibliography equals paragraph source set', set(bib) == {s for r in paragraphs for s in r['source_ids']})
for sid, entry in bib.items():
    source = resolve(entry['record_path'], 'source', sid)
    for field, value in entry.items():
        if field in source:
            check('canonical bibliographic field', value == source[field], [sid, field])
    check('source to paragraph reverse links', sorted(entry['paragraph_ids']) == sorted(r['paragraph_id'] for r in paragraphs if sid in r['source_ids']), sid)
check('independent study count not asserted', bibliography['independent_study_count'] is None)

index = read(P / 'index-candidates.json')['entries']
index_links = 0
check('30 index candidates', len(index) == 30)
for entry in index:
    check('index candidate has paragraphs', bool(entry['paragraph_ids']), entry['term'])
    for pid in entry['paragraph_ids']:
        index_links += 1
        check('index paragraph exists', pid in by_id, [entry['term'], pid])
        if pid in by_id:
            check('index term occurs or names section', entry['term'] in by_id[pid]['text'] or entry['term'] == by_id[pid]['section'], [entry['term'], pid])

input_rows = []
for row in read(P / 'input-manifest.json')['files']:
    actual = sha(R / row['path'])
    check('input source file hash', actual == row['sha256'], row['path'])
    input_rows.append({'path': row['path'], 'sha256': actual})

frozen = []
for manifest, directory in [('drafts/manifest.json', 'drafts/v0.1-initial'),
                            ('drafts/pre-collision-current/manifest.json', 'drafts/pre-collision-current')]:
    rows = read(P / manifest)['files']
    for row in rows:
        check('frozen file preserved', sha(P / directory / row['path']) == row['sha256'], directory + '/' + row['path'])
    frozen.append({'directory': directory, 'files': len(rows), 'manifest_sha256': sha(P / manifest)})

initial = {r['paragraph_id']: r for r in read(P / 'drafts/v0.1-initial/paragraph-map.json')['paragraphs']}
previous = {r['paragraph_id']: r for r in read(P / 'drafts/pre-collision-current/paragraph-map.json')['paragraphs']}
changed_initial = [r['paragraph_id'] for r in paragraphs if r['text'] != initial[r['paragraph_id']]['text']]
changed_migration = [r['paragraph_id'] for r in paragraphs if r['text'] != previous[r['paragraph_id']]['text']]
diff = read(P / 'reviews/revision-diff.json')
check('only declared three initial paragraphs changed', set(changed_initial) == {r['paragraph_id'] for r in diff['changed_body_paragraphs']})
for row in diff['changed_body_paragraphs']:
    pid = row['paragraph_id']
    check('declared old/new text hashes', row['old_sha256'] == initial[pid]['text_sha256'] and row['new_sha256'] == by_id[pid]['text_sha256'], pid)
check('94 paragraphs unchanged since migration input', not changed_migration)
check('post-cutoff paragraph excluded', 'P-CH25-026' not in by_id)
check('two post-cutoff claims excluded', not ({'C-B14-060', 'C-B14-061'} & {c for r in paragraphs for c in r['claim_ids']}))

intake = read(P / 'reviews/parallel-integration-author-record.json')
source_reviews = []
for row in intake['source_reviews']:
    for kind in ['review', 'recheck']:
        actual = sha(R / row[kind])
        check('inherited source review hash', actual == row[kind + '_sha256'], [row['batch'], kind])
        source_reviews.append({'batch': row['batch'], 'kind': kind, 'path': row[kind], 'sha256': actual})

state = read(P / 'manuscript-state.json')
for row in state['chapters']:
    if row.get('written') and not row.get('new_in_this_execution'):
        body = markdown_body(R / row['manuscript_path'])
        mapped = read(R / row['paragraph_map'])
        counts[row['chapter_id']] = {
            'paragraphs': len(body),
            'characters': sum(len(re.sub(r'\s', '', t)) for t in body),
            'new_in_this_execution': False,
        }
        check('inherited chapter paragraph count', len(body) == row['paragraphs'] == len(mapped), row['chapter_id'])
        check('inherited chapter character count', counts[row['chapter_id']]['characters'] == row['body_characters_excluding_whitespace'], row['chapter_id'])
        for text, mapping in zip(body, mapped):
            check('inherited chapter paragraph map opening', text.startswith(mapping['opening']), [row['chapter_id'], mapping['paragraph']])
check('8 partial and 22 unwritten chapters', len(counts) == 8 and len(state['unwritten_chapters']) == 22 and len(state['chapters']) == 30)
check('whole chapters accepted zero', state['full_accepted_chapters'] == 0 and not any(r['whole_chapter_accepted'] for r in state['chapters']))
check('scientific questions accepted zero', state['scientifically_accepted_questions'] == 0)

records = read(P / 'records.json')
cross = read(P / 'cross-chapter-check.json')
check('six comparison records consistent', len(records['new_comparisons']) == 6 and records['new_comparisons'] == cross['comparison_records'])
check('search IDs use collision-free range', [r['id'] for r in records['new_searches']] == [f'L-B19-{i:03}' for i in range(34, 42)])
check('six previous search IDs mapped', intake['search_id_map'] == [
    {'origin': 'this-execution fixed B19 initial/pre-collision', 'old_id': f'L-B19-{i:03}', 'new_id': f'L-B19-{i+12:03}'}
    for i in range(22, 28)])
check('next search/unresolved IDs', records['next_ids']['search'] == 'L-B19-042' and records['next_ids']['unresolved'] == 'U-B19-009')
check('no new source or claim definition at integration', not records['new_sources'] and not records['new_claims'])
check('no new independent study claimed at integration', records['independent_studies_added'] == 0)

before = read(P / 'reviews/bibliography-before-intake-fix.json')
before_by_id = {r['source_id']: r for r in before['entries']}
bib_changes = [sid for sid in bib if bib[sid] != before_by_id[sid]]
expected = ['S-B01-004', 'S-B01-005', 'S-B02-047', 'S-B03-001', 'S-B03-029',
            'S-B04-012', 'S-B05-001', 'S-B11-002', 'S-B11-003', 'S-B11-008', 'S-B11-012']
check('exact eleven bibliography records corrected', set(bib_changes) == set(expected), bib_changes)
provenance = bib['S-B04-012']['title_provenance']
source_b04 = resolve('research/batches/B04/sources.json', 'source', 'S-B04-012')
initial_bib = {r['source_id']: r for r in read(P / 'drafts/v0.1-initial/bibliography.json')['entries']}
check('B04 and B19 initial titles already correct', source_b04['title'] == initial_bib['S-B04-012']['title'] == bib['S-B04-012']['title'])
for field, pathfield in [('B14_initial_incorrect_title', 'B14_initial_record'), ('B14_corrected_citation', 'B14_correction_record')]:
    source = next(r for r in read(R / provenance[pathfield]) if r['source_id'] == 'S-B04-012')
    check('B14 title provenance matches retained record', provenance[field] == source['title'], field)

totals = {
    'new_characters': sum(r['characters'] for r in counts.values() if r['new_in_this_execution']),
    'new_paragraphs': sum(r['paragraphs'] for r in counts.values() if r['new_in_this_execution']),
    'main_characters': sum(r['characters'] for r in counts.values() if not r['new_in_this_execution']),
    'main_paragraphs': sum(r['paragraphs'] for r in counts.values() if not r['new_in_this_execution']),
    'combined_characters': sum(r['characters'] for r in counts.values()),
    'combined_paragraphs': sum(r['paragraphs'] for r in counts.values()),
    'distinct_claim_ids': len({c for r in paragraphs for c in r['claim_ids']}),
    'paragraph_claim_links': sum(len(r['claim_ids']) for r in paragraphs),
    'bibliography_entries': len(bib), 'index_candidates': len(index),
    'index_paragraph_links': index_links, 'cross_chapter_comparisons': 6,
}
check('requested final totals', (totals['new_characters'], totals['new_paragraphs'], totals['main_characters'], totals['main_paragraphs'], totals['combined_characters'], totals['combined_paragraphs']) == (19460, 94, 11246, 56, 30706, 150))
check('state totals agree with recalculation', state['new_body_characters'] == totals['new_characters'] and state['current_body_characters'] == totals['combined_characters'] and state['current_paragraphs'] == totals['combined_paragraphs'])

target_files = sorted(p for p in P.iterdir() if p.is_file())
target_files += [P / 'reviews' / name for name in ['parallel-integration-author-record.json',
                 'author-responses.json', 'author-responses.md', 'bibliography-before-intake-fix.json',
                 'revision-diff.json', 'revision-notes.md', 'intake-self-corrections.json', 'source-review-intake.json']]
output = {
    'reviewer': '/root/research_b14',
    'generated_at_jst': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(),
    'scope': 'ローカルの統合参照・文字列・文字数・出自の独立照合。原著新規再読ではない。',
    'base_main': state['base_main'],
    'chapter_counts': counts, 'totals': totals,
    'fixed_sets': frozen, 'input_files': input_rows, 'inherited_source_review_files': source_reviews,
    'changed_initial_paragraphs': changed_initial, 'changed_migration_paragraphs': changed_migration,
    'bibliography_records_corrected': bib_changes,
    'reviewed_current_files': [{'path': str(f.relative_to(R)), 'sha256': sha(f)} for f in target_files],
    'check_count': len(checks), 'checks': checks,
    'failed_checks': [c for c in checks if not c['passed']],
    'passed': all(c['passed'] for c in checks),
    'new_primary_source_reads': 0, 'scientific_acceptance': False,
}
print(json.dumps(output, ensure_ascii=False, indent=2))
