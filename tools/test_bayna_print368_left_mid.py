import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'

class Print368LeftMid(unittest.TestCase):
    def load(self):
        return json.loads((D/'entries_bayna_print368_left_mid_20261217.json').read_text())['entries']

    def test_cat_and_nonsense_are_distinct_headwords(self):
        cat, nonsense, *_ = self.load()
        self.assertEqual([x['arabic'] for x in (cat,nonsense)], [normalize('NFC', x) for x in ('هِرٌّ','هُرَاءٌ')])
        self.assertIn(normalize('NFC','هِرَرَةٌ'),cat['grammar'][0])
        self.assertTrue(cat['examples_ar'][2].endswith(normalize('NFC', 'حَتَّى مَاتَتْ')))
        self.assertEqual(cat['example_evidence'][2],'printed_hadith_quotation_wording_variants_documented')

    def test_quran_full_and_excerpt_not_conflated(self):
        *_, flee, rush = self.load()
        self.assertEqual(flee['source_provenance']['quran_reference'],'72:12')
        self.assertEqual(flee['example_evidence'][1],'printed_quran_full_verse')
        self.assertEqual(rush['source_provenance']['quran_reference'],'11:78')
        self.assertEqual(rush['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(rush['examples_ar'][1],normalize('NFC','وَجَاءَهُ قَوْمُهُ يُهْرَعُونَ إِلَيْهِ'))
        self.assertIn('نَائِبُ فَاعِلٍ',rush['usage_note_ar'])
