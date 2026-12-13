import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
def n(s):
    return normalize('NFC',s)

class BaynaPrint155LeftBottomTest(unittest.TestCase):
    def test_sip_vowel_witness_and_exact_negative_clause(self):
        rows=json.loads((ROOT/'entries_bayna_print155_left_bottom_20261213.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['رَشَفَ','رَشَقَ'])
        self.assertEqual(rows[0]['source_provenance']['confirmed_present_variants'],['يَرْشُفُ','يَرْشِفُ'])
        self.assertEqual(rows[0]['examples_ar'][0],n('أَعْطَاهُ عَصِيرًا فَرَشَفَهُ وَلَمْ يُبْقِ مِنْهُ شَيْئًا.'))
        self.assertEqual(rows[1]['source_provenance']['print_segment'],'left_bottom')
