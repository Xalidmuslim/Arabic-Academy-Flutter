import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
def read(n):
    return json.loads((ROOT/'assets/data'/n).read_text())['entries']

class Print367RightTop(unittest.TestCase):
    def test_derivative_cross_references_do_not_change_page_34(self):
        v,b,c,r=read('entries_bayna_print367_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (v,b,c,r)],['هَتَمَ','هُتْمٌ','هَتْمَاءُ','هَتَنَ'])
        for x in (b,c):
            self.assertEqual(x['source_provenance']['cross_reference'],'أَهْتَمُ')
            self.assertEqual(x['source_provenance']['printed_page'],367)
            self.assertEqual(x['example_evidence'],['editorial_example_i3rab_reviewed'])
        orig=next(e for e in read('entries_bayna_print34_20261206.json') if e['id']=='bayna_print34_20261206_020')
        self.assertEqual(orig['source_provenance']['printed_page'],34)

    def test_disputed_masdar_not_promoted_to_norm(self):
        *_,r=read('entries_bayna_print367_right_top_20261217.json')
        self.assertEqual(r['source_provenance']['printed_masdar_conflict'],'هَتَوَانًا')
        self.assertEqual(r['visual_verification']['status'],'printed_derivative_discrepancy_requires_review')
        self.assertNotIn('هَتَوَانًا',r['grammar'][0])
        self.assertIn('هَتَنَانٌ',r['grammar'][0])
        self.assertEqual(r['examples_ar'],[normalize('NFC',x) for x in ('هَتَنَتِ السَّمَاءُ فَفَرِحَ الْفَلَّاحُونَ.','هَتَنَ الدَّمْعُ عَلَى خَدِّهِ.')])
