import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175LeftBottomTest(unittest.TestCase):
    def test_existing_ids_source_forms_and_imperative(self):
        def row(path, id):
            return next(x for x in json.loads((D / path).read_text())['entries'] if x['id'] == id)
        mockery = row('entries_level3_07_08.json', 'l3u08_010')
        noun = row('entries_emotional_literacy_20261025.json', 'editorial_emotional_20261025_010')
        adjective = row('entries_adjectives_character_20261025.json', 'ind_adjective_character_20261025_075')
        new_path = 'entries_bayna_print175_left_bottom_20261214.json'
        verb = row(new_path, 'bayna_print175_20261214_019')
        heat = row(new_path, 'bayna_print175_20261214_020')
        self.assertEqual(mockery['source_provenance']['cross_reference'], 'سَخِرَ')
        self.assertEqual(mockery['book_references'][1]['printed_glossary_position'], 39)
        self.assertEqual(noun['arabic'], 'سَخَطٌ')
        self.assertEqual(noun['source_provenance']['printed_headword'], 'سُخْطٌ')
        self.assertEqual(noun['source_provenance']['cross_reference'], 'سَخِطَ')
        self.assertEqual(verb['examples_ar'][0], normalize('NFC', 'ذَلِكَ بِأَنَّهُمُ اتَّبَعُوا مَا أَسْخَطَ اللَّهَ وَكَرِهُوا رِضْوَانَهُ'))
        self.assertEqual(heat['examples_ar'][1], normalize('NFC', 'سَخِّنِ الْمَاءَ قَبْلَ الِاسْتِحْمَامِ فِي الشِّتَاءِ الْبَارِدِ.'))
        self.assertIn('أَسْخِيَاءُ', adjective['grammar'][0])
        self.assertTrue(all(x['visual_verification']['pdf_page'] == 179 for x in [mockery, noun, adjective, verb, heat]))
