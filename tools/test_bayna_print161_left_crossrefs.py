import json
from pathlib import Path
import unittest
from unicodedata import normalize


class BaynaPrint161CrossRefsTest(unittest.TestCase):
    def test_closing_five_printed_cross_references(self):
        p = Path('assets/data/entries_bayna_print161_left_crossrefs_20261214.json')
        words = json.loads(p.read_text())['entries']
        previous = json.loads(p.with_name('entries_bayna_textbook_v4u10_20261211.json').read_text())['entries']
        e = next(e for e in previous if e['id'] == 'bayna_textbook_v4u10_019')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 19)
        words.insert(0, e)
        self.assertEqual([e['arabic'] for e in words],
                         ['رَوَائِحُ', 'رَوَائِعُ', 'رَوَابِطُ', 'رَوَابٍ', 'رُوَاةٌ'])
        self.assertEqual([e['source_provenance']['cross_reference'] for e in words],
                         ['رَائِحَةٌ', 'رَائِعٌ', 'رَابِطَةٌ', 'رَابِيَةٌ', 'رَاوٍ'])
        self.assertTrue(all(not e['book_references'] for e in words[1:]))
        self.assertEqual(words[1]['source_provenance']['editorial_singular_for_masterpiece'], 'رَائِعَةٌ')
        self.assertEqual(words[3]['source_provenance']['printed_alternate_headword'], normalize('NFC', 'الرَّوَابِي'))
        self.assertEqual(words[4]['source_provenance']['printed_alternate_singular'], normalize('NFC', 'الرَّاوِي'))
