import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
def entry(fn,k):
    return next(e for e in json.loads((ROOT/fn).read_text())['entries'] if e['id']==k)
def n(s):
    return normalize('NFC',s)

class BaynaPrint155LeftTopTest(unittest.TestCase):
    def test_examples_are_source_bounded(self):
        e=entry('entries_bayna_print155_left_top_20261213.json','bayna_print155_20261213_007')
        self.assertEqual(e['examples_ar'][0],n('أَمْسِكْ رَسَنَ الْحِصَانِ وَوَجِّهْهُ.'))
        self.assertEqual(e['source_provenance']['printed_plurals'],['أَرْسُنٌ','أَرْسَانٌ'])
        e=entry('entries_level2_11_12.json','l2u11_009')
        self.assertEqual(e['examples_ar'][0],n('وَمَا مُحَمَّدٌ إِلَّا رَسُولٌ'))
        self.assertIn('مَجْرُورٌ بِالْبَاءِ',e['usage_note_ar'])
        self.assertEqual(len(e['book_references']),3)
        e=entry('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_042')
        self.assertEqual(e['source_provenance']['pdf_page'],159)
        self.assertEqual(e['examples_ar'][0],n('يَرُشُّ الْمُزَارِعُ الْأَرْضَ لِيَسْقِيَ الزَّرْعَ.'))
