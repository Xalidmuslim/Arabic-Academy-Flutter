import json
import unittest
import unicodedata
from pathlib import Path


class Print183RightMiddleTest(unittest.TestCase):
    def test_three_distinct_vowel_patterns_and_their_sources(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        year = row('entries.json', 'l1u3_027')
        self.assertEqual(year['arabic'], n('سَنَةٌ'))
        self.assertEqual(year['source_provenance']['quran_references'], ['29:14', '18:11'])
        self.assertEqual(year['examples_ar'][0], n('فَلَبِثَ فِيهِمْ أَلْفَ سَنَةٍ إِلَّا خَمْسِينَ عَامًا'))
        self.assertTrue(any(x.get('printed_glossary_page') == 475 for x in year['book_references']))
        for file, id in [('entries_level2_11_12.json', 'l2u11_008'), ('entries_level3_03_04.json', 'l3u04_001')]:
            sunna = row(file, id)
            self.assertEqual(n(sunna['arabic']), n('سُنَّةٌ'))
            self.assertEqual(sunna['source_provenance']['quran_reference'], '48:23')
            self.assertEqual(sunna['examples_ar'][1], n('وَلَنْ تَجِدَ لِسُنَّةِ اللَّهِ تَبْدِيلًا'))
        doze = row('entries_bayna_print183_right_middle_20261215.json', 'bayna_print183_20261215_006')
        self.assertEqual(doze['arabic'], n('سِنَةٌ'))
        self.assertEqual(doze['source_provenance']['quran_reference'], '2:255')
        self.assertEqual(doze['examples_ar'][1], n('لَا تَأْخُذُهُ سِنَةٌ وَلَا نَوْمٌ'))
