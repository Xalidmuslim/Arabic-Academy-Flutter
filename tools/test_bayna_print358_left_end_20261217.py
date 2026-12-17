import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print358LeftEnd(unittest.TestCase):
 def test_blessing_and_prosperity_are_distinct(self):
  a=row('entries_bayna_textbook_v2u06_20261210.json','bayna_textbook_v2u06_063')
  b=row('entries_bayna_print358_left_end_20261217.json','bayna_print358_left_end_20261217_1686')
  self.assertEqual((a['arabic'],b['arabic']),tuple(map(n,['نِعْمَةٌ','نَعْمَةٌ'])))
  self.assertEqual(a['examples_ar'][1],n('وَجَدْنَاهُمْ فِي نِعْمَةٍ عَظِيمَةٍ.'))
  self.assertEqual(a['example_evidence'][1],'printed_source_example_following_page')
  self.assertEqual(b['source_provenance']['printed_headword'],n('نِعْمَةٌ'))
  self.assertEqual(b['examples_ar'][0],n('وَنَعْمَةٍ كَانُوا فِيهَا فَاكِهِينَ'))
  self.assertEqual(b['example_evidence'][0],'printed_quran_full_verse_under_different_headword')
 def test_vocalization_of_diptote(self):
  a=row('entries_bayna_print358_left_end_20261217.json','bayna_print358_left_end_20261217_1685')
  self.assertIn(n('فِي نَعْمَاءَ'),a['examples_ar'][0])
  self.assertEqual(a['example_evidence'][1],'printed_quran_full_verse')
  self.assertTrue(a['examples_ar'][1].endswith(n('إِنَّهُ لَفَرِحٌ فَخُورٌ')))
