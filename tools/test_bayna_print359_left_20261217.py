import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f):return json.loads((D/f).read_text())['entries']
def one(f,k):return next(x for x in rows(f) if x['id']==k)
class Print359Left(unittest.TestCase):
 def test_new_stable_ids_and_distinct_spelling(self):
  a,b,c,d,e=rows('entries_bayna_print359_left_20261217.json')
  self.assertEqual([x['arabic'] for x in (a,b,c,d,e)],list(map(n,['نَفَخَ','نَفِدَ','نَفَرَ','نَفَرٌ','نَفَسٌ'])))
  self.assertIn(n('يَنْفَدُ'),b['grammar'][0])
  self.assertEqual(b['source_provenance']['quran_references'],['16:96','38:54'])
  self.assertNotEqual(one('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_026')['arabic'],e['arabic'])
 def test_existing_forms_and_correct_attribution(self):
  a=one('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_093')
  b=one('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_094')
  self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَفَذَ','نَفَّذَ'])))
  self.assertEqual(a['example_evidence'][3],'printed_quran_excerpt')
  self.assertIn(n('نَفَّذَتِ الشَّرِكَةُ'),b['examples_ar'][0])
