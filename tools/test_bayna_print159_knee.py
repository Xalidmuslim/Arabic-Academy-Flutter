import json
from pathlib import Path
import unittest

B=Path('assets/data')
class BaynaPrint159KneeTest(unittest.TestCase):
    def test_singular_and_plural_are_not_the_collective_riders(self):
        rows=json.loads((B/'entries_bayna_print159_left_knees_20261214.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['رُكَبٌ','رُكْبَةٌ'])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],'رُكْبَةٌ')
        self.assertEqual(rows[1]['source_provenance']['printed_plurals'],['رُكَبٌ'])
        self.assertTrue(rows[1]['examples_ar'][0].startswith('جَثَى'))
        self.assertEqual(rows[1]['visual_verification']['pdf_page'],163)
