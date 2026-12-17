import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print353RightTop(unittest.TestCase):
    def test_four_heads_and_quran_full(self):
        a,b,c,d=json.loads((D/'entries_bayna_print353_right_top_20261217.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نُجُومٌ','نَجَّى','نَجِيبٌ','نَحَا'])))
        self.assertEqual(a['source_provenance']['cross_reference'],n('نَجْمٌ'))
        self.assertEqual(b['example_evidence'][2],'printed_quran_full_verse')
        self.assertEqual(b['source_provenance']['quran_reference'],'21:88')
        self.assertIn(n('نُجَبَاءُ'),c['grammar'][0]); self.assertIn(n('مَنْحَى آبَائِهِ'),d['examples_ar'][0])
