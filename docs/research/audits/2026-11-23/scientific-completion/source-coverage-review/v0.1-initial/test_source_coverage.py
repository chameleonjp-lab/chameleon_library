import unittest
import sys
from pathlib import Path
import json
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
