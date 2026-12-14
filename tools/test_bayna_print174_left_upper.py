import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint174LeftUpperTest(unittest.TestCase):
    def test_existing_plural_links_and_printed_examples(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        smokes = next(e for e in rows('entries_bayna_textbook_v4u01_20261210.json')
                      if e['id'] == 'bayna_textbook_v4u01_038')
        self.assertIn(smokes['book_reference'], smokes['book_references'])
        self.assertEqual(smokes['source_provenance']['cross_reference'], 'سِجَارَةٌ')
        rug = next(e for e in rows('entries.json') if e['id'] == 'l1u3_016')
        self.assertEqual(rug['source_provenance']['printed_plurals'],
                         [normalize('NFC', 'سَجَّادَاتٌ'), 'سَجَاجِيدُ'])
        name = 'entries_bayna_print174_left_upper_20261214.json'
        self.assertIn(name, (D / 'corpus_manifest.json').read_text())
        smoke, bow = rows(name)
        self.assertEqual(smoke['arabic'], 'سِجَارَةٌ')
        self.assertEqual(bow['source_provenance']['quran_parallel_references'], ['15:30', '38:73'])
        self.assertEqual(bow['example_evidence'], ['printed_hadith_excerpt', 'printed_quran_excerpt'])
