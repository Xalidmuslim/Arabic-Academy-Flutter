import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print290_right_20261216.json'
L = 'entries_bayna_print290_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)








class Print290(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَازِمٌ لَامَسَ'), (L, 'left', 'لَبُؤَةٌ لُبْثٌ لَبِنَةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (290, 295, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_citations_and_reference(self):
        x = card(R, 'bayna_print290_right_20261216_1036')
        self.assertEqual(x['source_provenance']['parallel_quran_reference'], '5:6')
        self.assertEqual(x['example_evidence'][1], 'printed_quran_excerpt')
        a = card(L, 'bayna_print290_left_20261216_1038')
        self.assertEqual(a['source_provenance']['cross_reference'], n('لَبِثَ'))
