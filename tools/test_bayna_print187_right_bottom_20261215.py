import json
import unittest
import unicodedata
from pathlib import Path


class Print187RightBottomTest(unittest.TestCase):
    def test_printed_register_and_column_transition(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print187_right_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        lift, mar = json.loads((d/f).read_text())['entries']
        self.assertEqual(lift['arabic'], n('شَالَ'))
        self.assertEqual(lift['source_provenance']['text_status'], 'printed_form_verified_register_pending')
        self.assertIn(n('تَشِيلَ'), lift['examples_ar'][0])
        self.assertIn(n('تَرْفَعَ'), lift['examples_ar'][1])
        self.assertEqual(mar['source_provenance']['example_continuation_column'], 'left')
        self.assertEqual(mar['examples_ar'][0], n('لَا يَنْبَغِي أَنْ تَشِينَ صَاحِبَكَ وَلَا غَيْرَهُ.'))
        old = json.loads((d/'entries_practical_textiles_20261025.json').read_text())['entries']
        self.assertEqual(next(x for x in old if x['id']=='editorial_textiles_20261025_042')['arabic'], n('شَالٌ'))
