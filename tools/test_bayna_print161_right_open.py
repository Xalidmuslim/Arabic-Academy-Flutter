import json
from pathlib import Path
import unittest

class BaynaPrint161OpenTest(unittest.TestCase):
    def test_symbol_keeps_printed_example_but_corrects_its_maths(self):
        a,b=json.loads(Path('assets/data/entries_bayna_print161_right_open_20261214.json').read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic']),('رَمْزٌ','رِمْشٌ'))
        self.assertEqual(a['source_provenance']['quran_reference'],'3:41')
        self.assertEqual(a['source_provenance']['pdf_page'],165)
        self.assertTrue(a['examples_ar'][0].rstrip('.').endswith('النَّاتِجَ'))
        self.assertIn('التَّسَاوِي',a['usage_note_ar'])
        self.assertEqual(a['example_evidence'][0],'printed_source_pedagogical_example_editorial_math_correction_in_usage_note')
        self.assertEqual(b['source_provenance']['printed_plurals'],['رُمُوشٌ'])
