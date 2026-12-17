import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print353LeftTop(unittest.TestCase):
    def test_four_restored_heads_and_left_column(self):
        a,b,c,d=rows('entries_bayna_print353_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَحَّى','نَحِيبٌ','نَحِيلٌ','نُخْبَةٌ'])))
        self.assertEqual([x['source_provenance']['print_column'] for x in (a,b,c,d)],['left']*4)
        self.assertIn(n('تَبْكِي وَلَدَهَا'),b['examples_ar'][0])
    def test_stable_thin_adjective(self):
        a=next(x for x in rows('entries.json') if x['id']=='l1u5_024')
        self.assertEqual(a['source_provenance']['print_column'],'left')
        self.assertIn(n('سَمِينٌ'),a['antonyms'])
        self.assertIn(n('الطِّفْلُ نَحِيفٌ.'),a['examples_ar'])
