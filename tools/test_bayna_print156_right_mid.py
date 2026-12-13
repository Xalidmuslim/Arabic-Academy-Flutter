import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path('assets/data')
FILE = 'entries_bayna_print156_right_mid_20261214.json'

def n(s):
    return normalize('NFC', s)

class BaynaPrint156RightMidTest(unittest.TestCase):
    def setUp(self):
        self.rows = {e['arabic']: e for e in json.loads((ROOT / FILE).read_text())['entries']}

    def test_exact_three_print_headings_and_cross_references(self):
        self.assertEqual(list(self.rows), ['رَصَاصٌ', 'رَصَاصَةٌ', 'رِصَانٌ'])
        self.assertEqual(self.rows['رَصَاصٌ']['source_provenance']['cross_reference'], 'رَصَاصَةٌ')
        self.assertEqual(self.rows['رِصَانٌ']['source_provenance']['cross_reference'], 'رَصِينٌ')
        self.assertTrue(all(x['source_provenance']['pdf_page'] == 160 for x in self.rows.values()))

    def test_singular_printed_plural_and_distinct_externally_sourced_sense(self):
        singular = self.rows['رَصَاصَةٌ']
        self.assertEqual(singular['source_provenance']['printed_plural'], 'رَصَاصٌ')
        self.assertEqual(singular['example_evidence'][0], 'printed_source_example')
        self.assertIn('رَصَاصَاتٌ', singular['grammar'][0])
        plural = self.rows['رَصَاصٌ']
        self.assertEqual(plural['additional_meaning_evidence'][0]['type'], 'independent_source_not_in_printed_headword')
        self.assertIn(n('فِلِزٌّ'), plural['additional_meanings_ar'][0])
