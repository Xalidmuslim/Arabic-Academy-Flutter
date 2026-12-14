import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173RightEndTest(unittest.TestCase):
    def test_swimming_id_formula_and_cross_column_example(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        swim = next(e for e in rows('entries.json') if e['id'] == 'l1u12_023')
        self.assertIn(swim['book_reference'], swim['book_references'])
        self.assertEqual(swim['source_provenance']['printed_present'], 'يَسْبَحُ')
        self.assertEqual(swim['example_evidence'][:2], ['printed_source_example'] * 2)
        new_path = 'entries_bayna_print173_right_end_20261214.json'
        self.assertIn(new_path, (D / 'corpus_manifest.json').read_text())
        formula, probe = rows(new_path)
        self.assertEqual(formula['source_provenance']['quran_parallel_references'], ['10:18', '30:40', '39:67'])
        self.assertNotIn('quran_reference', formula['source_provenance'])
        self.assertEqual(probe['source_provenance']['printed_present'], 'يَسْبُرُ')
        self.assertEqual(probe['examples_ar'][0], normalize('NFC', 'سَبَرَ الْبَاحِثُ جَمِيعَ جَوَانِبِ الْمَوْضُوعِ.'))
