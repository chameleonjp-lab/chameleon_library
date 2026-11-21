"""One-time relocation of the local B14 draft; immutable inputs are never edited.

Authorized by the parent on 2026-11-22. This is an author migration, not an
independent review. Re-execution is refused after the migration manifest exists.
"""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import copy
import hashlib
import json
import re
import shutil

WORK = Path('/workspace/scratch/1fb5b16a06ba')
REPO = WORK / 'chameleon_library'
BATCH = REPO / 'research/batches/B14'
FOLLOWUP = BATCH / 'followups/2026-11-22-history-book'
BACKUP = WORK / 'b14-ours-before-collision'
EXTERNAL = WORK / 'external-pr34/research/batches/B14'
OLD_PREFIX = 'research/batches/B14'
NEW_PREFIX = OLD_PREFIX + '/followups/2026-11-22-history-book'
ORIGIN = 'local-research-b14-20261122'
EXTERNAL_ORIGIN = 'github-pr34-d40b6240d14f13b129a2917262ab84abcac7c440'
BASE = 'a1d567a0ddcf362a400bb9ed33dda9ff44e26958'
ORIGINAL_BASE = '9f92f2a04164e15e2e5f9cf560a61f847c736db0'
OFFSETS = {'S': 17, 'C': 34, 'L': 23, 'U': 14, 'M': 7, 'H': 15}
TABLES = {
    'sources.json': ('new_sources', 'S'),
    'claims.json': ('new_claims', 'C'),
    'search-log.json': ('new_searches', 'L'),
    'unresolved.json': ('new_unresolved', 'U'),
    'figure-designs.json': ('new_figures', 'F'),
    'study-comparisons.json': ('new_comparisons', 'M'),
    'history-records.json': ('new_history_records', 'H'),
}


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + '\n')


def convert_id(value):
    m = re.fullmatch(r'([SCLUMH])-B14-(\d{3})', value)
    if m:
        return f'{m[1]}-B14-{int(m[2]) + OFFSETS[m[1]]:03}'
    m = re.fullmatch(r'F-CH25-(\d{2})', value)
    if m:
        return f'F-CH25-{int(m[1]) + 3:02}'
    return value


def convert_text(value):
    # The second endpoint of an abbreviated range needs its own prefix first.
    value = re.sub(r'([SCLUMH])-B14-(\d{3})([/〜–—~・、,])(?P<end>\d{3})',
                   lambda m: f'{m[1]}-B14-{m[2]}{m[3]}{m[1]}-B14-{m["end"]}', value)
    value = re.sub(r'F-CH25-(\d{2})([/〜–—~・、,])(\d{2})',
                   lambda m: f'F-CH25-{m[1]}{m[2]}F-CH25-{m[3]}', value)
    value = re.sub(r'(?<![A-Za-z0-9_-])(?:[SCLUMH]-B14-\d{3}|F-CH25-\d{2})(?![A-Za-z0-9_-])',
                   lambda m: convert_id(m[0]), value)
    value = value.replace(OLD_PREFIX + '/', NEW_PREFIX + '/')
    shorthand = {
        'C026/027': 'C-B14-060/C-B14-061',
        'M001–006': 'M-B14-008〜M-B14-013',
        'M007–013': 'M-B14-014〜M-B14-020',
        'M001–013': 'M-B14-008〜M-B14-020',
        '次M014': '次M-B14-021',
        '次MはM-B14-021': '次MはM-B14-021',
        '5問とも限定的回答': '4問は限定的回答、Q25-05は調査中',
        '全5問が限定的回答': '4問が限定的回答、Q25-05が調査中',
        '全5件が限定的回答': '4件が限定的回答、Q25-05が調査中',
        '全5問の限定的回答': '4問の限定的回答とQ25-05の調査中',
    }
    for a, b in shorthand.items():
        value = value.replace(a, b)
    return value


if (FOLLOWUP / 'migration/file-relocation-manifest.json').exists():
    raise SystemExit('Migration already recorded; refusing to overwrite.')

protection = read(BACKUP / 'protection-manifest.json')
original_files = protection['files']
assert len(original_files) == 78
for item in original_files:
    assert digest(BACKUP / item['path']) == item['sha256'], item['path']
    assert digest(BATCH / item['path']) == item['sha256'], item['path']

external_files = [
    {'path': str(p.relative_to(EXTERNAL)), 'sha256': digest(p), 'bytes': p.stat().st_size}
    for p in sorted(EXTERNAL.rglob('*')) if p.is_file()
]
assert len(external_files) == 63
external_questions = {q['id']: q for q in read(EXTERNAL / 'questions.json')}

# Copy the protected local work before replacing the root of B14.
for item in original_files:
    target = FOLLOWUP / item['path']
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BACKUP / item['path'], target)
    assert digest(target) == item['sha256']

current_files = [r for r in original_files if Path(r['path']).parts[0] not in {'drafts', 'reviews'}]
protected_files = [r for r in original_files if r not in current_files]
for item in current_files:
    target = FOLLOWUP / 'drafts/pre-collision-current' / item['path']
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BACKUP / item['path'], target)
    assert digest(target) == item['sha256']

# The external PR root is copied byte-for-byte. Only the new followup is ours.
for item in list(BATCH.iterdir()):
    if item.name == 'followups':
        continue
    if item.is_dir():
        shutil.rmtree(item)
    else:
        item.unlink()
for item in external_files:
    target = BATCH / item['path']
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(EXTERNAL / item['path'], target)
    assert digest(target) == item['sha256']

# Historical drafts and all pre-existing review files keep their exact bytes.
for item in current_files:
    target = FOLLOWUP / item['path']
    target.write_text(convert_text((BACKUP / item['path']).read_text()))

now = datetime.now(ZoneInfo('Asia/Tokyo')).isoformat()
id_rows = []
tables = {}
for filename, (field, prefix) in TABLES.items():
    old = read(BACKUP / filename)
    current = read(FOLLOWUP / filename)
    assert [convert_id(x['id']) for x in old] == [x['id'] for x in current]
    for position, (before, after) in enumerate(zip(old, current)):
        origin = {
            'origin': ORIGIN,
            'original_path': OLD_PREFIX + '/' + filename,
            'old_id': before['id'],
            'original_file_sha256': digest(BACKUP / filename),
        }
        after['origin_record'] = origin
        after['canonical_record'] = {
            'path': NEW_PREFIX + '/records.json',
            'array': field,
            'json_pointer': f'/{field}/{position}',
            'id': after['id'],
        }
        id_rows.append({**origin, 'new_id': after['id'],
                        'new_path': NEW_PREFIX + '/records.json',
                        'new_json_pointer': f'/{field}/{position}',
                        'view_path': NEW_PREFIX + '/' + filename})
    tables[field] = current

same_source = [
    ('S-B14-019', 'S-B14-014', 'same_web_page', '2016年博物館記事。現在表示の観測は締切後監査で、本版に不採用。'),
    ('S-B14-021', 'S-B14-015', 'same_web_page', '2020年博物館記事。既存研究と同じ経緯紹介で、追加独立研究ではない。'),
    ('S-B11-003', 'S-B14-001', 'same_consulted_edition', 'PlinyのMayhoff1909電子本文。'),
    ('S-B11-008', 'S-B14-003', 'same_consulted_edition', 'Browne1672年第6版の同じ章。'),
    ('S-B11-012', 'S-B14-004', 'same_publication_different_access', 'Perrault1669。こちらのOCRと外部の該当画像確認を区別。'),
    ('S-B05-001', 'S-B14-006', 'same_article', '舌2004。同じ原著を独立研究へ二重加算しない。'),
    ('S-B03-001', 'S-B14-007', 'same_article', '色2015。方法別の分母を保持。'),
    ('S-B01-004', 'S-B14-009', 'same_article', 'Daza2016。同じBu154を2020と共有。'),
    ('S-B01-005', 'S-B14-010', 'same_article', 'Daza2020。公開稿・最終版の閲覧範囲を区別。'),
    ('S-B02-047', 'S-B14-011', 'same_article', 'B. nana2021。2タイプ標本と別の比較群を区別。'),
    ('S-B04-012', 'S-B14-013', 'same_correction_notice', '2026年の正式訂正。元B04の題名票は変更しない。'),
    ('S-B11-002', 'S-B14-002', 'same_work_different_language_or_edition', 'Aristotleの英訳とギリシア語校訂本文。確認範囲を合算しない。'),
    ('S-B14-018', 'S-B14-003', 'same_work_different_edition', 'Browne1646年初版と1672年第6版。異版比較を同一本文としない。'),
    ('S-B14-022', 'S-B14-016', 'related_work_different_edition_and_access', 'Belon1555年版抜粋と1553年版の書誌。1553年本文を取得したとはしない。'),
]
relationships = [dict(source_id=a, related_source_id=b, relationship=kind,
                      related_origin=EXTERNAL_ORIGIN, note=note,
                      adds_independent_study=False) for a, b, kind, note in same_source]
for source in tables['new_sources']:
    for relation in relationships:
        if relation['source_id'] == source['id']:
            source.setdefault('source_relationships', []).append(relation)
            if relation['relationship'] == 'same_web_page':
                source['same_source_as'] = relation['related_source_id']

for claim in tables['new_claims']:
    claim['review_status'] = '移行前の科学内容は独立AI確認・修正再確認済み。今回のID移行と参照対応は作成担当の点検段階で、独立検証は未実施。'
    claim['migration_independently_reviewed'] = False
    claim['legacy_review_scope'] = 'migration/identity-map.jsonのoriginと旧番号を通して、移行前のreviewsを参照する。'

questions = read(FOLLOWUP / 'questions.json')
for question in questions:
    question['canonical_update_record'] = NEW_PREFIX + '/records.json#question_updates'
    question['status_before_in_external_pr34'] = external_questions[question['id']]['status']
    question['status_before_in_local_draft'] = next(q['status'] for q in read(BACKUP / 'questions.json') if q['id'] == question['id'])
    question['acceptance_note'] = '移行前の根拠確認を継承。現行IDへの移行と質問状態の調整は独立検証待ち。科学的受入・章全体受入ではない。'
    question['migration_independently_reviewed'] = False
    if question['id'] == 'Q25-05':
        question['status'] = '調査中'
        question['status_change_reason'] = '日本語2例は色素と結晶を併記する説明の存在を示すが、訂正が一般書へ反映された過程や締切時点で古説が残る範囲までは確認していない。一般書の版比較と締切前のウェブ保存版が不足するため、外部PR34と同じ調査中へ保守的に揃える。'
        question['answer'] = 'この問いは調査中である。2015年の日本語研究紹介と2022年の教育記事が結晶と色素を併記する例は確認したが、一般書への訂正の反映過程、普及の割合、更新速度まではわからない。2020年の琥珀再同定、2025年のCalumma改訂、2026年1月の視神経論文の訂正は異なる種類の更新であり、一般向け説明へ反映された証拠と分けて扱う。\n\n11月22日に確認した2016年博物館記事と大学保存頁の表示は、11月20日以前の保存版がないため本版の根拠から除外し、C-B14-060/C-B14-061として資料監査・次版候補へ保持する。'

for issue in tables['new_unresolved']:
    if issue['id'] == 'U-B14-023':
        issue['reason'] += ' 日本語の研究紹介と教育記事の2例だけでは、訂正前後の同じ一般書の版、反映時期、更新しなかった説明の分布を比較できない。Q25-05を調査中へ戻す理由である。'
        issue['migration_status_decision'] = 'Q25-05は限定的回答から調査中へ。新しい未解決番号は発行せず、この不足を追記する。'
    if issue['id'] == 'U-B14-024':
        issue['reason'] += ' 外部PR34のC-B14-021の現在表示も同じ問題を持つため、移行で本版へ再採用しない。'

reuse = read(FOLLOWUP / 'data/cross-batch-reuse.json')
old_reuse_ids = [r['source_id'] for r in read(BACKUP / 'data/cross-batch-reuse.json')]
assert [r['source_id'] for r in reuse] == old_reuse_ids and len(old_reuse_ids) == 11
next_ids = dict(source='S-B14-027', claim='C-B14-066', search='L-B14-042',
                unresolved='U-B14-025', comparison='M-B14-021', history='H-B14-029',
                figure='F-CH25-07')
records = {
    'schema_version': '1.0', 'batch': 'B14', 'version': '0.3-migrated',
    'base_commit': BASE, 'research_origin_base_commit': ORIGINAL_BASE,
    'edition_cutoff': '2026-11-20', 'research_date': '2026-11-22',
    'created_at_jst': now, 'origin': ORIGIN,
    'scope': '別実行のPR34直下記録を保ち、独立に作成した研究史稿を追加追補へ移行。新規採番は参照衝突の解消であり、新しい独立研究を97件行った意味ではない。',
    'canonical_role': 'この追補の新規番号定義と質問更新の正本。sources/claims等は同じ配列の読みやすいビュー。',
    **tables, 'question_updates': questions,
    'issue_updates': [], 'closed_issue_ids': [], 'additional_readings': reuse,
    'counts': dict(sources=26, claims=65, searches=41, unresolved=24, figures=6,
                   comparisons=20, histories=28, questions=5),
    'counts_scope': '外部PR34直下台帳とこの追補の累積。原著数・独立研究数ではない。',
    'added_record_totals': {filename: len(tables[field]) for filename, (field, _) in TABLES.items()},
    'next_ids': next_ids, 'independent_studies_added': 0,
    'scientific_completion': False, 'scientifically_accepted_questions': 0,
    'migration_independently_reviewed': False,
    'prior_reviews_scope': '移行前の科学内容。旧番号はmigration/identity-map.jsonの出自付き対応で解決。',
    'external_baseline': {'origin': EXTERNAL_ORIGIN, 'pr': 34,
                          'head_commit': 'd40b6240d14f13b129a2917262ab84abcac7c440',
                          'merged': False, 'root_modified': False},
}
save(FOLLOWUP / 'records.json', records)
for filename, (field, _) in TABLES.items():
    save(FOLLOWUP / filename, tables[field])
save(FOLLOWUP / 'questions.json', questions)

paragraph_map = read(FOLLOWUP / 'manuscript-candidate/paragraph-map.json')
original_paragraphs = read(BACKUP / 'manuscript-candidate/paragraph-map.json')['paragraphs']
assert [p['text'] for p in paragraph_map['paragraphs']] == [p['text'] for p in original_paragraphs]
for paragraph in paragraph_map['paragraphs']:
    paragraph['review_status'] = '移行前の本文は独立AI確認済み。本文文字列は変更せず、ID対応の移行は独立検証待ち。'
    paragraph['migration_independently_reviewed'] = False
    paragraph['canonical_claim_record'] = NEW_PREFIX + '/records.json#new_claims'
paragraph_map['version'] = '0.3-migrated'
paragraph_map['migration_body_unchanged'] = True
save(FOLLOWUP / 'manuscript-candidate/paragraph-map.json', paragraph_map)
audit = read(FOLLOWUP / 'audit/web-observations-after-cutoff.json')
audit['claims'] = [c for c in tables['new_claims'] if not c['book_adoption']]
audit['external_related_audit_claim'] = 'C-B14-021'
audit['migration_rule'] = '外部の現在表示記録と統合して本版へ戻さない。'
save(FOLLOWUP / 'audit/web-observations-after-cutoff.json', audit)

state = read(FOLLOWUP / 'project-state.json')
state.update(version='0.3-migrated', base_commit=BASE, research_origin_base_commit=ORIGINAL_BASE,
             followup=NEW_PREFIX, canonical_records='records.json',
             deliverable_stage='移行前の科学内容は独立確認済み。PR34との番号衝突を避けた追補移行を作成担当が実施。移行の独立検証待ち。科学的受入0。',
             migration_independently_reviewed=False)
state['next_ids'] = {'S': next_ids['source'], 'C': next_ids['claim'], 'L': next_ids['search'],
                     'U': next_ids['unresolved'], 'M': next_ids['comparison'],
                     'H': next_ids['history'], 'F': next_ids['figure']}
state['question_statuses'] = {q['id']: q['status'] for q in questions}
state['counts_scope'] = 'この追補のみ。外部直下台帳との累積件数はrecords.jsonのcounts。'
state['counts']['manuscript_characters_excluding_whitespace'] = 5909
state['origin'] = ORIGIN
save(FOLLOWUP / 'project-state.json', state)

save(FOLLOWUP / 'input-audit.json', {
    'base_commit': BASE, 'research_origin_base_commit': ORIGINAL_BASE, 'origin': ORIGIN,
    'checked_at': '2026-11-22', 'external_pr34_head': 'd40b6240d14f13b129a2917262ab84abcac7c440',
    'external_maximum_ids': {'S': 'S-B14-017', 'C': 'C-B14-034', 'L': 'L-B14-023',
                             'U': 'U-B14-014', 'M': 'M-B14-007', 'H': 'H-B14-015', 'F': 'F-CH25-03'},
    'migration_offsets': {**OFFSETS, 'F-CH25': 3}, 'prior_input_audit': 'drafts/pre-collision-current/input-audit.json',
    'classification': read(BACKUP / 'input-audit.json')['classification'],
    'reused_source_ids_unchanged': old_reuse_ids, 'canonical_records': 'records.json',
    'migration_independently_reviewed': False,
})

save(FOLLOWUP / 'migration/identity-map.json', {
    'created_at_jst': now, 'origin': ORIGIN, 'external_origin': EXTERNAL_ORIGIN,
    'origin_snapshot': str(BACKUP), 'origin_snapshot_manifest_sha256': digest(BACKUP / 'protection-manifest.json'),
    'rule': '旧IDはoriginと元パスを伴って解決。外部PR34の同じ旧IDへ置き換えて読まない。',
    'offsets': {**OFFSETS, 'F-CH25': 3}, 'records': id_rows,
    'reused_other_batch_source_ids_unchanged': old_reuse_ids,
    'question_ids_unchanged': [q['id'] for q in questions],
    'paragraph_ids_unchanged': [p['paragraph_id'] for p in paragraph_map['paragraphs']],
    'scientific_acceptance': False, 'independent_migration_review': '未実施',
})
save(FOLLOWUP / 'migration/source-relationships.json', {
    'scope': '同じ原資料・別版・別言語を区別する出自付き対応。独立研究数の確定ではない。',
    'records': relationships, 'independent_study_count': None,
})
save(FOLLOWUP / 'migration/question-status-decision.json', {
    'question_id': 'Q25-05', 'origin': ORIGIN, 'old_status': '限定的回答', 'status': '調査中',
    'reason': next(q['status_change_reason'] for q in questions if q['id'] == 'Q25-05'),
    'unresolved_ids': ['U-B14-023', 'U-B14-024'], 'new_unresolved_created': False,
    'manuscript_body_changed': False, 'independently_reviewed': False,
})
save(FOLLOWUP / 'migration/view-register.json', {
    'canonical': 'records.json',
    'views': [{'path': filename, 'canonical_array': field, 'records': len(tables[field])}
              for filename, (field, _) in TABLES.items()] +
             [{'path': 'questions.json', 'canonical_array': 'question_updates', 'records': 5}],
    'edit_rule': 'records.jsonの該当配列を正本とし、同じ配列をビューへ反映する。重複する定義として数えない。',
})
save(FOLLOWUP / 'drafts/pre-collision-current-manifest.json', {
    'origin': ORIGIN, 'frozen_at_jst': now, 'files': current_files, 'file_count': len(current_files),
    'root': 'drafts/pre-collision-current',
    'scope': '移行前の現行38ファイル。元の固定draftsと過去reviews40ファイルは追補内で別にそのまま保持。元全78ファイルはscratchの保護複写にも保持。',
})

for name in ['build_records.py', 'build_manuscript.py', 'apply_review.py']:
    write(FOLLOWUP / 'maintenance' / name,
          '"""移行前の生成器は旧番号を再発行するため、現行では実行しない。"""\n'
          'raise SystemExit("この生成器は移行後に無効化しました。元コードはdrafts/pre-collision-current/maintenance/に保存。正本records.jsonを参照してください。")')

write(FOLLOWUP / 'README.md', '''# B14 研究史・本文化追補

この追補は、別実行の外部PR34と同じB14番号が重なったため、こちらで作成した調査稿を移したものです。外部PR34の直下台帳・固定稿・レビューはバイト単位で変更していません。現行IDをS+17、C+34、L+23、U+14、M+7、H+15、F-CH25+3で割り当てました。

## 正本と読みやすい表示

[records.json](records.json)が新規番号と質問更新の正本です。[sources.json](sources.json)、[claims.json](claims.json)、検索・未解決・方法比較・史的記録・図表の各JSONは同じ配列のビューです。資料9件、主張31件、検索18件、未解決10件、標準M台帳13件、史的記録13件、図表3件を追加の番号で保持します。既存他バッチ資料11件の番号は変えていません。資料・主張・再採番の件数を独立研究数へ変えません。

質問4件は限定的回答、Q25-05は調査中です。日本語記事2例だけでは一般書への訂正の反映過程を確かめられず、締切前のウェブ保存版も不足するため、保守的に状態を揃えました。科学的受入は0、人の専門家による査読は未了です。

[CH25本文候補](manuscript-candidate/CH25-v0.1.md)の28段落は文字列を変更していません。空白を除いて5,909字、本文内の空白を含む元計数で5,928字です。[段落対応表](manuscript-candidate/paragraph-map.json)の主張・資料番号だけを現行IDへ対応させました。締切後観測のC-B14-060/C-B14-061と除外済みP-CH25-026は本版本文へ戻していません。

## 移行の出自と確認段階

[ID対応](migration/identity-map.json)、[同じ資料・別版の対応](migration/source-relationships.json)、[ファイルの移動hash](migration/file-relocation-manifest.json)を保存しました。旧番号は実行元と元パスを伴って読み、外部PR34の同じ番号と混同しません。

移行前の科学内容には独立AIレビューと修正後再確認があります。そのレビューと固定初稿のbytesは保持しました。今回の移行は作成担当の点検段階で、独立検証はまだ行っていません。過去レビューの範囲は[移行後のレビュー案内](reviews/migration-scope.md)で区別しています。

情報締切は2026-11-20、閲覧日は2026-11-22日本時間。B00の241種・12属を維持します。
''')
write(FOLLOWUP / '01-report.md', '# B14 質問別報告（移行版）\n\n正本はrecords.json。情報締切2026-11-20、閲覧2026-11-22日本時間。4問が限定的回答、Q25-05が調査中。移行の独立検証は未実施、科学的受入0。\n\n' +
      '\n\n'.join(f"## {q['id']}　{q['question_text']}\n\n状態：{q['status']}。\n\n{q['answer']}\n\n本版の主張：{', '.join(q['claim_ids'])}。\n\n締切後監査：{', '.join(q['audit_claim_ids']) or 'なし'}。\n\n残件：{', '.join(q['unresolved_ids'])}。" for q in questions))
write(FOLLOWUP / '06-unresolved.md', '# B14 未解決（移行版）\n\n正本はrecords.jsonのnew_unresolved。移行時に新しいU番号は発行せず、Q25-05の状態判断をU-B14-023/024へ追記しました。\n\n' +
      '\n\n'.join(f"## {u['id']}　{u['issue']}\n\n{u['reason']}\n\n次：{u['next_step']}" for u in tables['new_unresolved']))
write(FOLLOWUP / '08-handoff.md', '''# B14 本文化追補の引継ぎ

外部PR34のB14直下を保ち、こちらの稿をこの追補に置きました。正本はrecords.json、各種類のJSONは読みやすいビューです。移行前の固定稿、過去レビュー、現行稿の保護版は変更しません。旧番号の解決にはmigration/identity-map.jsonのorigin・元パス・旧IDを使います。

次番号はS-B14-027、C-B14-066、L-B14-042、U-B14-025、M-B14-021、H-B14-029、F-CH25-07です。既存他バッチ資料11件は同じ番号で保持しています。

Q25-05は調査中へ揃えました。一般書の版比較と締切前ウェブ保存版が不足し、日本語2例だけでは訂正の反映過程まで確かめられません。U-B14-023/024を参照してください。締切後観測C-B14-060/061は本版不採用を維持します。

B19は本文28段落を変更せず、主張・資料・図表番号を新対応へ更新してください。本文は空白除外5,909字です。移行前の独立確認は科学内容の明記範囲のみで、今回の番号変換・配置・質問状態の調整は別担当の独立検証待ちです。科学的受入0を維持します。
''')
write(FOLLOWUP / '09-verification.md', '''# B14 移行版の確認段階

こちらの元78ファイルをscratchへ複写し、SHA-256の一致を確認してから移しました。固定draftsと過去reviewsはbytes不変で、現行38ファイルの移行前もdrafts/pre-collision-currentへ保存しました。外部PR34の直下63ファイルは変更していません。

新番号は正本records.jsonへ登録し、各JSONビュー、本文段落の主張・資料参照へ反映しました。本文28段落自体は変更していません。作成担当の検査はmigration/author-check.jsonへ記録します。移行の独立検証は未実施です。

過去の科学内容の独立レビューと今回の移行検査を混同しません。科学的受入と章全体受入は0です。
''')
write(FOLLOWUP / 'reviews/migration-scope.md', '''# 過去レビューと今回の移行を区別する

このフォルダの既存7ファイルは、local-research-b14-20261122の移行前稿を対象とした記録であり、bytesを変更していません。記載された旧S/C/L/U/M/H/F番号はmigration/identity-map.jsonでこの実行の出自を指定して解決します。外部PR34の同じ番号や、別実行のreviewer=/rootを今回の記録へ置き換えません。

初稿31主張の独立確認と4指摘の修正後再確認は移行前の科学内容に関するものです。今回のID変換、配置、正本records作成、Q25-05の状態調整を独立して検証した記録ではありません。移行の独立検証結果は、後から別ファイルへ保存します。
''')
evidence = (FOLLOWUP / 'evidence.md').read_text()
write(FOLLOWUP / 'evidence.md', '正本は[records.json](records.json)です。claims.jsonは同じnew_claims配列のビューです。\n\n' + evidence)
manuscript = (FOLLOWUP / 'manuscript-candidate/CH25-v0.1.md').read_text()
manuscript = manuscript.replace('> 本文化候補 v0.2。', '> 本文化候補 v0.3（番号移行版）。')
manuscript = manuscript.replace('修正後の独立再確認で4指摘すべて解決。', '移行前の独立再確認で4指摘すべて解決。今回のID移行は独立検証待ち。')
write(FOLLOWUP / 'manuscript-candidate/CH25-v0.1.md', manuscript)
write(FOLLOWUP / 'manuscript-candidate/README.md', '''# CH25 本文化候補・番号移行版

本文28段落は移行前と同じ文字列です。空白除外5,909字、元の空白込み計数5,928字。P-CH25-026は引き続き締切後監査へ分離しています。paragraph-map.jsonの主張・資料番号をrecords.jsonの現行IDへ対応させました。

過去の科学内容の独立確認と、今回のID移行の検証は別です。今回の移行は独立検証待ち、科学的受入0です。
''')
save(FOLLOWUP / 'verification.json', {
    'batch': 'B14', 'version': '0.3-migrated', 'date': '2026-11-22',
    'stage': '作成担当による移行。独立検証待ち。',
    'canonical_records': 'records.json', 'author_check': 'migration/author-check.json',
    'prior_scientific_review': 'reviews/independent-review.json',
    'prior_scientific_recheck': 'reviews/independent-recheck.json',
    'prior_review_origin': ORIGIN, 'migration_independently_reviewed': False,
    'scientific_acceptance': False, 'whole_chapter_accepted': False, 'human_peer_review': False,
    'body_paragraphs': 28, 'body_characters_excluding_whitespace': 5909,
    'body_characters_with_internal_spaces': 5928,
})

# Record every relocated original file, including unchanged historical material.
relocations = []
for item in original_files:
    target = FOLLOWUP / item['path']
    frozen = item in protected_files
    if frozen:
        assert digest(target) == item['sha256'], item['path']
    row = {'origin': ORIGIN, 'original_path': OLD_PREFIX + '/' + item['path'],
           'original_sha256': item['sha256'], 'original_bytes': item['bytes'],
           'new_path': NEW_PREFIX + '/' + item['path'], 'new_sha256': digest(target),
           'new_bytes': target.stat().st_size, 'protected_bytes_unchanged': frozen,
           'content_role': 'historical_unchanged' if frozen else 'current_migrated'}
    if not frozen:
        row['pre_collision_snapshot'] = NEW_PREFIX + '/drafts/pre-collision-current/' + item['path']
        row['pre_collision_snapshot_sha256'] = digest(FOLLOWUP / 'drafts/pre-collision-current' / item['path'])
        assert row['pre_collision_snapshot_sha256'] == item['sha256']
    relocations.append(row)
for item in external_files:
    assert digest(BATCH / item['path']) == item['sha256'], item['path']
save(FOLLOWUP / 'migration/file-relocation-manifest.json', {
    'created_at_jst': now, 'origin': ORIGIN, 'external_origin': EXTERNAL_ORIGIN,
    'protected_scratch_copy': str(BACKUP),
    'protected_scratch_manifest_sha256': digest(BACKUP / 'protection-manifest.json'),
    'original_files': len(original_files), 'historical_files_preserved': len(protected_files),
    'pre_collision_current_files': len(current_files), 'relocations': relocations,
    'external_root_files': external_files, 'external_root_hash_mismatches': [],
    'id_mapping_records': len(id_rows), 'independently_reviewed': False,
    'note': '移行後の検査で現行ファイルを追加修正した場合は、この現行hash表も更新する。保護元・固定稿・過去レビューのhashは変えない。',
})
print(json.dumps({'followup': str(FOLLOWUP), 'moved_files': len(original_files),
                  'protected_historical_files': len(protected_files), 'pre_collision_current_files': len(current_files),
                  'external_unchanged_files': len(external_files), 'id_mapping_records': len(id_rows),
                  'next_ids': next_ids, 'independent_migration_review': '未実施'}, ensure_ascii=False))
