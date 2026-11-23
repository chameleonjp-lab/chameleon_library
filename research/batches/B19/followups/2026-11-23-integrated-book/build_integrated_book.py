#!/usr/bin/env python3
"""Integrate selected, already written prose; do not create research records.

Run from any directory. --freeze VERSION fixes a new snapshot and never replaces
an existing snapshot. Manuscript inputs and explicit replacement choices are
re-read on every run so that reviewed B10 revisions can be synchronized.
"""
from __future__ import annotations

import argparse
import sys
import copy
import hashlib
import json
import re
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = next(p for p in OUT.parents if (p / 'docs/research').is_dir())
sys.path.insert(0, str(ROOT / 'scripts'))
from manuscript_order import order_paragraphs
from acceptance_decisions import load_question_decisions, DECISION_PATH

BASE = Path('research/batches/B19/followups/2026-11-22-research-to-book')
B11 = Path('research/batches/B11/followups/2026-11-22-history-chapters')
B15 = Path('research/batches/B15/followups/2026-11-22-husbandry-ch27')
B10 = Path('research/batches/B10/followups/2026-11-22-species-expansion')
SELECTION = Path('docs/research/current-manuscript-additions.json')
CUTOFF = '2026-11-20'
INPUTS: dict[str, dict] = {}


def digest_bytes(b):
    return hashlib.sha256(b).hexdigest()


def digest_text(s):
    return digest_bytes(s.encode('utf-8'))


def rel(p):
    p = Path(p)
    return str(p.relative_to(ROOT) if p.is_absolute() else p)


def read(path, purpose='integration input'):
    path = Path(path)
    p = path if path.is_absolute() else ROOT / path
    raw = p.read_bytes()
    rp = rel(p)
    if rp not in INPUTS:
        INPUTS[rp] = {'path': rp, 'sha256': digest_bytes(raw), 'bytes': len(raw), 'purposes': []}
    if purpose not in INPUTS[rp]['purposes']:
        INPUTS[rp]['purposes'].append(purpose)
    return raw.decode('utf-8')


def load(path, purpose='integration input'):
    return json.loads(read(path, purpose))


def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def write_md(name, lines):
    text = '\n'.join(lines).rstrip() + '\n' if isinstance(lines, list) else lines.rstrip() + '\n'
    (OUT / name).write_text(text, encoding='utf-8')


def as_list(value):
    return value if isinstance(value, list) else ([] if value is None else [value])


def joined(value):
    if isinstance(value, list):
        return '；'.join(joined(x) for x in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    return '' if value is None else str(value)


def first(*values):
    return next((value for value in values if value is not None and value != '' and value != []), None)


def cell(value):
    return joined(value).replace('|', '\\|').replace('\n', ' ')


def arr(obj, *keys):
    if isinstance(obj, list):
        return obj
    for k in keys:
        if isinstance(obj.get(k), list):
            return obj[k]
    return []


def pid_link(pid):
    return f'[{pid}](#para-{pid.lower()})'


def sid_link(sid):
    return f'[{sid}](#ref-{sid.lower()})'


def id_of(row):
    return row.get('id', row.get('source_id', row.get('claim_id')))


def chars(text):
    return len(re.sub(r'\s', '', text))


def get_paragraphs(chapter_id, manuscript, map_path, origin):
    raw = read(manuscript, f'{chapter_id} selected manuscript')
    rows = arr(load(map_path, f'{chapter_id} selected paragraph map'), 'paragraphs')
    selected = [copy.deepcopy(p) for p in rows if p.get('chapter_id', chapter_id) == chapter_id]
    if any('text' not in p for p in selected):
        blocks = [b.strip() for b in re.split(r'\n\s*\n', raw)
                  if b.strip() and not b.strip().startswith('#')]
        assert len(blocks) == len(selected), (chapter_id, len(blocks), len(selected))
        for p, text in zip(selected, blocks):
            assert text.startswith(p['opening']), (chapter_id, p['paragraph_id'])
            p['text'] = text
    for p in selected:
        assert p['text'] in raw, ('paragraph absent from manuscript', p['paragraph_id'], manuscript)
        actual_hash = digest_text(p['text'])
        actual_chars = chars(p['text'])
        if p.get('text_sha256'):
            assert p['text_sha256'] == actual_hash, ('input hash mismatch', p['paragraph_id'])
        if p.get('sha256'):
            assert p['sha256'] == actual_hash, ('input alias hash mismatch', p['paragraph_id'])
        for key in ['body_characters_excluding_whitespace', 'body_chars_excluding_whitespace']:
            if key in p:
                assert p[key] == actual_chars, ('input character count mismatch', p['paragraph_id'])
        if isinstance(p.get('section'), str):
            p['section'] = p['section'].replace('\\u3000', '\u3000')
        p['chapter_id'] = chapter_id
        p['text_sha256'] = actual_hash
        p['body_characters_excluding_whitespace'] = actual_chars
        p['integration_origin'] = origin
        p['selected_manuscript_path'] = str(manuscript)
        p['selected_paragraph_map_path'] = str(map_path)
        p['selected_manuscript_sha256'] = INPUTS[str(manuscript)]['sha256']
        p['selected_paragraph_map_sha256'] = INPUTS[str(map_path)]['sha256']
        p['inherited_metadata_base_path'] = str(Path(map_path).parent)
        p['inherited_metadata_path_rule'] = '元mapから継承したreviews/...等の相対メタデータ参照はこの基準から読む。research/...で始まるパスはリポジトリ基準。元の文字列は保持する。'
        p['original_paragraph_id_preserved'] = True
        p['newly_written_in_integration'] = False
        p['scientific_acceptance_completed'] = False
    return selected


def registries():
    sources, claims = {}, {}
    paths = sorted((ROOT / 'research/batches').glob('B??/sources.json'))
    for batch in ['B00', 'B01']:
        archive = ROOT / f'research/archives/{batch}-original/original/sources.json'
        if archive.exists():
            paths.append(archive)
    for path in paths:
        for row in arr(load(path, 'source registry'), 'sources', 'records'):
            sid = id_of(row)
            if sid and sid.startswith('S-'):
                assert sid not in sources, ('duplicate base source', sid)
                sources[sid] = {'record_path': rel(path), 'record': row}
    paths = sorted((ROOT / 'research/batches').glob('B??/claims.json'))
    for batch in ['B00', 'B01']:
        archive = ROOT / f'research/archives/{batch}-original/original/claims.json'
        if archive.exists():
            paths.append(archive)
    for path in paths:
        for row in arr(load(path, 'claims registry'), 'claims', 'records'):
            cid = id_of(row)
            if cid and cid.startswith('C-'):
                assert cid not in claims, ('duplicate base claim', cid)
                claims[cid] = {'record_path': rel(path), 'record': row}
    followups = []
    for path in sorted((ROOT / 'research/batches').glob('B??/followups/*/records.json')):
        if path.parent == OUT:
            continue
        data = load(path, 'canonical followup registry')
        followups.append((rel(path), data))
        for key, destination in [('new_sources', sources), ('new_claims', claims)]:
            for row in data.get(key, []):
                iid = id_of(row)
                if iid:
                    if iid in destination:
                        assert destination[iid]['record'] == row, ('conflicting canonical ID', iid, rel(path))
                    else:
                        destination[iid] = {'record_path': rel(path), 'record': row}
    return sources, claims, followups


def access_updates(followups):
    updates = defaultdict(list)

    def add(path, row):
        if not isinstance(row, dict):
            return
        ids = as_list(row.get('source_ids')) + as_list(row.get('source_id', row.get('id')))
        normalized = {**row,
                      'read_scope': first(row.get('read_scope'), row.get('access_category_this_round'),
                                           row.get('actual_access'), row.get('access_scope'), row.get('access_level'),
                                           row.get('access_status')),
                      'locations_read': first(row.get('locations_read'), row.get('exact_locations_read'),
                                              row.get('read_locations'), row.get('exact_locations'), row.get('read_sections'))}
        limits = {k: row[k] for k in ['limitations', 'access_limits',
                                      'not_obtained_or_not_read_this_round',
                                      'not_established_by_study_design', 'unread_or_unverified',
                                      'unread_scope', 'limits', 'failed_or_limited_access'] if row.get(k)}
        if limits:
            normalized['limitations'] = limits
        for sid in sorted({sid for sid in ids if isinstance(sid, str) and re.fullmatch(r'S-B\d\d-\d+', sid)}):
            entry = {'record_path': path, 'record': {**normalized, 'source_id': sid}}
            if entry not in updates[sid]:
                updates[sid].append(entry)

    for path, data in followups:
        for key in ['additional_readings', 'source_access_updates']:
            for row in data.get(key, []):
                add(path, row)
    for path in sorted((ROOT / 'research/batches').glob('B??/followups/*/source-access.json')):
        if path.parent == OUT:
            continue
        data = load(path, 'recovery reading scopes')
        for row in arr(data, 'sources', 'source_records', 'records', 'accesses'):
            add(rel(path), row)
        if isinstance(data, dict):
            for row in data.get('access_attempts', []):
                for sid in row.get('source_ids', []):
                    normalized = {**row, 'read_scope': row.get('status'), 'locations_read': row.get('locations'), 'limitations': row.get('not_read')}
                    add(rel(path), {**normalized, 'source_id': sid})
    return updates


def bibliographies(paragraphs, sources, followups):
    by_source = defaultdict(list)
    for p in paragraphs:
        for sid in p.get('source_ids', []):
            by_source[sid].append(p['paragraph_id'])
    curated = {e['source_id']: e for e in load(BASE / 'bibliography.json', 'previous curated bibliography')['entries']}
    history = {e['source_id']: e for e in load(B11 / 'bibliography-candidates.json', 'current history bibliography')}
    updates = access_updates(followups)
    entries = []
    for sid in sorted(by_source):
        assert sid in sources, ('missing source ID', sid)
        record = sources[sid]['record']
        previous = curated.get(sid, {})
        hist = history.get(sid, {})
        urls = []
        for item in [record, previous, hist] + [x['record'] for x in updates.get(sid, [])]:
            for key in ['url', 'urls', 'retrieval_url', 'other_urls', 'retrieval_paths',
                        'primary_url', 'consulted_urls', 'retrieval_urls', 'author_fulltext_url', 'download_url']:
                for url in as_list(item.get(key)):
                    if isinstance(url, str) and url.startswith('http') and url not in urls:
                        urls.append(url)
        history_update = hist.get('access_update') or {}
        if history_update.get('url') not in urls and history_update.get('url'):
            urls.append(history_update['url'])
        row = {
            'source_id': sid, 'record_path': sources[sid]['record_path'],
            'title': first(hist.get('title'), previous.get('title'), record.get('title')),
            'authors': first(hist.get('authors'), previous.get('authors'), record.get('authors')),
            'year_in_source_record': first(previous.get('year'), record.get('year')),
            'edition_year': first(hist.get('edition_year'), record.get('edition_year')),
            'publication': first(previous.get('publication'), record.get('publication'), record.get('journal'), record.get('edition')),
            'edition': first(hist.get('edition'), record.get('edition')),
            'published_at': first(record.get('published_at'), record.get('publication_date'), record.get('first_online')),
            'date_interpretation': '書誌年・版年を観察日や古典作品の成立年へ読み替えない。年表候補では日付の種類を分ける。',
            'doi': first(previous.get('doi'), record.get('doi')), 'urls': urls,
            'source_type': first(previous.get('source_type'), record.get('source_type'), record.get('type')),
            'inherited_access_scope': first(hist.get('actual_access'), previous.get('read_scope'), record.get('read_scope'), record.get('access_scope'), record.get('access')),
            'inherited_locations_read': first(hist.get('actual_range'), previous.get('locations_read'), record.get('locations_read'), record.get('exact_locations'), record.get('range'), record.get('read_sections')),
            'inherited_limitations': first(hist.get('limits'), previous.get('limitations'), record.get('limitations')),
            'current_access_records': updates.get(sid, []),
            'history_access_update': hist.get('access_update'),
            'source_relationships': record.get('source_relationships', []),
            'paragraph_ids': by_source[sid],
            'all_originals_reopened_for_this_integration': False,
        }
        policy = load('docs/research/validation-policy.json', 'canonical repository navigation')
        legacy = policy.get('legacy_repository_identifiers', [])
        if any(any(old in str(u) for old in legacy) for u in row['urls']):
            row['urls'] = [u for u in row['urls'] if not any(old in str(u) for old in legacy)]
            row['urls'].append('https://github.com/chameleonjp-lab/chameleon_library/blob/main/' + row['record_path'])
            row['historical_repository_url_note'] = '過去URLは元台帳に保持。現在の案内は正規リポジトリの同じ資料番号へ接続。'
        for correction_path, followup in followups:
            for correction in followup.get('bibliographic_corrections', []):
                if correction.get('source_id') == sid and correction.get('corrected_authors'):
                    row['previous_author_display'] = row['authors']
                    row['authors'] = correction['corrected_authors']
                    row['bibliographic_correction_path'] = correction_path
        if not row['title']:
            raise AssertionError(('source title missing', sid))
        entries.append(row)
    doi_groups = defaultdict(list)
    for e in entries:
        if e['doi']:
            doi = str(e['doi']).strip().lower().removeprefix('https://doi.org/')
            doi_groups[doi].append(e['source_id'])
    groups = [{'doi': doi, 'source_ids': ids, 'interpretation': '同一識別子を持つ資料。資料IDの数を独立研究数にしない。'}
              for doi, ids in doi_groups.items() if len(ids) > 1]
    return entries, groups


def bibliography_md(entries):
    lines = ['# 参考文献', '', '現行本文の段落で直接使った資料を、元の資料番号のまま示します。同じ研究を別の章の台帳でも使う場合があり、資料の件数は独立した研究の件数ではありません。書誌と取得範囲は各担当の記録を継承しています。統合処理自体は原著の新しい閲読として数えません。復旧後の各担当が再確認した資料と範囲は追加取得記録へ引き継ぎます。', '']
    for e in entries:
        lines += [f'<a id="ref-{e["source_id"].lower()}"></a>', '', f'## {e["source_id"]}', '',
                  f'{joined(e["authors"]) or "著者表示は出典台帳を参照"}。**{e["title"]}**。', '']
        date = []
        if e['year_in_source_record'] is not None:
            date.append('書誌の年：' + joined(e['year_in_source_record']))
        if e['edition_year'] is not None:
            date.append('参照版の年：' + joined(e['edition_year']))
        if e['published_at']:
            date.append('公表日の記録：' + joined(e['published_at']))
        lines += ['。'.join(date) + ('。' if date else '書誌年は出典台帳で確認できた範囲を参照。')]
        if e['publication'] or e['edition']:
            lines += [joined(e['publication'] or e['edition'])]
        if e['doi']:
            lines += ['DOI：' + str(e['doi'])]
        if e['urls']:
            lines += ['', '参照先：' + '／'.join(f'[公開先 {i + 1}]({u})' for i, u in enumerate(e['urls'])) + '。']
        lines += ['', ('基準記録の取得範囲：' if e['current_access_records'] else '取得範囲：') + (joined(e['inherited_access_scope']) or '個別の取得記録を参照。'),
                  '読んだ箇所：' + (joined(e['inherited_locations_read']) or '下記の追加取得記録または出典台帳を参照。'),
                  '留保：' + (joined(e['inherited_limitations']) or '出典台帳の条件を引き継ぐ。')]
        for update in e['current_access_records']:
            r = update['record']
            scope = next((r[k] for k in ['access_scope', 'read_scope', 'access_level_this_followup', 'new_access', 'access'] if r.get(k)), None)
            locations = next((r[k] for k in ['read_locations', 'locations_read', 'locations_read_this_followup', 'exact_locations', 'locations', 'location'] if r.get(k)), None)
            limits = next((r[k] for k in ['limitations', 'limits'] if r.get(k)), None)
            lines += ['', '追加取得記録（原稿担当から継承）：' + joined(scope or '範囲は元記録を参照。')]
            if locations:
                lines += ['追加で読んだ箇所：' + joined(locations)]
            if limits:
                lines += ['追加取得の留保：' + joined(limits)]
            if first(r.get('published_at'), r.get('publication_date')):
                lines += ['追加記録の公表日：' + joined(first(r.get('published_at'), r.get('publication_date')))]
        lines += ['', '使用段落：' + '、'.join(pid_link(p) for p in e['paragraph_ids']) + '。', '']
    return lines


def species_index(paragraphs):
    source_path = Path('research/batches/B00/species-index.json')
    fixed = load(source_path, 'fixed 241 species input')
    rows = []
    for species in fixed['records']:
        item = copy.deepcopy(species)
        refs, methods = [], {}
        for p in paragraphs:
            match = []
            if species['scientific_name'] in p['text']:
                match.append('exact_scientific_name_in_text')
            if species['scientific_name'] in p.get('section', ''):
                match.append('species_section')
            if p.get('taxon_id') == species['id'] or species['id'] in p['paragraph_id'].split('-'):
                match.append('explicit_taxon_id')
            if match:
                refs.append(p['paragraph_id'])
                methods[p['paragraph_id']] = match
        item.update({'paragraph_ids': refs, 'paragraph_match_methods': methods,
                     'page_numbers': None, 'nomenclature_reverified_in_integration': False})
        rows.append(item)
    assert len(rows) == fixed['species_count'] == 241
    counts = Counter(x['scientific_name'].split()[0] for x in rows)
    assert dict(counts) == fixed['genus_counts'] and len(counts) == 12
    assert len({x['id'] for x in rows}) == 241
    for original, integrated in zip(fixed['records'], rows):
        assert all(integrated[k] == value for k, value in original.items())
    result = {'source_path': str(source_path), 'source_sha256': INPUTS[str(source_path)]['sha256'],
              'information_cutoff_jst': fixed['information_cutoff_jst'],
              'classification': fixed['classification'], 'limitations': fixed['limitations'],
              'species_count': 241, 'genus_count': 12, 'genus_counts': dict(counts),
              'index_matching_scope': '学名の文字列、種見出し、明示T番号から本文段落を接続。古典の動物を現在種へ推定対応しない。和名だけの言及や略記を網羅した索引ではない。',
              'records': rows}
    lines = ['# 固定した全241種の索引', '', '2026年11月20日に固定したB00の241種・12属を、そのまま掲載します。T番号、学名、命名者の表示は変更していません。和名の欄が「未収録」の場合、確認済みの和名をこの固定台帳に持っていないことを表します。和名が存在しないという意味ではありません。', '',
             '本文への参照は、学名の文字列、種見出し、明示されたT番号から作りました。本文にない種も一覧から省いていません。古い文章に登場する動物の種は推測して結び付けていません。分布はこの索引では再調査していません。', '']
    for genus in fixed['genus_counts']:
        lines += [f'## {genus}（{fixed["genus_counts"][genus]}種）', '', '| T番号 | 学名 | 命名者の表記 | 固定台帳の和名 | 本文段落 |', '|---|---|---|---|---|']
        for x in rows:
            if x['scientific_name'].split()[0] != genus:
                continue
            lines += [f'| {x["id"]} | *{x["scientific_name"]}* | {cell(x["original_authorship"])} | {cell(x["japanese_name"]) or "未収録"} | {"、".join(pid_link(p) for p in x["paragraph_ids"]) or "本文の対応段落は未収録"} |']
        lines += ['']
    return result, lines


def keyword_index(paragraphs, species):
    inherited = load(BASE / 'index-candidates.json', 'previous index candidates')['entries']
    terms = [e['term'] for e in inherited]
    terms += ['色素', '結晶', '反射', '背景', '捕食者', '眼', 'ピント', '紫外線', '舌', '粘液',
              '空気', 'アリストテレス', 'プリニウス', 'イシドルス', 'ベロン', 'ブラウン', 'ペロー',
              'アリストテレス', '校訂', '翻訳', '木版', '寓意', '追従', '解剖', '昆虫', '図像',
              '動物福祉', '給水', 'ビタミン', 'カルシウム', '孵化', '腎', '湿度', '打ち切り', '寿命',
              '原記載', 'タイプ標本', '標本番号', '個体数', '母数', '再同定', '訂正', '電子公開']
    terms += [r['scientific_name'] for r in species['records'] if r['paragraph_ids']]
    entries = []
    for term in dict.fromkeys(terms):
        ids = [p['paragraph_id'] for p in paragraphs if term in p['text'] or term == p.get('section')]
        if ids:
            entries.append({'term': term, 'paragraph_ids': ids, 'page_numbers': None,
                            'match_method': 'literal text or exact section; editorial candidate',
                            'status': '索引候補。類義語・略記を含む全件確認と組版後の頁確定は未了。'})
    lines = ['# 索引候補', '', '現行本文に文字として現れる語と、種の見出しから作った索引候補です。頁はまだ確定していないため、元の段落番号へ案内します。類義語や表記揺れを含む最終索引ではありません。全241種は別の種索引に掲載します。', '', '| 語 | 本文段落 |', '|---|---|']
    lines += [f'| {cell(e["term"])} | {"、".join(pid_link(p) for p in e["paragraph_ids"])} |' for e in entries]
    return {'entries': entries, 'complete_index': False}, lines


def apply_selected_timeline_inputs(rows, choices, used_sources):
    """Apply pinned editorial candidates without replacing their prior evidence."""
    indexed = {}
    for row in rows:
        cid = row['candidate_id']
        if cid in indexed:
            raise ValueError('duplicate inherited timeline candidate: ' + cid)
        indexed[cid] = row
    seen_paths, seen_candidates = set(), set()
    counts = {'added': 0, 'updated': 0}
    for choice in choices:
        if not choice.get('selected'):
            continue
        path = rel((ROOT / choice['path']).resolve())
        if path in seen_paths:
            raise ValueError('duplicate selected timeline input: ' + path)
        seen_paths.add(path)
        expected_sha = choice.get('sha256')
        if not isinstance(expected_sha, str) or not re.fullmatch(r'[0-9a-f]{64}', expected_sha):
            raise ValueError('selected timeline input requires sha256: ' + path)
        raw = read(path, 'explicitly selected timeline updates or additions')
        actual_sha = digest_text(raw)
        if actual_sha != expected_sha:
            raise ValueError('selected timeline input sha256 mismatch: ' + path)
        if INPUTS[path]['sha256'] != actual_sha:
            raise ValueError('timeline input sha256 changed since earlier read: ' + path)
        data = json.loads(raw)
        format_name = choice.get('format')
        if format_name == 'history_updates':
            key = 'records'
        elif format_name == 'mechanisms_additions':
            key = 'entries'
        else:
            raise ValueError('unknown selected timeline format: ' + str(format_name))
        if not isinstance(data.get(key), list):
            raise ValueError('selected timeline input requires ' + key + ': ' + path)
        for index, original in enumerate(data[key]):
            cid = original['candidate_id']
            if cid in seen_candidates:
                raise ValueError('duplicate selected timeline candidate: ' + cid)
            seen_candidates.add(cid)
            operation = original.get('operation') if format_name == 'history_updates' else 'add_candidate'
            if operation == 'update_existing_candidate':
                if cid not in indexed:
                    raise ValueError('update of unknown timeline candidate: ' + cid)
            elif operation == 'add_candidate':
                if cid in indexed:
                    raise ValueError('duplicate added timeline candidate: ' + cid)
            else:
                raise ValueError('unknown timeline operation: ' + str(operation))
            if not set(original['source_ids']) & used_sources:
                raise ValueError('selected timeline candidate has no source in current body: ' + cid)
            row = copy.deepcopy(original)
            if format_name == 'mechanisms_additions':
                # The age of a geological layer is retained as its own object.
                # It never supplies an event, composition, or publication date.
                row.update({'event': original['text'],
                            'event_or_composition_date': None,
                            'publication_date': original.get('publication_date') or str(original['publication_year']) + '年',
                            'consulted_edition_date_or_label': None,
                            'limitations': original['input_output_limit'],
                            'integration_status': '明示選択した追補の年表候補。取得とレビューの範囲は入力記録を参照。'})
            for field in ['event', 'event_or_composition_date', 'publication_date',
                          'consulted_edition_date_or_label', 'limitations']:
                if field not in row:
                    raise ValueError('timeline candidate missing ' + field + ': ' + cid)
            row.update({'origin_path': path, 'origin_sha256': actual_sha,
                        'origin_json_pointer': '/' + key + '/' + str(index),
                        'origin_record': copy.deepcopy(original)})
            if operation == 'update_existing_candidate':
                previous = copy.deepcopy(indexed[cid])
                history = previous.pop('revision_history', [])
                row['revision_history'] = history + [{
                    'operation': operation, 'input_path': path, 'input_sha256': actual_sha,
                    'input_json_pointer': row['origin_json_pointer'], 'previous_record': previous}]
                counts['updated'] += 1
            else:
                counts['added'] += 1
            indexed[cid] = row
    return list(indexed.values()), counts


def timeline(paragraphs, timeline_inputs=None):
    used = {s for p in paragraphs for s in p.get('source_ids', [])}
    rows = []
    path = B11 / 'timeline-candidates.json'
    for old in load(path, 'historical timeline candidates'):
        date_type, date = old['date_type'], old['date_label']
        event_date = publication = edition = None
        if date_type in ['著作の成立', '後世研究による成立年代']:
            event_date = date
        elif date_type == '初版年／参照版の刊年':
            publication, edition = '初版1646年', '第6版1672年'
        elif date_type in ['今回の参照刊本', '電子抜粋の底本表示', '原語校訂版刊行', '翻訳版刊行', '校訂版刊行', '対訳版刊行']:
            edition = date
        else:
            publication = date
        rows.append({'candidate_id': old['candidate_id'], 'origin_path': str(path),
                     'origin_sha256': INPUTS[str(path)]['sha256'], 'origin_record': copy.deepcopy(old),
                     'event': old['event'], 'event_or_composition_date': event_date,
                     'publication_date': publication, 'consulted_edition_date_or_label': edition,
                     'original_date_type': date_type, 'original_date_label': date,
                     'source_ids': old['source_ids'], 'limitations': old['limitations'],
                     'original_adoption_label': old.get('adoption'),
                     'integration_status': '既存年表候補の継承。今回の原資料再読なし。'})
    path = Path('research/batches/B14/followups/2026-11-22-history-book/history-records.json')
    for old in load(path, 'method history dates'):
        row = {'candidate_id': old['id'], 'origin_path': str(path), 'event': old['title'],
               'origin_sha256': INPUTS[str(path)]['sha256'], 'origin_record': copy.deepcopy(old),
               'event_or_composition_date': old.get('event_date'), 'publication_date': old.get('publication_date'),
               'consulted_edition_date_or_label': old.get('consulted_edition'),
               'source_ids': old['source_ids'], 'limitations': old['limitations'],
               'integration_status': '既存年表記録の継承。今回の原資料再読なし。'}
        if old['id'] == 'H-B14-021':
            row['later_access_note'] = 'B11追補では同じS-B11-012の1669年刊本画像を追加確認した。ここに残すOCRの表記はB14当時の取得範囲。観察日の不明は解消していない。'
        rows.append(row)
    if timeline_inputs is None:
        timeline_inputs = load(SELECTION, 'explicit timeline selection').get('timeline_inputs', [])
    rows, selected_counts = apply_selected_timeline_inputs(rows, timeline_inputs, used)
    rows = [row for row in rows if set(row['source_ids']) & used]
    lines = ['# 年表候補', '', '動物を見た時期、著作が成立した時期、本が刊行された年、今回読んだ版の年を分けて示します。日付がわからない欄を、別の種類の日付で埋めていません。同じ著作が複数の行に現れることがあり、行数は発見や独立した研究の数を表しません。', '',
             'B11の古代・近世資料とB14の研究史を継承し、明示選択した追補から候補の更新・追加を反映しています。更新前の候補はJSONの履歴に残します。地層の推定年代は出典と留保の欄に別記します。最古の記録、方法の発明順、最初の発見を確定した一覧ではありません。', '',
             '| 元の候補・記録 | 内容 | 出来事・成立 | 刊行・公開 | 今回参照した版 | 出典と留保 |', '|---|---|---|---|---|---|']
    for r in rows:
        limits = r['limitations'] + (' ' + r['later_access_note'] if r.get('later_access_note') else '')
        if r.get('event_date_note'):
            limits += ' ' + r['event_date_note']
        if r.get('geological_age'):
            age = r['geological_age']
            limits += ' 地層の推定年代：' + age['value'] + '。根拠：' + age['basis'] + '。'
        lines += [f'| {r["candidate_id"]} | {cell(r["event"])} | {cell(r["event_or_composition_date"]) or "この行では未確定"} | {cell(r["publication_date"]) or "この行では未確定"} | {cell(r["consulted_edition_date_or_label"]) or "個別書誌を参照"} | {"、".join(sid_link(s) for s in r["source_ids"])}。{cell(limits)} |']
    return {'scope': '現行本文に関連する既存候補と、明示選択した更新・追加候補。新規H番号なし。', 'records': rows,
            'chronology_complete': False, 'new_historical_records': 0,
            'selected_candidates_updated': selected_counts['updated'],
            'selected_candidates_added': selected_counts['added']}, lines


def figures(followups):
    rows = []
    seen = set()
    pairs = []
    b01 = Path('research/archives/B01-original/original/figure-designs.json')
    pairs.append((str(b01), arr(load(b01, 'preserved B01 figure designs'), 'figures', 'designs', 'records')))
    for path in sorted((ROOT / 'research/batches').glob('B??/figure-designs.json')):
        pairs.append((rel(path), arr(load(path, 'existing figure design'), 'figures', 'designs', 'records')))
    for path, data in followups:
        if data.get('new_figures'):
            pairs.append((path, data['new_figures']))
    for path, records in pairs:
        for old in records:
            fid = old.get('id', old.get('figure_id'))
            if not fid or fid in seen:
                continue
            seen.add(fid)
            chapters = set()
            for key in ['chapter_id', 'chapter', 'chapters']:
                chapters.update(c for v in as_list(old.get(key)) for c in re.findall(r'CH\d\d', str(v)))
            chapters.update(re.findall(r'CH\d\d', fid))
            for key in ['q_ids', 'question_ids', 'questions']:
                for q in as_list(old.get(key)):
                    chapters.update('CH' + x for x in re.findall(r'Q(\d\d)-', str(q)))
            row = {'figure_id': fid, 'record_path': path, 'chapter_ids': sorted(chapters),
                   'title': first(old.get('title'), old.get('name'), old.get('purpose'), '名称は元の図案を参照'),
                   'inherited_status': first(old.get('status'), old.get('review_status')),
                   'data_ready': old.get('data_ready'),
                   'work_unit': old.get('work_unit'),
                   'design': old.get('design', old.get('plan', old.get('purpose'))),
                   'source_ids': old.get('source_ids', old.get('sources', [])),
                   'claim_ids': old.get('claim_ids', old.get('claims', [])),
                   'rights_and_limits': {k: old[k] for k in ['rights', 'rights_notes', 'warnings', 'uncertainty', 'remaining', 'not_allowed', 'caption', 'release_ready'] if k in old},
                   'new_figure_created_here': False, 'publication_ready_by_integration': False}
            rows.append(row)
    entrances = []
    for path in [BASE / 'figure-plan.md',
                 Path('research/batches/B19/followups/2026-11-22-manuscript-expansion-color/figure-plan.md'),
                 Path('research/batches/B19/followups/2026-11-22-manuscript-expansion/figure-plan.md')]:
        entrances.append({'path': str(path), 'content': read(path, 'previous figure plan entrance')})
    lines = ['# 図表計画の入口と一覧', '', '既存の図案番号と設計記録への入口をまとめました。ここに載ることは図の完成や出版許可を意味しません。原著の図や写真をこの統合稿へ転載していません。現行本文にまだない章の図案も残しています。B01の保存原物にある18件も、FIG番号を変えずに収録しました。B02で題名欄がない図案には、記録されている目的を表示しています。', '', '## 章をまたぐ既存の計画', '']
    for e in entrances:
        lines += [f'- [{Path(e["path"]).parent.name} の図表計画](../../../../../{e["path"]})']
    lines += ['', '## 元の図案番号による一覧', '', '| 図番号 | 章 | 図案 | 継承した状態 | 元の記録 |', '|---|---|---|---|---|']
    for r in rows:
        state = cell(r['inherited_status']) or '元の記録を参照'
        if r['data_ready'] is False:
            state += '。作図データの準備は未完了'
        lines += [f'| {r["figure_id"]} | {"、".join(r["chapter_ids"]) or "章番号の記載なし"} | {cell(r["title"])} | {state} | [{Path(r["record_path"]).parent.name}](../../../../../{r["record_path"]}) |']
    return {'scope': '既存計画の索引。図番号の新規発行と新規図表数への加算なし。',
            'entrances': entrances, 'figures': rows, 'new_figures': 0,
            'all_figure_rights_cleared': False}, lines


def apply_selected_replacements(paragraphs, replacement_paragraphs, choice_pairs):
    paragraphs = list(paragraphs)
    replacement_paragraphs = dict(replacement_paragraphs)
    replacement_audit = []
    for i, p in enumerate(paragraphs):
        seen_chain = set()
        while p['paragraph_id'] in replacement_paragraphs:
            assert p['paragraph_id'] not in seen_chain, 'cyclic paragraph replacement'
            seen_chain.add(p['paragraph_id'])
            new = replacement_paragraphs.pop(p['paragraph_id'])
            assert new['chapter_id'] == p['chapter_id'], 'replacement changes chapter'
            choice = choice_pairs[(p['paragraph_id'], new['paragraph_id'])]
            replacement_audit.append({'old_paragraph_id': p['paragraph_id'], 'new_paragraph_id': new['paragraph_id'],
                                  'old_text_sha256': p['text_sha256'], 'new_text_sha256': new['text_sha256'],
                                  'old_body_characters_excluding_whitespace': p['body_characters_excluding_whitespace'],
                                  'new_body_characters_excluding_whitespace': new['body_characters_excluding_whitespace'],
                                  'reason': choice.get('reason'), 'explicit_selection_path': str(SELECTION),
                                  'old_manuscript_path': p['selected_manuscript_path'], 'new_manuscript_path': new['selected_manuscript_path']})
            p = new
            if p['paragraph_id'] in seen_chain:
                raise ValueError('cyclic paragraph replacement')
        paragraphs[i] = p
    assert not replacement_paragraphs, ('replacement old target absent', list(replacement_paragraphs))
    assert len(replacement_audit) == len(choice_pairs), 'explicit replacement has no selected map row'
    return paragraphs, replacement_audit


def resolve_exported_claim_paths(paragraphs, claims, wrapper_paths):
    """Resolve current pointers while retaining the author's pre-export location."""
    changes = []
    for paragraph in paragraphs:
        before_paths = paragraph.get('claim_record_paths', [])
        if any(path in wrapper_paths for path in before_paths):
            canonical = sorted({claims[cid]['record_path'] for cid in paragraph.get('claim_ids', [])})
            if not canonical:
                raise ValueError('No canonical claim for exported pointer ' + paragraph['paragraph_id'])
            paragraph['inherited_claim_record_paths'] = copy.deepcopy(before_paths)
            paragraph['claim_record_paths'] = canonical
            changes.append({'paragraph_id': paragraph['paragraph_id'], 'field': 'claim_record_paths',
                            'before': before_paths, 'after': canonical})
        for location in paragraph.get('source_locations', []):
            before = location.get('source_record_path')
            if before not in wrapper_paths:
                continue
            cid = location.get('claim_id')
            if cid not in claims:
                raise ValueError('No canonical claim for exported source location ' + str(cid))
            after = claims[cid]['record_path']
            location['inherited_source_record_path'] = before
            location['source_record_path'] = after
            changes.append({'paragraph_id': paragraph['paragraph_id'], 'field': 'source_locations.source_record_path',
                            'claim_id': cid, 'before': before, 'after': after})
    return changes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', help='new immutable version, for example v0.1-initial')
    args = parser.parse_args()
    if args.freeze and ((OUT / 'drafts' / (args.freeze + '.zip')).exists() or (OUT / 'drafts' / (args.freeze + '-manifest.json')).exists()):
        raise SystemExit('Existing fixed draft will not be overwritten: ' + args.freeze)
    now = datetime.now(timezone(timedelta(hours=9))).isoformat(timespec='seconds')
    base_state = load(BASE / 'manuscript-state.json', 'selected existing eight chapters')
    selection = load(SELECTION, 'explicit current additions and replacements')
    chapters = copy.deepcopy(base_state['chapters'])
    paragraphs = []
    for c in chapters:
        if c.get('written'):
            map_path = Path(c['paragraph_map'])
            if not str(map_path).startswith('research/'):
                map_path = BASE / map_path
            got = get_paragraphs(c['chapter_id'], Path(c['manuscript_path']), map_path, 'inherited-eight-chapter-base')
            assert len(got) == c['paragraphs']
            assert sum(p['body_characters_excluding_whitespace'] for p in got) == c['body_characters_excluding_whitespace']
            paragraphs += got
    baseline = {'paragraphs': len(paragraphs), 'body_characters_excluding_whitespace': sum(p['body_characters_excluding_whitespace'] for p in paragraphs)}
    assert baseline == {'paragraphs': 150, 'body_characters_excluding_whitespace': 30706}
    replacement_choices = selection.get('replacements', [])
    choice_pairs = {(x['old_paragraph_id'], x['new_paragraph_id']): x for x in replacement_choices}
    assert len(choice_pairs) == len(replacement_choices), 'duplicate explicit replacement choice'
    pending = []
    replacement_paragraphs = {}
    for segment in selection['segments']:
        if not segment.get('selected'):
            continue
        got = get_paragraphs(segment['chapter_id'], Path(segment['manuscript_path']), Path(segment['paragraph_map']), segment.get('origin', 'selected-addition'))
        if segment.get('paragraph_ids'):
            got = [p for p in got if p['paragraph_id'] in segment['paragraph_ids']]
        for p in got:
            old = p.get('replaces_paragraph_id')
            if old:
                if (old, p['paragraph_id']) not in choice_pairs:
                    pending.append({'old_paragraph_id': old, 'new_paragraph_id': p['paragraph_id'], 'reason': '明示選択がまだないため差し替えない。'})
                else:
                    assert old not in replacement_paragraphs, ('duplicate replacement target', old)
                    replacement_paragraphs[old] = p
            else:
                paragraphs.append(p)
    paragraphs, replacement_audit = apply_selected_replacements(paragraphs, replacement_paragraphs, choice_pairs)
    # The parent identified these two paragraphs as requiring explicit correction.
    pending_old = {'P-CH20-T0162-001', 'P-CH20-T0162-003'} & {p['paragraph_id'] for p in paragraphs}
    if pending_old:
        pending += [{'old_paragraph_id': p, 'reason': '原資料内の不一致を反映する明示置換待ち。統合版の固定は保留。'} for p in sorted(pending_old)]
    order = {c['chapter_id']: i for i, c in enumerate(chapters)}
    paragraphs.sort(key=lambda p: order[p['chapter_id']])
    paragraphs = order_paragraphs(paragraphs)
    ids = [p['paragraph_id'] for p in paragraphs]
    assert len(ids) == len(set(ids)), 'duplicate selected paragraph ID'
    question_rows = load('docs/research/question-register.json', 'formal questions for explicit acceptance binding')['questions']
    decisions = load_question_decisions(ROOT, paragraphs, question_rows)
    if decisions:
        read(DECISION_PATH, 'explicit question-level acceptance decisions')
    accepted_questions = sum(d['scientific_acceptance_completed'] for d in decisions.values())
    editorial_blocks = defaultdict(list)
    for block in selection.get('editorial_inserts', []):
        if not block.get('selected'):
            continue
        anchor = block['insert_after_paragraph_id']
        assert anchor in ids, ('missing editorial block anchor', anchor)
        assert next(p['chapter_id'] for p in paragraphs if p['paragraph_id'] == anchor) == block['chapter_id']
        block_text = read(block['path'], 'selected editorial table outside prose count')
        assert digest_text(block_text) == block['sha256'], 'editorial block hash mismatch'
        editorial_blocks[anchor].append(block_text)
        if block.get('reader_note'):
            editorial_blocks[anchor].append(block['reader_note'])
    sources, claims, followups = registries()
    reference_adjustments = resolve_exported_claim_paths(
        paragraphs, claims, {path for path, data in followups if data.get('canonical_exports')})
    for p in paragraphs:
        for sid in p.get('source_ids', []):
            assert sid in sources, ('missing source', sid, p['paragraph_id'])
        for cid in p.get('claim_ids', []):
            assert cid in claims, ('missing claim', cid, p['paragraph_id'])
        if not p.get('evidence'):
            p['inherited_claim_records'] = [{'claim_id': cid, 'record_path': claims[cid]['record_path']} for cid in p.get('claim_ids', [])]
    bibliography, doi_groups = bibliographies(paragraphs, sources, followups)
    species, species_md = species_index(paragraphs)
    index, index_md = keyword_index(paragraphs, species)
    dates, dates_md = timeline(paragraphs, selection.get('timeline_inputs', []))
    figure_data, figure_md = figures(followups)
    refs_md = bibliography_md(bibliography)
    counts = Counter(p['chapter_id'] for p in paragraphs)
    totals = Counter()
    for p in paragraphs:
        totals[p['chapter_id']] += p['body_characters_excluding_whitespace']
    partial = [c['chapter_id'] for c in chapters if counts[c['chapter_id']]]
    unwritten = [c['chapter_id'] for c in chapters if not counts[c['chapter_id']]]
    for c in chapters:
        previous_review = c.pop('source_review_status', None)
        if previous_review is not None:
            c['inherited_base_review_status'] = previous_review
        c.update({'written': bool(counts[c['chapter_id']]), 'paragraphs': counts[c['chapter_id']],
                  'body_characters_excluding_whitespace': totals[c['chapter_id']],
                  'whole_chapter_accepted': False, 'complete_chapter_written': False,
                  'manuscript_path': rel(OUT / 'chameleon-library-integrated.md'),
                  'paragraph_map': rel(OUT / 'paragraph-map.json'),
                  'newly_written_in_integration': False})
        c.pop('new_in_this_execution', None)
        if c['written']:
            c['remaining'] = '取得資料の範囲に限った本文。章全体の執筆・科学的受入は未完了。'
            c['source_review_status'] = '元の各原稿の取得・レビュー範囲を段落の出自として継承。過去の確認済み表示は今回の統合版全体の確認を意味しない。'
            c['integration_review'] = {
                'version': args.freeze or 'working-integration',
                'status': '別担当の指摘記録あり。レビューと再確認の対象版をreviewsで照合する。' if (OUT / 'reviews/independent-editorial-review.json').exists() else '統合版の別担当最終レビュー待ち。',
                'paragraphs_in_this_chapter': counts[c['chapter_id']],
                'review_record': 'reviews/independent-editorial-review.json' if (OUT / 'reviews/independent-editorial-review.json').exists() else None,
                'whole_chapter_accepted': False,
            }
    state = {'schema_version': 1, 'edition_cutoff': CUTOFF, 'base_main': selection.get('base_main'),
             'updated_at_jst': now, 'version': args.freeze or 'working-integration',
             'chapters': chapters, 'partially_written_chapters': partial, 'unwritten_chapters': unwritten,
             'current_paragraphs': len(paragraphs), 'current_body_characters': sum(totals.values()),
             'new_body_characters': 0, 'new_paragraphs_written_in_integration': 0,
             'baseline': baseline, 'selected_replacement_count': len(replacement_audit),
             'replacement_audit': replacement_audit, 'pending_replacements': pending,
             'count_method': '現行選択後の元段落IDを各1回、本文textのUnicodeコードポイントから全空白を除いて計数。旧稿・固定複製・見出し・索引・参考文献・脚注・編集注は本文字数へ加算しない。',
             'full_accepted_chapters': 0, 'scientifically_accepted_questions': accepted_questions,
             'human_peer_review': False, 'all_originals_reopened_for_book_intake': False,
             'whole_book_scientific_verification_complete': False,
             'review_status': '別担当の指摘記録あり。レビューと再確認の対象版をreviewsで照合する。' if (OUT / 'reviews/independent-editorial-review.json').exists() else '統合担当の文字列・参照・計数確認。統合版の別担当最終レビュー待ち。'}
    write_json('manuscript-state.json', state)
    write_json('paragraph-map.json', {'scope': '明示選択した現行本文のみ。元段落IDと本文を保持。',
                                     'newly_written_paragraphs': 0, 'paragraphs': paragraphs})
    write_json('canonical-reference-adjustments.json', {
        'scope': '正規台帳へ配置された主張の現在の直接参照先。著者固定mapと科学本文は変更せず、元の場所をinherited欄に保持。',
        'adjustments': reference_adjustments})
    write_json('bibliography.json', {'scope': '現行本文の直接source_idsのみ。', 'entries': bibliography,
                                     'same_doi_groups': doi_groups, 'independent_studies_added': 0,
                                     'independent_study_count': None})
    def standalone(lines):
        return [line.replace('](#para-', '](chameleon-library-integrated.md#para-')
                .replace('](#ref-', '](chameleon-library-integrated.md#ref-') for line in lines]
    write_md('references.md', standalone(refs_md))
    write_json('species-index.json', species)
    write_md('species-index.md', standalone(species_md))
    write_json('index-candidates.json', index)
    write_md('index-candidates.md', standalone(index_md))
    write_json('timeline-candidates.json', dates)
    write_md('timeline-candidates.md', standalone(dates_md))
    write_json('figure-plan.json', figure_data)
    write_md('figure-plan.md', figure_md)
    book = ['# カメレオンライブラリー', '', '## 通読用の統合稿', '',
            f'情報の締切は2026年11月20日です。現在は{len(partial)}章に本文があり、未執筆の章は{len(unwritten)}章です。すべて、取得資料の範囲を明記した作業稿です。本文がそろったことと、章全体の科学的受入は区別します。各段落に残した条件や留保を、そのまま引き継いでいます。', '',
            'この稿は、各担当が作成した現行本文を続けて読めるようにまとめたものです。出典に戻れるよう、元の段落番号を脚注に残しました。書誌と索引は巻末にあります。古い文献の記述は、当時の動物観を知るための資料として読んでください。現在の科学的説明との対応は、各章で明示した範囲に限ります。', '',
            f'本文は{len(paragraphs)}段落、空白を除いて{sum(totals.values()):,}字です。目次、脚注、参考文献、索引、年表候補、図表計画の字数は含めていません。分類と種の索引には、B00で固定した241種・12属を使っています。', '']
    if pending:
        book += ['**編集上の保留：代表種の章に、明示選択を待つ修正があります。この作業版はまだ固定していません。**', '']
    book += ['## 目次', '', '| 章 | 題名 | 本文の状態 |', '|---|---|---|']
    for c in chapters:
        book += [f'| 第{int(c["chapter_id"][2:])}章 | [{c["planned_title"]}](#{c["chapter_id"].lower()}) | {"一部を収録" if c["written"] else "未執筆"} |']
    book += ['']
    part_titles = ['第I部 どのような生き物で、どう生まれたか', '第II部 体の仕組みと能力', '第III部 野生での暮らしと一生', '第IV部 世界の種類と多様性', '第V部 人が見て、語り、調べてきた歴史', '第VI部 人との関係と、これからの課題']
    for c in chapters:
        chapter_id = c['chapter_id']
        n = int(chapter_id[2:])
        if (n - 1) % 5 == 0:
            book += ['# ' + part_titles[(n - 1) // 5], '']
        book += [f'<a id="{chapter_id.lower()}"></a>', '', f'## 第{int(chapter_id[2:])}章　{c["planned_title"]}', '']
        ps = [p for p in paragraphs if p['chapter_id'] == chapter_id]
        if not ps:
            book += ['*この章の本文は未執筆です。章の位置と題名を残しています。*', '']
            continue
        book += ['*取得資料の範囲に限った本文を収録しています。章全体の完成稿ではありません。*', '']
        section = None
        for p in ps:
            if p.get('section') and p['section'] != section:
                section = p['section']
                book += ['### ' + section, '']
            book += [f'<a id="para-{p["paragraph_id"].lower()}"></a>', '',
                     p['text'] + f'[^{p["paragraph_id"]}]', '']
            for block_text in editorial_blocks[p['paragraph_id']]:
                book += [block_text, '']
    book += ['# 巻末資料', '',
             'ここからは本文をたどるための資料です。新しい調査結果や本文として字数へ加算していません。', '']
    for appendix in [refs_md, index_md, species_md, dates_md, figure_md]:
        # All appendix files retain their own headings; normalize one level here.
        book += [('#' + line if line.startswith('#') else line) for line in appendix] + ['']
    book += ['## 段落ごとの出典注', '']
    for p in paragraphs:
        evidence = '、'.join(sid_link(s) for s in p.get('source_ids', [])) or '元の段落台帳を参照'
        claim_ids = '、'.join(f'[{cid}](../../../../../{claims[cid]["record_path"]})' for cid in p.get('claim_ids', []))
        book += [f'[^{p["paragraph_id"]}]: 元段落 {p["paragraph_id"]}。出典：{evidence}。主張記録：{claim_ids}。取得範囲と留保は参考文献および paragraph-map.json を参照。', '']
    write_md('chameleon-library-integrated.md', book)
    # Give mobile readers small chapter files; these are the same selected text,
    # not new manuscript segments or extra characters in the canonical recount.
    chapter_dir = OUT / 'chapters'
    chapter_dir.mkdir(exist_ok=True)
    chapter_links = ['# 章ごとに読む', '',
                     '[全書の入口](README.md)。各章は同じ正本段落から作った閲覧用複製で、本文の字数へ重ねて加算しない。全章とも科学的受入は未完了。', '',
                     '| 章 | 題名 | 本文字数 | 段落 |', '|---|---|---:|---:|']
    for c in chapters:
        ch = c['chapter_id']
        ps = [p for p in paragraphs if p['chapter_id'] == ch]
        chunk = [f'# 第{int(ch[2:])}章　{c["planned_title"]}', '',
                 '[章一覧](../chapter-list.md)・[参考文献の取得範囲](../references.md)', '',
                 '取得資料の範囲に限る部分稿。本文は全書統合稿と同じであり、章全体の受入済みとはしていない。', '']
        section = None
        for p in ps:
            if p.get('section') and p['section'] != section:
                section = p['section']
                chunk += ['## ' + section, '']
            chunk += [f'<a id="para-{p["paragraph_id"].lower()}"></a>', '',
                      p['text'] + f'[^{p["paragraph_id"]}]', '']
            for block_text in editorial_blocks[p['paragraph_id']]:
                chunk += [block_text, '']
        chunk += ['## 出典注', '']
        for p in ps:
            refs = '、'.join(f'[{sid}](../references.md#ref-{sid.lower()})' for sid in p.get('source_ids', []))
            claims_here = '、'.join(f'[{cid}](../../../../../../{claims[cid]["record_path"]})' for cid in p.get('claim_ids', []))
            chunk += [f'[^{p["paragraph_id"]}]: {p["paragraph_id"]}。出典：{refs}。主張記録：{claims_here}。', '']
        write_md('chapters/' + ch + '.md', chunk)
        chapter_links.append(f'| {ch} | [{c["planned_title"]}](chapters/{ch}.md) | {totals[ch]:,} | {counts[ch]} |')
    write_md('chapter-list.md', chapter_links)
    dependencies = sorted({sources[s]['record_path'] for s in {s for p in paragraphs for s in p.get('source_ids', [])} if '/followups/' in sources[s]['record_path'] and sources[s]['record_path'].endswith('/records.json')}
                          | {claims[c]['record_path'] for c in {c for p in paragraphs for c in p.get('claim_ids', [])} if '/followups/' in claims[c]['record_path'] and claims[c]['record_path'].endswith('/records.json')})
    write_json('records.json', {'schema_version': 1, 'batch': 'B19', 'edition_cutoff': CUTOFF,
                                'scope': '既存本文と現行追加稿の編集統合のみ。新規調査・新規主張として登録しない。',
                                'new_sources': [], 'new_claims': [], 'new_searches': [], 'new_unresolved': [],
                                'new_figures': [], 'new_history_records': [], 'independent_studies_added': 0,
                                'depends_on_followups': [p for p in dependencies if p.startswith('research/batches/B19/')],
                                'evidence_followup_inputs': dependencies, 'scientific_completion': False})
    duplicate_text = defaultdict(list)
    for p in paragraphs:
        duplicate_text[p['text_sha256']].append(p['paragraph_id'])
    exact_duplicates = [v for v in duplicate_text.values() if len(v) > 1]
    verify = {'checked_at_jst': now, 'author': '/root acting as recovery integration editor',
              'scope': '本文の文字列・段落ID・出典参照・元ファイルSHA・241種転記・明示置換・計数を機械照合。原著全件の再読ではない。',
              'paragraph_ids_unique': True, 'paragraph_texts_present_in_selected_manuscripts': True,
              'text_sha256_checked': True, 'character_counts_checked': True,
              'source_references_resolved': True, 'claim_references_resolved': True,
              'chapter_titles_retained': len(chapters) == 30,
              'all_30_chapters_accounted_for': len(partial) + len(unwritten) == 30,
              'fixed_species_exactly_preserved': True, 'species_count': 241, 'genus_count': 12,
              'exact_duplicate_text_groups': exact_duplicates,
              'selected_paragraphs': len(paragraphs), 'body_characters_excluding_whitespace': sum(totals.values()),
              'bibliography_entries': len(bibliography), 'index_candidate_entries': len(index['entries']),
              'timeline_candidates': len(dates['records']), 'existing_figure_design_entries': len(figure_data['figures']),
              'explicit_replacements_checked': len(replacement_audit), 'pending_replacements': pending,
              'independent_final_review_completed': False,
              'review_status_note': '生成時点の自己照合。生成後の独立再確認はreviewsの版指定票とreview-completion.jsonで確認し、この生成時点の値を上書きしない。'}
    write_json('reviews/author-validation.json', verify)
    write_json('verification.json', verify)
    write_json('input-manifest.json', {'created_at_jst': now, 'selection_path': str(SELECTION),
                                      'note': '読み込んだ入力のSHA。原著ファイルの新規取得記録ではない。旧稿・固定稿はここから編集しない。',
                                      'files': sorted(INPUTS.values(), key=lambda x: x['path'])})
    report = ['# B19 通読版の統合記録', '',
              f'現行選択から{len(paragraphs)}段落、空白を除いて{sum(totals.values()):,}字を収録した。本文のある章は{len(partial)}章、未執筆は{len(unwritten)}章。全章の題名と順番を維持した。', '',
              'この追補で新しく書いた科学本文は0字。各分野で新たに作成した本文を編集上まとめたため、分野別成果と統合版を足し合わせない。新規資料・主張・検索・未解決・独立研究・図番号の発行はすべて0件。原著の新規再読は行っていない。', '',
              '元の段落本文を文字列のまま取り込み、段落番号、本文SHA、本文字数、出典と主張番号、採用元の原稿と台帳のSHAを保存した。別の旧稿や固定コピーは計数しない。明示された置換は旧段落の位置へ新段落を入れ、旧文を現在の計数から除外する。', '',
              f'現在の明示置換は{len(replacement_audit)}件。置換待ちは{len(pending)}件。置換の採用には選択ファイルのold/new番号と新mapのreplaces_paragraph_idが一致することを必要とする。', '',
              f'参考文献は本文の直接出典{len(bibliography)}件。DOIが同じ資料の組を別記し、資料番号の数を独立研究数にはしない。取得範囲は元担当の記録を継承し、要旨、文字抽出、原画像、該当節、全面精読を一括して格上げしない。', '',
              '全241種索引はB00のT番号・学名・命名者・和名欄を完全一致で転記した。空欄の和名や分布を推測で埋めていない。本文への参照は学名の文字列・種見出し・明示T番号で作った候補である。略記と和名だけの言及は網羅していない。', '',
              '年表候補はB11/B14の既存記録を引き継ぎ、成立・出来事と公表・参照版を分けた。同じ資料の複数行を別の観察として数えない。図表は既存設計の入口と一覧だけを作り、図の完成や権利処理の完了とは扱わない。', '',
              '## 再同期と固定', '',
              'build_integrated_book.py は current-manuscript-additions.json と各現行mapを毎回読み直す。各担当のレビュー修正後は再実行し、入力SHA・本文SHAと置換差分を比較する。--freeze に新しい版名を渡すと drafts 配下のZIPと全ファイルSHA一覧へ固定する。ZIPにはこの統合担当が作成した成果だけを入れる。第三者の画像、PDF、原データは含めない。相対リンクの基準を変えて深い階層へMarkdownを複製しない。既存版への上書きは拒否する。', '',
              '独立レビューは別担当AIへ依頼する。統合担当自身の機械照合を、独立確認や全章の科学的受入と呼ばない。人による査読、全30章の受入、全図版の権利確認は未完了。', '']
    if (OUT / 'reviews/independent-editorial-review.json').exists():
        report += ['## 別担当の確認記録', '', '初稿の指摘、採否と理由、改訂版との差分、再確認をreviewsに保存する。ファイルの存在だけでは再確認済みとしない。各記録の対象SHAと確認範囲を参照する。', '']
    write_md('report.md', report)
    write_md('README.md', ['# B19 通読用の統合稿', '', '[章ごとに読む](chapter-list.md)・[本文と巻末資料を続けて読む](chameleon-library-integrated.md)。', '',
                           '[統合記録](report.md)、[参考文献](references.md)、[索引候補](index-candidates.md)、[全241種索引](species-index.md)、[年表候補](timeline-candidates.md)、[図表計画](figure-plan.md)を別ファイルでも参照できる。', '',
                           '本文の採否と字数は manuscript-state.json、元段落との対応は paragraph-map.json に記録する。独立最終確認前の状態と、章全体未受入の状態を区別する。'])
    write_md('handoff.md', ['# 別担当確認への引継ぎ', '',
                           f'chameleon-library-integrated.md と paragraph-map.json を確認してください。原稿の元段落ID・本文のSHA・明示置換{len(replacement_audit)}件の扱い、全30章の本文と残る科学的未解決、付録を除いた字数、241種・12属の固定索引が重点です。', '',
                           '参考文献の直接出典集合と各段落のsource_idsの一致、既存DOIの重複、古典の成立と参照版の区別、取得範囲の引継ぎも確認してください。既存原著を統合のために新規再読したとの記録はありません。', '',
                           '指摘はこのフォルダの reviews/independent-editorial-review.json/.md に保存してください。固定稿は編集せず、現行稿で指摘対応してから新しい版として固定します。'])
    if args.freeze:
        if pending:
            raise SystemExit('Unresolved explicit replacement selection; fixed snapshot not created.')
        folder = OUT / 'drafts'
        folder.mkdir(parents=True, exist_ok=True)
        archive_path = folder / (args.freeze + '.zip')
        fixed = []
        with zipfile.ZipFile(archive_path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for p in sorted(OUT.rglob('*')):
                if not p.is_file() or 'drafts' in p.relative_to(OUT).parts or '__pycache__' in p.relative_to(OUT).parts:
                    continue
                r = p.relative_to(OUT)
                raw = p.read_bytes()
                archive.writestr(str(r), raw)
                fixed.append({'path': str(r), 'sha256': digest_bytes(raw), 'bytes': len(raw)})
        write_json('drafts/' + args.freeze + '-manifest.json', {'version': args.freeze, 'created_at_jst': now,
                                                              'scope': '自作統合成果のZIP固定。files.pathはZIP内の相対パス。現行ファイルの今後の更新は別の版として保存する。',
                                                              'archive': {'path': str(archive_path.relative_to(OUT)), 'sha256': digest_bytes(archive_path.read_bytes()), 'bytes': archive_path.stat().st_size},
                                                              'files': fixed})
    print(json.dumps({'paragraphs': len(paragraphs), 'body_characters': sum(totals.values()),
                      'partial_chapters': len(partial), 'unwritten_chapters': len(unwritten),
                      'sources': len(bibliography), 'replacements': len(replacement_audit),
                      'pending_replacements': len(pending), 'frozen_version': args.freeze}, ensure_ascii=False))


if __name__ == '__main__':
    main()
