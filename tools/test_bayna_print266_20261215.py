import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print266_right_20261215.json'
L = 'entries_bayna_print266_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print266(unittest.TestCase):
    def test_inventory_and_plural_distinction(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَبَائِلُ قِبَابٌ قُبَبٌ قَبُحَ قُبْحٌ قَبَرَ قَبَسٌ قَبْضٌ'), (L, 'left', 'قَبَعَ قَبْوٌ قُبُورٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (266, 271, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_033')
        self.assertIn(n('مَقْبَرَةٍ'), a['source_provenance']['print_plural_note'])

    def test_homographs_and_boundaries(self):
        for f, ident, h in (
            ('entries.json', 'l1u13_016', 'قَبِلَ'),
            ('entries.json', 'l1u11_026', 'قَبْلَ'),
            ('entries_bayna_textbook_v4u11_20261211.json', 'bayna_textbook_v4u11_034', 'قَبَّلَ'),
        ):
            self.assertEqual(card(f, ident)['source_provenance']['printed_headword'], n(h))
        a = card('entries_level2_11_12.json', 'l2u11_014')
        self.assertEqual(a['source_provenance']['quran_references'], ['10:87', '2:144'])
        b = card('entries_bayna_textbook_v2u14_20261210.json', 'bayna_textbook_v2u14_043')
        self.assertEqual(b['source_provenance']['print_continuation_column'], 'left')
