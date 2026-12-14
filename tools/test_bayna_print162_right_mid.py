import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint162RightMidTest(unittest.TestCase):
    def test_two_headwords_have_distinct_grammatical_origins(self):
        path = D / 'entries_bayna_print162_right_mid_20261214.json'
        a, b = json.loads(path.read_text())['entries']
        self.assertEqual((a['arabic'], b['arabic']), (normalize('NFC', 'رُوتِينِيٌّ'), 'رَوْثٌ'))
        self.assertEqual(a['source_provenance']['derived_from'], 'رُوتِينٌ')
        self.assertEqual(b['source_provenance']['printed_image_scope'], 'illustration_not_lexical_gloss')

    def test_existing_recreation_verb_keeps_its_textbook_position(self):
        es = json.loads((D / 'entries_bayna_textbook_v2u02_20261209.json').read_text())['entries']
        a = next(e for e in es if e['id'] == 'bayna_textbook_v2u02_026')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'], 26)
        self.assertEqual(a['source_provenance']['printed_page'], 162)
        self.assertEqual(a['example_evidence'][:2], ['printed_source_example'] * 2)
