import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print334RightTail(unittest.TestCase):
    def test_scoped_measure_quotation_and_same_id(self):
        e = next(e for e in read('entries_daily_food_20261025.json') if e['id']=='editorial_daily_food_20261025_031')
        self.assertEqual(e['source_provenance']['quran_reference'],'11:84')
        self.assertEqual(e['examples_ar'][1],norm('وَلَا تَنْقُصُوا الْمِكْيَالَ وَالْمِيزَانَ'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
    def test_air_conditioner_active_vocalization(self):
        e, = read('entries_bayna_print334_right_tail_20261217.json')
        self.assertEqual(e['arabic'],norm('مُكَيِّفٌ'))
        self.assertIn(norm('هَوَاءٌ مُكَيَّفٌ'),e['usage_note_ar'])
        self.assertEqual(e['examples_ar'][0],norm('شَغَّلْتُ الْمُكَيِّفَ بَعْدَ أَنْ اشْتَدَّ الْحَرُّ.'))
        self.assertFalse(e['antonyms'])
