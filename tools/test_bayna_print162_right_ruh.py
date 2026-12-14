import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint162RightRuhTest(unittest.TestCase):
    def test_existing_ruuh_retains_four_quran_examples_and_textbook_link(self):
        es = json.loads((D / 'entries_bayna_textbook_v3u04_20261210.json').read_text())['entries']
        a = next(e for e in es if e['id'] == 'bayna_textbook_v3u04_024')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'], 24)
        self.assertEqual(a['source_provenance']['quran_reference'], ['16:2', '42:52', '26:193', '17:85'])
        self.assertEqual(a['example_evidence'].count('printed_quran_excerpt'), 4)
        self.assertEqual(len(a['examples_ar']), len(a['example_evidence']))

    def test_relative_adjective_is_independent(self):
        f = D / 'entries_bayna_print162_right_ruh_20261214.json'
        a, = json.loads(f.read_text())['entries']
        self.assertEqual(a['arabic'], normalize('NFC', 'رُوحِيٌّ'))
        self.assertEqual(a['source_provenance']['derived_from'], 'رُوحٌ')
