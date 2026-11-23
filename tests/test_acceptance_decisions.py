import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from acceptance_decisions import load_question_decisions, CRITERIA


class AcceptanceDecisionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'docs/research').mkdir(parents=True)
        self.q = [{'question_id':'Q20-01', 'question_text':'どの種を選ぶか。'}]
        self.p = [{'paragraph_id':'P1', 'text_sha256':'a'*64}]
        evidence=[]
        for role in ['initial', 'review', 'decisions', 'revised', 'recheck']:
            path=self.root/(role+'.json');path.write_text('{}')
            evidence.append({'role':role, 'path':path.name, 'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        self.decision={'question_id':'Q20-01', 'question_text':'どの種を選ぶか。',
            'answer_status':'回答あり', 'scientific_acceptance_completed':True,
            'acceptance_scope':'比較事例の編集上の選定理由', 'author':'author-agent',
            'independent_reviewer':'reviewer-agent', 'criteria':{k:True for k in CRITERIA},
            'body_evidence':[{'paragraph_id':'P1','text_sha256':'a'*64}], 'evidence':evidence}

    def save(self):
        (self.root/'docs/research/question-decisions.json').write_text(json.dumps({'decisions':[self.decision]}))

    def test_absent_decision_does_not_infer_acceptance_from_prose(self):
        self.assertEqual(load_question_decisions(self.root,self.p,self.q),{})

    def test_documented_current_decision_is_read(self):
        self.save()
        self.assertTrue(load_question_decisions(self.root,self.p,self.q)['Q20-01']['scientific_acceptance_completed'])

    def test_stale_prose_cannot_keep_acceptance(self):
        self.save();self.p[0]['text_sha256']='b'*64
        with self.assertRaisesRegex(ValueError,'body'):
            load_question_decisions(self.root,self.p,self.q)

    def test_missing_recheck_or_changed_evidence_blocks_acceptance(self):
        self.decision['evidence']=[e for e in self.decision['evidence'] if e['role']!='recheck'];self.save()
        with self.assertRaisesRegex(ValueError,'recheck'):
            load_question_decisions(self.root,self.p,self.q)
        self.setUp()
        self.save();(self.root/'recheck.json').write_text('{"changed":true}')
        with self.assertRaisesRegex(ValueError,'evidence'):
            load_question_decisions(self.root,self.p,self.q)

    def test_self_review_and_missing_criterion_are_rejected(self):
        self.decision['independent_reviewer']='author-agent';self.save()
        with self.assertRaisesRegex(ValueError,'independent'):
            load_question_decisions(self.root,self.p,self.q)
        self.decision['independent_reviewer']='other';self.decision['criteria'][CRITERIA[0]]=False;self.save()
        with self.assertRaisesRegex(ValueError,'criteria'):
            load_question_decisions(self.root,self.p,self.q)


if __name__=='__main__':unittest.main()
