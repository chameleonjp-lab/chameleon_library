import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from manuscript_order import order_paragraphs

class ManuscriptOrderTests(unittest.TestCase):
    def row(self, pid, **kw): return dict(paragraph_id=pid, chapter_id='CH20', **kw)
    def test_insert_preface_without_reordering_species(self):
        rows=[self.row('species1'),self.row('species2'),self.row('a',insert_before='species1'),self.row('b',insert_after='a')]
        self.assertEqual([p['paragraph_id'] for p in order_paragraphs(rows)],['a','b','species1','species2'])
    def test_same_anchor_retains_declared_order(self):
        rows=[self.row('anchor'),self.row('a',insert_after='anchor'),self.row('b',insert_after='anchor')]
        self.assertEqual([p['paragraph_id'] for p in order_paragraphs(rows)],['anchor','a','b'])
    def test_missing_or_cyclic_anchor_fails(self):
        with self.assertRaises(ValueError):order_paragraphs([self.row('a',insert_before='absent')])
        with self.assertRaises(ValueError):order_paragraphs([self.row('a',insert_before='b'),self.row('b',insert_before='a')])
    def test_insertion_cannot_change_chapter(self):
        with self.assertRaises(ValueError):order_paragraphs([self.row('a'),dict(paragraph_id='b',chapter_id='CH01',insert_before='a')])

if __name__=='__main__':unittest.main()
