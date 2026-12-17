import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def n(x): return normalize('NFC',x)
def rows(): return json.loads((D/'entries_bayna_print370_left_head_20261217.json').read_text())['entries']

class Print370LeftHead(unittest.TestCase):
    def test_exact_printed_quran_boundaries(self):
        die,_,fear,_,intent=rows()
        self.assertEqual(die['examples_ar'][1],n('لِيَهْلِكَ مَنْ هَلَكَ عَنْ بَيِّنَةٍ وَيَحْيَى مَنْ حَيَّ عَنْ بَيِّنَةٍ'))
        self.assertEqual(die['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(fear['examples_ar'][0],n('إِنَّ الْإِنْسَانَ خُلِقَ هَلُوعًا'))
        self.assertEqual(fear['example_evidence'][0],'printed_quran_full_verse')
        self.assertEqual(intent['examples_ar'][0],n('إِذْ هَمَّ قَوْمٌ أَنْ يَبْسُطُوا إِلَيْكُمْ أَيْدِيَهُمْ فَكَفَّ أَيْدِيَهُمْ عَنْكُمْ'))
        self.assertEqual(intent['example_evidence'][0],'printed_quran_excerpt')

    def test_worry_and_intention_are_separate_and_hadith_variants_flagged(self):
        _,_,_,worry,intent=rows()
        self.assertEqual((worry['arabic'],intent['arabic']),tuple(map(n,['هَمٌّ','هَمَّ'])))
        self.assertNotEqual(worry['id'],intent['id'])
        for e in worry,intent:
            self.assertEqual(e['visual_verification']['status'],'printed_hadith_wording_requires_separate_review')
            self.assertNotIn('printed_hadith_authenticated',e['example_evidence'])

    def test_two_meanings_of_hallucination_are_not_confused(self):
        _,x,*_=rows()
        self.assertEqual(x['arabic'],'هَلْوَسَةٌ')
        self.assertIn('إِدْرَاكٌ',x['additional_meanings_ar'][0])
        self.assertEqual(x['examples_ar'][0],n('مَا أَسْمَعُهُ هَلْوَسَةٌ لَا نَفْعَ فِيهِ.'))
