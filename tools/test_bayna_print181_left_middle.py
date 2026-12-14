import json
import unittest
import unicodedata
from pathlib import Path


class Print181LeftMiddleTest(unittest.TestCase):
    def test_existing_entries_cross_reference_and_excerpt(self):
        def row(file, id):
            return next(x for x in json.loads(Path('assets/data', file).read_text())['entries'] if x['id'] == id)
        norm = lambda s: unicodedata.normalize('NFC', s)
        refs = row('entries_bayna_textbook_v1u15_20261209.json', 'bayna_textbook_v1u15_031')
        self.assertEqual(len(refs['book_references']), 2)
        self.assertEqual(refs['source_provenance']['cross_reference'], norm('سَالِمٌ'))
        for fn, id in [('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_030'),('entries_bayna_textbook_v4u03_20261211.json','bayna_textbook_v4u03_035')]:
            r = row(fn, id)
            self.assertEqual(r['example_evidence'][:2], ['printed_source_example'] * 2)
            self.assertEqual(r['source_provenance']['pdf_page'], 185)
            self.assertEqual(r['source_provenance']['print_column'], 'left')
        sky = row('entries.json','l1u10_002')
        self.assertEqual(sky['examples_ar'][0], norm('وَزَيَّنَّا السَّمَاءَ الدُّنْيَا بِمَصَابِيحَ'))
        self.assertEqual(sky['book_references'][0]['printed_glossary_position'], 22)
        self.assertEqual(sky['source_provenance']['quran_reference'], '41:12')
