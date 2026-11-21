"""Verify the archived B00 inventory and cross-references, using local facts only.

This verifies transcription and record integrity, not the biological validity
of every species, synonym, range or primary publication.
"""
from pathlib import Path
import json
import hashlib
import collections
import re
import datetime

ROOT=Path(__file__).resolve().parent
def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
family=read('snapshots/family-query-facts.json')['raw_factual_records']
excel=read('snapshots/checklist-family-facts.json')['rows']
page_facts=read('snapshots/species-page-fields-facts.json')['records']
taxa=read('taxa.json')
sources=read('sources.json')
claims=read('claims.json')
questions=read('questions.json')
unresolved=read('unresolved.json')
changes=read('name_changes.json')
logs=read('search_log.json')
state=read('project-state.json')
manifest=read('snapshots/manifest.json')

checks=[]
def check(label,passed,details):
    checks.append({'check':label,'passed':bool(passed),'details':details})

fn=[r['name'] for r in family]
en=[r['name'] for r in excel]
tn=[r['adopted_name'] for r in taxa]
check('元一覧の件数と一意性',len(fn)==len(set(fn))==241,{'rows':len(fn),'unique':len(set(fn))})
check('Excel抽出の件数と一意性',len(en)==len(set(en))==241,{'rows':len(en),'unique':len(set(en))})
check('整理後の件数と一意性',len(tn)==len(set(tn))==241,{'rows':len(tn),'unique':len(set(tn))})
check('科検索・Excel・整理後の名称集合が一致',set(fn)==set(en)==set(tn),{'query_only':sorted(set(fn)-set(en)),'excel_only':sorted(set(en)-set(fn)),'normalized_only':sorted(set(tn)-set(fn))})
check('元行順と種IDを維持',fn==tn and [t['taxon_id'] for t in taxa]==[f'T{i:04d}' for i in range(1,242)],'T0001〜T0241は取得時の科検索一覧の順。')
g=collections.Counter(t['genus'] for t in taxa)
check('属別の件数の合計',len(g)==12 and sum(g.values())==241 and dict(g)==state['genera'],dict(g))
check('全種ページの対象科',len(page_facts)==241 and all(any('Chamaeleonidae' in v for v in r['higher_taxa']) for r in page_facts),'241件のHigher Taxaを確認。')
check('命名者年の原表記の維持',all(t['authorship_as_source']==r['authority'] and t['source_record']==r['source_record'] for t,r in zip(taxa,family)),'原記載の正誤を検証する検査ではない。')
year_diff=[t['taxon_id'] for t,e in zip(taxa,excel) if t['name_year']!=str(e['year'])]
check('Excelと元一覧の年の照合',not year_diff,{'different_ids':year_diff,'note':'原記載の実際の刊行年の正誤は未検証。'})
name_uses_ok=all([u['source_text'] for u in t['name_uses']]==p['name_uses_as_indexed'] for t,p in zip(taxa,page_facts))
check('名前履歴と亜種・通称の転記',name_uses_ok and all(t['subspecies_as_indexed']==p['subspecies_as_indexed'] and t['common_names_as_indexed']==p['common_names_as_indexed'] for t,p in zip(taxa,page_facts)),'名前の関係を確定する検査ではない。')
check('亜種欄の取得件数',sum(bool(t['subspecies_as_indexed']) for t in taxa)==14 and sum(len(t['subspecies_as_indexed']) for t in taxa)==38,{'pages':14,'entries':38})
check('和名の確認数',sum(t['japanese_name'] is not None for t in taxa)==5 and sum(t['japanese_name'] is None for t in taxa)==236,{'confirmed_usage':5,'unconfirmed':236})
check('Common Namesの取得数',sum(bool(t['common_names_as_indexed']) for t in taxa)==155,{'nonempty_pages':155,'note':'英名が155種確定した意味ではない。'})
sid={s['source_id'] for s in sources};cid={c['claim_id'] for c in claims};tid={t['taxon_id'] for t in taxa};uid={u['unresolved_id'] for u in unresolved}
check('資料・主張IDの一意性と連番',len(sid)==len(sources)==293 and len(cid)==len(claims)==522 and sid=={f'S-B00-{i:03d}' for i in range(1,294)} and cid=={f'C-B00-{i:03d}' for i in range(1,523)},'S-B00-001〜293、C-B00-001〜522。')
check('全主張の出典が存在',all(c['evidence'] and all(e['source_id'] in sid and e['locator'] for e in c['evidence']) for c in claims),'資料ごとの該当位置を保持。')
check('主張に必要な判定欄',all(c.get('q_ids') and c.get('applicability') and c.get('importance_reason') and c.get('evidence_status') in ['裏付けあり','条件付き','見解が分かれる','不明'] for c in claims),'Q・適用範囲・重要度と理由・状態が存在。')
expected_q={f'Q{ch:02d}-{i:02d}' for ch in [1,2] for i in range(1,6)}
check('10問と状態・回答・引継ぎ',len(questions)==10 and {q['q_id'] for q in questions}==expected_q and all(q['current_answer'] and q['owner_next'] and all(x in cid for x in q['claim_ids']) and all(x in uid for x in q['unresolved_ids']) for q in questions),{q['q_id']:q['status'] for q in questions})
check('種の出典・主張の参照',all(t['page_source_id'] in sid and all(x in sid for x in t['classification_sources']) and t['name_claim_id'] in cid and t['range_claim_id'] in cid for t in taxa),'241件すべて。')
check('旧概念と新IDの参照',len(changes)==13 and all(x['old_id'].startswith('H-B00-') and all(i in tid for i in x['new_ids']) and all(i in sid for i in x['source_ids']) for x in changes),'歴史概念Hは241種へ加算しない。')
check('検索・未解決の参照',all(all(i in sid for i in x['source_ids']) for x in unresolved+logs),'探索経路28群・未解決19件。')
check('仮締切日と全問完了の分離',state['provisional_book_cutoff']=='2026-11-20' and state['foundation_ready'] and not state['all_introductory_questions_final'],'基盤は引渡し可能、入口章全問の最終確定は未完。')
hash_ok=all(hashlib.sha256((ROOT/f['path']).read_bytes()).hexdigest()==f['sha256'] for f in manifest['snapshot_files'])
check('固定した事実抽出のハッシュ値',hash_ok,'元一覧・Excel科抽出・種ページ事実項目の3ファイル。')
remaining_placeholders=[]
for f in ROOT.glob('*.md'):
    if re.search(r'\{(?:S|C|SP):|\{GENUS_TABLE\}',f.read_text()):remaining_placeholders.append(f.name)
check('置換前の参照記号が残っていない',not remaining_placeholders,remaining_placeholders)

result={'verified_at_jst':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(),
 'scope':'保存データの照合と参照整合性の検査。原著・標本による全種の科学的再検証ではない。',
 'all_checks_passed':all(c['passed'] for c in checks),'checks':checks,'failed':[c['check'] for c in checks if not c['passed']]}
(ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_checks_passed':result['all_checks_passed'],'checks':len(checks),'failed':result['failed']},ensure_ascii=False))
if not result['all_checks_passed']:raise SystemExit(1)
