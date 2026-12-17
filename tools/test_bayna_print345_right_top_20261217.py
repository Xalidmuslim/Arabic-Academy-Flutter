import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345RightTop(unittest.TestCase):
    def test_exact_print_plural_links(self):
        r=rows('entries_bayna_print345_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَوَاقِدُ','مَوَاقِعُ','مَوَاكِبُ'])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r],['مَوْقِدٌ','مَوْقِعٌ','مَوْكِبٌ'])
        self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in r))

    def test_preserve_approval_and_positions_ids(self):
        for f,i in [('entries_level4_draft_05_06.json','l4draft06_029'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_058'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_120')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],345)
            self.assertEqual(e['antonyms'],['رَفْضٌ'])
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
        e=next(x for x in rows('entries_bayna_textbook_v4u09_20261211.json') if x['id']=='bayna_textbook_v4u09_059')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['cross_reference'],'مَوْقِفٌ')
        self.assertEqual(len(e['examples_ar']),3)
