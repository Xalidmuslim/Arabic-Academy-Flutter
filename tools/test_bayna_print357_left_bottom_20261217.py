import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print357LeftBottom(unittest.TestCase):
 def test_doubled_and_other_forms_keep_exact_evidence(self):
  a,b,c=json.loads((D/'entries_bayna_print357_left_bottom_20261217.json').read_text())['entries']
  self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَطَّ','نِطَاقٌ','نَطَحَ'])))
  self.assertEqual(a['source_provenance']['printed_present_as_seen'],n('يَنُطُّ'))
  self.assertIn(n('يَنِطُّ'),a['grammar'][0])
  self.assertIn(n('نُطُقٌ'),b['grammar'][0])
  self.assertIn(n('يَنْطِحُ'),c['grammar'][0])
  self.assertEqual(c['source_provenance']['printed_present_as_seen'],n('يَنْطُحُ'))
 def test_examples_are_not_misattributed(self):
  a,b,c=json.loads((D/'entries_bayna_print357_left_bottom_20261217.json').read_text())['entries']
  self.assertEqual(b['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
  self.assertIn(n('فَأَلْقَاهُ أَرْضًا'),c['examples_ar'][0])
