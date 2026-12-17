import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print358LeftMid(unittest.TestCase):
 def test_differing_vowels_and_print_evidence(self):
  a=row('entries_bayna_print358_left_mid_20261217.json','bayna_print358_left_mid_20261217_1683')
  b=row('entries_bayna_print358_left_mid_20261217.json','bayna_print358_left_mid_20261217_1684')
  c=row('entries_bayna_textbook_v1u1_20261208.json','bayna_textbook_v1u1_037')
  self.assertEqual([x['arabic'] for x in [a,b,c]],list(map(n,['نِعَمٌ','نَعَمٌ','نَعَمْ'])))
  self.assertEqual(a['source_provenance']['cross_reference'],n('نِعْمَةٌ'))
  self.assertIn(n('الْحَمِيرُ'),b['source_provenance']['printed_gloss_as_seen'])
  self.assertNotIn(n('الْحَمِيرُ'),b['meaning_ar'])
 def test_verse_boundaries(self):
  a=row('entries_bayna_print358_left_mid_20261217.json','bayna_print358_left_mid_20261217_1684')
  b=row('entries_bayna_textbook_v1u1_20261208.json','bayna_textbook_v1u1_037')
  self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt_plural_form')
  self.assertEqual(b['examples_ar'][1],n('فَهَلْ وَجَدْتُمْ مَا وَعَدَ رَبُّكُمْ حَقًّا قَالُوا نَعَمْ'))
