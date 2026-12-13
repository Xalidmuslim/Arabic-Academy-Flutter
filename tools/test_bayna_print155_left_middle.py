import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
def n(s):
    return normalize('NFC',s)

class BaynaPrint155LeftMiddleTest(unittest.TestCase):
    def test_exact_headwords_and_quranic_source_boundaries(self):
        rows=json.loads((ROOT/'entries_bayna_print155_left_middle_20261213.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['رَشَا','رَشَحَ','رُشْدٌ'])
        self.assertIn('يَرْشَحُ',rows[1]['grammar'][0])
        self.assertEqual(rows[1]['source_provenance']['print_segment'],'left_middle')
        self.assertEqual(rows[2]['examples_ar'][1],n('قَدْ تَبَيَّنَ الرُّشْدُ مِنَ الْغَيِّ'))
        self.assertEqual(rows[2]['examples_ar'][2],n('فَإِنْ آنَسْتُمْ مِنْهُمْ رُشْدًا فَادْفَعُوا إِلَيْهِمْ أَمْوَالَهُمْ'))
        self.assertEqual(rows[2]['source_provenance']['pdf_page'],159)
