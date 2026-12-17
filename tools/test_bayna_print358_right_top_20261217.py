import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print358RightTop(unittest.TestCase):
 def test_printed_references_without_invented_examples(self):
  for f,k,target in [('entries_level2_07_08.json','l2u07_005','نَطَقَ'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_118','نَطَقَ'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_042','نَطَقَ'),('entries.json','l2u01_026','نَظُفَ')]:
   e=row(f,k)
   self.assertEqual(e['source_provenance']['cross_reference'],n(target))
   self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(358,361))
   self.assertTrue(all('printed' not in x for x in e['example_evidence']))
 def test_glasses_and_system_keep_printed_examples(self):
  a=row('entries.json','l1u2_030')
  self.assertEqual(a['examples_ar'][:2],list(map(n,['أَصْبَحَ طَارِقٌ لَا يَقْرَأُ إِلَّا بِالنَّظَّارَةِ.','هَذَا الشَّيْخُ يَسْتَطِيعُ الْقِرَاءَةَ دُونَ نَظَّارَةٍ.'])))
  for f,k in [('entries_level2_13_14.json','l2u14_006'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_054'),('entries_level3_01_02.json','l3u02_026')]:
   e=row(f,k)
   self.assertEqual(e['examples_ar'][0],n('هَذَا نِظَامٌ جَيِّدٌ لِلْغُرْفَةِ.'))
   self.assertIn(n('أَنْظِمَةٌ'),e['grammar'][0])
