import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print359Top(unittest.TestCase):
 def test_printed_articles_and_quran_boundary(self):
  a,b=json.loads((D/'entries_bayna_print359_right_top_20261217.json').read_text())['entries']
  self.assertEqual((a['arabic'],b['arabic']),tuple(map(n,['نَعَى','نَعِيمٌ'])))
  self.assertEqual(a['examples_ar'][0],n('نَعَى الْمِذْيَاعُ أَحَدَ كِبَارِ عُلَمَائِنَا.'))
  self.assertEqual(b['examples_ar'][0],n('إِنَّ الْمُتَّقِينَ فِي جَنَّاتٍ وَنَعِيمٍ'))
  self.assertEqual(b['example_evidence'][0],'printed_quran_full_verse')
  self.assertEqual((b['source_provenance']['printed_page'],b['source_provenance']['pdf_page']),(359,362))
 def test_verbal_forms_and_no_invented_antonym(self):
  a,b=json.loads((D/'entries_bayna_print359_right_top_20261217.json').read_text())['entries']
  for s in ('يَنْعَى','اِنْعَ','مَنْعِيٌّ'):
   self.assertIn(n(s),a['grammar'][0])
  self.assertEqual(a['antonyms'],[])
 def test_old_ids_retained_for_tone_and_distress(self):
  a=next(x for x in json.loads((D/'entries_bayna_textbook_v3u15_20261208.json').read_text())['entries'] if x['id']=='bayna_textbook_v3u15_047')
  b=next(x for x in json.loads((D/'entries_nouns_arts_media_20261026.json').read_text())['entries'] if x['id']=='editorial_arts_20261026_127')
  self.assertIn(n('إِذْ كَثُرُوا'),a['examples_ar'][0])
  self.assertEqual(b['examples_ar'][0],n('يَقْرَأُ هَذَا الْقَارِئُ الْقُرْآنَ بِنَغْمَةٍ مُتَمَيِّزَةٍ.'))
  self.assertIn(n('أَنَاغِيمُ'),b['grammar'][0])
