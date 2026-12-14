import json
import unittest
from pathlib import Path
class Print181RightMiddleTest(unittest.TestCase):
    def test_loan_and_verb_are_distinct(self):
        D = Path('assets/data')
        name = 'entries_bayna_print181_right_middle_20261214.json'
        self.assertIn(name, (D/'corpus_manifest.json').read_text())
        rows = json.loads((D/name).read_text())['entries']
        self.assertEqual(rows[0]['source_provenance']['quran_reference'],'5:95')
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],'سُلْفَةٌ')
        r = next(x for x in json.loads((D/'entries_level2_15_16.json').read_text())['entries'] if x['id']=='l2u16_031')
        self.assertEqual(r['book_references'][0]['index'],31)
        self.assertEqual(r['source_provenance']['pdf_page'],185)
