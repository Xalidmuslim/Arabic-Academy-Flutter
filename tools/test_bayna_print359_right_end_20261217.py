import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f):return json.loads((D/f).read_text())['entries']
def one(f,k):return next(x for x in rows(f) if x['id']==k)
class Print359RightEnd(unittest.TestCase):
 def test_printed_morphology_discrepancy_and_four_missing_headwords(self):
  a,b,c,d=rows('entries_bayna_print359_right_end_20261217.json')
  self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَفَائِسُ','نِفَاقٌ','نُفَايَةٌ','نَفَحَ'])))
  self.assertEqual(a['source_provenance']['printed_singular_as_seen'],n('نَفِيسٌ'))
  self.assertIn(n('نَفِيسَةٌ'),a['grammar'][0])
  self.assertEqual(b['examples_ar'][0],n('مَرَدُوا عَلَى النِّفَاقِ'))
  self.assertIn(n('نُفَايَاتٌ'),c['examples_ar'][0])
  self.assertIn(n('نَفْحٌ'),d['grammar'][0])
 def test_existing_ids_and_verse_attribution(self):
  a=one('entries_bayna_textbook_v4u16_20261212.json','bayna_textbook_v4u16_049')
  b=one('entries_bayna_textbook_v2u10_20261210.json','bayna_textbook_v2u10_053')
  self.assertEqual(a['examples_ar'][0],n('وَمِنْ شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ'))
  self.assertEqual(a['example_evidence'][0],'printed_quran_full_verse_plural_other_sense')
  self.assertIn(n('الْمُدَّةُ'),b['additional_meanings_ar'][0])
  self.assertEqual(b['example_evidence'][0],'printed_source_example_linguistic_not_jurisprudential_guidance')
