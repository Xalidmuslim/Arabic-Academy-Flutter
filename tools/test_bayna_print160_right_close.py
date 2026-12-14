import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
class BaynaPrint160RightCloseTest(unittest.TestCase):
    def test_fragment_and_full_verses_keep_the_printed_boundary(self):
        rows=json.loads((ROOT/'entries_bayna_print160_right_close_20261214.json').read_text())['entries']
        a,b=rows
        self.assertEqual((a['arabic'],b['arabic']),('رَكَمَ','رُكْنٌ'))
        self.assertEqual(a['source_provenance']['quran_references'],['8:37','52:44'])
        self.assertTrue(a['examples_ar'][1].startswith('وَيَجْعَلَ'))
        self.assertTrue(a['examples_ar'][1].endswith(normalize('NFC','جَهَنَّمَ')))
        self.assertEqual(b['source_provenance']['continuation_print_column'],'left')
        self.assertEqual(b['example_evidence'][1],'printed_source_educational_example_not_verbatim_hadith')
