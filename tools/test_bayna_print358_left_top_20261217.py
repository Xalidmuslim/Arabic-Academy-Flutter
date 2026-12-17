import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print358LeftTop(unittest.TestCase):
 def test_printed_distinct_senses_of_counterpart(self):
  a=row('entries_bayna_textbook_v3u04_20261210.json','bayna_textbook_v3u04_043')
  self.assertEqual(a['examples_ar'][:3],list(map(n,['أَقَامَتِ الشَّرِكَةُ الْمَبْنَى نَظِيرَ مَبْلَغٍ كَبِيرٍ مِنَ الْمَالِ.','لَيْسَ لَهُ نَظِيرٌ فِي الْعِلْمِ.','قَلَّ نَظِيرُهُ فِي الْأَدَبِ.'])))
  self.assertTrue(any(n('عِوَضٌ') in x for x in a['additional_meanings_ar']))
 def test_examples_and_antonyms(self):
  b=row('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_092')
  self.assertIn(n('بَعْثَرَ'),b['antonyms'][0])
  self.assertIn(n('تَنْظِيمًا طَيِّبًا'),b['examples_ar'][0])
  c=row('entries_bayna_textbook_v2u10_20261210.json','bayna_textbook_v2u10_052')
  self.assertTrue(any(n('قَذِرٌ') in x for x in c['antonyms']))
  self.assertEqual(c['source_provenance']['print_column'],'left')
 def test_drowsiness_uses_the_masdar_in_verse(self):
  a=row('entries_bayna_print358_left_top_20261217.json','bayna_print358_left_top_20261217_1682')
  self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt_masdar_not_verb')
  self.assertEqual(a['examples_ar'][1],n('إِذْ يُغَشِّيكُمُ النُّعَاسَ أَمَنَةً مِنْهُ'))
  self.assertIn(n('يَنْعَسُ'),a['grammar'][0])
  self.assertIn(n('يَنْعُسُ'),a['grammar'][0])
