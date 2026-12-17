import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print362LeftEnd(unittest.TestCase):
 def test_new_heads_examples_and_verse_extent(self):
    a,b,c=rows('entries_bayna_print362_left_end_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَمَّقَ','نَمْلَةٌ','نَمُوذَجٌ'])))
    self.assertIn(n('بِأَزْرَارٍ'),a['examples_ar'][0])
    self.assertIn(n('بِشَوَاهِدَ'),a['examples_ar'][1])
    self.assertEqual(b['source_provenance']['quran_reference'],'27:18')
    self.assertTrue(b['examples_ar'][1].endswith(n('مَسَاكِنَكُمْ')))
    self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt')
    self.assertEqual(c['source_provenance']['example_continuation_printed_page'],363)
    self.assertTrue(c['examples_ar'][0].endswith(n('فِي الْعَمَلِ وَالْأَخْلَاقِ.')))
    self.assertEqual(len(c['additional_meanings_ar']),2)
 def test_existing_growth_noun_stays_cross_reference(self):
    a=one('entries_level4_draft_03_04.json','l4draft04_004')
    self.assertEqual(a['source_provenance']['cross_reference'],n('نَمَا'))
    self.assertNotIn('printed_source_example',a['example_evidence'])
    self.assertTrue(a['book_references'])
