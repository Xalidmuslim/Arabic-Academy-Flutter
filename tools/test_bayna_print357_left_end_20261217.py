import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print357LeftEnd(unittest.TestCase):
 def test_both_printed_plurals_and_full_quran_quote(self):
  e=row('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_072')
  for s in ('نِطَافٌ','نُطَفٌ'):self.assertIn(n(s),e['grammar'][0])
  self.assertEqual(e['examples_ar'][0],n('مِنْ نُطْفَةٍ خَلَقَهُ فَقَدَّرَهُ'))
  self.assertEqual(e['example_evidence'][0],'printed_quran_full_verse')
 def test_page_boundary_and_partial_quran_quote(self):
  for f,k in [('entries_level2_07_08.json','l2u07_031'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_042')]:
   e=row(f,k)
   self.assertEqual(e['examples_ar'][1],n('نَطَقَ الرَّجُلُ قَائِلًا: لَقَدْ فَعَلْتَ ذَلِكَ.'))
   self.assertEqual(e['source_provenance']['printed_present_as_seen'],n('يَنْطُقُ'))
   self.assertEqual(e['examples_ar'][0],n('مَتَى يَنْطِقُ هَذَا الطِّفْلُ؟'))
   self.assertEqual(e['source_provenance']['quran_references'],['53:3','27:85','77:35'])
   self.assertEqual(e['examples_ar'][3],n('لَا يَنْطِقُونَ'))
   self.assertNotIn(n('نَطَقَ الْمُعَلِّمُ الْكَلِمَةَ.'),e['examples_ar'])
