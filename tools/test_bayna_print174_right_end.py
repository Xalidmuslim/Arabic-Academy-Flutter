import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint174RightEndTest(unittest.TestCase):
    def test_exact_print_hadith_and_sixty_excerpt(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        number = next(e for e in rows('entries_bayna_textbook_v1u5_20261209.json')
                      if e['id'] == 'bayna_textbook_v1u5_018')
        self.assertIn(number['book_reference'], number['book_references'])
        self.assertEqual(number['source_provenance']['quran_reference'], '58:4')
        self.assertTrue(number['examples_ar'][0].endswith('مِسْكِينًا'))
        self.assertNotIn('ذَلِكَ', number['examples_ar'][0])
        path = 'entries_bayna_print174_right_end_20261214.json'
        self.assertIn(path, (D / 'corpus_manifest.json').read_text())
        word, = rows(path)
        self.assertEqual(word['source_provenance']['printed_present'], 'يَسْتُرُ')
        self.assertTrue(word['source_provenance']['printed_example_continues_in_left_column'])
        self.assertEqual(word['examples_ar'][1], normalize('NFC', 'مَنْ سَتَرَ أَخَاهُ الْمُسْلِمَ فِي الدُّنْيَا سَتَرَهُ اللَّهُ يَوْمَ الْقِيَامَةِ'))
