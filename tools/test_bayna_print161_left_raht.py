import json
from pathlib import Path
import unittest


class BaynaPrint161RahtTest(unittest.TestCase):
    def test_group_and_pledge_have_separate_citation_bindings(self):
        path = Path('assets/data/entries_bayna_print161_left_raht_20261214.json')
        a, b = json.loads(path.read_text())['entries']
        self.assertEqual((a['arabic'], b['arabic']), ('رَهْطٌ', 'رَهَنَ'))
        self.assertEqual(a['source_provenance']['printed_plurals'], ['أَرْهُطٌ', 'أَرْهَاطٌ'])
        self.assertEqual(a['source_provenance']['quran_reference'], '27:48')
        self.assertEqual(b['source_provenance']['quran_reference'], '2:283')
        self.assertEqual(b['source_provenance']['printed_present'], 'يَرْهَنُ')
        self.assertEqual(b['examples_ar'][1], 'فَرِهَانٌ مَقْبُوضَةٌ')
