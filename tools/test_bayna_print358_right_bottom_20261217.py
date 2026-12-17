import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print358RightEnd(unittest.TestCase):
 def test_looking_and_eyesight_are_separate(self):
  a=row('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_025')
  b=row('entries.json','level1_topic1_032')
  self.assertEqual((a['arabic'],b['arabic']),tuple(map(n,['نَظَرٌ','نَظَرَ'])))
  self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt')
  self.assertEqual(b['examples_ar'][1],n('وَتَرَاهُمْ يَنْظُرُونَ إِلَيْكَ وَهُمْ لَا يُبْصِرُونَ'))
  self.assertIn(n('أَنْظَارٌ'),a['grammar'][0])
 def test_theoretical_and_cleaned(self):
  a=row('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_063')
  self.assertIn(n('عَمَلِيٌّ'),a['antonyms'])
  for f,k in [('entries_level2_09_10.json','l2u10_020'),('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_038')]:
   b=row(f,k)
   self.assertEqual(b['examples_ar'][1],n('كَمْ مَرَّةً تُنَظِّفُ أَسْنَانَكَ فِي الْيَوْمِ؟'))
   self.assertIn(n('وَسَّخَ'),b['antonyms'][0])
