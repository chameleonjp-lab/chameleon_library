#!/usr/bin/env python3
"""Build current management from selected prose, explicit decisions and fixed audits.

This writes current navigation only. Old audits and original research records are
inputs, never outputs. Scientific acceptance is an explicit editorial decision.
"""
from __future__ import annotations
import argparse
from collections import Counter
from copy import deepcopy
from datetime import datetime
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from acceptance_decisions import load_question_decisions

ROOT = Path(__file__).resolve().parents[1]
A = Path('docs/research/audits/2026-11-23/scientific-completion')
BOOK = Path('research/batches/B19/followups/2026-11-23-integrated-book')
MAIN = '1b91d3ebfc904563159bce564c10bdd705fd7035'
BRANCH = 'research/scientific-completion-20261123'
ASSESSMENTS = [
    Path('research/batches/B10/followups/2026-11-23-selection-originals/question-assessment.json'),
    Path('research/batches/B19/followups/2026-11-23-mechanisms-evolution/question-assessment.json'),
    Path('research/batches/B19/followups/2026-11-23-ecology-regions/question-assessment.json'),
    Path('research/batches/B19/followups/2026-11-23-history-human/question-assessment.json'),
]
NEXT = {
 'B00':'nasutum群とdilepis群の旧名・標本・採集地・配列を固定T番号へ対応し、各質問の分類上の例外を原図で再確認する。',
 'B01':'Tolley2013とFlorio2016の実際のBEAST入力XMLを著者配布先・データ保管庫で探す。Florio S4の16.4 Maと本文18 Maの関係、18と8の設定対応、原化石の標本番号と原記載を確定する。',
 'B06':'高地調査2025の行別原データ・除外した調査線・季節別努力量・密度の信頼区間を取得する。昼夜の枝利用は利用可能な枝を含む対照と比較する。',
 'B07':'Eckhardt2019の原集計・訂正情報から847と883、6月8試料と57.1％の分母を確認する。反復回数・個体数・記録数を混同しない。',
 'B08':'染色体2024研究のS2行選択・S3丸め前データと解析コード、S4対応を確認する。2016年4卵塊の母親IDと2005年試験の個体対応も未確定。',
 'B09':'自然分布・移入を241種の固定番号へ照合し、地域別の観察努力と自然史の対象数を補う。スリランカの聞取り割合の回答者数と対象集団は原記録が必要。',
 'B10':'30種の原記載確認行列で未取得の原刊とタイプ台帳を優先する。Nadzikambiaは博物館の実台帳・計測票・正式訂正で46/43、5/6、性別・月・全長を照合する。選定理由の受入を全30種の完成と扱わない。',
 'B11':'Belon1554年II.34と別の1555年刊本、電子抜粋の底本を照合し、追記の初出と引用経路を調べる。観察年月・現代種の同定は不明を維持する。',
 'B12':'Renel129/148の原ノート・話者・採録言語、Callawayの採録日、Dahle原語刊本を照合する。刊年を採録年や伝承の発生年へ置換しない。',
 'B15':'Hoby2010既報の56個体・6群の実験とHaxhiu2014との個体ごとの対応・介入条件、Fergusonの卵・母親・反復、Adurizの学位論文原章を照合する。一般家庭の全飼育条件へ広げない。',
 'B16':'欄定義のQ28-02と数量系列を分け、2026-11-20以前の保存版、CITES名と241種、国別報告・実量/許可量・再輸出を確認する。',
 'B17':'公式保全評価の版・日付・分類概念を241種へ対応する。tarzan原票、森林表と本文の不一致、保全措置後の長期効果を優先する。',
 'B18':'Dong2019の動画計測・装置の温度分布と独立装置数、2021年Fig.2aの固有設定、時系列とばらつきを取得する。動物の測定値と装置条件を別に保つ。',
 'B19':'150問の個別不足一覧から原資料を追跡し、改訂ごとに固定・別担当AI検証・再確認を続ける。残る刊行物の同定・全文読了記録・同一標本再利用、用語索引と図表権利を確認する。',
}

def load(p): return json.loads((ROOT / p).read_text())
def sha(p): return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
def save(p, value):
    (ROOT / p).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / p).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
def md(p, lines): (ROOT / p).write_text('\n'.join(lines).rstrip() + '\n')

def explain(value):
    """Render substantive assessment text without losing object values."""
    if isinstance(value,str): return value
    if isinstance(value,list): return '；'.join(filter(None,(explain(v) for v in value)))
    if isinstance(value,dict):
        if value.get('reason'): return explain(value['reason'])
        keys=['remaining_scope','specific_need','textual_answer_deficit','target','access_state']
        parts=list(dict.fromkeys(explain(value[k]) for k in keys if value.get(k)))
        if value.get('issue_ids'): parts.append('未解決票：'+'、'.join(value['issue_ids']))
        if value.get('starting_source_ids'): parts.append('開始資料：'+'、'.join(value['starting_source_ids']))
        return '；'.join(parts) if parts else json.dumps(value,ensure_ascii=False)
    return str(value) if value is not None else ''

def current_blockers(value, cycle):
    result=deepcopy(value)
    if not cycle.get('recheck_completed'): return result
    if isinstance(result,dict):
        result.pop('independent_recheck_pending',None)
    elif isinstance(result,list):
        resolved='初稿の独立検証を受けた改訂版を、別担当が再確認する必要がある。質問全域の原資料に残る不足とは別の条件。'
        result=[b for b in result if not (isinstance(b,dict) and b.get('reason')==resolved)]
    return result
def summary(book):
    chars = book['body_characters']; chapters = book['chapters']
    return dict(chapters_planned=30, target_characters=210000, body_characters=chars,
        paragraphs=book['paragraph_count'], chapters_written=sum(c['written'] for c in chapters),
        partially_written_chapters=[c['chapter_id'] for c in chapters if c['written']],
        unwritten_chapters=[c['chapter_id'] for c in chapters if not c['written']],
        chapters_accepted=0, complete_chapters_written=0,
        remaining_to_180000=max(0,180000-chars), remaining_to_210000=max(0,210000-chars),
        remaining_to_240000=max(0,240000-chars),
        state='全30章が部分稿。質問の個別受入と章全体の受入を分ける。',
        original_sources_fully_verified=False, whole_book_rechecked=False,
        chapter_register='docs/research/chapter-register.json')

def build(pr_number=None):
    now = datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds')
    previous_management=[dict(path=p,sha256_at_start=sha(p)) for p in [
        'docs/research/question-register.json','docs/research/chapter-register.json','docs/research/progress.json']]
    base = load(A / 'main-recount.json'); current = load(A / 'current-recount.json')
    assert base['metadata']['observed_commit'] == MAIN
    assert not current['errors'], current['errors']
    assert len(current['questions']) == 150 and len(current['book']['chapters']) == 30
    paragraphs = {p['paragraph_id']:p for p in load(BOOK/'paragraph-map.json')['paragraphs']}
    assert len(paragraphs) == current['summary']['manuscript_paragraphs']
    selection = load('docs/research/current-manuscript-additions.json')
    replacement = {p['old_paragraph_id']:p['new_paragraph_id'] for p in selection['replacements']}
    def final_pid(pid):
        seen = set()
        while pid in replacement:
            assert pid not in seen, pid
            seen.add(pid); pid = replacement[pid]
        assert pid in paragraphs, ('unknown final paragraph',pid)
        return pid
    decisions=load_question_decisions(ROOT,list(paragraphs.values()),current['questions'])
    for q in current['questions']:
        decision=decisions.get(q['question_id'])
        expected=decision['scientific_acceptance_completed'] if decision else False
        if q['scientific_acceptance_completed'] is not expected:
            raise ValueError('Recount acceptance differs from validated decision '+q['question_id'])
        if decision and q['status']!=decision['answer_status']:
            raise ValueError('Recount status differs from validated decision '+q['question_id'])
    if current['summary']['scientifically_accepted_questions']!=sum(q['scientific_acceptance_completed'] for q in current['questions']):
        raise ValueError('Recount acceptance summary differs from question rows')
    cycles = load(A/'review-cycles.json')
    cycle_by_path = {c['assessment_path']:c for c in cycles['cycles']}
    assessments = {}
    for path in ASSESSMENTS:
        for author in load(path)['questions']:
            qid = author['question_id']; assert qid not in assessments, qid
            q = next(q for q in current['questions'] if q['question_id']==qid)
            assert author['question_text']==q['question_text'], qid
            pids = list(dict.fromkeys(final_pid(p) for p in author['paragraph_ids']))
            assert all(paragraphs[p]['chapter_id']==q['chapter_id'] for p in pids), qid
            suff = author['answer_sufficiency']
            label = suff.get('rating',suff.get('status')) if isinstance(suff,dict) else suff
            label = '十分' if label=='十分' else ('不足' if label in ['不足','未対応'] else '限定')
            reason = suff.get('reason') if isinstance(suff,dict) else author.get('answer_sufficiency_reason')
            blockers = deepcopy(author.get('blockers',[]))
            row = dict(question_id=qid, chapter_id=q['chapter_id'], question_text=q['question_text'],
                owner_batch=q['owner_batch'], formal_status=q['status'], body_exists=bool(pids),
                paragraph_ids=pids, original_assessment_paragraph_ids=author['paragraph_ids'],
                answer_sufficiency=label, answer_sufficiency_reason=reason,
                original_assessment_path=str(path), original_assessment_sha256=sha(path),
                primary_source_verification=author.get('primary_source_verification'),
                current_independent_review=cycle_by_path[str(path)],
                scientific_acceptance_completed=q['scientific_acceptance_completed'],
                acceptance_decision_path='docs/research/question-decisions.json' if qid in decisions else None,
                remaining_scientific_blockers=current_blockers(blockers,cycle_by_path[str(path)]),
                original_assessment_blockers=blockers,
                inherited_blocker_note='固定した担当評価の当時の指摘を保持。別担当再確認の現状はcurrent_independent_review、受入は個別決定を優先する。',
                next_primary_sources=author.get('next_primary_sources',[]),
                important_claim_ids=sorted({c for p in pids for c in paragraphs[p].get('claim_ids',[])}),
                source_ids=sorted({s for p in pids for s in paragraphs[p].get('source_ids',[])}),
                body_evidence=[dict(paragraph_id=p,text_sha256=paragraphs[p]['text_sha256']) for p in pids],
                all_originals_reread_this_round=False, whole_chapter_accepted=False)
            if qid in decisions and decisions[qid]['scientific_acceptance_completed'] is True:
                row.update(answer_sufficiency='十分', acceptance_scope=decisions[qid]['acceptance_scope'],
                    remaining_scientific_blockers=[], outside_acceptance_scope=decisions[qid]['not_accepted'])
            assessments[qid] = row
    assert set(assessments)=={q['question_id'] for q in current['questions']}
    qsummary = dict(questions=150, body_correspondence=sum(q['body_exists'] for q in assessments.values()),
        answer_sufficiency_counts=dict(Counter(q['answer_sufficiency'] for q in assessments.values())),
        scientific_acceptance_completed=sum(q['scientific_acceptance_completed'] for q in assessments.values()),
        whole_chapters_accepted=0)
    save(A/'question-assessment.json',dict(updated_at_jst=now,criteria='docs/research/09-chapter-acceptance.md',
        summary=qsummary, count_meaning='本文対応、十分さ、原資料の範囲、独立AI確認、個別受入を別に判定。十分の判断だけで正式質問の状態や受入を変更しない。',
        questions=[assessments[k] for k in sorted(assessments)]))
    chrows=[]; base_ch={c['chapter_id']:c for c in base['book']['chapters']}
    for chapter in current['book']['chapters']:
        cid=chapter['chapter_id']; qs=[q for q in assessments.values() if q['chapter_id']==cid]
        assert len(qs)==5
        cp=[p for p in paragraphs.values() if p['chapter_id']==cid]
        current_new=[p for p in cp if '2026-11-23-' in p['selected_manuscript_path']]
        chrows.append(dict(chapter_id=cid,title=chapter['planned_title'],state='部分稿',
            body_characters=chapter['body_characters_excluding_whitespace'],paragraphs=chapter['paragraphs'],
            net_added_characters=chapter['body_characters_excluding_whitespace']-base_ch[cid]['body_characters_excluding_whitespace'],
            new_or_revised_paragraph_ids=[p['paragraph_id'] for p in current_new],
            formal_questions=[q['question_id'] for q in qs],question_assessments=qs,
            answer_sufficiency_counts=dict(Counter(q['answer_sufficiency'] for q in qs)),
            scientifically_accepted_questions=[q['question_id'] for q in qs if q['scientific_acceptance_completed']],
            whole_chapter_accepted=False, acceptance_decision='保留',
            chapter_blockers=['正式5問の原資料・説明・独立確認の全条件がそろっていない。各問の不足と必要資料を参照。',
                '全重要主張の原資料再確認、章間照合、最終的な読み直しは未完。今回の部分改訂を章全体の確認に置き換えない。'],
            source_scope_inventory=str(A/'source-reading-inventory.json')))
    save(A/'chapter-acceptance-assessment.json',dict(updated_at_jst=now,criteria='docs/research/09-chapter-acceptance.md',
        chapters=chrows,whole_chapters_accepted=0,questions=qsummary))
    lines=['# 30章の本文・受入点検','',f'更新：{now}。情報締切は2026年11月20日。5問の本文対応・説明の十分さ・原資料・独立AI確認を別々に点検した。章全体を受け入れた章は0。',
        '', '| 章 | 現行本文字数 | 段落 | 今回の純増 | 説明が十分／限定／不足 | 個別受入 |', '|---|---:|---:|---:|---|---|']
    for c in chrows:
        sc=c['answer_sufficiency_counts']
        lines.append(f"| {c['chapter_id']} {c['title']} | {c['body_characters']:,} | {c['paragraphs']} | {c['net_added_characters']:+,} | {sc.get('十分',0)}／{sc.get('限定',0)}／{sc.get('不足',0)} | {'、'.join(c['scientifically_accepted_questions']) or '0'} |")
    for c in chrows:
        lines += ['', '## '+c['chapter_id']+' '+c['title'], '', '判定：部分稿・章全体受入は保留。']
        for q in c['question_assessments']:
            blockers=q['remaining_scientific_blockers']
            text=explain(blockers)
            if q['scientific_acceptance_completed']: text=q['acceptance_scope']
            nexts=explain(q['next_primary_sources'])
            presence='本文対応あり' if q['body_exists'] else '本文対応は未確認'
            lines+=['',f"**{q['question_id']} {q['question_text']}**",'',f"{presence}。説明：{q['answer_sufficiency']}。科学的受入：{'あり（明示範囲）' if q['scientific_acceptance_completed'] else '未完'}。{q['answer_sufficiency_reason'] or ''}", '',text]
            if nexts and not q['scientific_acceptance_completed']:lines+=['','次の確認対象：'+nexts]
    md(A/'chapter-acceptance-assessment.md',lines)
    provenance=dict(branch=BRANCH,pr_number=pr_number,base='main',merged=False,
        recount=str(A/'current-recount.json'),summary=current['summary'])
    baseqs={q['question_id']:q for q in base['questions']}
    register=load('docs/research/question-register.json')
    register.update(observed_main=MAIN, observed_at_jst=base['metadata']['audited_at_jst'],updated_at=now,updated_at_jst=now,
        note='PR43はmainへ反映済み。mainの実ファイルと履歴を照合。今回の作業ブランチの回答と受入はmainとは別に記録。',
        recount_evidence=str(A/'main-recount.json'),current_branch_additions=provenance,
        current_assessment=str(A/'question-assessment.json'), current_status_counts=current['summary']['question_status_counts'])
    for row in register['questions']:
        q=baseqs[row['question_id']]; ca=assessments[q['question_id']]
        row.update(main_status=q['status'],evidence_path=q['record_path'])
        row['main_assessment']=dict(requested_status=q['status'],basis='main '+MAIN+' の実台帳を再集計。',
            answer_record_exists=q['answer_record_exists'],chapter_written=True,
            scientific_acceptance_completed=False,whole_chapter_accepted=False,
            source_reading_inventory=str(A/'source-reading-inventory.json'), originals_reopened_in_management_audit=False)
        row['proposal']=dict(branch=BRANCH,base='main',pr_number=pr_number,merged=False,
            status=ca['formal_status'],scientific_acceptance_completed=ca['scientific_acceptance_completed'],
            answer_sufficiency=ca['answer_sufficiency'],body_exists=ca['body_exists'],assessment_path=str(A/'question-assessment.json'))
    save('docs/research/question-register.json',register)
    bs=summary(base['book']);cs=summary(current['book'])
    cs.update(branch=BRANCH,base='main',pr_number=pr_number,merged=False,integrated_manuscript=str(BOOK/'chameleon-library-integrated.md'),
        scientifically_accepted_questions=current['summary']['scientifically_accepted_questions'])
    cr=load('docs/research/chapter-register.json');cr.update(observed_main=MAIN,updated_at_jst=now,
        acceptance_assessment=str(A/'chapter-acceptance-assessment.json'),main_summary=bs,current_branch_summary=cs)
    cr['chapters']=[]
    for c in current['book']['chapters']:
        row=deepcopy(base_ch[c['chapter_id']]);row.update(question_record_count=5,whole_chapter_accepted=False,
            source_version_note='main '+MAIN+' の実ファイル。今回の未マージ改訂はproposal。')
        row['proposal']={**c,**{k:provenance[k] for k in ['branch','pr_number','base','merged']},
            'review_evidence':str(A/'chapter-acceptance-assessment.json'),
            'added_body_characters':c['body_characters_excluding_whitespace']-row['body_characters_excluding_whitespace']}
        cr['chapters'].append(row)
    save('docs/research/chapter-register.json',cr)
    coverage=load(A/'source-reading-inventory.json')['summary']
    progress=load('docs/research/progress.json');progress.update(observed_main=MAIN,updated_at=now,
        main_question_status_counts=base['summary']['question_status_counts'],manuscript=bs,proposed_manuscript=cs,
        github_observation=str(A/'github-observed.json'),main_recount=str(A/'main-recount.json'),
        previous_management_snapshot='https://github.com/chameleonjp-lab/chameleon_library/tree/'+MAIN+'/docs/research',
        main_record_counts_recountable=base['summary']['record_counts_recountable'],
        current_branch_proposal=provenance,current_source_reading_summary=coverage,
        source_reading_note='原著本文読了の明記による確認済み最小数、部分確認、要旨のみを分離。全書の読了総数と独立研究総数は不明。',
        current_assessment=str(A/'question-assessment.json'),chapter_acceptance=str(A/'chapter-acceptance-assessment.json'))
    baseb={b['batch']:b for b in base['per_batch']};curb={b['batch']:b for b in current['per_batch']}
    batch_review=[]
    for b in progress['batches']:
        bid=b['batch'];bb=baseb[bid];cb=curb[bid]
        b['record_counts']={**b.get('record_counts',{}),**bb['record_counts_recountable']}
        b['record_counts_recountable']=bb['record_counts_recountable']
        b['main_question_status_counts']=bb['question_status_counts']
        b['next_ids'].update(bb['next_ids']);b['source_reading_audit']=str(A/'source-reading-inventory.json')
        b['proposal']=dict(branch=BRANCH,pr_number=pr_number,base='main',merged=False,
            record_additions={k:cb['record_counts_recountable'].get(k,0)-bb['record_counts_recountable'].get(k,0) for k in ['sources','claims','searches','unresolved']},
            next_ids_after_proposal=cb['next_ids'],scientific_acceptance=cb['scientific_acceptance'],
            question_assessment=str(A/'question-assessment.json'),research_complete=False)
        b['review_round_note']='全担当単位の既存票と質問不足を照合。今回の原資料再取得範囲は取得台帳へ明示。全件再読ではない。'
        b['next_action']=NEXT.get(bid,b['next_action'].replace('今回読む','追加確認する').replace('今回照合する','追加照合する').replace('本文を作る','現行本文を補う'))
        batch_review.append(dict(batch=bid,title=b['title'],chapters=b['chapters'],
            current_record_counts=cb['record_counts_recountable'],added_records=b['proposal']['record_additions'],
            official_questions=[q['question_id'] for q in assessments.values() if q['owner_batch']==bid],
            scientific_acceptance_completed=cb['scientific_acceptance'],
            assessment=str(A/'question-assessment.json'),source_scope=str(A/'source-reading-inventory.json'),
            review_scope='既存の質問・未解決票と今回の記録を照合。新規記録0件の担当も原資料読了扱いにはしない。',
            next_primary_work=b['next_action']))
    save('docs/research/progress.json',progress)
    save(A/'batch-review.json',dict(scope='全20調査単位の引継ぎと不足。原資料再取得の有無は資料別の取得台帳で確認。',batches=batch_review))
    md(A/'batch-review.md',['# 全20調査単位の点検と引継ぎ','','資料数は登録件数。取得範囲と研究の独立性は別の記録で確認する。',
        '', '| 単位 | 今回の追加 S/C/L/U | 次に確認する原資料・条件 |','|---|---|---|',
        *[f"| {b['batch']} {b['title']} | "+'/'.join(str(b['added_records'][k]) for k in ['sources','claims','searches','unresolved'])+f" | {b['next_primary_work']} |" for b in batch_review]])
    save(A/'chapter-delta.json',dict(baseline=base['summary'],current=current['summary'],
        net_added_characters=current['summary']['manuscript_characters']-200235,
        chapters_revised=sum(bool(c['new_or_revised_paragraph_ids']) for c in chrows),
        changed_paragraphs=sum(len(c['new_or_revised_paragraph_ids']) for c in chrows),
        chapters=[{k:c[k] for k in ['chapter_id','title','body_characters','paragraphs','net_added_characters','new_or_revised_paragraph_ids']} for c in chrows]))
    save(A/'management-inputs.json',dict(updated_at_jst=now,inputs=[dict(path=str(p),sha256=sha(p)) for p in [
        A/'main-recount.json',A/'current-recount.json',A/'source-reading-inventory.json',A/'review-cycles.json',
        BOOK/'paragraph-map.json',Path('docs/research/question-decisions.json'),Path('docs/research/current-manuscript-additions.json'),
        Path('scripts/build_scientific_management.py'),*ASSESSMENTS]],
        previous_management_inputs=previous_management,
        previous_input_note='管理台帳3件は読込前のSHAを保存し、今回の正本から再生成した。出力後の現行SHAと比較する対象ではない。',
        count_policy='正本のみ。mainと提案、回答と受入、資料と独立研究を分離。'))
    print(json.dumps(dict(questions=qsummary,manuscript=cs,coverage={k:v for k,v in coverage.items() if k!='not_grouped_title_candidates'}),ensure_ascii=False))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--pr-number',type=int);args=ap.parse_args();build(args.pr_number)
