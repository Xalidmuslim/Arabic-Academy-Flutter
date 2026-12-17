import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(): return json.loads((D/'entries_bayna_print369_left_tail_20261217.json').read_text())['entries']

class Print369LeftTail(unittest.TestCase):
    def test_conflicting_present_vowels_are_recorded_not_adopted(self):
        for i,k,norm in [(0,'يَهْشُمُ','يَهْشِمُ'),(2,'يَهْصُرُ','يَهْصِرُ')]:
            e=rows()[i]
            self.assertEqual(e['source_provenance']['printed_present_conflict'],k)
            self.assertIn(norm,e['grammar'][0])
            self.assertEqual(e['visual_verification']['status'],'printed_derivative_discrepancy_requires_review')

    def test_plant_excerpt_and_cross_reference(self):
        _,dry,_,lion,hills=rows()
        self.assertEqual(dry['source_provenance']['quran_reference'],'18:45')
        self.assertEqual(dry['examples_ar'][1],normalize('NFC','فَأَصْبَحَ هَشِيمًا تَذْرُوهُ الرِّيَاحُ'))
        self.assertEqual(dry['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn('هَوَاصِرُ',lion['grammar'][0])
        self.assertEqual(hills['source_provenance']['cross_reference'],'هَضْبَةٌ')
        self.assertEqual(hills['source_provenance']['printed_cross_reference_conflict'],'هَضَبَةٌ')
