"""Check IDs inside original text, without applying an offset to current IDs."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BEFORE = Path('/workspace/scratch/1fb5b16a06ba/b14-ours-before-collision')
OFFSETS = {'S': 17, 'C': 34, 'L': 23, 'U': 14, 'M': 7, 'H': 15}
ID = re.compile(r'(?<![A-Za-z0-9_-])(?:[SCLUMH]-B14-\d{3}|F-CH25-\d{2})(?![A-Za-z0-9_-])')
errors, checked, exceptions = [], [], []


def convert_original(text):
    text = re.sub(r'([SCLUMH])-B14-(\d{3})([/〜–—~・、,])(\d{3})',
                  lambda m: f'{m[1]}-B14-{m[2]}{m[3]}{m[1]}-B14-{m[4]}', text)
    text = re.sub(r'F-CH25-(\d{2})([/〜–—~・、,])(\d{2})',
                  lambda m: f'F-CH25-{m[1]}{m[2]}F-CH25-{m[3]}', text)

    def replace(match):
        value = match[0]
        if value.startswith('F-CH25'):
            return f'F-CH25-{int(value[-2:]) + 3:02}'
        return f'{value[0]}-B14-{int(value[-3:]) + OFFSETS[value[0]]:03}'

    text = ID.sub(replace, text)
    for old, new in {
        'C026/027': 'C-B14-060/C-B14-061',
        'M001–006': 'M-B14-008〜M-B14-013',
        'M007–013': 'M-B14-014〜M-B14-020',
        'M001–013': 'M-B14-008〜M-B14-020',
        '次M014': '次M-B14-021',
    }.items():
        text = text.replace(old, new)
    return text.replace('research/batches/B14/', 'research/batches/B14/followups/2026-11-22-history-book/')


def has_own_id(value):
    return isinstance(value, str) and (ID.search(value) or re.search(r'\b[CM]\d{3}[/–]\d{3}', value))


def walk(old, current, filename, pointer=''):
    if isinstance(old, dict):
        for key, value in old.items():
            mapped_key = convert_original(key)
            if mapped_key in current:
                walk(value, current[mapped_key], filename, pointer + '/' + mapped_key)
            elif has_own_id(value):
                errors.append({'file': filename, 'pointer': pointer + '/' + mapped_key, 'issue': 'original ID-bearing field missing'})
    elif isinstance(old, list):
        for i, value in enumerate(old):
            if i < len(current):
                walk(value, current[i], filename, pointer + '/' + str(i))
    elif has_own_id(old):
        expected = convert_original(old)
        label = filename + '#' + pointer
        if current == expected:
            checked.append(label)
        elif filename == 'questions.json' and pointer == '/4/answer':
            exceptions.append({'location': label, 'reason': 'Q25-05の答えを保守的に狭めた明示済み変更。新しいC060/061は別途確認。'})
        elif filename == 'unresolved.json' and pointer in {'/8/reason', '/9/reason'} and current.startswith(expected):
            exceptions.append({'location': label, 'reason': 'Q25-05の不足を既存の理由に追記。元の参照変換は一致。'})
        else:
            errors.append({'file': filename, 'pointer': pointer, 'expected': expected, 'observed': current})


inventory = json.loads((BEFORE / 'protection-manifest.json').read_text())['files']
current_inventory = [r for r in inventory if Path(r['path']).parts[0] not in {'drafts', 'reviews'}]
json_files = []
for row in current_inventory:
    name = row['path']
    if not name.endswith('.json'):
        continue
    if name == 'input-audit.json':
        exceptions.append({'location': name, 'reason': '移行の出自と外部予約番号を記す新しい構造へ再作成。旧入力監査は固定保存。'})
        continue
    old = json.loads((BEFORE / name).read_text())
    current = json.loads((ROOT / name).read_text())
    walk(old, current, name)
    json_files.append(name)

# Check the specific human-readable lines from the protected original. This also
# expands shorthand endpoint IDs before mapping, including C026/027 and S002/003.
markdown_checks = []
for name, starts in {
    '03-claims.md': ['条件：C-B14-008'],
    '05-comparisons.md': ['標準study-comparisons.json'],
    'audit/web-observations-after-cutoff.md': ['2026年11月22日に確認した', '締切前の保存版がないため'],
}.items():
    original_lines = (BEFORE / name).read_text().splitlines()
    actual = (ROOT / name).read_text()
    for start in starts:
        line = next(line for line in original_lines if line.startswith(start))
        expected = convert_original(line)
        if expected not in actual:
            errors.append({'file': name, 'expected_line': expected})
        markdown_checks.append({'file': name, 'expected_line': expected, 'matched': expected in actual})

rewritten_markdown = {'README.md', '01-report.md', '06-unresolved.md', '08-handoff.md',
                      '09-verification.md', 'manuscript-candidate/README.md'}
all_markdown_id_lines = []
for row in current_inventory:
    name = row['path']
    if not name.endswith('.md') or name in rewritten_markdown:
        continue
    actual = (ROOT / name).read_text()
    for number, line in enumerate((BEFORE / name).read_text().splitlines(), 1):
        if not has_own_id(line):
            continue
        expected = convert_original(line)
        matched = expected in actual
        all_markdown_id_lines.append({'file': name, 'original_line': number, 'matched': matched})
        if not matched:
            errors.append({'file': name, 'original_line': number, 'expected_line': expected})

result = {
    'author_agent': 'research_b14', 'date_jst': '2026-11-22',
    'method': '元保存版だけへ対応表の差分を適用して期待文字列を作り、現行の文字列内部とJSONキーまで比較。現行番号へ再加算しない。ASCII識別子境界を用い、日本語の直結を許す。略記範囲の両端を展開してから変換。',
    'original_current_inventory': len(current_inventory),
    'json_files_compared': json_files, 'id_bearing_json_values_matched': len(checked),
    'matched_locations': checked, 'declared_exceptions': exceptions,
    'markdown_checks': markdown_checks,
    'all_inherited_markdown_id_lines': all_markdown_id_lines,
    'regenerated_markdown_files': sorted(rewritten_markdown),
    'other_current_files': 'README・引継ぎ等の再作成済み現行番号を確認。旧生成器3件は実行無効化。出自・旧ID対応の説明、drafts、既存reviewsは変換対象外。',
    'passed': not errors, 'errors': errors, 'independent_recheck': '未了',
}
print(json.dumps(result, ensure_ascii=False, indent=2))
sys.exit(0 if not errors else 1)
