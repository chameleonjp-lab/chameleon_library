"""Reject the PR42 failure mode without rejecting a main-targeted proposal."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_pr_target import target_error


class PullRequestTargetTests(unittest.TestCase):
    def test_completed_work_branch_cannot_be_the_submission_target(self):
        self.assertIsNotNone(target_error('pull_request', 'research/recovery-audit-20261122', 'refs/pull/42/merge'))

    def test_main_target_is_accepted(self):
        self.assertIsNone(target_error('pull_request', 'main', 'refs/pull/43/merge'))

    def test_missing_target_is_not_assumed_to_be_main(self):
        self.assertIsNotNone(target_error('pull_request', '', 'refs/pull/43/merge'))

    def test_main_push_validation_is_preserved(self):
        self.assertIsNone(target_error('push', '', 'refs/heads/main'))

    def test_workflow_rechecks_a_changed_pull_request_target(self):
        workflow = (Path(__file__).resolve().parents[1] / '.github/workflows/research-validation.yml').read_text()
        event = workflow.split('  pull_request:\n', 1)[1].split('  push:\n', 1)[0]
        declaration = re.search(r'^    types:\s*\[([^\]]+)\]', event, re.MULTILINE)
        self.assertIsNotNone(declaration, 'The PR event must include later base-branch edits.')
        activities = {item.strip() for item in declaration.group(1).split(',')}
        self.assertTrue({'opened', 'synchronize', 'reopened', 'edited'} <= activities)
        self.assertIn('run: python3 scripts/check_pr_target.py', workflow)


if __name__ == '__main__':
    unittest.main()
