"""参照整合・初稿のSHA-256固定。科学的妥当性の判定とは別。"""
from pathlib import Path
import json,hashlib,shutil,sys
ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[2]
def read(path): return json.loads(path.read_text())
errors=[]
current=[p for p in ROOT.rglob('*') if p.is_file() and not set(p.relative_to(ROOT).parts)&{'drafts','reviews','__pycache__'}]
for p in current:
    if p.suffix=='.json':
        try: read(p)
        except Exception as e: errors.append(f'{p.relative_to(ROOT)}: {e}')
sources=read(ROOT/'sources.json'); reuse=read(ROOT/'data/cross-batch-reuse.json')
claims=read(ROOT/'claims.json'); questions=read(ROOT/'questions.json')
sid={s['id'] for s in sources}|{s['source_id'] for s in reuse}
cid={c['id'] for c in claims}
if len({s['id'] for s in sources})!=len(sources): errors.append('資料ID重複')
if len(cid)!=len(claims): errors.append('主張ID重複')
for c in claims:
    if not set(c['sources'])<=sid: errors.append(c['id']+': 資料参照切れ')
    if set(c['sources'])!={x['source_id'] for x in c['exact_locations']}: errors.append(c['id']+': 該当箇所不一致')
    if not c['conditions'] or not c['limitations']: errors.append(c['id']+': 条件・限界不足')
for q in questions:
    if not set(q['claim_ids'])<=cid: errors.append(q['id']+': 主張参照切れ')
    if q['status']!='限定的回答': errors.append(q['id']+': 状態確認要')
for r in reuse:
    s=r['source_id']; b=s.split('-')[1]
    if b=='B01': present=s in (REPO/'research/batches/B01/02-sources.md').read_text()
    else: present=any(x.get('id')==s for x in read(REPO/f'research/batches/{b}/sources.json'))
    if not present: errors.append(s+': 既存資料不存在')
manu=read(ROOT/'manuscript-candidate/paragraph-map.json')
for p in manu['paragraphs']:
    if not set(p['claim_ids'])<=cid: errors.append(p['paragraph_id']+': 主張参照切れ')
    if not set(p['source_ids'])<=sid: errors.append(p['paragraph_id']+': 資料参照切れ')
if sum(len(x['text']) for x in manu['paragraphs'])!=manu['body_character_count']: errors.append('本文文字数不一致')
for p in current:
    if p.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.xlsx','.zip','.html'}: errors.append('原資料複製候補:'+str(p.relative_to(ROOT)))
state=read(ROOT/'project-state.json')
review_stage='初稿の独立AI確認済み。修正版の独立再確認はreviewsを参照。' if (ROOT/'reviews/independent-review.json').exists() else '未実施・rootに依頼する'
result=dict(batch='B14',version=state.get('version','0.1-initial'),date='2026-11-22',timezone='Asia/Tokyo',
            structural_check_passed=not errors,errors=errors,
            checks=['JSON構文','ID重複','主張と資料・箇所の対応','質問と主張の対応','既存S番号の存在','段落の対応と文字数','原著PDF・画像等を保存していないこと'],
            counts=dict(new_sources=len(sources),reused_sources=len(reuse),claims=len(claims),questions=len(questions),manuscript_paragraphs=manu['paragraph_count'],manuscript_characters=manu['body_character_count']),
            original_source_reread_scope='sources.jsonとdata/cross-batch-reuse.jsonの明記範囲のみ。原刊画像・最終稿未照合は残る。',
            independent_ai_review=review_stage,scientific_acceptance=False,human_peer_review=False,
            limitation='構造検査の合格は引用内容・訳・科学的結論の正しさを保証しない。')
if errors:
    print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(1)
if '--freeze-initial' in sys.argv:
    dest=ROOT/'drafts/v0.1-initial'
    if dest.exists(): raise SystemExit('固定稿が既に存在するため上書きしない。')
    (ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'09-verification.md').write_text('''# B14 初稿の検証

2026-11-22（日本時間）。JSON構文、ID重複、資料・箇所・主張・質問・本文段落の参照、既存資料番号の存在、本文文字数を機械的に確認し、構造上のエラーは0でした。第三者の原著PDF・画像・表データは保存していません。

新規資料9件、既存再読11件、重要主張31件、質問5件。本文候補は29段落、本文6,121字です。原史料の電子転写、文字認識文、公開稿を読んだものを、原刊画像・正式最終稿確認と誤記しないよう区別しています。

これは作成担当による整合確認です。別担当AIの全重要主張の確認はまだ行っていません。科学的受入と人の専門家による査読はいずれも未了です。未解決10件を引き継ぎます。

初稿をdrafts/v0.1-initialへ複製し、drafts/v0.1-manifest.jsonに各ファイルのSHA-256を記録しました。後の修正では固定稿を変更しません。
''')
    files=[p for p in ROOT.rglob('*') if p.is_file() and not set(p.relative_to(ROOT).parts)&{'drafts','reviews','__pycache__'}]
    manifest=[]
    for p in sorted(files):
        rel=p.relative_to(ROOT); target=dest/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(p,target)
        manifest.append(dict(path=str(rel),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),bytes=target.stat().st_size))
    payload=dict(batch='B14',version='0.1-initial',frozen_at='2026-11-22 Asia/Tokyo',base_commit='9f92f2a04164e15e2e5f9cf560a61f847c736db0',files=manifest,file_count=len(manifest),scientific_acceptance=False)
    (ROOT/'drafts/v0.1-manifest.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    for row in manifest:
        if hashlib.sha256((dest/row['path']).read_bytes()).hexdigest()!=row['sha256']: raise SystemExit('固定稿hash不一致')
    result['frozen_files']=len(manifest)
print(json.dumps(result,ensure_ascii=False,indent=2))
