import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print288_right_20261216.json'
L = 'entries_bayna_print288_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)







class Print288(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كُهُولَةٌ كَوَّاءٌ كُوَّةٌ كُوخٌ كَوَّرَ كُوعٌ كَوَّمَ كَوْمٌ'), (L, 'left', 'كَيْ كِيسٌ كَيَّفَ كَيْلٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (288, 293, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_print_continuation_and_measure_homograph(self):
        x = card(R, 'bayna_print288_right_20261216_1021')
        self.assertEqual(x['source_provenance']['print_continuation_column'], 'left')
        a = card(L, 'bayna_print288_left_20261216_1025')
        b = card('entries_bayna_textbook_v1u5_20261209.json', 'bayna_textbook_v1u5_039')
        self.assertNotEqual(n(a['arabic']), n(b['arabic']))
        c = card('entries_advanced_astronomy_20261025.json', 'editorial_astronomy_20261025_004')
        self.assertIn('print_definition_review_note', c['source_provenance'])
        self.assertEqual(c['example_evidence'][0], 'printed_quran_excerpt')
