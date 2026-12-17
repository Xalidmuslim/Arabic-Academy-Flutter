import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print357LeftMid(unittest.TestCase):
 def test_source_rows_and_printed_evidence(self):
  a,b,c=json.loads((D/'entries_bayna_print357_left_mid_20261217.json').read_text())['entries']
  self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَضَبَ','نَضِجَ','نَضَحَ'])))
  self.assertIn(n('نَضَبَ الْخَيْرُ فِي النَّاسِ.'),a['examples_ar'])
  self.assertIn(n('لَمْ يَنْضَجْ.'),b['examples_ar'])
  self.assertEqual(b['source_provenance']['printed_present_as_seen'],n('يَنْضُجُ'))
  self.assertEqual(c['source_provenance']['printed_present_as_seen'],n('يَنْضُحُ'))
  self.assertEqual(b['example_evidence'][1],'unvocalized_image_caption_editorially_vocalized')
  self.assertEqual(c['example_evidence'][1],'printed_hadith_excerpt_sunan_abi_dawud_1308')
  self.assertEqual(c['examples_ar'][1],n('فَإِنْ أَبَتْ نَضَحَ فِي وَجْهِهَا الْمَاءَ.'))
 def test_printed_print_order(self):
  s=(D/'corpus_manifest.json').read_text()
  self.assertLess(s.index('entries_bayna_print357_left_top_20261217.json'),s.index('entries_bayna_print357_left_mid_20261217.json'))
