#!/usr/bin/env python3
"""Rebuild current management views from explicit main/proposal recounts.

This edits only active management views. Scientific records and old audits remain
unchanged. Review the resulting files before recording approval hashes.
"""
import argparse
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
AUDIT='docs/research/audits/2026-11-22/pr43-scientific-revision/'
BOOK='research/batches/B19/followups/2026-11-22-main-recovery-integrated-book/'
BRANCH='research/restore-pr42-main-20261122'
def load(p):return json.loads((ROOT/p).read_text())
def save(p,d):(ROOT/p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def summary(d):
 b=d['book'];n=b['body_characters']
 return {'chapters_planned':30,'target_characters':210000,'body_characters':n,'paragraphs':b['paragraph_count'],'chapters_written':b['chapters_with_partial_manuscripts'],'partially_written_chapters':[c['chapter_id'] for c in b['chapters'] if c['written']],'unwritten_chapters':[c['chapter_id'] for c in b['chapters'] if not c['written']],'chapters_accepted':0,'complete_chapters_written':0,'remaining_to_180000':max(0,180000-n),'remaining_to_210000':max(0,210000-n),'remaining_to_240000':max(0,240000-n),'state':'部分稿。章全体受入と原資料の全体確認は未完。','original_sources_fully_verified':False,'whole_book_rechecked':False,'chapter_register':'docs/research/chapter-register.json'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--proposal-recount',required=True);a=ap.parse_args()
 start=load(AUDIT+'main-recount.json');proposal=load(a.proposal_recount);gh=load(AUDIT+'github-observed.json');main_sha=start['metadata']['observed_commit'];now=datetime.now(ZoneInfo('Asia/Tokyo')).isoformat()
 assert main_sha==gh['observed_main'] and proposal['summary']['question_count']==150
 qs={r['question_id']:r for r in start['questions']};sc={r['chapter_id']:r for r in start['book']['chapters']};pc={r['chapter_id']:r for r in proposal['book']['chapters']}
 sb={r['batch']:r for r in start['per_batch']};pb={r['batch']:r for r in proposal['per_batch']}
 register=load('docs/research/question-register.json');register.update({'observed_main':main_sha,'observed_at_jst':start['metadata']['audited_at_jst'],'updated_at':now,'updated_at_jst':now,'recount_evidence':AUDIT+'main-recount.json','note':'最新mainとmain向けDraft PR43を分けて記録。PR42は作業ブランチにマージされたためmainへ未反映。本文存在、質問状態、科学的受入、章受入、マージは別。','current_branch_additions':{'branch':BRANCH,'pr_number':43,'base':'main','merged':False,'recount':a.proposal_recount,'question_status_changes':0,'note':'復旧と追加根拠・本文の提案。正式質問状態と科学的受入は据え置く。'}})
 for r in register['questions']:
  q=qs[r['question_id']];r.update({'main_status':q['status'],'evidence_path':q['record_path'],'proposal':None});r['main_assessment'].update({'basis':'観測main '+main_sha+' の正式質問台帳を再計数。管理更新を原著全件再読とはしない。','requested_status':q['status'],'answer_record_exists':True,'scientific_acceptance_completed':False,'whole_chapter_accepted':False,'chapter_written':sc[r['chapter_id']]['written'],'originals_reopened_in_management_audit':False,'source_reading_inventory':AUDIT+'source-reading-inventory.json'})
 save('docs/research/question-register.json',register)
 cr={'observed_main':main_sha,'updated_at_jst':now,'count_method':'選択した本文だけのUnicode文字から空白を除く。見出し・注・索引・旧稿・統合複製は加算しない。','acceptance_criteria':'docs/research/09-chapter-acceptance.md','acceptance_assessment':AUDIT+'chapter-acceptance-assessment.json','chapters':[]}
 for ch,c in sc.items():
  qrows=[q for q in qs.values() if q['chapter_id']==ch];r={**c,'question_status_counts':dict(Counter(q['status'] for q in qrows)),'question_record_count':len(qrows),'current_manuscript_path':c['segments'][0]['manuscript_path'] if c['segments'] else None,'originals_fully_confirmed':False,'written_passages_rechecked':False,'source_version_note':'観測mainの本文。復旧PR・未マージ追補をmainへ混ぜない。','proposal':{**pc[ch],'branch':BRANCH,'pr_number':43,'base':'main','merged':False,'added_body_characters':pc[ch]['body_characters_excluding_whitespace']-c['body_characters_excluding_whitespace'],'review_evidence':AUDIT+'chapter-acceptance-assessment.json'}};cr['chapters'].append(r)
 cr['main_summary']=summary(start);cr['current_branch_summary']=summary(proposal);save('docs/research/chapter-register.json',cr)
 progress=load('docs/research/progress.json');progress.update({'updated_at':now,'observed_main':main_sha,'main_question_status_counts':start['summary']['question_status_counts'],'main_assessment_counts':{'scientifically_accepted_questions':0,'recorded_questions':150},'github_observation':AUDIT+'github-observed.json','previous_management_snapshot':'https://github.com/chameleonjp-lab/chameleon_library/tree/'+main_sha+'/docs/research','main_recount':AUDIT+'main-recount.json','manuscript':summary(start),'source_reading_note':'資料登録と原著読了・独立研究数は別。取得範囲は原台帳と新しいsource-access記録に残す。全書の全文読了数・独立研究数は未確定。','main_record_counts_recountable':start['summary']['record_counts_recountable'],'reported_but_not_recountable':start['summary']['reported_but_not_recountable'],'independent_study_count':None,'full_original_articles_read_to_completion':None,'current_branch_proposal':{'branch':BRANCH,'pr_number':43,'base':'main','merged':False,'recount':a.proposal_recount,'summary':proposal['summary']},'proposed_manuscript':summary(proposal)})
 for r in progress['batches']:
  batch=r['batch'];b=sb[batch];p=pb[batch];r['record_counts'].update(b['record_counts_recountable'])
  if batch=='B01':r['record_counts']['searches']=102
  r.update({'record_counts_recountable':b['record_counts_recountable'],'main_question_status_counts':b['question_status_counts'],'research_complete':False,'main_research_stage':'限定的調査・科学的受入未完','next_ids':{**r.get('next_ids',{}),**b['next_ids']},'next_ids_scope':'観測mainの次候補。新規発行時はcurrent_branch_proposalと全現行台帳を再確認。','source_reading_audit':AUDIT+'source-reading-inventory.json','record_counts_meaning':'観測mainの登録実体数。原著全文読了数や独立研究数ではない。','proposal':{'branch':BRANCH,'pr_number':43,'base':'main','merged':False,'record_additions':{k:p['record_counts_recountable'].get(k,0)-b['record_counts_recountable'].get(k,0) for k in ['sources','claims','searches','unresolved']},'next_ids_after_proposal':p['next_ids'],'scientific_acceptance':0}})
  r['workflow_artifacts']['scope']='以前のファイル集計。今回の現在値はmain-recountとcurrent-recountを参照。'
  if batch in ['B07','B08','B09','B10','B19']:
   prs={p['number']:p for p in r.get('pull_requests',[])}
   for p in gh['verified_prs']:
    if p['number'] in [40,41,42,43]:prs[p['number']]={k:p.get(k) for k in ['number','title','state','merged','merged_at','merge_commit_sha','base','head','head_sha','url']}
   r['pull_requests']=list(prs.values())
 save('docs/research/progress.json',progress)
 now_n=proposal['summary']['manuscript_characters'];now_p=proposal['summary']['manuscript_paragraphs'];base_n=start['summary']['manuscript_characters'];base_p=start['summary']['manuscript_paragraphs']
 state=f'観測mainは `{main_sha}`。PR #40・#41はmainへマージ済みです。PR #42は作業ブランチへマージされたため、今回のmainには未反映でした。[Draft PR #43](https://github.com/chameleonjp-lab/chameleon_library/pull/43)で復旧・追加研究をmain向けに提出しています。依頼者のマージ前です。'
 prose=f'この提案の本文は **{now_n:,}字・{now_p:,}段落、全30章の部分稿** です。未執筆の章は0ですが、章全体受入は0章です。観測mainの{base_n:,}字・{base_p:,}段落と、復旧元PR #42の175,002字・852段落を区別します。統合稿・旧稿・固定版は二重に加算していません。'
 questions='正式質問150問は、回答あり13、限定的回答101、調査中33、確認待ち3です。科学的受入0問を維持します。回答の状態が存在することを、質問全域の原著確認や章の完成と同じ意味にしません。'
 intro='# カメレオンライブラリー\n\nカメレオンの進化、身体、生態、種類、歴史、文化、人との関係を、根拠までたどれる日本語の本にまとめる調査プロジェクトです。\n\n'+state+'\n\n'+prose+'\n\n'+questions+'\n\n6部30章・150問、本文約21万字（目安18万〜24万字）、情報締切2026年11月20日、固定241種・12属・T0001〜T0241を維持します。\n\n## 読む入口\n\n| 内容 | 資料 |\n|---|---|\n| 通読する本文と巻末資料 | [全30章の統合稿]('+BOOK+'README.md) |\n| 復旧193ファイルの保全証拠 | [PR42復旧監査](docs/research/audits/2026-11-22/pr42-main-restoration/README.md) |\n| 全20調査単位・150問 | [進捗](docs/research/07-progress.md)・[質問台帳](docs/research/question-register.json) |\n| 各章の字数と受入 | [30章台帳](docs/research/chapter-register.json)・[今回の受入点検]('+AUDIT+'chapter-acceptance-assessment.md) |\n| 原資料と残る作業 | [今回の報告]('+AUDIT+'report.md)・[引継ぎ](docs/research/08-next-actions.md) |\n\n固定稿、原資料台帳、番号、旧レビュー、過去監査は保持します。別チャットの180,699字の未送信原稿を回収した証拠はなく、今回の原稿をその回収成果とは扱いません。AIによる確認は人間の学術査読ではありません。\n'
 (ROOT/'README.md').write_text(intro)
 (ROOT/'docs/research/README.md').write_text('# 調査資料の入口\n\n'+state+'\n\n'+prose+'\n\n'+questions+'\n\n[進捗](07-progress.md)、[引継ぎ](08-next-actions.md)、[章受入基準](09-chapter-acceptance.md)、[今回の報告](audits/2026-11-22/pr43-scientific-revision/report.md)を参照してください。\n\n[通読版と巻末資料](../../'+BOOK+'README.md)は正本段落の閲覧用統合です。根拠の取得範囲、原刊と異版、同一研究と補足、章の受入を区別します。\n')
 lines=['# 全20単位の進捗','',state,'',questions,'',prose,'','## mainと提案を分けた再集計','','| 対象 | 観測main | PR43内の現行提案 |','|---|---:|---:|']
 for key,label in [('sources','資料登録'),('claims','主張'),('searches','公開検索'),('unresolved','未解決票')]:lines.append(f"| {label} | {start['summary']['record_counts_recountable'].get(key,0):,} | {proposal['summary']['record_counts_recountable'].get(key,0):,} |")
 lines+=['','資料数は原著全文読了数・独立研究数ではありません。B01の非公開検索102件は公開検索へ足していません。未解決票は登録票の数で、現在も開いている論点数とは限りません。issue_updatesで確認範囲が進んだ票も、元の票を消さず保持します。','','## 単位別','','| 単位 | 正式質問状態 | 現行提案の資料／主張／公開検索／未解決票 |','|---|---|---|']
 for r in progress['batches']:
  b=pb[r['batch']];counts='/'.join(str(b['record_counts_recountable'].get(k,0)) for k in ['sources','claims','searches','unresolved']);q='／'.join(k+str(v) for k,v in b['question_status_counts'].items()) or '全体照合・所有問0';lines.append(f"| [{r['batch']} {r['title']}](../../research/batches/{r['batch']}/README.md) | {q} | {counts} |")
 lines+=['','[現行再集計](audits/2026-11-22/pr43-scientific-revision/current-recount.json)・[main再集計](audits/2026-11-22/pr43-scientific-revision/main-recount.json)・[全20単位の原資料点検](audits/2026-11-22/main-recovery-evidence/unit-audit.md)。','','既存警告113件と新規差分は[検査記録](audits/2026-11-22/pr43-scientific-revision/report.md)で区別します。過去稿の書換えで警告を消しません。']
 (ROOT/'docs/research/07-progress.md').write_text('\n'.join(lines)+'\n')
 f=ROOT/'docs/research/00-research-plan.md';s=f.read_text();old='開始main `6dcf4125033b68b701e249ffefe08ce70841f27a` では150問に状態記録があり、8章30,706字の部分稿があります。';s=s.replace(old,'観測mainと未マージ提案を分けた現在値は進捗に記録します。PR #42の全30章175,002字はmainへ未反映だったため、main向けDraft PR #43へ保全して科学的補強を続けています。');f.write_text(s)
 print(json.dumps({'main':base_n,'proposal':now_n,'paragraphs':now_p,'question_status_changes':0},ensure_ascii=False))
if __name__=='__main__':main()
