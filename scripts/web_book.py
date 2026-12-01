"""Bind the reader to the selected manuscripts, paragraph notes and decisions."""
from collections import defaultdict
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from acceptance_decisions import load_question_decisions
from recount_post37 import row_at
from validate_research import Validator

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs/research'
WEB = ROOT / 'web'


@cache
def read_json(path):
    return json.loads((ROOT / path).read_text())


def indexed(rows, field):
    result = {row[field]: row for row in rows}
    if len(rows) != len(result):
        raise ValueError(f'Duplicate {field}')
    return result


def editorial(file):
    rows = [line.split('\t') for line in (WEB / file).read_text().splitlines()
            if line and not line.startswith('#')]
    result = {key: rest for key, *rest in rows}
    if len(result) != len(rows):
        raise ValueError(f'Duplicate editorial key in {file}')
    return result


def archive_link(path, ref, fragment=''):
    relative = path.resolve().relative_to(ROOT)
    if not path.is_file():
        raise ValueError(f'Missing research file: {relative}')
    return f'https://github.com/chameleonjp-lab/chameleon_library/blob/{ref}/{relative}{fragment}'


def external(url):
    return isinstance(url, str) and urlsplit(url).scheme in ('http', 'https') and urlsplit(url).netloc


def prose(value):
    if isinstance(value, list):
        return '、'.join(map(str, value))
    return str(value or '記録に記載なし')


@cache
def bibliography(path):
    records = {}
    for block in re.split(r'<a id="ref-', path.read_text())[1:]:
        anchor, rest = block.split('"></a>', 1)
        sid, record = rest.strip().removeprefix('## ').split('\n\n', 1)
        if anchor != sid.lower() or sid in records:
            raise ValueError(f'Invalid source anchor: {path} {sid}')
        authors, title = re.match(r'(.+?)。\*\*(.+?)\*\*。', record).groups()
        year_match = re.search(r'^書誌の年：(.+?)。', record, re.M)
        year = year_match[1] if year_match else '年の特定なし'
        scope = re.search(r'^(?:基準記録の)?取得範囲：(.+)', record, re.M)[1]
        # The separator is Japanese punctuation outside the URL. DOIs can contain parentheses.
        line = re.search(r'^参照先：(.+)', record, re.M)
        urls = [] if not line else [p.split('](', 1)[1].removesuffix(')') for p in
                                    line[1].rstrip('。').split('／') if '](' in p]
        details = [s for s in record.splitlines() if s.startswith(('読んだ箇所：','追加で読んだ箇所：',
                                                                    '追加取得記録（','留保：','追加取得の留保：'))]
        records[sid] = dict(id=sid, authors=authors, title=title, year=year, scope=scope,
                            urls=[u for u in urls if external(u)], details=details)
    return records


@cache
def ledger_sources():
    validator = Validator(ROOT, 'docs/research/validation-policy.json')
    validator.read_files()
    validator.check_questions()
    validator.check_archives()
    validator.collect_records()
    locations = {**validator.archive_ids, **validator.ids}
    return {sid: row_at(validator, loc) for sid, loc in locations.items() if sid.startswith('S-')}


def record_sources(path, pid):
    bundle = read_json(path)
    row = indexed(read_json(path.with_name('paragraph-map.json'))['paragraphs'], 'paragraph_id')[pid]
    result = []
    for sid in row['source_ids']:
        source = ledger_sources()[sid]
        readings = [r for r in bundle.get('additional_readings', []) if r.get('source_id') == sid]
        scopes = [r['read_scope'] for r in readings if r.get('read_scope')]
        scope = '／'.join(scopes) or next((prose(source[k]) for k in ('read_scope','access','access_level','range')
                                        if source.get(k)), '個別の取得記録を参照')
        urls = [r.get('url') for r in readings] + (source.get('urls') or []) + [source.get('url')]
        result.append(dict(id=sid, title=source['title'], authors=prose(source.get('authors')),
                           year=prose(source.get('year')), scope=scope, details=[],
                           urls=list(dict.fromkeys(u for u in urls if external(u)))))
    return result


def parse_note(chapter_path, pid, note, ref):
    sources, records = [], []
    for label, dest in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', note):
        location, _, anchor = dest.partition('#')
        path = (chapter_path.parent / location).resolve()
        link = archive_link(path, ref, '#' + anchor if anchor else '')
        if label.startswith('S-'):
            if anchor != 'ref-' + label.lower():
                raise ValueError(f'Mismatched source for {pid}: {dest}')
            sources.append({**bibliography(path)[label], 'record': link})
        elif label == '資料と主張':
            sources.extend({**s, 'record': link} for s in record_sources(path, pid))
            records.append((label, link))
        else:
            records.append((label, link))
    if not sources:
        raise ValueError('No source for ' + pid)
    return sources, records


def load_chapter(path, cid, title, ref):
    text = path.read_text()
    body, notes = text.split('## 出典注', 1)
    defs = re.findall(r'^\[\^([^\]]+)\]: (.+)$', notes, re.M)
    footnotes = dict(defs)
    if len(footnotes) != len(defs):
        raise ValueError('Duplicate notes in ' + cid)
    blocks, paragraphs, section = [], {}, None
    blocks_in = iter(re.split(r'\n\s*\n', body.strip()))
    for block in blocks_in:
        if block.startswith(('## ', '### ')):
            section = block.lstrip('# ')
            blocks.append(('heading' if block.startswith('## ') else 'subheading', section))
        elif block.startswith('<a '):
            anchor = re.fullmatch(r'<a id="(para-[a-z0-9-]+)"></a>', block)[1]
            line, pid = re.fullmatch(r'(.+)\[\^([^\]]+)\]', next(blocks_in), re.S).groups()
            if not section or anchor != 'para-' + pid.lower() or pid in paragraphs:
                raise ValueError('Bad paragraph ' + pid)
            sources, claims = parse_note(path, pid, footnotes.pop(pid), ref)
            paragraphs[pid] = dict(paragraph_id=pid, anchor=anchor, text=line, section=section,
                                   text_sha256=sha256(line.encode()).hexdigest(), sources=sources, claims=claims)
            blocks.append(('paragraph', paragraphs[pid]))
        elif section:
            blocks.append(('table' if block.startswith('|') else 'aside', block))
    if footnotes:
        raise ValueError('Unused notes in ' + cid)
    return dict(id=cid, title=title, blocks=blocks, paragraphs=paragraphs,
                date=re.match(r'\d{4}-\d\d-\d\d', path.parent.parent.name)[0])


def load_book(ref):
    outline = (DOCS / '01-book-outline.md').read_text()
    parts = re.findall(r'^## (第[IV]+部) (.+)$', outline, re.M)
    registry = read_json(DOCS / 'chapter-register.json')
    chapter_rows = indexed(registry['chapters'], 'chapter_id')
    links = re.findall(r'^\| (CH\d+) \| \[([^\]]+)\]\(([^)]+)\)', (DOCS/'current-reading.md').read_text(), re.M)
    chapters = {}
    all_paras = {}
    for cid, title, dest in links:
        chapter = load_chapter((DOCS / dest).resolve(), cid, title, ref)
        row = chapter_rows[cid]
        if title != row['planned_title'] or len(chapter['paragraphs']) != row['paragraphs']:
            raise ValueError('Current reading disagrees with chapter register: ' + cid)
        if cid in chapters or all_paras.keys() & chapter['paragraphs'].keys():
            raise ValueError('Duplicate chapter or paragraph: ' + cid)
        all_paras.update(chapter['paragraphs'])
        chapters[cid] = dict(chapter, accepted=row['whole_chapter_accepted'], questions=[])
    register = read_json(DOCS / 'question-register.json')
    questions = indexed(register['questions'], 'question_id')
    assessment = indexed(read_json(register['current_assessment'])['questions'], 'question_id')
    decisions = load_question_decisions(ROOT, all_paras.values(), register['questions'])
    labels = editorial('questions.tsv')
    related = editorial('related.tsv')
    expected = [f'CH{i:02}' for i in range(1,31)]
    expected_q = {f'Q{i:02}-{j:02}' for i in range(1,31) for j in range(1,6)}
    if (len(parts) != 6 or list(chapters) != expected or set(chapter_rows) != set(expected)
            or set(related) != set(expected) or any(keys != expected_q for keys in
                                                     (questions.keys(), labels.keys(), assessment.keys()))):
        raise ValueError('Expected six parts, 30 chapters and 150 unique questions')
    # The last full editorial crosswalk contains text hashes; newer assessments add changed paragraphs.
    crosswalk = indexed(read_json(DOCS/'audits/2026-11-23/scientific-completion/question-assessment.json')['questions'], 'question_id')
    selection = read_json(DOCS/'current-manuscript-additions.json')
    moves = {r['old_paragraph_id']: r['new_paragraph_id'] for r in selection['replacements']}
    redirects = {}
    for old, new in moves.items():
        seen = {old}
        while new in moves and new not in seen:
            seen.add(new)
            new = moves[new]
        if new not in all_paras or new in seen or old in all_paras:
            raise ValueError('Invalid paragraph replacement ' + old)
        redirects[old] = new
    outline_q = dict(re.findall(r'^\| (Q\d{2}-\d{2}) \| ([^|]+?) \|$', outline, re.M))
    if {k: q['question_text'] for k, q in questions.items()} != outline_q:
        raise ValueError('Formal questions disagree with the outline')
    for cid, chapter in chapters.items():
        direct = defaultdict(set)
        for segment in chapter_rows[cid]['segments']:
            data = read_json(segment['paragraph_map'])
            for row in data if isinstance(data,list) else data['paragraphs']:
                pid = row['paragraph_id']
                paragraph = chapter['paragraphs'].get(pid)
                if not paragraph or not row.get('question_ids'):
                    continue
                if row.get('text_sha256', paragraph['text_sha256']) != paragraph['text_sha256']:
                    raise ValueError('Manuscript differs from its paragraph map: ' + pid)
                for target_q in row['question_ids']:
                    if target_q in questions and questions[target_q]['chapter_id'] == cid:
                        direct[target_q].add(pid)
        num = int(cid[2:])
        chapter['part'] = (num-1)//5 + 1
        chapter['related'] = related[cid]
        for i in range(1,6):
            qid = f'Q{num:02}-{i:02}'
            q, current = questions[qid], assessment[qid]
            candidates = direct[qid] | set(current['new_or_revised_paragraph_ids'])
            for item in crosswalk[qid]['body_evidence']:
                pid = item['paragraph_id']
                if pid in redirects:
                    # Replacements require a current mapping to this question.
                    continue
                if pid not in all_paras or item['text_sha256'] != all_paras[pid]['text_sha256']:
                    raise ValueError('Stale question crosswalk: ' + qid + ' ' + pid)
                candidates.add(pid)
            decision = decisions.get(qid, {})
            accepted = decision.get('scientific_acceptance_completed', False)
            if accepted != current['scientific_acceptance_completed'] or q['chapter_id'] != cid:
                raise ValueError('Question assessment mismatch: ' + qid)
            candidates.update(p['paragraph_id'] for p in decision.get('body_evidence', []))
            if not candidates <= chapter['paragraphs'].keys():
                raise ValueError('Missing question target: ' + qid)
            targets = [pid for pid in chapter['paragraphs'] if pid in candidates]
            label, *aliases = labels[qid]
            status = '限られた条件で説明' if current['question_status'] in ('限定的回答','回答あり') else '確認中'
            chapter['questions'].append(dict(id=qid, cid=cid, text=q['question_text'], label=label,
                aliases=' '.join(aliases), targets=targets, status='この範囲は確認済み' if accepted else status,
                scope=decision.get('acceptance_scope', '') if accepted else ''))
    return parts, chapters, redirects, read_json(DOCS/'progress.json')['edition_cutoff']
