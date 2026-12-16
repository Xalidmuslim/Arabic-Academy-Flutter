import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print289_right_20261216.json'
L = 'entries_bayna_print289_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)








class Print289(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَأْلَأَ لُؤْلُؤٌ لَئِيمٌ'), (L, 'left', 'لَائِقٌ اللَّائِي اللَّاتُ لَاحَ لَاحَقَ لَاذَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (289, 294, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_continuation_and_excerpt(self):
        a = card('entries_level4_draft_05_06.json', 'l4draft06_002')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        b = card(L, 'bayna_print289_left_20261216_1030')
        self.assertEqual(b['source_provenance']['quran_reference'], '58:2')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_excerpt')
