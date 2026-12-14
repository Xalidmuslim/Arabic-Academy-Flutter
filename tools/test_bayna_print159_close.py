import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def n(s):
    return normalize('NFC',s)
class BaynaPrint159CloseTest(unittest.TestCase):
    def test_end_of_column_uses_two_distinct_forms_and_keeps_source_boundaries(self):
        rows=json.loads((ROOT/'entries_bayna_print159_left_close_20261214.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['رَكَدَ','رَكَّزَ'])))
        self.assertEqual([x['source_provenance']['printed_present'] for x in rows],list(map(n,['يَرْكُدُ','يُرَكِّزُ'])))
        self.assertEqual(rows[1]['source_provenance']['printed_sense_count'],2)
        self.assertEqual(rows[1]['example_evidence'][1],'printed_source_pedagogical_example_not_general_scientific_rule')
        self.assertTrue(all(x['source_provenance']['pdf_page']==163 for x in rows))
