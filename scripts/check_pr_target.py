"""Validate the requested research submission destination."""
import os
import sys


def target_error(event_name, base_ref, ref):
    if event_name == 'pull_request' and base_ref != 'main':
        return '研究成果の提出先はmainです。PRのマージ先を確認してください。'
    return None


if __name__ == '__main__':
    error = target_error(os.environ.get('GITHUB_EVENT_NAME', ''),
                         os.environ.get('GITHUB_BASE_REF', ''),
                         os.environ.get('GITHUB_REF', ''))
    if error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
    print('Research submission target: OK')
