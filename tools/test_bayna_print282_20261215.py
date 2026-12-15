import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print282_right_20261215.json'
L = 'entries_bayna_print282_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print282(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كُحْلِيٌّ كَدَّ كَدَحَ كَدَرَ كَدَّرَ كَدَّسَ'), (L, 'left', 'كَذَّبَ كَرَّ كَرَائِمُ كُرَّاسَةٌ كَرَاسِيُّ كَرْبٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (282, 287, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_print_and_reference_difference(self):
        a = card(R, 'bayna_print282_right_20261215_947')
        self.assertEqual(n(a['source_provenance']['printed_headword']), n('كَدَرَ'))
        self.assertIn(n('كَدِرَ'), a['source_provenance']['print_conjugation_note'])
        b = card(L, 'bayna_print282_left_20261215_955')
        self.assertEqual(b['source_provenance']['quran_reference'], '21:76')
        self.assertEqual(b['example_evidence'][0], 'printed_quran_excerpt')
