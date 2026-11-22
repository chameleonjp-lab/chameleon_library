#!/usr/bin/env python3
"""Record the editor's explicit reading of four inherited chapters.

This script serializes a human-readable mapping selected by /root after reading
the prose. It does not infer scientific acceptance from keyword matches.
"""
import copy
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / 'research/batches/B19/followups/2026-11-22-recovery-integrated-book/paragraph-map.json'
OUT = ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-editorial'


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / 'reviews').mkdir(exist_ok=True)
    rows = json.loads(OLD.read_text())['paragraphs']
    by_id = {p['paragraph_id']: p for p in rows}
    questions = json.loads((ROOT / 'docs/research/question-register.json').read_text())['questions']
    q_by_id = {q['question_id']: q for q in questions}
    mappings = {
        'CH21': [
            [2, 3, 4], [1, *range(5, 14), 17], [*range(14, 20)],
            [7, 8, 9, 10, 16, 17, 20, 21, 23], [2, 4, 8, 22]],
        'CH22': [
            [1, 2, 3, 13, 14], [4, 5, 6, 23, 24],
            [6, 7, 10, 11, 12, 20, 21, 22], [*range(7, 11), *range(13, 23)],
            [6, 11, 20, 21, 22, 23, 24]],
        'CH25': [
            list(range(1, 12)), list(range(3, 12)), [*range(12, 19), 24],
            list(range(19, 25)), [17, 18, 19, 24, 25, 27, 28, 29]],
        'CH26': [
            [1, 2, *range(6, 15), 25, 26, 27, 28],
            [*range(3, 15), 17, 18, 19, 20],
            [1, 2, 4, 8, 10, 11, 12, 13, 14, 15, 16, 20, 21, 22, 23, 24, 27, 28],
            [17, 18, 19, 20, 26], [15, 16, 21, 22, 23, 24]],
    }
    topics = {
        'CH21': ['名称と語源の限界', 'アリストテレスの本文・参照版と観察の帰属', 'プリニウスの継承と異読', '古典の身体・食物記述と現代との比較範囲', '古代の動物名から現在の種を決めない理由'],
        'CH22': ['中世の引用経路と未確認写本', '象徴表現と生物観察の区別', '版・刊行・読者と引用経路', '生体観察・解剖・図像・刊行の証拠', '絵の作成経路と帰属の限界'],
        'CH25': ['空気食説が伝わった経路', '観察した人と引用した人', '新しい観察・実験の方法', '研究者・収蔵・標本の役割', '誤りの訂正と普及を別に確かめる'],
        'CH26': ['観察方法と見付からないことの限界', '標本・発見・測定の偏り', '日時・方法・努力量・個体を記録する', '観察者と照明の影響', '市民記録・博物館資料・同定・権利・希少種位置'],
    }
    limits = {
        'CH21': '古代本文の写本全体・翻訳系統は未確認。古代名と現生種を確定対応させていない。',
        'CH22': '中世の原写本、1555年ベロン原刊、図の彫師等の帰属は未確認部分が残る。',
        'CH25': '引用の中間版、普及の実態、琥珀標本の最終的な公表系列等は全体確認未完。',
        'CH26': '研究ごとに対象種・場所・観察条件が違う。照明の安全な一律基準や各地域の最新許可条件を確認したものではない。',
    }
    crosswalk = []
    for ch, groups in mappings.items():
        for i, nums in enumerate(groups, 1):
            qid = f'Q{ch[2:]}-{i:02d}'
            ids = [(f'{ch}-P{n:03d}' if ch in ['CH21', 'CH22'] else
                    f'P-CH25-{n:03d}' if ch == 'CH25' else f'P26-{n:02d}') for n in nums]
            assert all(pid in by_id for pid in ids)
            entries = [{'paragraph_id': pid, 'text_sha256': by_id[pid]['text_sha256'],
                        'source_ids': by_id[pid]['source_ids'], 'claim_ids': by_id[pid]['claim_ids']} for pid in ids]
            q = q_by_id[qid]
            crosswalk.append({'question_id': qid, 'chapter_id': ch,
                              'question_text': q.get('question_text', q.get('question')),
                              'relation': topics[ch][i-1], 'paragraphs': entries,
                              'coverage': '限定本文の説明箇所を編集担当が通読して対応付けた。質問の全範囲を満たすという判定ではない。',
                              'remaining': limits[ch], 'scientific_acceptance_completed': False})
    save('question-crosswalk.json', {
        'author': '/root', 'source_version': 'PR42の保存版・復旧コミット0e1af3103efe7e27b2075cd9b76ea99187b8bebaと同じ本文',
        'source_path': str(OLD.relative_to(ROOT)),
        'source_sha256': hashlib.sha256(OLD.read_bytes()).hexdigest(),
        'read_scope': 'CH21全23段落、CH22全24段落、CH25全28段落、CH26全28段落を通読。原史料・原著全件の再読ではない。',
        'method': '正式な質問文と本文を読み、説明に対応する段落だけを指定。自動キーワード割当ては行わない。',
        'questions': crosswalk})
    text = ('ベロンの記述は、参照する版をそろえて読む必要がある。第22章で確認した1553年の刊本には、舌で虫を捕らえる説明がある。一方、1555年版と表示された抜粋に載る、消化器官があるのに食物が不要なら不合理だという趣旨の文は、今回読んだ1553年版の該当章末尾にはない。1555年の印刷画像は未確認なので、ここでは改訂の時点や理由を決めない。後にブラウンは、ベロンの報告として胃の中の虫にも言及した。しかし、今回確認した1553年の箇所と1555年参照の抜粋だけでは、その解剖の場面までたどれていない。虫を捕らえる記述を確かめたことと、引用された胃の内容物を確かめたことは別である。ベロンが解剖したとも、ブラウンが誤ったとも、まだ決めることはできない。')
    old = by_id['P-CH25-004']
    evidence = copy.deepcopy(old['evidence'])
    for pid in ['CH22-P012', 'CH22-P014']:
        evidence += copy.deepcopy(by_id[pid]['evidence'])
    p = {'paragraph_id': 'R3-CH25-P004', 'chapter_id': 'CH25',
         'section': '1　書かれていることと、見たこと', 'text': text,
         'text_sha256': hashlib.sha256(text.encode()).hexdigest(),
         'body_characters_excluding_whitespace': len(re.sub(r'\s', '', text)),
         'replaces_paragraph_id': 'P-CH25-004',
         'question_ids': ['Q25-01', 'Q25-02'],
         'claim_ids': sorted({e['claim_id'] for e in evidence}),
         'source_ids': sorted({sid for e in evidence for sid in e['source_ids']}),
         'evidence': evidence,
         'review_scope': 'CH22とCH25で継承した原資料確認範囲をそろえる編集修正。今回の原刊再取得とは数えない。',
         'scientific_acceptance_completed': False, 'whole_chapter_accepted': False}
    save('paragraph-map.json', {'paragraphs': [p]})
    (OUT / 'CH25-replacement.md').write_text('# 第25章の章間整合修正\n\n## 1　書かれていることと、見たこと\n\n' + text + '\n')
    save('records.json', {'schema_version': 1, 'batch': 'B19', 'edition_cutoff': '2026-11-20',
         'scope': '本文の編集対応と章間整合。新しい科学的主張・原資料確認は登録しない。',
         'new_sources': [], 'new_claims': [], 'new_searches': [], 'new_unresolved': [],
         'new_figures': [], 'new_history_records': [], 'depends_on_followups': [],
         'evidence_followup_inputs': ['research/batches/B11/followups/2026-11-22-history-chapters/records.json',
                                      'research/batches/B14/followups/2026-11-22-history-book/records.json'],
         'scientific_completion': False})
    (OUT / 'README.md').write_text('# 章間整合と正式質問への対応\n\n第21・22・25・26章の本文を読み、正式質問20問と103段落の説明箇所の対応を保存した。対応が付くことは科学的受入を意味しない。\n\n第25章のベロンの段落は、第22章に保存された1553年原刊の確認範囲を引き継ぐ。1555年原刊未確認と、胃の内容物の引用元未確定を維持し、元の段落は変更しない。追加本文の選択で旧段落から明示置換する。\n\n初稿・別担当の指摘・採否・改訂・再確認はreviewsとdraftsに保存する。AIによる確認は人間の学術査読ではない。\n')
    print(json.dumps({'questions_mapped': len(crosswalk), 'replacement_characters': p['body_characters_excluding_whitespace'],
                      'character_difference': p['body_characters_excluding_whitespace'] - old['body_characters_excluding_whitespace']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
