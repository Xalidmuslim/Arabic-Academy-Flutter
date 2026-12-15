import json
import unittest
import unicodedata
from pathlib import Path

class Print182LeftBottomTest(unittest.TestCase):
    def test_tooth_and_verb_keep_distinct_vowels(self):
        D = Path('assets/data')
        f = 'entries_bayna_print182_left_bottom_20261215.json'
        n = lambda s: unicodedata.normalize('NFC', s)
        self.assertIn(f, (D/'corpus_manifest.json').read_text())
        verb, grain = json.loads((D/f).read_text())['entries']
        self.assertEqual(verb['arabic'], n('سَنَّ'))
        self.assertIn(n('إِلَى يَوْمِ الْقِيَامَةِ'), verb['examples_ar'][1])
        self.assertEqual(grain['source_provenance']['cross_reference'], n('سُنْبُلَةٌ'))
        tooth = next(r for r in json.loads((D/'entries.json').read_text())['entries'] if r['id']=='l1u15_001')
        self.assertEqual(tooth['source_provenance']['quran_reference'], '5:45')
        self.assertEqual(tooth['examples_ar'][0], n('وَالسِّنَّ بِالسِّنِّ'))
        self.assertTrue(any(n('سِنَّ الدُّخُولِ') in x for x in tooth['examples_ar']))
