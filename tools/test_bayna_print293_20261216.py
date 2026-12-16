import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print293_right_20261216.json'
L = 'entries_bayna_print293_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6'

class Print293(unittest.TestCase):
    def test_inventory_and_scan_identity(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَغَا لَغَطٌ لُغْمٌ لِفَافَةٌ'),
                                 (L, 'left', 'لَفَتَ لَفَّقَ لَقَبٌ لُقَطَةٌ لُقْمَةٌ لَقَّنَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (293, 297, column))
            self.assertEqual(obj['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
            self.assertTrue(all(x['source_provenance']['scan_sha256'] == SCAN for x in obj['entries']))
    def test_cross_column_and_unmerged_homographs(self):
        wrap = card(R, 'bayna_print293_right_20261216_1070')
        self.assertEqual(wrap['source_provenance']['print_continuation_column'], 'left')
        lost = card(L, 'bayna_print293_left_20261216_1074')
        video = card('entries_nouns_arts_media_20261026.json','editorial_arts_20261026_084')
        self.assertEqual(lost['arabic'], n('لُقَطَةٌ'))
        self.assertEqual(video['arabic'], n('لَقْطَةٌ'))
        self.assertNotEqual(lost['id'], video['id'])
        old = card('entries_practical_textiles_20261025.json','editorial_textiles_20261025_057')
        self.assertIn(n('يَلُفُّ'), old['grammar'][0])
        self.assertEqual(old['source_provenance']['scan_sha256'], SCAN)
