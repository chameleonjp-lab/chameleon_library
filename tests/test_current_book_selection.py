import importlib.util
from pathlib import Path
import unittest

SCRIPT=Path(__file__).resolve().parents[1]/'research/batches/B19/followups/2026-11-23-integrated-book/build_integrated_book.py'
spec=importlib.util.spec_from_file_location('current_book',SCRIPT)
book=importlib.util.module_from_spec(spec);spec.loader.exec_module(book)


class CurrentBookReplacementTests(unittest.TestCase):
    def row(self,pid):
        return {'paragraph_id':pid,'chapter_id':'CH25','text_sha256':pid,
            'body_characters_excluding_whitespace':1,'selected_manuscript_path':pid+'.md'}

    def test_successive_versions_keep_latest_at_original_position(self):
        a,b,c,x=map(self.row,['A','B','C','X'])
        result,audit=book.apply_selected_replacements([a,x],{'A':b,'B':c},{('A','B'):{},('B','C'):{}})
        self.assertEqual([p['paragraph_id'] for p in result],['C','X'])
        self.assertEqual([(r['old_paragraph_id'],r['new_paragraph_id']) for r in audit],[('A','B'),('B','C')])

    def test_cycle_cannot_disappear_as_replacements_are_consumed(self):
        a,b=map(self.row,['A','B'])
        with self.assertRaisesRegex(ValueError,'cyclic'):
            book.apply_selected_replacements([a],{'A':b,'B':a},{('A','B'):{},('B','A'):{}})

    def test_exported_claim_pointers_resolve_without_changing_prose_or_old_locator(self):
        wrapper='B19/records.json'; canonical='B16/records.json'
        row={'paragraph_id':'P','text':'年と単位を分けて読む。','text_sha256':'fixed',
             'claim_ids':['C-B16-035'],'claim_record_paths':[wrapper],
             'source_locations':[{'claim_id':'C-B16-035','source_record_path':wrapper,'locator':'p16'}]}
        changes=book.resolve_exported_claim_paths([row],{'C-B16-035':{'record_path':canonical}},{wrapper})
        self.assertEqual(row['claim_record_paths'],[canonical])
        self.assertEqual(row['inherited_claim_record_paths'],[wrapper])
        self.assertEqual(row['source_locations'][0]['source_record_path'],canonical)
        self.assertEqual(row['source_locations'][0]['inherited_source_record_path'],wrapper)
        self.assertEqual(row['source_locations'][0]['locator'],'p16')
        self.assertEqual((row['text'],row['text_sha256']),('年と単位を分けて読む。','fixed'))
        self.assertEqual(len(changes),2)

    def test_exported_pointer_without_a_canonical_claim_is_rejected(self):
        row={'paragraph_id':'P','source_locations':[{'claim_id':'missing','source_record_path':'wrapper'}]}
        with self.assertRaisesRegex(ValueError,'No canonical claim'):
            book.resolve_exported_claim_paths([row],{}, {'wrapper'})


if __name__=='__main__':unittest.main()
