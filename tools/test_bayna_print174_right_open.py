import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint174RightOpenTest(unittest.TestCase):
    def test_existing_path_and_chronological_headwords(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        path = next(e for e in rows('entries_bayna_textbook_v2u03_20261210.json')
                    if e['id'] == 'bayna_textbook_v2u03_027')
        self.assertIn(path['book_reference'], path['book_references'])
        self.assertEqual(path['source_provenance']['quran_references'], ['4:115', '16:125', '9:60'])
        self.assertEqual(path['examples_ar'][1], normalize('NFC', 'وَيَتَّبِعْ غَيْرَ سَبِيلِ الْمُؤْمِنِينَ'))
        self.assertTrue(path['examples_ar'][4].endswith('فَرِيضَةً مِنَ اللَّهِ'.replace('اللَّهِ', normalize('NFC', 'اللَّهِ'))))
        file = 'entries_bayna_print174_right_top_20261214.json'
        self.assertIn(file, (D / 'corpus_manifest.json').read_text())
        capture, ingot = rows(file)
        self.assertEqual(capture['source_provenance']['printed_present'], 'يَسْبِي')
        self.assertEqual(ingot['source_provenance']['printed_plural'], 'سَبَائِكُ')
