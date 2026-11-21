#!/usr/bin/env python3
"""Read a public CITES comparative CSV and emit only the author's aggregates.

This does not fetch or redistribute third-party rows. Supply a separately
obtained CSV and retain its digest/version outside the public repository.
Null quantities remain missing; exporters and importers are never added.
"""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input_csv', type=Path)
    ap.add_argument('--json-export', type=Path)
    ap.add_argument('--count-response', type=Path)
    args = ap.parse_args()
    raw = args.input_csv.read_bytes()
    with args.input_csv.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    required = {'Year','Taxon','Family','Importer','Exporter','Origin',
                'Importer reported quantity','Exporter reported quantity',
                'Term','Unit','Purpose','Source'}
    if not rows or not required.issubset(rows[0]):
        raise ValueError('Missing rows or required comparative-table columns')
    for r in rows:
        if r['Family'] != 'Chamaeleonidae' or r['Importer'] != 'JP' or r['Term'] != 'live':
            raise ValueError('Unexpected family, importer, or trade term')
        if not 2020 <= int(r['Year']) <= 2024:
            raise ValueError('Year outside the recorded query')
        if r['Unit'] not in ('', 'Number of specimens', 'NAR'):
            raise ValueError('Unknown unit: inspect before aggregating')
        for k in ('Importer reported quantity','Exporter reported quantity'):
            if r[k] and (not r[k].isdigit() or int(r[k]) < 0):
                raise ValueError('Quantity is not a nonnegative integer: inspect')
    equality = None
    if args.json_export:
        jr = json.loads(args.json_export.read_text())['shipment_comptab_export']['rows']
        equality = len(jr) == len(rows) and all(
            all(('' if a[k] is None else str(a[k])) == b[k] for k in b)
            for a,b in zip(jr,rows))
        if not equality:
            raise ValueError('CSV and JSON disagree')
    def summarize(group):
        out = {'comparative_rows':len(group)}
        for side,key in [('importer','Importer reported quantity'),('exporter','Exporter reported quantity')]:
            values=[int(r[key]) for r in group if r[key] != '']
            out[side+'_reported_number']=sum(values) if values else None
            out[side+'_nonmissing_rows']=len(values)
            out[side+'_missing_rows']=len(group)-len(values)
        return out
    def by(fields):
        groups=collections.defaultdict(list)
        for r in rows: groups[tuple(r[f] or '(blank)' for f in fields)].append(r)
        return [dict(zip(fields,k),**summarize(v)) for k,v in sorted(groups.items())]
    output={
      'edition_status':'次版候補。締切2026-11-20時点の版・国別年次報告の全提出状況が未確認のため本版の数量結論に不採用。',
      'source_id':'S-B16-009',
      'input_sha256':hashlib.sha256(raw).hexdigest(),
      'csv_json_all_cells_equal':equality,
      'quantity_definition':'報告された生体の個体数。実移動総数・国内消費・一意な個体数・違法量ではない。',
      'normalization':'UnitのNumber of specimens / NAR / 空欄を公式定義の個体数として集計。元単位別の表を併記。',
      'missing_policy':'数量空欄を欠測として数え、全欠測の側はnull。加算の対象にしない。',
      'reexports':'原産国記載の再輸出を含む。空欄は直接取引または未報告の可能性を含み、直接取引確定群と呼ばない。',
      'totals_separate_reporters':summarize(rows),
      'by_year':by(['Year']),
      'by_year_source':by(['Year','Source']),
      'by_source':by(['Source']),
      'by_purpose':by(['Purpose']),
      'by_original_unit':by(['Unit']),
      'origin_field_rows':dict(collections.Counter('blank_or_unreported' if not r['Origin'] else 'origin_reported' for r in rows)),
      'taxon_resolution':{
         'distinct_labels':len({r['Taxon'] for r in rows}),
         'genus_only_labels':sorted({r['Taxon'] for r in rows if r['Taxon'].endswith(' spp.')}),
         'not_a_confirmed_species_count':True},
      'distinct_exporter_codes':len({r['Exporter'] for r in rows}),
      'query_count_endpoint_total':json.loads(args.count_response.read_text()).get('total') if args.count_response else None,
      'query_count_interpretation':'endpoint totalの計数単位は未確認。363比較表行や個体数とは別の取得値。発送数と断定しない。'
    }
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
