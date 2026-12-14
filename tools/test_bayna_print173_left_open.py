import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173LeftOpenTest(unittest.TestCase):
    def test_existing_ids_and_distinct_number_and_animal(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        relatives = next(e for e in rows('entries.json') if e['id'] == 'l1u2_020')
        self.assertIn(relatives['book_reference'], relatives['book_references'])
        self.assertEqual(relatives['source_provenance']['quran_reference'], '4:163')
        seven = next(e for e in rows('entries_bayna_textbook_v1u2_20261208.json')
                     if e['id'] == 'bayna_textbook_v1u2_018')
        seventy = next(e for e in rows('entries_bayna_textbook_v1u15_20261209.json')
                       if e['id'] == 'bayna_textbook_v1u15_027')
        self.assertEqual(seven['source_provenance']['quran_reference'], '2:196')
        self.assertEqual(seventy['source_provenance']['quran_reference'], '69:32')
        self.assertTrue(seven['examples_ar'][0].endswith('إِذَا رَجَعْتُمْ'))
        path = 'entries_bayna_print173_left_open_20261214.json'
        self.assertIn(path, (D / 'corpus_manifest.json').read_text())
        beast, = rows(path)
        seventeen = next(e for e in rows('entries_bayna_textbook_v1u14_20261209.json')
                         if e['id'] == 'bayna_textbook_v1u14_026')
        self.assertIn(seventeen['book_reference'], seventeen['book_references'])
        self.assertEqual(beast['arabic'], 'سَبُعٌ')
        self.assertEqual(beast['source_provenance']['quran_reference'], '5:3')
        self.assertEqual(seventeen['arabic'], 'سَبْعَةَ عَشَرَ')
        self.assertIn(normalize('NFC', 'سَبْعَ عَشْرَةَ طَالِبَةً'), seventeen['examples_ar'][1])
