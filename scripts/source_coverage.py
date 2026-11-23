#!/usr/bin/env python3
"""Conservative, provenance-bearing reading inventory; publication != independent study."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

LEVELS = ['scope_unspecified','unavailable','metadata_only','abstract_only','supplement_only','partial_text','full_text_explicit']
SCOPE_KEYS = ('read_scope','access','access_level','access_scope','access_category','verified_scope','access_category_this_round','access_scope_this_round','scope_read','actual_access','access_status')
LOCATION_KEYS = ('locations_read','exact_locations_read','exact_locations','read_locations','read_sections','range','locations','verified_locations','pages_figures_tables')


def text_fields(event, keys):
    return ' '.join(json.dumps(event[k], ensure_ascii=False) for k in keys if event.get(k))


def classify_reading(event):
    scope=text_fields(event,SCOPE_KEYS)
    locations=text_fields(event,LOCATION_KEYS)
    description=scope+' '+locations
    if (event.get('article_body_complete_read_this_round') is True or event.get('whole_work_read') is True) and locations:
        return 'full_text_explicit'
    if event.get('primary_source_relevant_part_read') is True and locations:
        return 'partial_text'
    # Access labels describe what was read. A target section named in a failure
    # or bibliography is never positive reading evidence.
    if re.search(r'要旨(?:と書誌|・書誌|および書誌)?のみ|要旨まで|Abstract only|abstract-only',scope,re.I):
        return 'abstract_only'
    if re.search(r'書誌のみ|書誌情報のみ|metadata.only',scope,re.I):return 'metadata_only'
    if re.search(r'入手不能|unavailable',scope,re.I):return 'unavailable'
    if event.get('primary_source_relevant_part_read') is False or re.search(r'取得のみ|取得しただけ',scope):
        return 'scope_unspecified'
    # Negative access statements can be recorded in the location field too.
    # A separately documented body excerpt remains partial even when the whole
    # article was not acquired; an unread target section never does.
    affirmative_parts=[part for part in re.split(r'[。；;\n]',description)
                       if not re.search(r'未読|未取得|未確認|入手不能|取得待ち|403|404',part,re.I)]
    affirmative_text=re.sub(r'要旨(?:の)?全文|full abstract','要旨',' '.join(affirmative_parts),flags=re.I)
    body_excerpt_read=bool(re.search(
        r'(?:本文|全文|Methods|Results)[^。；;]{0,30}(?:該当|一部|部分|断片|抜粋|確認|読了|読解|閲読)'
        r'|(?:方法|結果|考察)[^。；;]{0,30}(?:部分確認|抜粋|読解)',
        affirmative_text,re.I))
    if not body_excerpt_read:
        if re.search(r'要旨(?:と書誌|・書誌|および書誌)?のみ|要旨まで|要旨(?:の)?全文|full abstract|Abstract only|abstract-only',description,re.I):
            return 'abstract_only'
        if re.search(r'(?:本文|全文|原著PDF|原著)[^。；;]{0,60}(?:未取得|未読|入手不能)',description,re.I):
            return 'abstract_only' if re.search(r'要旨|abstract',description,re.I) else 'unavailable'
    if re.search(r'補足のみ|補足資料のみ|supplement.only',scope,re.I):
        return 'supplement_only'
    if body_excerpt_read:return 'partial_text'
    if re.search(r'全文の該当|本文の該当|原著.*(?:確認|読了)|本文.*(?:確認|読了)|本文.*一部|本文.*節|一部|本文|Methods|Results|(?<![A-Za-z])Tables?(?=[^A-Za-z]|$)|(?<![A-Za-z])Fig(?:s|ures?)?\.?(?=[^A-Za-z]|$)',scope+locations,re.I):
        # Acquisition of a PDF alone is intentionally not a reading claim.
        return 'partial_text'
    if re.search(r'要旨|abstract',scope,re.I):return 'abstract_only'
    if re.search(r'書誌|metadata|目録',scope,re.I):return 'metadata_only'
    if re.search(r'入手不能|未取得|403|404|500|503|unavailable',scope,re.I):return 'unavailable'
    return 'scope_unspecified'


def normalized_doi(value):
    if not isinstance(value,str):return None
    s=unquote(value).strip().lower()
    s=re.sub(r'^https?://(?:dx\.)?doi\.org/','',s)
    return s.rstrip('.,;') if re.fullmatch(r'10\.\d{4,9}/\S+',s) else None


def original_identity(row):
    if isinstance(row.get('original_research_article_confirmed'),bool):return row['original_research_article_confirmed']
    t=str(row.get('source_type') or '')
    if re.search(r'補足|総説|レビュー|データベース|文学|民話|古典|公式|目録|計画|固定入力|二次|公開データ|付属データ|データセット|データ集|訂正|正誤表|学位論文|supplement|dataset|correction|erratum|thesis',t,re.I):return False
    if re.search(r'原著|原論文|一次研究|実証|実験',t):return True
    return None


def group_publications(rows, explicit_families=()):
    byid={r['source_id']:r for r in rows}
    parent={s:s for s in byid}
    def find(s):
        while parent[s]!=s:parent[s]=parent[parent[s]];s=parent[s]
        return s
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[max(a,b)]=min(a,b)
    doi_owner={}
    for sid,row in byid.items():
        doi=normalized_doi(row.get('doi'))
        if doi:
            if doi in doi_owner:union(sid,doi_owner[doi])
            else:doi_owner[doi]=sid
    for family in explicit_families:
        if not all(s in byid for s in family):raise ValueError('Unknown source in explicit family: '+str(family))
        for s in family[1:]:union(family[0],s)
    groups={}
    for sid,row in sorted(byid.items()):groups.setdefault(find(sid),[]).append(row)
    result=[]
    for gid,rr in sorted(groups.items()):
        events=[e for row in rr for e in row.get('readings',[])]
        levels=[classify_reading(e) for e in events] or ['scope_unspecified']
        ids=[original_identity(r) for r in rr]
        # Article identity and reading evidence may be documented on different
        # source IDs for the same publication. Keep the alias evidence, while
        # explicitly non-article records (supplements/data/etc.) stay excluded.
        article_levels=[classify_reading(e) for r in rr if True in ids and original_identity(r) is not False
                        and not re.search(r'補足|supplement|dataset',str(r.get('source_type','')),re.I)
                        for e in r.get('readings',[]) if e.get('reading_target') not in {'supplement','data'}
                        and not re.search(r'補足のみ|補足資料のみ|supplement(?:ary information)?[ -]only',text_fields(e,SCOPE_KEYS),re.I)]
        result.append({'publication_group_id':'PG-'+gid,'source_ids':[r['source_id'] for r in rr],'dois':sorted(set(d for r in rr if (d:=normalized_doi(r.get('doi'))))),'best_documented_reading':max(levels,key=LEVELS.index),'original_article_reading':max(article_levels,key=LEVELS.index) if article_levels else 'scope_unspecified','reading_levels_observed':sorted(set(levels)),'original_research_article_confirmed':True if True in ids else (False if all(x is False for x in ids) else None),'independence_from_other_publications':None,'grouping_rule':'same normalized DOI or explicitly documented publication family; no title-only merging'})
    return result


def summarize_groups(groups):
    known=[g for g in groups if g['original_research_article_confirmed'] is True]
    return {'publication_identity_groups_provisional':len(groups),'confirmed_original_publication_groups':len(known),'confirmed_full_original_publications_minimum':sum(g['original_article_reading']=='full_text_explicit' for g in known),'confirmed_partial_original_publications_minimum':sum(g['original_article_reading']=='partial_text' for g in known),'confirmed_abstract_only_original_publications':sum(g['original_article_reading']=='abstract_only' for g in known),'original_article_identity_unknown_groups':sum(g['original_research_article_confirmed'] is None for g in groups),'group_reading_category_counts':dict(Counter(g['best_documented_reading'] for g in groups)),'original_article_reading_category_counts':dict(Counter(g['original_article_reading'] for g in known)),'independent_studies_total':None,'all_original_articles_fully_read_total':None,'why_totals_unknown':'原著種別や読了記録が未確定の資料と、論文間の同一個体・データ再利用が残る。登録件数、DOIでまとめた刊行物、独立した研究は別の数。読了記録は内容の再現性や科学的受入を保証しない。'}


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def source_ids(event):
    values=event.get('source_ids',[])
    values=list(values) if isinstance(values,list) else [values]
    values+= [event.get('source_id',event.get('id'))]
    return sorted({v for v in values if isinstance(v,str)})


def build_inventory(root,recount,curation,curation_path=None,recount_path=None):
    rows=[];byid={};inputs={}
    for src in recount['sources']:
        s=dict(src);s['readings']=[dict(s.get('recorded_reading',{}),provenance={'path':s['record_path'],'pointer':s['record_pointer'],'sha256':digest(root/s['record_path'])})]
        inputs[s['record_path']]=digest(root/s['record_path']);rows.append(s);byid[s['source_id']]=s
    for path in sorted(root.glob('research/batches/B??/followups/*/source-access.json')):
        obj=json.loads(path.read_text());events=[]
        if isinstance(obj,list):events=[('/'+str(i),e) for i,e in enumerate(obj)]
        else:
            for key in ('sources','source_records','records','accesses','access_attempts'):
                value=obj.get(key,[])
                if isinstance(value,list):events.extend(('/'+key+'/'+str(i),e) for i,e in enumerate(value))
        rel=str(path.relative_to(root));inputs[rel]=digest(path)
        for pointer,event in events:
            if not isinstance(event,dict):continue
            for sid in source_ids(event):
                if sid in byid:
                    copy=dict(event);copy['provenance']={'path':rel,'pointer':pointer,'sha256':inputs[rel]};byid[sid]['readings'].append(copy)
    for path in sorted(root.glob('research/batches/B??/followups/*/records.json')):
        obj=json.loads(path.read_text());rel=str(path.relative_to(root))
        for key in ('additional_readings','source_access_updates'):
            for i,event in enumerate(obj.get(key,[])):
                if not isinstance(event,dict):continue
                for sid in source_ids(event):
                    if sid in byid:
                        inputs[rel]=digest(path);copy=dict(event);copy['provenance']={'path':rel,'pointer':f'/{key}/{i}','sha256':inputs[rel]};byid[sid]['readings'].append(copy)
    for decision in curation.get('original_article_decisions',[]):
        sid=decision['source_id']
        if sid not in byid:raise ValueError('Unknown curation source '+sid)
        byid[sid]['original_research_article_confirmed']=decision['is_original_research_article'];byid[sid]['identity_decision']=decision
        if decision.get('prior_explicit_full_read_record'):
            proof=decision['prior_explicit_full_read_record'];path=root/proof['path']
            if digest(path)!=proof['sha256']:raise ValueError('Changed reading proof '+str(path))
            byid[sid]['readings'].append({'article_body_complete_read_this_round':True,'read_scope':'過去正本の本文読了という明記を継承。今回の原著再読ではない。','locations_read':proof['locations'],'provenance':proof})
    for row in rows:
        row['best_documented_reading']=max((classify_reading(e) for e in row['readings']),key=LEVELS.index)
        row['original_research_article_confirmed']=original_identity(row)
    for family in curation.get('publication_families',[]):
        proof=family.get('evidence',{});path=root/proof.get('path','')
        if not path.is_file() or digest(path)!=proof.get('sha256'):
            raise ValueError('Missing or changed family evidence '+str(path))
        record=json.loads(path.read_text())
        try:
            for part in proof['pointer'].lstrip('/').split('/'):
                part=part.replace('~1','/').replace('~0','~')
                record=record[int(part)] if isinstance(record,list) else record[part]
        except (KeyError,IndexError,TypeError,ValueError) as exc:
            raise ValueError('Missing family evidence pointer '+str(proof.get('pointer'))) from exc
        def id_set(value):
            values=value if isinstance(value,list) else [value]
            return {v for v in values if isinstance(v,str) and re.fullmatch(r'S-(?:B\d\d-\d+|\d+)',v)}
        relationships=proof.get('relationship_fields',{})
        if not relationships:raise ValueError('Missing explicit family relationship')
        related=set()
        for key,expected in relationships.items():
            if id_set(record.get(key))!=id_set(expected):raise ValueError('Family relationship differs '+key)
            related.update(id_set(expected))
        record_id=record.get('id',record.get('source_id'))
        if set(family['source_ids'])!={record_id}|related:raise ValueError('Family source IDs differ from evidence')
        inputs[proof['path']]=proof['sha256']
    groups=group_publications(rows,[x['source_ids'] for x in curation.get('publication_families',[])])
    summary=summarize_groups(groups);summary.update(registered_source_records=len(rows),source_record_category_counts=dict(Counter(r['best_documented_reading'] for r in rows)),not_grouped_title_candidates=recount.get('duplicates',{}).get('same_title_and_year_candidates',[]))
    curation_evidence={'object_sha256':hashlib.sha256(json.dumps(curation,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'path':str(curation_path) if curation_path else None}
    if curation_path:
        cp=Path(curation_path).resolve();curation_evidence['file_sha256']=digest(cp)
        if cp.is_relative_to(root.resolve()):inputs[str(cp.relative_to(root.resolve()))]=digest(cp)
    generation_inputs={'recount':{'object_sha256':hashlib.sha256(json.dumps(recount,sort_keys=True,ensure_ascii=False).encode()).hexdigest()}}
    for name,path in [('script',Path(__file__)),('recount',recount_path)]:
        if path:
            resolved=Path(path).resolve()
            recorded_path=str(resolved.relative_to(root.resolve())) if resolved.is_relative_to(root.resolve()) else str(resolved)
            generation_inputs.setdefault(name,{}).update(path=recorded_path,sha256=digest(resolved))
    return {'schema_version':1,'edition_cutoff':'2026-11-20','summary':summary,'source_records':rows,'publication_groups':groups,'curation_evidence':curation_evidence,'generation_inputs':generation_inputs,'input_manifest':[{'path':p,'sha256':s} for p,s in sorted(inputs.items())],'limitations':['原著本文の読了と全図画像・補足・生データ再解析を分ける。','カテゴリは取得記録の明記に基づく。あいまいな「全文」の語だけでは読了に昇格させない。','同じDOIの照合以外は、独立性を自動判定しない。']}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('.'));ap.add_argument('--recount',type=Path,required=True);ap.add_argument('--curation',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    report=build_inventory(a.repo.resolve(),json.loads(a.recount.read_text()),json.loads(a.curation.read_text()),a.curation,a.recount);a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report['summary'].items() if k!='not_grouped_title_candidates'},ensure_ascii=False))
if __name__=='__main__':main()
