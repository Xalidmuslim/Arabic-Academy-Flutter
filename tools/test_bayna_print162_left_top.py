import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')
FILE = 'entries_bayna_print162_left_top_20261214.json'

class BaynaPrint162LeftTopTest(unittest.TestCase):
    def test_ethnonym_and_splendor_have_independent_source_entries(self):
        manifest = (D / 'corpus_manifest.json').read_text()
        self.assertIn(FILE, manifest)
        a, b = json.loads((D / FILE).read_text())['entries']
        self.assertEqual((a['arabic'], b['arabic']), (normalize('NFC', 'الرُّومُ'), 'رَوْنَقٌ'))
        self.assertEqual(a['examples_ar'], [normalize('NFC', 'غُلِبَتِ الرُّومُ')])
        self.assertEqual(a['example_evidence'], ['printed_quran_excerpt'])
        self.assertEqual(a['source_provenance']['printed_variants'], ['روم', 'الروم'])
        self.assertIn('رَوْنَقُهَا', b['examples_ar'][1])
        for e in (a, b):
            self.assertEqual(e['source_provenance']['printed_page'], 162)
            self.assertEqual(e['source_provenance']['pdf_page'], 166)
            self.assertEqual(e['book_references'], [])
