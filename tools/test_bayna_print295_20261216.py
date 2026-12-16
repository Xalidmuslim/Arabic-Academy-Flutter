import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print295_right_20261216.json'
L = 'entries_bayna_print295_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995'

class Print295(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَهَبٌ لَهِجَ لَهِيبٌ لَوْ لَوَازِمُ'),
                                 (L, 'left', 'لَوْلَا لَوَّنَ لَيَالٍ لَيْتَ لَيْثٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (295, 298, column))
            self.assertEqual(obj['original_scan_sha256'], SCAN)
            self.assertTrue(all(x['source_provenance']['scan_sha256'] == SCAN for x in obj['entries']))
            self.assertEqual(' '.join(x['arabic'] for x in obj['entries']), n(words))
    def test_continuations(self):
        poem = card(L, 'bayna_print295_left_20261216_1097')
        self.assertEqual(poem['source_provenance']['print_continuation_page'], 296)
        self.assertEqual(poem['source_provenance']['print_continuation_pdf_page'], 299)
        for f, ident in [('entries.json','l1u11_024'),('entries_level2_15_16.json','l2u15_029')]:
            x = card(f, ident)
            self.assertEqual(x['source_provenance']['print_continuation_column'], 'left')
            self.assertEqual(n(x['arabic']), n('لَوَّثَ'))
