import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print351RightTop(unittest.TestCase):
    def test_four_heads_and_quran_boundaries(self):
        a,b,c,d=json.loads((D/'entries_bayna_print351_right_top_20261217.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَاهَزَ','نَاهَضَ','نَبَأٌ','نَبَّأَ'])))
        self.assertEqual(c['example_evidence'][1:], ['printed_quran_full_two_verses','printed_quran_excerpt'])
        self.assertTrue(c['examples_ar'][2].startswith(n('يَوَدُّوا لَوْ')))
        self.assertEqual(d['source_provenance']['quran_reference'],'15:49')
        self.assertEqual(d['example_evidence'][1],'printed_quran_full_verse')
