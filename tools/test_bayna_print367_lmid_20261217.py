import json
from pathlib import Path
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def get(fn,key):
 return next(a for a in json.loads((D/fn).read_text())['entries'] if a['id']==key)
class Print367LeftMiddle(unittest.TestCase):
 def test_hadaa_stable_rows_and_no_guessed_print_suffix(self):
  for fn,key in [('entries.json','l1u11_022'),('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_053')]:
   a=get(fn,key)
   self.assertEqual(a['visual_verification']['status'],'printed_example_ending_requires_review')
   self.assertTrue(a['source_provenance']['visible_example_prefix'].endswith('مِنْ'))
   self.assertEqual(a['example_evidence'],['editorial_example_i3rab_reviewed'])
 def test_reference_is_not_a_replacement_for_the_target(self):
  rs=json.loads((D/'entries_bayna_print367_left_mid_20261217.json').read_text())['entries']
  self.assertEqual([x['source_provenance']['cross_reference'] for x in rs],['هَادٍ','هِدْمٌ','هَدِيَّةٌ'])
  self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in rs))
  target=next(a for a in json.loads((D/'entries_bayna_textbook_v4u14_20261212.json').read_text())['entries'] if a['arabic']=='هَادٍ')
  self.assertNotEqual(target['source_provenance']['printed_page'],367)
