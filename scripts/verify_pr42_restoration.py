"""Read-only independent preservation/count check. Does not edit index or tracked inputs."""
import collections, datetime, hashlib, json, pathlib, re, subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/research/audits/2026-11-22/main-recovery-evidence'
BASE='e982b94cdf6e7c57e885ea0ac2a986b13b633cd1'
SOURCE='0b5041b20a93fccd294bf7e675cc474d3334700b'
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def tree(ref):
 result={}
 for line in git('ls-tree','-rz',ref).split(b'\0'):
  if not line:continue
  meta,path=line.split(b'\t',1);mode,typ,oid=meta.decode().split()
  result[path.decode()]={'mode':mode,'type':typ,'git_blob':oid}
 return result
def work_blob(path):
 p=ROOT/path
 if not p.is_file():return None
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
base,source=tree(BASE),tree(SOURCE)
diff_rows=[]
for p in sorted(set(base)|set(source)):
 if base.get(p)==source.get(p):continue
 diff_rows.append({'path':p,'base_blob':base.get(p,{}).get('git_blob'),'source_blob':source.get(p,{}).get('git_blob'),'working_blob':work_blob(p),'matches_source':work_blob(p)==source.get(p,{}).get('git_blob')})
protected=[p for p in base if p.startswith(('research/','docs/research/audits/'))]
protected_rows=[{'path':p,'base_blob':base[p]['git_blob'],'working_blob':work_blob(p),'unchanged':base[p]['git_blob']==work_blob(p)} for p in sorted(protected)]
map_path='research/batches/B19/followups/2026-11-22-recovery-integrated-book/paragraph-map.json'
rows=json.loads((ROOT/map_path).read_text())['paragraphs']
integrated_path='research/batches/B19/followups/2026-11-22-recovery-integrated-book/chameleon-library-integrated.md'
integrated=(ROOT/integrated_path).read_text()
ids=collections.Counter(r['paragraph_id'] for r in rows)
body_hashes=collections.Counter(hashlib.sha256(r['text'].encode()).hexdigest() for r in rows)
errors=[]
for r in rows:
 text=r['text'];sha=hashlib.sha256(text.encode()).hexdigest();length=sum(not c.isspace() for c in text)
 if sha!=r['text_sha256']:errors.append([r['paragraph_id'],'text hash'])
 if length!=r['body_characters_excluding_whitespace']:errors.append([r['paragraph_id'],'declared character count'])
 if text not in (ROOT/r['selected_manuscript_path']).read_text():errors.append([r['paragraph_id'],'source manuscript text missing'])
 if text not in integrated:errors.append([r['paragraph_id'],'integrated manuscript text missing'])
counts=collections.defaultdict(lambda:{'paragraphs':0,'body_characters':0})
for r in rows:counts[r['chapter_id']]['paragraphs']+=1;counts[r['chapter_id']]['body_characters']+=sum(not c.isspace() for c in r['text'])
obs=json.loads((ROOT/'docs/research/audits/2026-11-22/pr42-main-restoration/github-observation.json').read_text())
index_tree=git('write-tree').decode().strip()
source_tree=git('rev-parse',SOURCE+'^{tree}').decode().strip()
result={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer':'reproducible checker derived from evidence_audit; execution is not an independent scientific review','repository':'chameleonjp-lab/chameleon_library','base_main':BASE,'source_commit':SOURCE,'source_tree':source_tree,'observed_head':git('rev-parse','HEAD').decode().strip(),'observed_origin_main':git('rev-parse','origin/main').decode().strip(),'observed_index_tree':index_tree,'index_tree_matches_source':index_tree==source_tree,'changed_files_independent_count':len(diff_rows),'changed_files_matching_source':sum(x['matches_source'] for x in diff_rows),'changed_file_mismatches':[x for x in diff_rows if not x['matches_source']],'changed_file_manifest_sha256':hashlib.sha256(json.dumps(diff_rows,sort_keys=True).encode()).hexdigest(),'protected_scope':'All files in BASE under research/** or docs/research/audits/**; compare canonical Git blob hashes with current file bytes.','protected_files_independent_count':len(protected_rows),'protected_unchanged_count':sum(x['unchanged'] for x in protected_rows),'protected_changed':[x for x in protected_rows if not x['unchanged']],'protected_manifest_sha256':hashlib.sha256(json.dumps(protected_rows,sort_keys=True).encode()).hexdigest(),'paragraph_map':map_path,'paragraph_map_sha256':hashlib.sha256((ROOT/map_path).read_bytes()).hexdigest(),'integrated_manuscript_sha256':hashlib.sha256((ROOT/integrated_path).read_bytes()).hexdigest(),'count_method':'Independently sum non-whitespace Unicode codepoints of every mapped paragraph text; require distinct paragraph IDs, identical text in selected source manuscript and integrated manuscript, and matching stored SHA-256/declared counts. Headings/references/notes outside paragraph text are excluded.','paragraph_count':len(rows),'unique_paragraph_ids':len(ids),'duplicate_paragraph_ids':{k:v for k,v in ids.items() if v>1},'unique_body_hashes':len(body_hashes),'duplicate_body_hashes':{k:v for k,v in body_hashes.items() if v>1},'body_characters':sum(x['body_characters'] for x in counts.values()),'per_chapter':dict(sorted(counts.items())),'paragraph_check_errors':errors,'github_observation_read_scope':'Saved observation JSON repository/PR identifiers and status fields read; no new independent remote GitHub request in this subcheck. Git objects verified locally.','github_observation_sha256':hashlib.sha256((ROOT/'docs/research/audits/2026-11-22/pr42-main-restoration/github-observation.json').read_bytes()).hexdigest(),'scientific_quality_accepted':False,'limits':['Preservation and internal text count only; does not verify all original references, scientific validity, suitability for publication, or completion of chapters.','Counts describe the restored integrated version; new later manuscripts are outside this restoration check.','Current untracked audit/research files are excluded from the indexed source-tree comparison.','No checkout, commit, push, or tracked-source mutation performed.']}
result['restoration_preservation_pass']=len(diff_rows)==193 and all(x['matches_source'] for x in diff_rows) and len(protected_rows)==2272 and all(x['unchanged'] for x in protected_rows) and len(rows)==852 and result['body_characters']==175002 and not errors and len(ids)==852
print(json.dumps(result,ensure_ascii=False,indent=2))
