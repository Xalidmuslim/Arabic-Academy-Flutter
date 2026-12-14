import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint161RahimTest(unittest.TestCase):
    def test_frightening_is_not_from_pledge_root(self):
        e, = json.loads((D / 'entries_bayna_print161_left_rahim_20261214.json').read_text())['entries']
        self.assertEqual(e['arabic'], 'رَهِيبٌ')
        self.assertIn('ر ه ب', e['grammar'][0])
        self.assertEqual(e['example_evidence'][0], 'printed_source_example')

    def test_pledge_adjective_keeps_textbook_position_and_quran_text(self):
        es = json.loads((D / 'entries_bayna_textbook_v3u13_20261210.json').read_text())['entries']
        e = next(e for e in es if e['id'] == 'bayna_textbook_v3u13_035')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 35)
        self.assertEqual(e['source_provenance']['printed_plurals'], ['رَهَائِنُ'])
        self.assertEqual(e['source_provenance']['quran_reference'], '52:21')
        self.assertEqual(e['examples_ar'][0], normalize('NFC', 'كُلُّ امْرِئٍ بِمَا كَسَبَ رَهِينٌ'))
