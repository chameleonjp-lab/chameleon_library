import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / 'research/batches/B19/followups/2026-11-23-integrated-book/build_integrated_book.py'
spec = importlib.util.spec_from_file_location('current_timeline_book', SCRIPT)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)


class CurrentTimelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.root_patch = patch.object(book, 'ROOT', self.root)
        self.inputs_patch = patch.object(book, 'INPUTS', {})
        self.root_patch.start()
        self.inputs_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.addCleanup(self.inputs_patch.stop)
        self.old = {
            'candidate_id': 'B11-TIMELINE-005', 'date_label': '1553年',
            'date_type': '今回の参照刊本', 'event': '旧版の説明',
            'source_ids': ['S-B11-023'], 'limitations': '観察日は不明。',
            'adoption': '候補',
        }
        self.update = {
            'candidate_id': 'B11-TIMELINE-005', 'operation': 'update_existing_candidate',
            'event': '1553年刊本の記述', 'event_or_composition_date': None,
            'event_date_note': '解剖した年月日は不明。', 'publication_date': '1553年',
            'consulted_edition_date_or_label': '1553 Paris／1554 Parisと照合',
            'source_ids': ['S-B11-023'], 'claim_ids': ['C-B11-052'],
            'limitations': '別版を別の観察として数えない。',
            'new_formal_history_id': False,
        }
        self.addition = {
            'candidate_id': 'ME-TL-2020', 'publication_year': 2020,
            'publication_date': '2020-01-10', 'event_type': '標本再検討の刊行',
            'text': '既存標本を新種の基準標本として記載した。',
            'geological_age': {'value': '約1800万年前', 'basis': '付着する岩石', 'direct_fossil_date': False},
            'input_output_limit': '地層の推定年代を骨の直接測年としない。',
            'source_ids': ['S-B01-003'], 'claim_ids': ['C-B01-158'],
            'visual_scope': '補足p.2画像を確認。', 'scientific_acceptance': False,
        }
        self.paragraphs = [{'source_ids': ['S-B11-023', 'S-B01-003']}]
        self.write(book.B11 / 'timeline-candidates.json', [self.old])
        self.write('research/batches/B14/followups/2026-11-22-history-book/history-records.json', [])
        self.select([])

    def write(self, path, data):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, ensure_ascii=False) + '\n', encoding='utf-8')
        return hashlib.sha256(target.read_bytes()).hexdigest()

    def input(self, path, records, format):
        key = 'records' if format == 'history_updates' else 'entries'
        sha = self.write(path, {key: records})
        return {'path': str(path), 'sha256': sha, 'format': format, 'selected': True}

    def select(self, choices):
        self.write(book.SELECTION, {'timeline_inputs': choices})

    def test_update_keeps_previous_candidate_and_exact_input_provenance(self):
        choice = self.input('history/timeline-updates.json', [self.update], 'history_updates')
        self.select([choice])
        result, lines = book.timeline(self.paragraphs)
        row = result['records'][0]
        self.assertEqual(row['event'], '1553年刊本の記述')
        self.assertIsNone(row['event_or_composition_date'])
        self.assertEqual(row['publication_date'], '1553年')
        self.assertEqual(row['consulted_edition_date_or_label'], '1553 Paris／1554 Parisと照合')
        previous = row['revision_history'][0]['previous_record']
        self.assertEqual(previous['event'], '旧版の説明')
        self.assertIsNone(previous['publication_date'])
        self.assertEqual(previous['consulted_edition_date_or_label'], '1553年')
        self.assertEqual(row['origin_record'], self.update)
        self.assertEqual(row['origin_sha256'], choice['sha256'])
        self.assertEqual(book.INPUTS[choice['path']]['sha256'], choice['sha256'])
        self.assertEqual(result['selected_candidates_updated'], 1)
        self.assertIn('解剖した年月日は不明。', '\n'.join(lines))
        self.assertEqual(json.loads((self.root / book.B11 / 'timeline-candidates.json').read_text()), [self.old])

    def test_additions_do_not_turn_geological_age_or_publication_into_event_date(self):
        history_add = dict(self.update, candidate_id='HH-TIMELINE-002', operation='add_candidate')
        year_only = dict(self.addition, candidate_id='ME-TL-2013', publication_year=2013, geological_age=None)
        year_only.pop('publication_date')
        choices = [
            self.input('history/timeline-updates.json', [history_add], 'history_updates'),
            self.input('mechanisms/timeline-additions.json', [self.addition, year_only], 'mechanisms_additions'),
            {'path': 'not-present.json', 'selected': False},
        ]
        self.select(choices)
        result, lines = book.timeline(self.paragraphs)
        rows = {r['candidate_id']: r for r in result['records']}
        self.assertEqual(set(rows), {'B11-TIMELINE-005', 'HH-TIMELINE-002', 'ME-TL-2020', 'ME-TL-2013'})
        fossil = rows['ME-TL-2020']
        self.assertEqual(fossil['publication_date'], '2020-01-10')
        self.assertIsNone(fossil['event_or_composition_date'])
        self.assertIsNone(fossil['consulted_edition_date_or_label'])
        self.assertEqual(fossil['geological_age']['value'], '約1800万年前')
        self.assertFalse(fossil['geological_age']['direct_fossil_date'])
        self.assertFalse(fossil['scientific_acceptance'])
        self.assertEqual(fossil['origin_record'], self.addition)
        self.assertEqual(rows['ME-TL-2013']['publication_date'], '2013年')
        self.assertEqual(result['selected_candidates_added'], 3)
        self.assertEqual(result['new_historical_records'], 0)
        self.assertIn('地層の推定年代：', '\n'.join(lines))
        self.assertIn('約1800万年前', '\n'.join(lines))
        self.assertNotIn('not-present.json', book.INPUTS)

    def test_duplicate_candidates_are_rejected_before_they_can_overwrite(self):
        cases = [
            ('inherited', [self.old, self.old], []),
            ('add_existing', [self.old], [dict(self.update, operation='add_candidate')]),
            ('repeat_update', [self.old], [self.update, self.update]),
        ]
        for name, old, updates in cases:
            with self.subTest(name=name):
                book.INPUTS.clear()
                self.write(book.B11 / 'timeline-candidates.json', old)
                self.select([self.input('history/timeline-updates.json', updates, 'history_updates')])
                with self.assertRaisesRegex(ValueError, 'duplicate'):
                    book.timeline(self.paragraphs)

    def test_update_of_unknown_candidate_is_rejected(self):
        update = dict(self.update, candidate_id='unknown')
        self.select([self.input('history/timeline-updates.json', [update], 'history_updates')])
        with self.assertRaisesRegex(ValueError, 'unknown'):
            book.timeline(self.paragraphs)

    def test_changed_or_unpinned_selected_file_is_rejected(self):
        for sha in ['0' * 64, None]:
            with self.subTest(sha=sha):
                book.INPUTS.clear()
                choice = self.input('history/timeline-updates.json', [self.update], 'history_updates')
                if sha is None:
                    choice.pop('sha256')
                else:
                    choice['sha256'] = sha
                self.select([choice])
                with self.assertRaisesRegex(ValueError, 'sha256'):
                    book.timeline(self.paragraphs)

    def test_file_changed_since_an_earlier_read_cannot_leave_a_stale_manifest_hash(self):
        path = 'history/timeline-updates.json'
        self.input(path, [], 'history_updates')
        book.read(path)
        choice = self.input(path, [self.update], 'history_updates')
        self.select([choice])
        with self.assertRaisesRegex(ValueError, 'sha256'):
            book.timeline(self.paragraphs)

    def test_selected_candidate_must_have_a_source_in_current_body(self):
        addition = copy.deepcopy(self.addition)
        addition['source_ids'] = ['S-B01-999']
        self.select([self.input('mechanisms/timeline-additions.json', [addition], 'mechanisms_additions')])
        with self.assertRaisesRegex(ValueError, 'current body'):
            book.timeline(self.paragraphs)


if __name__ == '__main__':
    unittest.main()
