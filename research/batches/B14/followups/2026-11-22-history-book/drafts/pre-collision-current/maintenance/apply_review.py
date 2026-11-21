"""B14 v0.1固定稿への独立レビュー4指摘を現行稿に反映する。

固定稿は読取専用。2026-11-22の一度限りの移行記録。
適用後に手で加えた図表・計数定義・引継ぎの修正を守るため、現行v0.2には再適用しない。
"""
from pathlib import Path
import json,hashlib,copy
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text())
def save(p,x):
    f=ROOT/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def md(p,x):
    f=ROOT/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(x.rstrip()+'\n')
VERSION='0.2-revised'
if read('project-state.json').get('version') == VERSION:
    raise SystemExit('v0.2へ適用済み。現行稿と独立レビュー後の追記を保つため再実行しない。')
title='Collins et al. 2026, Correction: A new twist in the evolution of chameleons uncovers an extremely specialized optic nerve morphology'
reuse=read('data/cross-batch-reuse.json')
for r in reuse:
    if r['source_id']=='S-B04-012':
        r['title']=title
        r['bibliographic_correction']={'review_id':'B14-R001','date':'2026-11-22','verified_url':'https://www.nature.com/articles/s41598-026-37237-z','scope':'B14の参照票題名を訂正。元のB04記録と固定稿は変更しない。'}
save('data/cross-batch-reuse.json',reuse)
sources=read('sources.json')
for s in sources:
    if s['id'] in {'S-B14-002','S-B14-003'}:
        s['adoption']='締切後の資料監査・次版候補。現在表示の比較は本版本文に不採用。'
        s['edition_adoption']='audit_next_edition_only'
        s['cutoff_note']='2016年記事の存在と、2026-11-22に観測した訂正表示の有無は別。2026-11-20以前の保存版未取得。'
save('sources.json',sources)
claims=read('claims.json')
for c in claims:
    c['review_status']='初稿の独立AI確認済み。4指摘反映後の再確認待ち。'
    c['independent_review']='reviews/independent-review.json'
    c['book_adoption']=c['id'] not in {'C-B14-026','C-B14-027'}
    if not c['book_adoption']:
        c['adoption']='本版本文に不採用。締切後の資料監査・次版候補。'
        c['edition_adoption']='audit_next_edition_only'
        c['audit_path']='audit/web-observations-after-cutoff.json'
save('claims.json',claims)
by_claim={c['id']:c for c in claims}
questions=read('questions.json')
for q in questions:
    q['audit_claim_ids']=[c for c in q['claim_ids'] if not by_claim[c]['book_adoption']]
    q['claim_ids']=[c for c in q['claim_ids'] if by_claim[c]['book_adoption']]
    q['source_ids']=sorted({s for c in q['claim_ids'] for s in by_claim[c]['sources']})
    q['acceptance_note']='初稿の全31重要主張を別担当AIが原資料の明記範囲で確認。4指摘の修正後の再確認待ち。科学的受入・章全体の完了ではない。'
    if q['id']=='Q25-05':
        q['answer']='本版の根拠として、2015年の日本語研究紹介と2022年の教育記事が結晶と色素の説明を扱う例を確認した。2020年の琥珀標本の再同定、2025年のCalummaの名前の対応修正、2026年1月の視神経論文の表示訂正は、いずれも締切前に公表された異なる種類の更新である。一般書・教科書の版を系統的に追えていないため、普及の割合や更新速度はわからない。\n\n2016年の博物館記事と大学保存頁が現在どのように訂正を示すかは2026-11-22の観測であり、締切2026-11-20以前の保存版を得ていない。この比較（C-B14-026/027）は本版本文の回答根拠から外し、締切後の資料監査・次版候補へ分離した。'
save('questions.json',questions)

comparisons=read('claim-inheritance-corrections.json')
methods=read('method-history.json')
standard=[]
for m in methods:
    r=copy.deepcopy(m);r['record_kind']='method_history';r['comparison']=r['new_question']
    r['sources']=sorted({s for c in r['claims'] for s in by_claim[c]['sources']});r['claim_ids']=r['claims']
    r['source_table']='method-history.json';standard.append(r)
for i,c in enumerate(comparisons,7):
    c['standard_id']=f'M-B14-{i:03}'
    if c['id']=='R-B14-005':
        c['book_claim_ids']=[x for x in c['claim_ids'] if x not in {'C-B14-026','C-B14-027'}]
        c['audit_claim_ids']=['C-B14-026','C-B14-027']
        c['disposition']='2016/2020の再同定は本版に採用。2026-11-22のウェブ表示比較は締切後監査・次版候補に限定。正式な論文撤回と同義にしない。'
    r=copy.deepcopy(c);r['legacy_comparison_id']=r.pop('id');r['id']=r['standard_id'];r['record_kind']='claim_inheritance_or_correction'
    r['sources']=sorted({s for cl in r['claim_ids'] for s in by_claim[cl]['sources']});r['comparison']=r['relationship']
    r['source_table']='claim-inheritance-corrections.json';standard.append(r)
save('claim-inheritance-corrections.json',comparisons)
save('study-comparisons.json',standard)
save('data/comparison-id-map.json',{'note':'方法M001–006を保持。継承・訂正比較R001–007に標準M007–013を対応。種類を分け、独立研究数に足さない。','methods':[{'method_id':m['id'],'standard_id':m['id']} for m in methods],'inheritance':[{'legacy_id':c['id'],'standard_id':c['standard_id']} for c in comparisons]})

mapping=read('drafts/v0.1-initial/manuscript-candidate/paragraph-map.json')
paragraphs=[];deferred=[]
for p in mapping['paragraphs']:
    if p['paragraph_id']=='P-CH25-026':
        p['adoption']='本版本文から除外。締切後の資料監査・次版候補。'
        p['reason']='現在表示の観測日2026-11-22が情報締切後であり、締切前保存版を確認できていない。'
        deferred.append(p);continue
    if p['paragraph_id']=='P-CH25-012':
        p['text']=p['text'].replace('外から見える舌の位置を追い、内部の部品の動きと照らし合わせることで、舌に蓄えた力が放出される仕組みを検討したのである。','外から見える舌の位置を追い、内部の部品の動きと照らし合わせた。変形した組織が元に戻ろうとする性質を、弾性という。この働きによって蓄えたエネルギーが放出され、舌の発射を支えるという説明を検討したのである。')
    if p['paragraph_id']=='P-CH25-014':p['text']=p['text'].replace('弾性を使うという考え','この性質を使うという考え')
    if p['paragraph_id']=='P-CH25-027':p['text']=p['text'].replace('日本語の色の紹介にも、','日本語での色の紹介では、')
    p['review_status']='初稿を独立AI確認済み。修正後再確認待ち。';paragraphs.append(p)
mapping.update(version=VERSION,paragraphs=paragraphs,paragraph_count=len(paragraphs),body_character_count=sum(len(p['text']) for p in paragraphs),excluded_paragraph_ids=['P-CH25-026'],excluded_paragraph_record='deferred-paragraphs.json')
save('manuscript-candidate/paragraph-map.json',mapping)
save('manuscript-candidate/deferred-paragraphs.json',{'version':VERSION,'book_cutoff':'2026-11-20','observation_date':'2026-11-22','status':'本版不採用・資料監査/次版候補','paragraphs':deferred})
parts=['# CH25　カメレオンをどう調べ、どう確かめ直してきたか','',
       '> 本文化候補 v0.2。2026-11-20情報締切。初稿の全31重要主張・29段落を別担当AIが確認し、指摘4件を反映。修正後の独立再確認と科学的受入は未了。原史料の翻訳全文ではなく自作の要約。','',
       f"本文{mapping['body_character_count']:,}字、{len(paragraphs)}段落（見出し・段落ID・注記を除く）。初稿のP-CH25-026は締切後監査へ分離し、後続段落のIDは再利用しない。",'']
last=None
for p in paragraphs:
    if p['section']!=last:parts+=['## '+p['section'],''];last=p['section']
    parts+=['<!-- '+p['paragraph_id']+' -->',p['text'],'']
parts+=['## 編集時の確認','', '原刊画像・最終版を未照合の史料がある。段落対応表のS番号と箇所へ戻り、限定を残す。2026-11-22に観測したウェブの訂正表示比較は本稿から外し、audit/web-observations-after-cutoff.jsonとdeferred-paragraphs.jsonに保存した。']
md('manuscript-candidate/CH25-v0.1.md','\n'.join(parts))
md('manuscript-candidate/README.md',f"# CH25 本文化候補\n\n現在の本文版はv0.2、{mapping['body_character_count']:,}字・{len(paragraphs)}段落です。参照先を保つためファイル名CH25-v0.1.mdを維持しています。paragraph-map.jsonでP→C→S→該当箇所へ接続します。P-CH25-026は本版から除外しdeferred-paragraphs.jsonへ保存しました。固定初稿の29段落はdrafts内に残しています。科学的受入は0です。")

save('audit/web-observations-after-cutoff.json',{'audit_date':'2026-11-22','timezone':'Asia/Tokyo','edition_cutoff':'2026-11-20','edition_adoption':'audit_next_edition_only','reason':'閲覧時点の表示を締切日までの表示として保証する保存版を未取得。','claims':[c for c in claims if not c['book_adoption']],'source_ids':['S-B14-002','S-B14-003'],'deferred_paragraph_ids':['P-CH25-026'],'next_step':'締切前の保存版を確認できるまでは、本版本文へ戻さない。'})
md('audit/web-observations-after-cutoff.md','# 締切後のウェブ表示監査・次版候補\n\n2026年11月22日に確認したFlorida Museumの編集注とUniversity of Floridaの保存記事本文の比較は、2026年11月20日締切の本版本文から外しました。C-B14-026/027とP-CH25-026は記録を削除せず、次版の候補として保管します。2016年・2020年の原著の公表と、閲覧時点で注が見えるかは別の事実です。\n\n締切前の保存版がないため、現在の表示を締切日当日の表示に置き換えません。資料はS-B14-002/003、具体的な観測内容は同名JSONにあります。')
searches=read('search-log.json')
if not any(l['id']=='L-B14-018' for l in searches):
    searches.append({'id':'L-B14-018','q_ids':['Q25-05'],'date':'2026-11-22','timezone':'Asia/Tokyo','method':'独立レビュー指摘後の公式書誌再確認','query_or_action':'"10.1038/s41598-026-37237-z" をnature.com/pubmed/PMCに限定して検索','urls':['https://www.nature.com/articles/s41598-026-37237-z','https://pubmed.ncbi.nlm.nih.gov/41593200/'],'result':'直接openは認証/リダイレクトで不成功。検索サービスが取得した出版社訂正文・PubMed書誌で正式題名と2026-01-27、HTML図4のみの訂正を再確認。B14の題名誤記を修正。','source_ids':['S-B04-012']})
save('search-log.json',searches)
state=read('project-state.json');state.update(version=VERSION,deliverable_stage='初稿固定・31重要主張の独立AI確認・4指摘反映。修正版の独立再確認待ち。科学的受入0。',independent_recheck='reviews/independent-review.json')
state['counts'].update(searches=len(searches),comparisons=len(standard),inheritance_comparisons=7,methods=6,book_adopted_claims=29,post_cutoff_audit_claims=2,manuscript_paragraphs=len(paragraphs),manuscript_characters=mapping['body_character_count'])
state['comparison_count_note']='標準M台帳13件＝方法史6件（M001–006）＋継承・訂正比較7件（M007–013）。研究数ではない。'
state['next_ids'].update(M='M-B14-014',L='L-B14-019');save('project-state.json',state)

# 影響した人向け台帳は現行JSONから再出力する。固定稿には触れない。
md('01-report.md','# B14 質問別報告（v0.2）\n\n情報締切2026-11-20、閲覧2026-11-22日本時間。全5問が限定的回答、科学的受入0。\n\n'+'\n\n'.join(f"## {q['id']}　{q['question_text']}\n\n{q['answer']}\n\n本版の主張：{', '.join(q['claim_ids'])}。\n\n締切後監査：{', '.join(q['audit_claim_ids']) or 'なし'}。\n\n残件：{', '.join(q['unresolved_ids'])}。" for q in questions))
md('02-sources.md','# B14 資料台帳（v0.2）\n\n新規9件、既存再読11件。現在表示の監査2件は本版に不採用。\n\n'+'\n\n'.join(f"## {s['id']}　{s['title']}\n\n[{s['authors']}]({s['url']})、{s['year']}。\n\n確認：{s['access']}。{s['range']}\n\n限定：{s['limitations']}\n\n採否：{s['adoption']}。" for s in sources)+'\n\n## 既存資料の再読\n\n'+'\n\n'.join(f"### {r['source_id']}　{r['title']}\n\n[閲覧URL]({r['url']})。{r['access']}。\n\n箇所：{r['exact_locations']}\n\n対象：{json.dumps(r['sample'],ensure_ascii=False)}\n\n限定：{r['limitations']}" for r in reuse))
md('03-claims.md','# B14 主張台帳（v0.2）\n\n31重要主張を保持。C026/027は本版不採用・締切後監査へ分離。全件の初稿独立AI確認後、修正箇所の再確認待ちです。\n\n'+'\n\n'.join(f"## {c['id']}\n\n{c['claim']}\n\n性質：{c['evidence_type']}。採否：{c['adoption']}\n\n根拠："+'；'.join(f"{x['source_id']} — {x['location']}" for x in c['exact_locations'])+f"\n\n条件：{c['conditions']}\n\n限定：{c['limitations']}" for c in claims))
md('05-comparisons.md','# B14 継承・訂正比較と標準番号\n\n標準study-comparisons.jsonは13件です。既存の方法史M-B14-001〜006を保持し、下の7比較にはM-B14-007〜013を新たに対応させました。R番号は旧表示用の対応番号として残し、別の独立研究には数えません。\n\n| 旧対応番号 | 標準番号 | 対象 | 関係と採用範囲 |\n|---|---|---|---|\n'+'\n'.join(f"| {r['id']} | {r['standard_id']} | {r['topic']} | {r['relationship']} {r['disposition']} |" for r in comparisons)+'\n\n書誌訂正：B14でのS-B04-012題名を出版社の正式題名へ修正しました（B14-R001）。元のB04票と固定初稿は変更していません。')
with (ROOT/'04-search-log.md').open('a') as f:f.write('\n\n## L-B14-018\n\n独立レビュー後に訂正文DOIを出版社・PubMed・PMCへ限定検索し、正式題名を照合。直接openの失敗と検索取得本文による確認を区別しました。詳細はsearch-log.json。\n')
for name in ['README.md','08-handoff.md']:
    text=(ROOT/name).read_text()
    text=text.replace('全重要主張の独立AIレビュー待ち','初稿の独立AI確認済み・修正後再確認待ち').replace('検索17件','検索18件')
    text=text.replace('L-B14-018','L-B14-019')
    text+=f"\n\n## 独立レビュー反映版 v0.2\n\n4指摘を反映しました。現在の本文候補は{mapping['body_character_count']:,}字・{len(paragraphs)}段落。C026/027とP026は締切後の資料監査へ分離し、本版に不採用としました。標準M台帳は13件（方法6・継承訂正7）、次MはM-B14-014です。修正後の独立再確認待ち、科学的受入0を維持します。対応はreviews/author-responses.jsonに残しました。\n"
    md(name,text)
responses={'version':VERSION,'date':'2026-11-22','author':'research_b14','reviewer':'root','fixed_initial_unchanged':True,'items':[
 {'finding_id':'B14-R001','action':'正式題名を出版社検索取得本文とPubMed書誌で再照合しB14再読票・資料一覧に修正。継承訂正表へ追記。','files':['data/cross-batch-reuse.json','02-sources.md','05-comparisons.md','search-log.json'],'status':'修正済み・別担当再確認待ち'},
 {'finding_id':'B14-R002','action':'P012で変形した組織が戻る性質を説明してから弾性と呼び、蓄えたエネルギーの放出と説明。P014の初出問題も解消。','files':['manuscript-candidate/CH25-v0.1.md','manuscript-candidate/paragraph-map.json'],'status':'修正済み・別担当再確認待ち'},
 {'finding_id':'B14-R003','action':'標準M台帳を13件にし、既存方法M001–006と継承訂正R001–007→M007–013を別種類で対応。件数の意味と次M014を明示。','files':['study-comparisons.json','data/comparison-id-map.json','project-state.json','05-comparisons.md'],'status':'修正済み・別担当再確認待ち'},
 {'finding_id':'B14-R004','action':'C026/027をbook_adoption=false、Q25-05本版根拠から分離。P026を本文から外し締切後監査・次版候補へ保存。残る段落IDを保持し字数を再計数。','files':['claims.json','questions.json','sources.json','audit/web-observations-after-cutoff.json','manuscript-candidate/deferred-paragraphs.json','manuscript-candidate/CH25-v0.1.md'],'status':'修正済み・別担当再確認待ち'}],
 'current_manuscript':{'characters':mapping['body_character_count'],'paragraphs':len(paragraphs)},'scientific_acceptance':False}
save('reviews/author-responses.json',responses)
md('reviews/author-responses.md','# B14 独立レビューへの対応\n\nv0.2。4件すべてを現行稿へ反映しました。固定初稿・そのhash・reviewerの独立レビューは変更していません。\n\n'+'\n\n'.join(f"## {x['finding_id']}\n\n{x['action']}\n\n状態：{x['status']}。" for x in responses['items']))
manifest=read('drafts/v0.1-manifest.json')
errors=[x['path'] for x in manifest['files'] if hashlib.sha256((ROOT/'drafts/v0.1-initial'/x['path']).read_bytes()).hexdigest()!=x['sha256']]
if errors:raise ValueError(errors)
save('reviews/revision-verification.json',{'version':VERSION,'date':'2026-11-22','initial_hash_mismatches':errors,'initial_files':len(manifest['files']),'comparison_records':len(standard),'method_records':len(methods),'inheritance_records':len(comparisons),'current_manuscript_characters':mapping['body_character_count'],'current_manuscript_paragraphs':len(paragraphs),'deferred_paragraphs':len(deferred),'book_claims':sum(c['book_adoption'] for c in claims),'audit_claims':sum(not c['book_adoption'] for c in claims),'independent_recheck':'未了','scientific_acceptance':False})
print(json.dumps({'version':VERSION,'characters':mapping['body_character_count'],'paragraphs':len(paragraphs),'standard_comparisons':len(standard),'initial_hash_errors':errors},ensure_ascii=False))
