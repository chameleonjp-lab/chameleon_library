"""Read explicit scholarly decisions, validating their current evidence bindings.

This does not judge scientific sufficiency. Editors and independent reviewers
make that decision; this module prevents old prose or missing review artifacts
from silently inheriting it.
"""
from pathlib import Path
import hashlib
import json

DECISION_PATH = 'docs/research/question-decisions.json'
CRITERIA = ('formal_question', 'primary_evidence', 'paragraph_claim_sources',
            'observation_interpretation_separated', 'edition_cutoff', 'readable_answer',
            'cross_chapter_consistency', 'independent_review_cycle',
            'unresolved_impact', 'canonical_version_fixed')
STATUSES = {'回答あり','限定的回答','調査中','確認待ち','未着手','調べても不明'}


def load_question_decisions(root, paragraphs, questions):
    root=Path(root)
    path=root/DECISION_PATH
    if not path.exists():return {}
    body={p['paragraph_id']:p for p in paragraphs}
    formal={q['question_id']:q['question_text'] for q in questions}
    result={}
    for decision in json.loads(path.read_text())['decisions']:
        qid=decision['question_id']
        if qid in result or qid not in formal:raise ValueError('Unknown or duplicate question decision '+qid)
        if decision.get('question_text')!=formal[qid]:raise ValueError('Changed formal question '+qid)
        if decision.get('answer_status') not in STATUSES:raise ValueError('Invalid answer status '+qid)
        accepted=decision.get('scientific_acceptance_completed')
        if not isinstance(accepted,bool):raise ValueError('Acceptance must be an explicit boolean '+qid)
        if accepted:
            if not decision.get('acceptance_scope'):raise ValueError('Missing acceptance scope '+qid)
            if not decision.get('author') or not decision.get('independent_reviewer') or decision['author']==decision['independent_reviewer']:
                raise ValueError('Missing independent reviewer '+qid)
            if not all(decision.get('criteria',{}).get(c) is True for c in CRITERIA):
                raise ValueError('Unmet acceptance criteria '+qid)
            if not decision.get('body_evidence'):raise ValueError('Missing body evidence '+qid)
            for row in decision['body_evidence']:
                current=body.get(row['paragraph_id'])
                if current is None or current['text_sha256']!=row['text_sha256']:
                    raise ValueError('Acceptance body changed '+qid+' '+row['paragraph_id'])
            roles={e['role'] for e in decision.get('evidence',[])}
            missing={'initial','review','decisions','revised','recheck'}-roles
            if missing:raise ValueError('Missing acceptance evidence roles '+str(sorted(missing)))
            for evidence in decision['evidence']:
                source=(root/evidence['path']).resolve()
                if not source.is_relative_to(root.resolve()) or not source.is_file():
                    raise ValueError('Missing acceptance evidence file '+evidence['path'])
                if hashlib.sha256(source.read_bytes()).hexdigest()!=evidence['sha256']:
                    raise ValueError('Changed acceptance evidence '+evidence['path'])
        result[qid]=decision
    return result
