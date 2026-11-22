import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / 'research/batches/B19/followups/2026-11-22-main-recovery-integrated-book/build_integrated_book.py'
spec = importlib.util.spec_from_file_location('pr43_book', SCRIPT)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)


class SourceAccessIntegrationTests(unittest.TestCase):
    def collect(self, documents):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative, document in documents.items():
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(document))

            def load(path, purpose=None):
                path = Path(path)
                if path.is_absolute():
                    path = path.relative_to(root)
                return documents.get(str(path), {})

            with patch.object(book, 'ROOT', root), patch.object(book, 'load', side_effect=load):
                return dict(book.access_updates([]))

    def test_source_records_keep_new_exact_reading_scope(self):
        path = 'research/batches/B19/followups/test-color/source-access.json'
        got = self.collect({path: {'source_records': [{
            'source_id': 'S-B03-001',
            'access_category_this_round': '指定本文のみ',
            'exact_locations_read': ['Methods p.6'],
            'not_obtained_or_not_read_this_round': ['補足未再取得'],
        }]}})
        self.assertIn('S-B03-001', got)
        record = got['S-B03-001'][0]['record']
        self.assertEqual(record['read_scope'], '指定本文のみ')
        self.assertEqual(record['locations_read'], ['Methods p.6'])
        self.assertEqual(record['not_obtained_or_not_read_this_round'], ['補足未再取得'])

    def test_one_reading_can_identify_multiple_preserved_source_ids(self):
        path = 'research/batches/B19/followups/test-calibration/source-access.json'
        got = self.collect({path: {'sources': [{
            'source_ids': ['S-B01-001', 'S-B01-073'],
            'read_scope': '補足のテキスト抜粋',
            'locations_read': ['Table S3'],
        }]}})
        self.assertEqual(set(got), {'S-B01-001', 'S-B01-073'})
        self.assertEqual(got['S-B01-073'][0]['record']['locations_read'], ['Table S3'])

    def test_existing_reading_is_not_added_twice_by_overlapping_path_lists(self):
        path = 'research/batches/B19/followups/2026-11-22-manuscript-expansion-color/source-access.json'
        got = self.collect({path: {'sources': [{
            'source_id': 'S-B03-001', 'read_scope': '旧版の指定範囲',
        }]}})
        self.assertEqual(len(got['S-B03-001']), 1)

    def test_an_unread_supplement_remains_visible_in_the_reading_summary(self):
        path = 'research/batches/B19/followups/test-tongue/source-access.json'
        got = self.collect({path: {'sources': [{
            'source_id': 'S-B05-020',
            'access_status': '本文と補足の指定箇所を確認',
            'exact_locations': 'Supplement p.1',
            'access_limits': '動画未視聴、105標本の原表未取得',
            'limitations': '測定対象は5個体',
        }]}})
        record = got['S-B05-020'][0]['record']
        self.assertEqual(record['read_scope'], '本文と補足の指定箇所を確認')
        self.assertIn('動画未視聴', book.joined(record['limitations']))
        self.assertIn('測定対象は5個体', book.joined(record['limitations']))


if __name__ == '__main__':
    unittest.main()
