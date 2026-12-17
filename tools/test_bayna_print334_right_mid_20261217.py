import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id'] == key)

class Print334RightMid(unittest.TestCase):
    def test_exact_printed_quran_boundaries(self):
        new = {e['arabic']: e for e in read('entries_bayna_print334_right_mid_20261217.json')}
        enabled = new[norm('مَكَّنَ')]
        self.assertEqual(enabled['source_provenance']['quran_reference'], '18:84')
        self.assertEqual(enabled['examples_ar'][2], norm('إِنَّا مَكَّنَّا لَهُ فِي الْأَرْضِ'))
        self.assertEqual(enabled['example_evidence'][2], 'printed_quran_excerpt')
        guarded = get('entries_bayna_textbook_v4u10_20261211.json','bayna_textbook_v4u10_040')
        self.assertEqual(guarded['source_provenance']['quran_reference'], '37:49')
        self.assertEqual(guarded['examples_ar'][1], norm('كَأَنَّهُنَّ بَيْضٌ مَكْنُونٌ'))
        self.assertEqual(guarded['example_evidence'][1], 'printed_quran_full_verse')

    def test_two_old_broom_ids_and_two_constituent_readings(self):
        for f, key in [('entries_level2_09_10.json','l2u10_006'),('entries_practical_home_20261025.json','editorial_home_20261025_001')]:
            e = get(f,key)
            self.assertEqual(e['source_provenance']['printed_page'],334)
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
            self.assertIn('مَكَانِسُ', e['grammar'][0])
        entry = read('entries_bayna_print334_right_mid_20261217.json')[1]
        existing = get('entries_daily_food_20261025.json','editorial_daily_food_20261025_005')
        self.assertEqual(entry['arabic'], norm('مُكَوَّنٌ'))
        self.assertEqual(norm(existing['arabic']), norm('مُكَوِّنٌ'))
