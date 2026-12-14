import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175LeftTopTest(unittest.TestCase):
    def test_p175_left_top(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        heater = next(x for x in rows('entries.json') if x['id'] == 'l1u3_020')
        self.assertEqual(heater['book_reference']['index'], 20)
        self.assertEqual(heater['book_references'][0]['printed_glossary_position'], 29)
        self.assertEqual(heater['source_provenance']['print_column'], 'left')
        self.assertIn(normalize('NFC', 'سَخَّانَاتٌ'), heater['grammar'][0])
        self.assertEqual(heater['visual_verification']['printed_page'], 175)
        name = 'entries_bayna_print175_left_top_20261214.json'
        self.assertIn(name, (D / 'corpus_manifest.json').read_text())
        word, = rows(name)
        self.assertEqual(word['arabic'], 'سَخَافَةٌ')
        self.assertEqual(word['example_evidence'],
                         ['printed_source_example', 'editorial_example_i3rab_reviewed'])
