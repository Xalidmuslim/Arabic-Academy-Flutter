import json
from pathlib import Path
import unittest

D = Path('assets/data')


class BaynaPrint162ColumnTurnTest(unittest.TestCase):
    def test_kindergarten_and_garden_carry_across_same_printed_page(self):
        es = json.loads((D / 'entries_nouns_education_20261025.json').read_text())['entries']
        e = next(e for e in es if e['id'] == 'ind_noun_education_20261025_002')
        self.assertEqual(e['source_provenance']['printed_page'], 162)
        self.assertEqual(e['source_provenance']['printed_columns'], ['right', 'left'])
        self.assertEqual(e['source_provenance']['quran_reference'], '30:15')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 36)

    def test_fear_noun_is_not_the_damma_form(self):
        es = json.loads((D / 'entries_bayna_print162_left_open_20261214.json').read_text())['entries']
        e, = es
        self.assertEqual(e['arabic'], 'رَوْعٌ')
        self.assertEqual(e['source_provenance']['quran_reference'], '11:74')
