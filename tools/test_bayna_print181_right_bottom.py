import json
import unittest
import unicodedata
from pathlib import Path


class Print181RightBottomTest(unittest.TestCase):
    def test_existing_entries_and_printed_evidence(self):
        def row(file, id):
            return next(x for x in json.loads(Path('assets/data', file).read_text())['entries'] if x['id'] == id)

        norm = lambda s: unicodedata.normalize('NFC', s)
        travel = row('entries_bayna_textbook_v3u13_20261210.json', 'bayna_textbook_v3u13_038')
        greet = row('entries.json', 'level1_topic1_047')
        ladder = row('entries_practical_home_20261025.json', 'editorial_home_20261025_012')
        for r in (travel, greet, ladder):
            self.assertEqual(r['source_provenance']['printed_page'], 181)
            self.assertEqual(r['source_provenance']['pdf_page'], 185)
            self.assertEqual(len(r['examples_ar']), len(r['example_evidence']))
        self.assertEqual(travel['book_references'][0]['printed_glossary_position'], 38)
        self.assertEqual(travel['examples_ar'][1], norm('مَا سَلَكَكُمْ فِي سَقَرَ'))
        self.assertIn(norm('سَلَّمْتُ عَلَى الْحُضُورِ جَمِيعِهِمْ.'), greet['examples_ar'])
        self.assertTrue(any(norm('أَقَرَّ') in x for x in greet['synonyms']))
        self.assertEqual(ladder['book_references'][0]['printed_glossary_position'], 30)
        self.assertEqual(ladder['examples_ar'][1], norm('فَإِنِ اسْتَطَعْتَ أَنْ تَبْتَغِيَ نَفَقًا فِي الْأَرْضِ أَوْ سُلَّمًا فِي السَّمَاءِ فَتَأْتِيَهُمْ بِآيَةٍ'))
        self.assertEqual(ladder['source_provenance']['examples_continued_in_column'], 'left')
