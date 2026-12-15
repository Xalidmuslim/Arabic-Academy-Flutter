import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print283_right_20261215.json'
L = 'entries_bayna_print283_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print283(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كُرْبَةٌ كُرْسِيٌّ كَرُمَ كَرَّهَ'), (L, 'left', 'كَرِيهٌ كَسَا كِسَاءٌ كَسَادٌ كُسَالَى كَسَدَ كَسَّرَ كَسَفَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (283, 288, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_hadith_variant_and_quran_excerpt(self):
        a = card(R, 'bayna_print283_right_20261215_956')
        self.assertIn('https://sunnah.com/bukhari:2442', a['sources'])
        self.assertIn('hadith_variant_note', a['source_provenance'])
        b = card(L, 'bayna_print283_left_20261215_965')
        self.assertEqual(b['source_provenance']['quran_reference'], '9:24')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_excerpt')
