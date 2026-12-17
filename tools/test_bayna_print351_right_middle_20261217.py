import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print351RightMiddle(unittest.TestCase):
    def test_two_restored_verbs_and_three_stable_articles(self):
        a,d=rows('entries_bayna_print351_right_middle_20261217.json')
        b=next(x for x in rows('entries_verbs_nature_20261025.json') if x['id']=='editorial_verbs_nature_20261025_061')
        self.assertEqual([x['arabic'] for x in (a,b,d)],list(map(n,['نَبَا','نَبَتَ','نَبَذَ'])))
        self.assertIn(n('الْخُلُقُ السَّلِيمُ'),a['examples_ar'][1])
        self.assertIn(n('يَنْبُتُ'),b['examples_ar'][1])
        self.assertIn(n('نَبَتَتِ الْبُذُورُ بَعْدَ الْمَطَرِ.'),b['examples_ar'])
        c=next(x for x in rows('entries_bayna_textbook_v2u15_20261210.json') if x['id']=='bayna_textbook_v2u15_052')
        self.assertEqual(c['source_provenance']['quran_reference'],'78:15')
        self.assertIn(n('نَمَا النَّبَاتُ فِي تُرْبَةٍ خَصْبَةٍ.'),c['examples_ar'])
        self.assertEqual(d['source_provenance']['quran_reference'],'104:4')
        z=next(x for x in rows('entries_bayna_textbook_v3u11_20261210.json') if x['id']=='bayna_textbook_v3u11_052')
        self.assertIn(n('يَنْبِحُ'),z['grammar'][0])
