import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print284_right_20261215.json'
L = 'entries_bayna_print284_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print284(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كِسْوَةٌ كَشَّافَةٌ كَشَّافٌ كَشَّرَ'), (L, 'left', 'كَشَفَ كَظَمَ كَفَّ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (284, 289, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_cross_page_and_citation(self):
        a = card(L, 'bayna_print284_left_20261215_974')
        self.assertEqual(a['source_provenance']['printed_continuation_page'], 285)
        self.assertEqual(a['source_provenance']['quran_reference'], '5:11')
        self.assertEqual(a['example_evidence'][2], 'printed_quran_excerpt')
        self.assertIn(n('كَفَّ بَصَرُ'), a['examples_ar'][3])
