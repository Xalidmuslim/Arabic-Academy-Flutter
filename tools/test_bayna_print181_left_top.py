import json
import unittest
import unicodedata
from pathlib import Path


class Print181LeftTopTest(unittest.TestCase):
    def test_primary_cross_reference_and_restored_head(self):
        D = Path('assets/data')
        def row(file, id):
            return next(x for x in json.loads((D/file).read_text())['entries'] if x['id'] == id)
        new_file = 'entries_bayna_print181_left_top_20261215.json'
        self.assertIn(new_file, (D/'corpus_manifest.json').read_text())
        r = row(new_file, 'bayna_print181_20261215_011')
        norm = lambda s: unicodedata.normalize('NFC', s)
        self.assertEqual(norm('سَلِيقَةٌ'), r['arabic'])
        self.assertIn(norm('سَلَائِقُ'), r['grammar'][0])
        source = row('entries_level2_11_12.json', 'l2u12_014')['source_provenance']
        self.assertEqual(source['cross_reference'], 'سَلَكَ')
        self.assertEqual(source['print_column'], 'left')
        r = row('entries_bayna_textbook_v3u01_20261210.json', 'bayna_textbook_v3u01_016')
        self.assertEqual(r['book_references'][0]['chapter'], 1)
        self.assertEqual(r['source_provenance']['pdf_page'], 185)
