import unittest
import sys
from pathlib import Path
import json
import hashlib
import subprocess
import tempfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from source_coverage import classify_reading, group_publications, summarize_groups, build_inventory


class SourceCoverageTests(unittest.TestCase):
    def test_fulltext_named_section_is_partial(self):
        self.assertEqual(classify_reading({'read_scope': '全文の該当箇所', 'locations_read': ['Methods']}), 'partial_text')

    def test_download_alone_is_not_read(self):
        self.assertEqual(classify_reading({'read_scope': '原著PDF全文を取得'}), 'scope_unspecified')

    def test_full_read_requires_explicit_evidence(self):
        self.assertEqual(classify_reading({'read_scope': '原著本文全節読了', 'article_body_complete_read_this_round': True, 'locations_read': ['pp.1–8全本文']}), 'full_text_explicit')
        self.assertEqual(classify_reading({'article_body_complete_read_this_round': True}), 'scope_unspecified')

    def test_abstract_stays_abstract(self):
        self.assertEqual(classify_reading({'access': '要旨のみ', 'limitations': '全文未取得'}), 'abstract_only')

    def test_failed_attempt_does_not_erase_reading(self):
        groups=group_publications([{'source_id':'S-1','doi':'10.1234/a','source_type':'原著論文','readings':[{'read_scope':'本文の該当箇所'},{'read_scope':'入手不能'}]}])
        self.assertEqual(groups[0]['best_documented_reading'],'partial_text')

    def test_unread_fulltext_is_not_read_just_because_body_or_table_is_named(self):
        self.assertEqual(classify_reading({'read_scope':'原著本文未取得', 'locations_read':['Table 1（取得待ち）']}), 'unavailable')
        self.assertEqual(classify_reading({'read_scope':'要旨を確認。本文未取得'}), 'abstract_only')

    def test_same_doi_formats_collapse(self):
        groups=group_publications([{'source_id':'S-1','doi':'https://doi.org/10.1234/AbC'},{'source_id':'S-2','doi':'10.1234/abc'}])
        self.assertEqual(len(groups),1)
        self.assertEqual(groups[0]['source_ids'],['S-1','S-2'])

    def test_explicit_supplement_belongs_to_parent(self):
        groups=group_publications([{'source_id':'S-1','doi':'10.1234/a'},{'source_id':'S-2','doi':'10.1234/a.s001'}],[['S-1','S-2']])
        self.assertEqual(len(groups),1)

    def test_different_editions_are_not_merged_by_title(self):
        self.assertEqual(len(group_publications([{'source_id':'S-1','title':'Observations','year':1553},{'source_id':'S-2','title':'Observations','year':1555}])),2)

    def test_unknown_independence_is_null(self):
        totals=summarize_groups(group_publications([{'source_id':'S-1','doi':'10.1234/a'}]))
        self.assertIsNone(totals['independent_studies_total'])
        self.assertIsNone(totals['all_original_articles_fully_read_total'])

    def test_cultural_fulltext_is_not_full_original_scientific_article(self):
        gs=group_publications([{'source_id':'S-1','source_type':'文学作品','readings':[{'article_body_complete_read_this_round':True,'read_scope':'全文読了','locations_read':['全篇']}]}])
        self.assertEqual(summarize_groups(gs)['confirmed_full_original_publications_minimum'],0)

    def test_multi_id_access_record_preserves_each_source_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'canonical.json').write_text('{}')
            folder=root/'research/batches/B01/followups/test';folder.mkdir(parents=True)
            (folder/'source-access.json').write_text(json.dumps({'sources':[{
                'source_ids':['S-1','S-2'],'read_scope':'原著の該当本文を確認',
                'locations_read':['Methods']}]}))
            rows=[{'source_id':sid,'record_path':'canonical.json','record_pointer':'/0'} for sid in ['S-1','S-2']]
            result=build_inventory(root,{'sources':rows},{})
            for row in result['source_records']:
                self.assertEqual(row['best_documented_reading'],'partial_text')
                self.assertEqual(row['readings'][-1]['provenance']['pointer'],'/sources/0')

    def test_explicit_access_limits_override_unread_section_names(self):
        cases=[
            ({'access_level':'入手不能','verified_scope':'URLと本文取得失敗を記録'},'unavailable'),
            ({'read_scope':'入手不能','read_locations':['書誌と引用を確認。原著本文・要旨未確認']},'unavailable'),
            ({'read_scope':'書誌のみ','read_locations':['検索結果の要旨を発見、本文再取得は失敗']},'metadata_only'),
            ({'access':'要旨と書誌のみ','range':'出版社要旨。全文Methods・Results・補足未取得'},'abstract_only'),
            ({'access':'書誌のみ','range':'原文rus/本文jpn'},'metadata_only'),
            ({'read_scope':'本文PDF取得のみ','primary_source_relevant_part_read':False},'scope_unspecified'),
            ({'read_scope':'全文ファイルを取得し、該当頁を読解。全頁読了ではない。','locations_read':['pp.104–105原頁画像目視'],'primary_source_relevant_part_read':True},'partial_text'),
            ({'read_scope':'原著本文のMethodsを確認した。補足は未取得。','locations_read':['Methods']},'partial_text'),
        ]
        for event,expected in cases:
            with self.subTest(event=event):self.assertEqual(classify_reading(event),expected)

    def test_full_supplement_never_promotes_abstract_only_parent_article(self):
        groups=group_publications([
            {'source_id':'S-main','source_type':'原著論文','readings':[{'read_scope':'要旨のみ'}]},
            {'source_id':'S-supp','source_type':'補足資料','readings':[{'read_scope':'補足全文読了','article_body_complete_read_this_round':True,'locations_read':['補足全節']}]}],
            [['S-main','S-supp']])
        summary=summarize_groups(groups)
        self.assertEqual(summary['confirmed_full_original_publications_minimum'],0)
        self.assertEqual(summary['confirmed_abstract_only_original_publications'],1)

    def test_unread_body_in_location_does_not_promote_abstract(self):
        # Real failure patterns from B01-062/063 and B15-028/030/037.
        for location in [
            '書誌・要旨のみ。方法・結果の本文未読。',
            'PubMed要旨・書誌。本文未取得。初回オンライン2011-06-03。',
            '出版社の書誌と要旨。本文・群別標本数・卵と母親の対応は未取得。',
        ]:
            with self.subTest(location=location):
                self.assertEqual(classify_reading({'access':'要旨','range':location}), 'abstract_only')
        self.assertEqual(classify_reading({
            'access':'要旨と検索経由の本文断片',
            'range':'PubMed要旨、出版社索引に出たMethods/Resultsの断片。出版社本文は403、全文未取得。'
        }), 'partial_text')

    def test_attached_data_correction_and_thesis_are_not_original_articles(self):
        groups=group_publications([
            {'source_id':'S-data','source_type':'原著付属の公開データ（直接取得して読取）'},
            {'source_id':'S-correction','source_type':'原著の訂正通知'},
            {'source_id':'S-thesis','source_type':'学位論文（既存原著と同じ研究を含む）'},
        ])
        self.assertEqual(len(groups),3)
        self.assertEqual(summarize_groups(groups)['confirmed_original_publication_groups'],0)

    def test_confirmed_article_uses_reading_from_same_doi_alias(self):
        groups=group_publications([
            {'source_id':'S-typed','doi':'10.1234/paper','source_type':'実証原著',
             'readings':[{'access':'要旨'}]},
            {'source_id':'S-alias','doi':'10.1234/paper','source_type':None,
             'readings':[{'access_scope':'本文の該当箇所','locations_read':['Methods; Results']}]},
        ])
        self.assertEqual(len(groups),1)
        self.assertEqual(groups[0]['original_article_reading'],'partial_text')

    def test_alias_supplement_only_full_read_does_not_promote_article(self):
        groups=group_publications([
            {'source_id':'S-main','doi':'10.1234/paper','source_type':'原著論文',
             'readings':[{'access':'要旨のみ'}]},
            {'source_id':'S-alias','doi':'10.1234/paper','source_type':None,
             'readings':[{'whole_work_read':True,
                          'read_scope':'補足資料のみを全頁閲読。原著本文未読。',
                          'locations_read':['Supplementary Information pp.1–3']}]},
        ])
        self.assertEqual(groups[0]['best_documented_reading'],'full_text_explicit')
        self.assertEqual(groups[0]['original_article_reading'],'abstract_only')
        self.assertEqual(summarize_groups(groups)['confirmed_full_original_publications_minimum'],0)

    def test_indexed_methods_read_in_japanese_survive_unavailable_whole_text(self):
        event={'access':'出版社索引の方法・結果・表・考察を部分確認',
               'range':'出版社本文索引のExperimental design、Table1、Results、Discussion、PubMed要旨。17頁の連続した全本文と全補足は未取得。'}
        self.assertEqual(classify_reading(event),'partial_text')

    def test_figshare_metadata_does_not_promote_abstract_only_parent(self):
        groups=group_publications([
            {'source_id':'S-main','doi':'10.1234/paper','source_type':'原論文',
             'readings':[{'access':'要旨','range':'出版社Abstract・Supporting Informationの説明欄・データ所在'}]},
            {'source_id':'S-alias','doi':'10.1234/paper','source_type':None,
             'readings':[{'access_scope':'原著要旨・出版社補足キャプション・公式データメタデータ',
                          'locations_read':['Abstract','公開補足図説明','Figshare article29135747/v1 metadata']}]},
        ])
        self.assertEqual(groups[0]['original_article_reading'],'abstract_only')

    def test_search_result_bibliography_is_not_body_results_read(self):
        event={'read_scope':'書誌',
               'locations_read':['検索結果とS-B01-003 References9で書誌確認。PDF本文未読']}
        self.assertEqual(classify_reading(event),'unavailable')

    def test_japanese_method_excerpt_counts_as_partial(self):
        event={'access':'出版社の要旨・方法の抜粋、大学書誌',
               'range':'Abstract、Data collection冒頭のcomparative table記載。大学記録で全著者・頁・年照合。'}
        self.assertEqual(classify_reading(event),'partial_text')

    def test_figure_number_next_to_japanese_text_is_reading_evidence(self):
        event={'read_scope':'PDF全体取得、指定頁のみ文字読取。',
               'locations_read':'journal p.448/PDFp.3 地質図Fig1; journal p.450/PDFp.5 地層の測年値'}
        self.assertEqual(classify_reading(event),'partial_text')

    def test_complete_abstract_is_not_body_excerpt(self):
        for scope in ['公式学会ページの要旨全文（文字）を取得・読了。',
                      '原著要旨の全文を読了。']:
            with self.subTest(scope=scope):
                self.assertEqual(classify_reading({'read_scope':scope}),'abstract_only')
        self.assertEqual(classify_reading({'read_scope':'要旨全文と本文Methodsの該当箇所を確認'}),'partial_text')

    def test_complete_resolution_text_is_full_document_but_not_original_article(self):
        event={'whole_work_read':True,'read_scope':'2頁の全本文と脚注を確認',
               'pages_figures_tables':'pp.1–2、本文と脚注'}
        groups=group_publications([{'source_id':'S-resolution','source_type':'締約国会議決議',
                                   'readings':[event]}])
        self.assertEqual(groups[0]['best_documented_reading'],'full_text_explicit')
        self.assertEqual(summarize_groups(groups)['confirmed_full_original_publications_minimum'],0)
        self.assertNotEqual(classify_reading({'whole_work_read':True}),'full_text_explicit')

    def test_cli_records_actual_recount_and_script_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);recount=root/'recount.json';curation=root/'curation.json';output=root/'inventory.json'
            recount.write_text('{"sources": []}\n');curation.write_text('{}\n')
            script=Path(__file__).resolve().parents[1]/'scripts/source_coverage.py'
            subprocess.run([sys.executable,str(script),'--repo',str(root),
                            '--recount',str(recount),'--curation',str(curation),
                            '--output',str(output)],check=True,capture_output=True,text=True)
            report=json.loads(output.read_text())
            self.assertIn('generation_inputs',report)
            self.assertEqual(report['generation_inputs']['recount']['sha256'],
                             hashlib.sha256(recount.read_bytes()).hexdigest())
            self.assertEqual(report['generation_inputs']['script']['sha256'],
                             hashlib.sha256(script.read_bytes()).hexdigest())

    def test_explicit_family_requires_unchanged_pointer_and_relationship(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);proof=root/'canonical.json'
            proof.write_text(json.dumps([{'id':'S-1','same_work_as':'S-2'}]))
            rows=[{'source_id':s,'record_path':'canonical.json','record_pointer':'/0'} for s in ['S-1','S-2']]
            family={'source_ids':['S-1','S-2'],'evidence':{'path':'canonical.json','pointer':'/0',
                'sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'relationship_fields':{'same_work_as':['S-2']}}}
            curation={'publication_families':[family]}
            self.assertEqual(len(build_inventory(root,{'sources':rows},curation)['publication_groups']),1)
            for key,bad in [('sha256','0'*64),('pointer','/999'),('relationship_fields',{'same_work_as':['S-9']})]:
                old=family['evidence'][key];family['evidence'][key]=bad
                with self.subTest(key=key),self.assertRaises(ValueError):build_inventory(root,{'sources':rows},curation)
                family['evidence'][key]=old


if __name__ == '__main__':
    unittest.main()
