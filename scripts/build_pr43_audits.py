#!/usr/bin/env python3
"""Build explicit, limited editorial assessments from the selected manuscript.

No scientific acceptance is inferred. The full recount goes to scratch; compact
reviewable reports go into this repository. Old audits are never overwritten.
"""
from collections import Counter, defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
from pathlib import Path
import re

from recount_post37 import audit

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs/research/audits/2026-11-22/pr43-scientific-revision'
BOOK = ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-integrated-book'
EDITORIAL = ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-editorial'


def load(p):
    return json.loads(p.read_text())


def save(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def source_ids(row):
    out = set()
    for key in ['id', 'source_id', 'source_ids']:
        value = row.get(key, [])
        for sid in value if isinstance(value, list) else [value]:
            if isinstance(sid, str) and re.fullmatch(r'S-B\d{2}-\d+', sid):
                out.add(sid)
    return sorted(out)


def main():
    full = audit(ROOT)
    # Keep the huge diagnostic object out of canonical record discovery.
    save(ROOT.parent / 'pr43-current-full-recount.json', full)
    compact = {k: full[k] for k in ['metadata', 'summary', 'per_batch', 'questions', 'input_manifest', 'errors']}
    compact['book'] = {k: v for k, v in full['book'].items() if k != 'paragraphs'}
    compact['full_recount_sha256'] = digest(ROOT.parent / 'pr43-current-full-recount.json')
    save(AUDIT / 'current-recount.json', compact)
    save(AUDIT / 'identifier-and-doi-audit.json', {
        'counts': full['summary']['record_counts_recountable'],
        'duplicates': full['duplicates'], 'unresolved': full['unresolved'],
        'issue_updates': full['issue_updates'],
        'meaning': '番号の登録数と更新の出自。未解決票の総数を現在未解決の論点数や研究数に置き換えない。'})
    accesses = defaultdict(list)
    access_files = []
    for path in sorted((ROOT / 'research/batches/B19/followups').glob('2026-11-22-main-recovery-*/source-access.json')):
        document = load(path)
        access_files.append({'path': str(path.relative_to(ROOT)), 'sha256': digest(path)})
        for key in ['source_records', 'sources', 'records', 'accesses']:
            values = document.get(key, []) if isinstance(document, dict) else document
            if not isinstance(values, list):
                continue
            for i, row in enumerate(values):
                if not isinstance(row, dict):
                    continue
                for sid in source_ids(row):
                    accesses[sid].append({'path': str(path.relative_to(ROOT)), 'pointer': '/' + key + '/' + str(i),
                                         'scope': {k: v for k, v in row.items() if k in [
                                             'actual_access', 'read_scope', 'locations_read', 'access_category_this_round',
                                             'exact_locations_read', 'not_obtained_or_not_read_this_round',
                                             'not_established_by_study_design', 'unread_or_unverified',
                                             'access_category', 'access_scope', 'read_locations', 'unread_scope',
                                             'read_sections', 'access_level', 'range', 'exact_locations',
                                             'limitations', 'limits', 'access_status', 'verified_scope',
                                             'access_limits', 'failed_or_limited_access']}})
            if isinstance(document, list):
                break
    reading = []
    for row in full['sources']:
        reading.append({**row, 'reopened_by_this_editorial_inventory': False,
                        'this_execution_access_records': accesses.get(row['source_id'], [])})
    save(AUDIT / 'source-reading-inventory.json', {
        'generated_at_jst': datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(),
        'meaning': '正本資料ごとの書誌・取得範囲と新しい原資料確認への索引。全件再読や独立研究数の確定を意味しない。',
        'source_rows': len(reading), 'this_execution_access_files': access_files,
        'sources_with_new_access_records': sum(bool(r['this_execution_access_records']) for r in reading),
        'full_original_articles_read_to_completion': None, 'independent_study_count': None,
        'sources': reading})

    paragraphs = load(BOOK / 'paragraph-map.json')['paragraphs']
    selected = {p['paragraph_id']: p for p in paragraphs}
    assert len(selected) == len(paragraphs)
    state = load(BOOK / 'manuscript-state.json')
    assert state['current_body_characters'] == full['book']['body_characters']
    assert state['current_paragraphs'] == full['book']['paragraph_count']
    replacement = {r['old_paragraph_id']: r['new_paragraph_id'] for r in state['replacement_audit']}
    manual = defaultdict(list)
    crosswalk_paths = [EDITORIAL / 'question-crosswalk.json',
                       ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-primary-audit/question-crosswalk.json']
    for path in crosswalk_paths:
        for row in load(path)['questions']:
            for p in row['paragraphs']:
                pid = replacement.get(p['paragraph_id'], p['paragraph_id'])
                assert pid in selected
                if pid == p['paragraph_id']:
                    assert p['text_sha256'] == selected[pid]['text_sha256'], ('stale editorial crosswalk', pid)
                manual[row['question_id']].append(pid)
    units = {u['batch']: u for u in load(ROOT / 'docs/research/audits/2026-11-22/main-recovery-evidence/unit-inventory.json')['units']}
    inherited_species_coverage = load(ROOT / 'research/batches/B10/followups/2026-11-22-recovery-ten-species/question-coverage.json')['questions']
    species_claims = {q['question_id']: set(q['new_claim_ids']) for q in inherited_species_coverage}
    chapter_rows = []
    for ch in full['book']['chapters']:
        cid = ch['chapter_id']
        ps = [p for p in paragraphs if p['chapter_id'] == cid]
        qs = [q for q in full['questions'] if q['chapter_id'] == cid]
        assert len(qs) == 5
        batch = qs[0]['owner_batch']
        question_rows = []
        for q in qs:
            qid = q['question_id']
            direct = [p['paragraph_id'] for p in ps if qid in p.get('question_ids', [])]
            indirect = [p['paragraph_id'] for p in ps if set(p.get('claim_ids', [])) & species_claims.get(qid, set())]
            question_rows.append({**q, 'direct_map_paragraph_ids': direct,
                                  'editor_read_crosswalk_paragraph_ids': sorted(set(manual[qid])),
                                  'inherited_claim_link_candidates': indirect,
                                  'coverage_status': '限定本文との対応あり。質問全域の科学的受入ではない。' if direct or manual[qid] else
                                                     '既存の質問・主張表から説明候補がある。章全文の編集確認は未完。' if indirect else
                                                     '質問の状態記録はあるが、本文段落との直接対応を追加する必要がある。',
                                  'scientific_acceptance_completed': False})
        fresh = [p for p in ps if 'main-recovery' in p.get('selected_paragraph_map_path', '')]
        blockers = [units[batch]['main_remaining'],
                    '初稿・改訂・再確認の範囲は追補ごと。既存部分を含む章全体の独立最終確認は実施していない。']
        if any(not (q['direct_map_paragraph_ids'] or q['editor_read_crosswalk_paragraph_ids']) for q in question_rows):
            blockers.append('正式5問のうち、本文段落との直接対応を編集確認する項目が残る。')
        entry = {**ch, 'owner_batch': batch, 'questions': question_rows,
                 'selected_text_sha256': hashlib.sha256('\n\n'.join(p['text'] for p in ps).encode()).hexdigest(),
                 'paragraph_map_path': str((BOOK / 'paragraph-map.json').relative_to(ROOT)),
                 'all_paragraphs_have_claim_and_source_ids': all(p.get('claim_ids') and p.get('source_ids') for p in ps),
                 'selected_new_paragraph_ids': [p['paragraph_id'] for p in fresh],
                 'five_question_full_acceptance': False, 'all_important_sources_verified': False,
                 'whole_chapter_independent_recheck': False,
                 'intake_decision': '部分稿として保存。章全体受入は保留。',
                 'remaining_and_impact': blockers, 'source_scope_note': units[batch]['inherited_primary_access_summary'],
                 'current_source_updates': [r for r in access_files if any(
                     e['path'] == r['path'] for p in ps for sid in p.get('source_ids', []) for e in accesses.get(sid, []))]}
        chapter_rows.append(entry)
    save(AUDIT / 'chapter-acceptance-assessment.json', {
        'criteria': 'docs/research/09-chapter-acceptance.md',
        'assessment_scope': '全30章の選択・計数・段落根拠・正式5問との対応と、受入を妨げる未完条件の点検。全本文を原著まで新規検証した審査ではない。',
        'version': state['version'], 'input_paragraph_map_sha256': digest(BOOK / 'paragraph-map.json'),
        'editorial_crosswalks': [{'path': str(p.relative_to(ROOT)), 'sha256': digest(p)} for p in crosswalk_paths],
        'scientifically_accepted_questions': 0, 'whole_chapters_accepted': 0,
        'chapters': chapter_rows})
    lines = ['# 全30章の受入点検', '',
             '全30章の正本・字数・段落と資料番号・正式5問の対応を点検した。原著確認範囲と未完条件を合わせて判定し、全章を部分稿として保存する。科学的受入0問、章全体受入0章である。', '',
             '本文が存在することや、質問の説明箇所が見つかることだけでは受入条件を満たさない。各追補の別担当確認と、既存部分を含む章全体の最終確認を区別する。', '',
             '| 章 | 題名 | 字数 | 段落 | 5問の直接対応 | 状態・受入 |', '|---|---|---:|---:|---|---|']
    for c in chapter_rows:
        direct = sum(bool(q['direct_map_paragraph_ids'] or q['editor_read_crosswalk_paragraph_ids']) for q in c['questions'])
        lines.append(f"| {c['chapter_id']} | {c['planned_title']} | {c['body_characters_excluding_whitespace']:,} | {c['paragraphs']} | {direct}/5 | 部分稿・保留 |")
    lines += ['', '## 章別の未完条件', '']
    for c in chapter_rows:
        lines += ['### ' + c['chapter_id'] + '　' + c['planned_title'], '',
                  '正式質問：' + '、'.join(q['question_id'] for q in c['questions']) + '。', '',
                  ' '.join(c['remaining_and_impact']), '',
                  '今回の原資料確認が進んだ項目は、JSONのcurrent_source_updatesと追補の採否・再確認記録を優先して読む。元の未解決票は保持し、新しい確認を無視して古い取得不足へ戻さない。', '']
    (AUDIT / 'chapter-acceptance-assessment.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps({'summary': full['summary'], 'recount_errors': len(full['errors']),
                      'direct_question_mapping': sum(bool(q['direct_map_paragraph_ids'] or q['editor_read_crosswalk_paragraph_ids']) for c in chapter_rows for q in c['questions']),
                      'source_rows_with_new_access_records': sum(bool(r['this_execution_access_records']) for r in reading)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
