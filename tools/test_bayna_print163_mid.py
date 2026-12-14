import json
from pathlib import Path
import unittest

D=Path('assets/data')
FILE='entries_bayna_print163_right_mid_20261214.json'

class BaynaPrint163MidTest(unittest.TestCase):
    def test_inherited_senses_are_distinct_and_quote_boundaries_are_kept(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic']),('رَيْحَانٌ','رِيشٌ'))
        self.assertEqual(a['source_provenance']['quran_references'],['55:12','56:88–89'])
        self.assertEqual(a['example_evidence'],['printed_quran_excerpt','printed_quran_excerpt'])
        self.assertEqual(b['example_evidence'],['printed_source_example','printed_quran_excerpt'])
        self.assertTrue(b['examples_ar'][1].endswith('وَرِيشًا'))
        self.assertNotIn('وَلِبَاسُ التَّقْوَى',b['examples_ar'][1])
