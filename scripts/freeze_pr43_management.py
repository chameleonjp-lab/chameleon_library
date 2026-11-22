#!/usr/bin/env python3
"""Freeze a new reviewable management snapshot without overwriting old ones."""
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-editorial/drafts'
AUDIT = 'docs/research/audits/2026-11-22/pr43-scientific-revision/'
FILES = [
    'README.md', 'docs/research/README.md', 'docs/research/00-research-plan.md',
    'docs/research/07-progress.md', 'docs/research/08-next-actions.md',
    'docs/research/question-register.json', 'docs/research/chapter-register.json',
    'docs/research/current-manuscript-additions.json', 'docs/research/progress.json',
    'docs/research/validation-policy.json', 'scripts/verify_pr43_preservation.py',
    'scripts/freeze_pr43_management.py',
    '.github/workflows/research-validation.yml', 'scripts/check_pr_target.py',
    'tests/test_pr_target.py', 'tests/test_book_access_scopes.py', 'scripts/build_pr43_audits.py',
    'scripts/reconcile_pr43_management.py', 'scripts/write_pr43_status.py',
] + [AUDIT + name for name in [
    'github-observed.json', 'main-recount.json', 'current-recount.json',
    'source-reading-inventory.json', 'identifier-and-doi-audit.json',
    'chapter-acceptance-assessment.json', 'chapter-acceptance-assessment.md',
    'pr-target-check.json', 'bibliography-integration-fix.json', 'report.md', 'unittest.md',
]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    args = parser.parse_args()
    assert '/' not in args.version and args.version.startswith('management-v')
    OUT.mkdir(exist_ok=True)
    archive = OUT / (args.version + '.zip')
    manifest = OUT / (args.version + '-manifest.json')
    if archive.exists() or manifest.exists():
        raise SystemExit('Refusing to overwrite an existing fixed version.')
    paths = list(FILES)
    for name in ['validation.json', 'warning-diff.json', 'final-preservation.json']:
        if (ROOT / AUDIT / name).exists():
            paths.append(AUDIT + name)
    rows = []
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for path in paths:
            data = (ROOT / path).read_bytes()
            z.writestr(path, data)
            rows.append({'path': path, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)})
    result = {'version': args.version, 'created_at_jst': datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(),
              'scope': '現在の管理・再集計・受入点検・PR宛先検査を固定。ZIP内はリポジトリ基準パスを保つ。科学本文は別の分野別固定稿と統合稿を参照。',
              'archive': {'path': str(archive.relative_to(ROOT)), 'sha256': hashlib.sha256(archive.read_bytes()).hexdigest(), 'bytes': archive.stat().st_size},
              'files': rows, 'scientific_acceptance_completed': False, 'whole_chapter_acceptance_completed': False}
    manifest.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'archive': result['archive'], 'manifest': str(manifest.relative_to(ROOT)), 'files': len(rows)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
