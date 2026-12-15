import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print274_right_20261215.json'
L = 'entries_bayna_print274_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)


class Print274(unittest.TestCase):
    def test_inventory_and_cross_reference(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَلَّ قَلَائِدُ قِلَادَةٌ قِلَاعٌ قَلَاقِلُ قَلَبَ قَلَّبَ'), (L, 'left', 'قَلَعَ قَلْعَةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (274, 279, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card(R, 'bayna_print274_right_20261215_879')
        self.assertIn(n('قَلْعَةٍ'), json.dumps(a, ensure_ascii=False))
    def test_heart_continuation_and_excerpt_scope(self):
        a = card('entries.json', 'l1u15_012')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(a['source_provenance']['quran_reference'], '26:89')
        self.assertEqual(a['example_evidence'][0], 'printed_quran_full_verse')
        b = card('entries_level2_15_16.json', 'l2u15_032')
        self.assertEqual(b['source_provenance']['quran_reference'], '8:44')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_excerpt')
