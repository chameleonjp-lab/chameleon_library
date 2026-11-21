"""Check historical input verification without editing evidence files."""
from contextlib import redirect_stdout
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location(
    'b04_record_validation', Path(__file__).resolve().parents[1] / 'validate_records.py')
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class InputSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.audit = VALIDATOR.read('input-audit.json')

    def test_recorded_snapshot_survives_later_main_updates(self):
        result = VALIDATOR.verify_input_snapshot(self.audit)
        self.assertEqual(result['snapshot_mismatches'], [])
        self.assertEqual(result['files_checked'], len(self.audit['read_files']))

    def test_wrong_recorded_hash_fails_the_seventeen_check_run(self):
        altered = copy.deepcopy(self.audit)
        altered['read_files'][0]['sha256'] = '0' * 64
        original_read = VALIDATOR.read
        output = io.StringIO()
        with patch.object(VALIDATOR, 'read', side_effect=lambda name:
                          altered if name == 'input-audit.json' else original_read(name)):
            with redirect_stdout(output):
                exit_code = VALIDATOR.run(write=False)
        result = json.loads(output.getvalue())
        self.assertEqual(exit_code, 1)
        self.assertEqual(result['failed_count'], 1)
        failure = result['failures'][0]
        self.assertEqual(failure['name'], 'read input snapshot matches base commit')
        self.assertEqual(failure['detail']['snapshot_mismatches'][0]['path'],
                         altered['read_files'][0]['path'])

    def test_missing_git_snapshot_is_not_accepted(self):
        altered = copy.deepcopy(self.audit)
        altered['base_commit'] = '0' * 40
        result = VALIDATOR.verify_input_snapshot(altered)
        self.assertEqual(len(result['snapshot_mismatches']), len(altered['read_files']))

    def test_current_hash_cannot_replace_the_original_reading(self):
        altered = copy.deepcopy(self.audit)
        entry = altered['read_files'][0]
        current_sha = hashlib.sha256((VALIDATOR.REPO / entry['path']).read_bytes()).hexdigest()
        self.assertNotEqual(current_sha, entry['sha256'])
        entry['sha256'] = current_sha
        result = VALIDATOR.verify_input_snapshot(altered)
        self.assertEqual(result['snapshot_mismatches'][0]['path'], entry['path'])


if __name__ == '__main__':
    unittest.main()
