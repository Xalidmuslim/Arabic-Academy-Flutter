import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print294_right_20261216.json'
L = 'entries_bayna_print294_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995'

class Print294(unittest.TestCase):
    def test_inventory_and_return_to_primary_scan(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَقِيَ لَكَمَ لَكِنَّ لَكِنَ لَمَّا لَمَحَ'),
                                 (L, 'left', 'لَمْحَةٌ لَمْسٌ لَنْ لَهَا لَهَاةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (294, 297, column))
            self.assertEqual(obj['original_scan_sha256'], SCAN)
            self.assertTrue(all(x['source_provenance']['scan_sha256'] == SCAN for x in obj['entries']))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_distinct_homographs_and_context(self):
        plain = card('entries_bayna_textbook_v1u11_20261209.json','bayna_textbook_v1u11_031')
        emphatic = card(R,'bayna_print294_right_20261216_1079')
        verb = card(R,'bayna_print294_right_20261216_1080')
        self.assertEqual([n(x['arabic']) for x in (plain, emphatic, verb)], list(map(n, ['لَكِنْ','لَكِنَّ','لَكِنَ'])))
        particle = card(R,'bayna_print294_right_20261216_1081')
        self.assertEqual(particle['source_provenance']['quran_references'], ['49:14','10:39','29:65','86:4'])
        self.assertEqual(card(R,'bayna_print294_right_20261216_1082')['source_provenance']['print_continuation_column'], 'left')
