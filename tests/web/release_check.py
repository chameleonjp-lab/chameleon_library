"""Tie physical-device and first-reader observations to the exact tested build."""
from hashlib import sha256
import json
from pathlib import Path
from serve import OUT

RECORD = Path(__file__).with_name('reader-acceptance.json')


def fingerprint():
    digest = sha256()
    for path in sorted(p for p in OUT.rglob('*') if p.is_file()):
        digest.update(path.relative_to(OUT).as_posix().encode() + b'\0')
        digest.update(sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def eligible(record, candidate):
    if not record or record.get('site_sha256') != candidate:
        return False
    device = record.get('iphone17pro_safari', {})
    required = ('portrait','landscape','short_402x700','text_200','voiceover','reduced_motion','reading_round_trip')
    readers = record.get('first_readers', [])
    if not all(device.get(key) is True for key in required) or len(readers) != 5:
        return False
    cover = sum(type(r.get('seconds')) in (int,float) and 0 <= r['seconds'] <= 30
                and r.get('identified_views') is True for r in readers)
    sources = sum(r.get('found_source_scope_and_returned') is True for r in readers)
    return cover >= 4 and sources >= 4


if __name__ == '__main__':
    import os
    candidate = fingerprint()
    record = json.loads(RECORD.read_text()) if RECORD.exists() else None
    passed = eligible(record, candidate)
    print('site_sha256 =', candidate)
    print('公開判定:', '実機・読者とも合格' if passed else 'この生成物の実機・初見読者の合格記録を待っています。')
    if 'GITHUB_OUTPUT' in os.environ:
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
            print('eligible=' + str(passed).lower(),file=f)
            print('fingerprint=' + candidate,file=f)
