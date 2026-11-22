#!/usr/bin/env python3
"""Check both the immutable PR42 recovery and intentional current selection edit."""
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MAIN = 'e982b94cdf6e7c57e885ea0ac2a986b13b633cd1'
SOURCE = '0b5041b20a93fccd294bf7e675cc474d3334700b'
RECOVERY = '0e1af3103efe7e27b2075cd9b76ea99187b8beba'
SELECTION = 'docs/research/current-manuscript-additions.json'


def git(*args, data=None):
    return subprocess.check_output(['git', *args], cwd=ROOT, input=data)


def tree(commit):
    result = {}
    for line in git('ls-tree', '-r', '--full-tree', commit).decode().splitlines():
        meta, path = line.split('\t', 1)
        result[path] = meta.split()[2]
    return result


def main():
    audit = json.loads((ROOT / 'docs/research/audits/2026-11-22/pr42-main-restoration/file-preservation.json').read_text())
    recovered = tree(RECOVERY)
    rows = []
    for old in audit['changes']:
        path = old['path']
        raw = (ROOT / path).read_bytes()
        current_sha = hashlib.sha256(raw).hexdigest()
        frozen_bytes = git('show', RECOVERY + ':' + path)
        rows.append({'path': path, 'source_git_blob': old['pr42_git_blob'],
                     'recovery_git_blob': recovered.get(path),
                     'source_sha256': old['sha256'],
                     'recovery_sha256': hashlib.sha256(frozen_bytes).hexdigest(),
                     'current_sha256': current_sha,
                     'current_matches_source': current_sha == old['sha256'],
                     'intentional_active_selection_extension': path == SELECTION})
    protected = {p: sha for p, sha in tree(MAIN).items()
                 if p.startswith('research/') or p.startswith('docs/research/audits/')}
    paths = sorted(protected)
    current_blobs = git('hash-object', '--stdin-paths', data=('\n'.join(paths) + '\n').encode()).decode().splitlines()
    changed = [p for p, sha in zip(paths, current_blobs) if protected[p] != sha]
    frozen_ok = all(r['source_git_blob'] == r['recovery_git_blob'] and r['source_sha256'] == r['recovery_sha256'] for r in rows)
    unexpected = [r['path'] for r in rows if not r['current_matches_source'] and not r['intentional_active_selection_extension']]
    source_is_ancestor = subprocess.run(['git', 'merge-base', '--is-ancestor', SOURCE, RECOVERY], cwd=ROOT).returncode == 0
    result = {'checked_at_jst': datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(),
              'main': MAIN, 'source_pr42': SOURCE, 'recovery': RECOVERY,
              'source_is_ancestor_of_recovery': source_is_ancestor,
              'pr42_changed_files': len(rows), 'pr42_files_exactly_preserved_at_recovery': sum(
                  r['source_git_blob'] == r['recovery_git_blob'] and r['source_sha256'] == r['recovery_sha256'] for r in rows),
              'pr42_files_still_byte_identical_in_current_worktree': sum(r['current_matches_source'] for r in rows),
              'current_intentional_changed_paths': [r['path'] for r in rows if not r['current_matches_source'] and r['intentional_active_selection_extension']],
              'intentional_change_reason': '現行選択に新追補とCH25の明示置換を追加。PR42の選択と175,002字は復旧コミットにそのまま保存。',
              'unexpected_pr42_changes': unexpected,
              'protected_existing_files': len(protected), 'protected_existing_unchanged': len(protected) - len(changed),
              'protected_existing_changed_paths': changed,
              'all_checks_passed': frozen_ok and not unexpected and not changed and source_is_ancestor,
              'files': rows}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['all_checks_passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
